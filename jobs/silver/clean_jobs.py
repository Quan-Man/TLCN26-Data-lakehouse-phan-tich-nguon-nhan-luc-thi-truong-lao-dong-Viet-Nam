#!/usr/bin/env python3

from __future__ import annotations

import hashlib
import unicodedata
from collections import OrderedDict
import html
import io
import json
import re
import os
from tqdm import tqdm
from html.parser import HTMLParser
from urllib.parse import urlsplit, urlunsplit

from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from zoneinfo import ZoneInfo

import csv
from pathlib import Path

import argparse
from collections import Counter
import logging
import shutil
import sys
import tempfile
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.normalization import normalize_whitespace
from common.job_snapshot_state import prior_status, apply_status
from common import job_snapshot_state

def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()

def clean_text(value):
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError("Expected string, got " + type(value).__name__)
    return normalize_whitespace(value)

class _HTMLText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.hidden += 1
        if tag in {"br", "p", "div", "li", "tr", "h1", "h2", "h3"}:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style"}:
            self.hidden = max(0, self.hidden - 1)
        if tag in {"p", "div", "li", "tr"}:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)

def clean_multiline(value):
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError("Expected multiline string")
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    if re.search(r"</?(?:p|div|li|br|span|ul|ol|b|strong|script|style)\b", value, re.I):
        parser = _HTMLText()
        parser.feed(value)
        value = "".join(parser.parts)
    value = html.unescape(value)
    lines = [clean_text(line) or "" for line in value.split("\n")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() or None

def clean_array(value):
    if value is None:
        return None
    if not isinstance(value, list):
        raise ValueError("Expected array of strings")
    return list(dict.fromkeys(x for item in value if (x := clean_text(item))))

def normalize_source(value):
    value = clean_text(value)
    if not value:
        return None
    value = value.casefold()
    return {"timviec365.vn": "timviec365", "careerviet.vn": "careerviet"}.get(value, value)

def normalize_url(value):
    value = clean_text(value)
    if not value:
        return None
    try:
        parsed = urlsplit(value)
        if parsed.scheme.lower() not in {"http", "https"} or not parsed.hostname:
            return None
        if parsed.username or parsed.password or re.search(r"\s", value):
            return None
        port = parsed.port
        host = parsed.hostname.lower()
        if ":" in host:
            host = "[" + host + "]"
        netloc = host + (":" + str(port) if port else "")
        return urlunsplit((parsed.scheme.lower(), netloc, parsed.path, parsed.query, ""))
    except ValueError:
        return None

def job_identity(source, source_id, url):
    if not source:
        raise ValueError("SOURCE_NAME_MISSING")
    if source_id:
        return canonical_hash(["job", source, "source_id", source_id])
    if url:
        return canonical_hash(["job", source, "url", url])
    raise ValueError("JOB_IDENTITY_MISSING")

LOCAL_TZ = ZoneInfo("Asia/Ho_Chi_Minh")
NUM = r"\d+(?:[.,]\d+)*"
MONEY = r"(?:triệu|tr|nghìn|ngàn|k|vnđ|vnd|đồng|₫|usd|eur|\$|€)"

def parse_date(value, flags=None, flag="DATE_PARSE_FAILED"):
    value = clean_text(value)
    if value is None:
        return None
    # Bắt ngày tuyệt đối; không suy ngày từ '3 giờ trước'.
    match = re.fullmatch(r"(\d{2}[/-]\d{2}[/-]\d{4}|\d{4}-\d{2}-\d{2})(?:\s*\([^\n]*\))?", value)
    if match:
        for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d"):
            try:
                return datetime.strptime(match[1], fmt).date().isoformat()
            except ValueError:
                pass
    if flags is not None:
        flags.append(flag)
    return None

def parse_timestamp(value, flags=None):
    value = clean_text(value)
    if value is None:
        return None
    try:
        if not re.match(r"^\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}", value):
            raise ValueError("Not an ISO timestamp")
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=LOCAL_TZ)
            if flags is not None:
                flags.append("TIMEZONE_ASSUMED")
        return dt.astimezone(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")
    except ValueError:
        if flags is not None:
            flags.append("CRAWLED_AT_PARSE_FAILED")
        return None

def local_date(timestamp):
    return datetime.fromisoformat(timestamp.replace("Z", "+00:00")).astimezone(LOCAL_TZ).date().isoformat() if timestamp else None

def decimal_string(value):
    return format(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), ".2f")

def _number(token, multiplier):
    if multiplier != 1:
        if not re.fullmatch(r"\d+(?:[.,]\d{1,2})?", token):
            raise ValueError("Ambiguous scaled amount")
        return Decimal(token.replace(",", ".")) * multiplier
    if re.fullmatch(r"\d+", token):
        return Decimal(token)
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+|\d{1,3}(?:,\d{3})+", token):
        return Decimal(token.replace(".", "").replace(",", ""))
    raise ValueError("Ambiguous amount")

def _normalize(value):
    return (clean_text(value) or "").casefold().replace("–", "-").replace("—", "-")

def _bounds(body, unit_pattern):
    # Fullmatch để không lấy nhầm tiền thưởng/năm kinh nghiệm khác trong chuỗi.
    unit = "(?:" + unit_pattern + ")?"
    pair = re.fullmatch(r"(?:từ\s+)?(" + NUM + r")\s*(" + unit_pattern + r")?\s*(?:-|đến|tới)\s*(" + NUM + r")\s*(" + unit_pattern + r")?", body)
    if pair:
        return "RANGE", pair[1], pair[3], True, True, pair[2], pair[4]
    single = re.fullmatch(r"(?:(từ|trên|hơn|ít nhất|tối thiểu|đến|tới|tối đa|dưới|>=|>|<=|<)\s*)?(" + NUM + r")\s*(" + unit_pattern + r")?", body)
    if not single:
        raise ValueError("Unsupported numeric text")
    prefix, value, raw_unit = single.groups()
    if prefix in {"từ", "trên", "hơn", "ít nhất", "tối thiểu", ">", ">="}:
        return "LOWER_BOUND", value, None, prefix not in {"trên", "hơn", ">"}, None, raw_unit, raw_unit
    if prefix in {"đến", "tới", "tối đa", "dưới", "<", "<="}:
        return "UPPER_BOUND", None, value, None, prefix not in {"dưới", "<"}, raw_unit, raw_unit
    return "FIXED", value, value, True, True, raw_unit, raw_unit

def parse_salary(value):
    body = _normalize(value)
    body = re.sub(r"^lương\s*:\s*", "", body)
    out = dict(salary_min_vnd=None, salary_max_vnd=None, salary_midpoint_vnd=None,
               salary_type="MISSING", salary_currency=None)
    flags = []
    if not body:
        return out, ["SALARY_MISSING"]
    if body in {"thỏa thuận", "thoả thuận", "cạnh tranh", "negotiable", "competitive"}:
        out["salary_type"] = "NEGOTIABLE"
        return out, flags
    else:
        flags.append("SALARY_PARSED")
    currencies = set()
    if re.search(r"\busd\b|\$", body): currencies.add("USD")
    if re.search(r"\beur\b|€", body): currencies.add("EUR")
    if re.search(r"\b(?:vnđ|vnd|đồng)\b|₫", body): currencies.add("VND")
    if len(currencies) > 1:
        out["salary_type"] = "UNPARSED"
        return out, flags + ["SALARY_MIXED_CURRENCIES"]
    currency = next(iter(currencies), None)
    scaled = bool(re.search(r"\b(?:triệu|tr|nghìn|ngàn|k)\b", body))
    if currency is None and scaled:
        currency = "VND"
        flags.append("SALARY_CURRENCY_INFERRED")
    out["salary_currency"] = currency
    if currency and currency != "VND":
        out["salary_type"] = "UNPARSED"
        return out, flags + ["SALARY_NON_VND"]
    # Bỏ tiền tệ, giữ đơn vị triệu/nghìn tại từng cận để xử lý '10 triệu - 15 triệu'.
    body = re.sub(r"\b(?:vnđ|vnd|đồng)\b|₫", "", body).strip()
    try:
        typ, low, high, li, hi, lu, hu = _bounds(body, r"triệu|tr|nghìn|ngàn|k")
        if not currency:
            raise ValueError("Currency unknown")
        def multiplier(unit):
            return Decimal(1000000 if unit in {"triệu", "tr"} else 1000 if unit in {"nghìn", "ngàn", "k"} else 1)
        lower = _number(low, multiplier(lu or hu)) if low else None
        upper = _number(high, multiplier(hu or lu)) if high else None
        if (lower is not None and upper is not None and lower > upper):
            raise ValueError("Invalid range")
        if any(x is not None and (x < 0 or x >= Decimal("1e16")) for x in [lower, upper]):
            raise ValueError("Decimal overflow")
        out.update(salary_type=typ,
                   salary_min_vnd=decimal_string(lower) if lower is not None else None,
                   salary_max_vnd=decimal_string(upper) if upper is not None else None,
                   salary_midpoint_vnd=decimal_string((lower+upper)/2) if lower is not None and upper is not None else None)
    except (ValueError, InvalidOperation):
        out["salary_type"] = "UNPARSED"
        flags.append("SALARY_UNPARSED")
    return out, flags

def parse_experience(value):
    body = _normalize(value)
    out = dict(experience_min_years=None, experience_max_years=None, experience_type="MISSING")
    if not body:
        return out, []
    if body in {"không yêu cầu", "chưa có kinh nghiệm", "không yêu cầu kinh nghiệm"}:
        out["experience_type"] = "NO_REQUIREMENT"
        return out, []
    try:
        # Chỉ parse trường kinh nghiệm riêng, không đoán từ đoạn requirement nhiều số.
        body = re.sub(r"\s+kinh nghiệm$", "", body)
        typ, lo, hi, li, ui, lu, hu = _bounds(body, r"năm|tháng")
        if not (lu or hu): raise ValueError("Missing unit")
        def years(s, unit):
            if s is None: return None
            number = Decimal(s.replace(",", ".")) / (12 if unit == "tháng" else 1)
            if not 0 <= number.quantize(Decimal('0.01'),rounding=ROUND_HALF_UP) <= Decimal('999.99'): raise ValueError("Out of range")
            return number
        lower, upper = years(lo, lu or hu), years(hi, hu or lu)
        if lower is not None and upper is not None and lower > upper: raise ValueError("Invalid range")
        out.update(experience_type=typ,
                   experience_min_years=decimal_string(lower) if lower is not None else None,
                   experience_max_years=decimal_string(upper) if upper is not None else None)
        return out, []
    except (ValueError, InvalidOperation):
        out["experience_type"] = "UNPARSED"
        return out, ["EXPERIENCE_UNPARSED"]

def normalize_company(source, value):
    name = clean_text(value)
    if not name: return None
    normalized = name.casefold()
    return dict(company_id=canonical_hash(["company", source, normalized]),
                company_name=name, normalized_name=normalized, source_name=source,
                identity_status="PROVISIONAL_NAME")

def read_csv(path, required):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not set(required).issubset(reader.fieldnames or []):
            raise ValueError(f"{path}: cần các cột {required}")
        return list(reader)

def as_bool(value, default=False):
    if value is None or value == "": return default
    if str(value).strip().casefold() in {"1", "true", "yes"}: return True
    if str(value).strip().casefold() in {"0", "false", "no"}: return False
    raise ValueError("Giá trị boolean CSV không hợp lệ: " + str(value))

def skill_name_issue(name):
    if not name or not any(c.isalpha() for c in name):
        return 'NO_LETTERS'
    if name[0] in "&'\"-,;:!?/)]}" or name[-1] in ",;:!?":
        return 'EDGE_PUNCTUATION'
    if any(unicodedata.category(c).startswith('C') for c in name):
        return 'CONTROL_CHARACTER'
    # Preserve internal dots in .NET, Node.js and version numbers.
    if re.search(r'[.!?;:]\s+\S', name):
        return 'POSSIBLE_CROSS_SENTENCE'
    return None


def valid_skill_name(name):
    return skill_name_issue(name) is None


def validate_skill_span(text, span, min_confidence):
    try:
        label = span['label']
        a, b = span['start'], span['end']
        score = float(span['score'])
        raw = span['text']
        if label not in {'HARD_SKILL', 'SOFT_SKILL'}:
            return None, 'INVALID_LABEL'
        if type(a) is not int or type(b) is not int or not 0 <= a < b <= len(text):
            return None, 'INVALID_OFFSET'
        if not min_confidence <= score <= 1:
            return None, 'INVALID_OR_LOW_CONFIDENCE'
        if not isinstance(raw, str) or raw != text[a:b]:
            return None, 'SOURCE_TEXT_MISMATCH'
        if '\n' in raw or '\r' in raw:
            return None, 'CROSS_LINE'
        def word_char(c):
            return c.isalnum() or c == '_' or unicodedata.category(c).startswith('M')
        if (a > 0 and word_char(text[a-1]) and word_char(text[a])) or (b < len(text) and word_char(text[b-1]) and word_char(text[b])):
            return None, 'PARTIAL_WORD'
        name = normalize_whitespace(unicodedata.normalize('NFC', raw))
        return name, skill_name_issue(name)
    except (KeyError, TypeError, ValueError, OverflowError):
        return None, 'MALFORMED_SPAN'


class SkillRecovery:
    """Recover only phrases containing the exact validated NER offsets."""
    def __init__(self, path):
        self.path = Path(path)
        self.digest = file_hash(self.path)
        self.rules = {}
        self.unmatched_policy = {}
        self.counts = Counter()
        self.audit = []
        for row in read_csv(path, ['skill_type','fragment','phrase','canonical_name']):
            label, fragment, phrase, name = (row[k] for k in ('skill_type','fragment','phrase','canonical_name'))
            key = (label, self.key(fragment))
            if label not in {'HARD_SKILL','SOFT_SKILL'} or not valid_skill_name(name) or not fragment.strip() or not phrase.strip():
                raise ValueError('Invalid recovery rule')
            pattern = re.compile(r'(?<!\w)' + r'[ \t]+'.join(re.escape(w) for w in phrase.split()) + r'(?!\w)', re.I)
            policy = row.get('unmatched_policy') or 'QUARANTINE'
            if policy not in {'QUARANTINE', 'KEEP_REVIEW'}:
                raise ValueError('Invalid recovery unmatched policy')
            if key in self.unmatched_policy and self.unmatched_policy[key] != policy:
                raise ValueError('Conflicting recovery unmatched policy')
            self.unmatched_policy[key] = policy
            self.rules.setdefault(key, []).append((pattern, name))

    @staticmethod
    def key(name):
        return normalize_whitespace(unicodedata.normalize('NFC', name)).casefold()

    def resolve(self, job_id, text, span, name):
        rules = self.rules.get((span['label'], self.key(name)))
        if not rules:
            return None, False
        a, b = span['start'], span['end']
        lo, hi = max(0, a-100), min(len(text), b+100)
        matches = {}
        for pattern, canonical in rules:
            for m in pattern.finditer(text, lo, hi):
                if m.start() <= a < b <= m.end():
                    matches.setdefault((m.start(), m.end()), set()).add(canonical)
        # Prefer a containing phrase, never choose between overlapping
        # but non-containing phrases merely by length.
        maximal = {k: v for k, v in matches.items() if not any(
            other != k and other[0] <= k[0] and k[1] <= other[1]
            for other in matches)}
        recovered = sorted(next(iter(maximal.values()))) if len(maximal) == 1 else []
        status = 'RECOVERED' if recovered else 'NEEDS_REVIEW'
        self.counts[status] += 1
        self.audit.append(dict(job_id=job_id, skill_type=span['label'], extracted_skill_name=name,
            recovered_name=recovered[0] if len(recovered) == 1 else None, recovered_names=recovered, status=status, start=a, end=b,
            source_text_sha256=hashlib.sha256(text.encode('utf-8')).hexdigest(),
            raw_skill_text=text[lo:hi]))
        return recovered, bool(recovered) or self.unmatched_policy[(span['label'], self.key(name))] == 'QUARANTINE'


class NLPSkillExtractor:
    """NER extraction followed by dynamic SBERT normalization."""
    def __init__(self, checkpoint):
        self.checkpoint = checkpoint
        self.ner = None
        self.skills = {}
        self.cache = OrderedDict()
        self.prefetched = {}
        self.fresh = set()
        self.cache_size = int(os.getenv('JOBS_NER_CACHE_SIZE', '4096'))
        if self.cache_size < 1:
            raise ValueError('JOBS_NER_CACHE_SIZE must be positive')
        self.rejected_skills = []
        self.recovery = None
        self.min_confidence = float(os.getenv("JOBS_NER_MIN_CONFIDENCE", "0.75"))
        if not 0 <= self.min_confidence <= 1:
            raise ValueError("Invalid NER threshold")
        self.cache_hits = 0
        self.cache_misses = 0

    def _model(self):
        if self.ner is None:
            from jobs.nlp.ner import SkillNER
            self.ner = SkillNER(self.checkpoint)
        return self.ner

    def _remember(self, text, spans):
        self.cache[text] = spans
        self.cache.move_to_end(text)
        while len(self.cache) > self.cache_size:
            self.cache.popitem(last=False)

    def prefetch(self, texts):
        self.prefetched = {}
        self.fresh = set()
        missing = []
        for text in dict.fromkeys(t for t in texts if t):
            if text in self.cache:
                self.prefetched[text] = self.cache[text]
                self.cache.move_to_end(text)
            else:
                missing.append(text)
        if missing:
            results = self._model().predict_batch(missing)
            if len(results) != len(missing):
                raise RuntimeError('NER batch output count mismatch')
            for text, spans in zip(missing, results):
                self.prefetched[text] = spans
                self.fresh.add(text)
                self._remember(text, spans)
                self.cache_misses += 1

    def predict(self, text):
        if text in self.prefetched:
            if text in self.fresh:
                self.fresh.remove(text)
            else:
                self.cache_hits += 1
            return self.prefetched[text]
        if text in self.cache:
            self.cache_hits += 1
            self.cache.move_to_end(text)
            return self.cache[text]
        spans = self._model().predict(text)
        self.cache_misses += 1
        self._remember(text, spans)
        return spans

    def extract(self, job_id, texts):
        selected = {}
        for text in texts:
            if not text:
                continue
            for span in self.predict(text):
                name, issue = validate_skill_span(text, span, self.min_confidence)
                if issue:
                    self.rejected_skills.append(dict(job_id=job_id, reason=issue,
                        span_repr=repr(span), source_text_sha256=hashlib.sha256(text.encode('utf-8')).hexdigest()))
                    continue
                label = span['label']
                recovered, targeted = self.recovery.resolve(job_id, text, span, name) if self.recovery else (None, False)
                if targeted and not recovered:
                    continue  # Preserve uncertain evidence in recovery audit, not analytical facts.
                for target in (recovered or [name]):
                    normalized = unicodedata.normalize('NFC', target.casefold())
                    sid = canonical_hash(['ner-skill-v1', label, normalized])
                    self.skills[sid] = dict(skill_id=sid, skill_name=normalized, skill_type=label)
                    a, b = span['start'], span['end']
                    score = float(span['score'])
                    if not 0 <= score <= 1:
                        raise RuntimeError('Invalid NER confidence')
                    row = dict(job_id=job_id, skill_id=sid,
                               skill_name=normalized, skill_type=label,
                               extracted_skill_name=name, similarity_score=1.0,
                               raw_skill_text=text[max(0,a-100):min(len(text),b+100)],
                               confidence_score=score)
                    if recovered:
                        row['_recovered_name'] = target
                    if sid not in selected or (bool(row.get('_recovered_name')), score) > (bool(selected[sid].get('_recovered_name')), selected[sid]['confidence_score']):
                        selected[sid] = row
        return [selected[sid] for sid in sorted(selected)]



class NormalizedCacheExtractor(NLPSkillExtractor):
    def __init__(self, path):
        import sqlite3
        super().__init__("normalized-cache-v4")
        self.path = Path(path).resolve()
        self.digest = file_hash(self.path)
        self.db = sqlite3.connect(self.path.as_uri() + "?mode=ro", uri=True)
        if self.db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("Normalized SQLite integrity failure")
        self.metadata = json.loads(self.db.execute("SELECT value FROM metadata").fetchone()[0])
        meta = self.metadata
        if meta.get("cache_version") != "skill-normalized-v4-trial" or meta.get("schema_version") != 1:
            raise ValueError("Unsupported normalized cache version")
        source = meta["source_ner_metadata"]
        expected = {"ner_sha256": file_hash(ROOT/"jobs/nlp/ner.py"),
                    "normalization_sha256": file_hash(ROOT/"jobs/common/normalization.py"),
                    "confidence": self.min_confidence,
                    "aggregation": os.getenv("JOBS_NER_AGGREGATION", "first")}
        if any(source.get(k) != v for k,v in expected.items()):
            raise ValueError("Normalized cache source configuration mismatch")
        if self.db.execute("SELECT count(*) FROM predictions").fetchone()[0] != meta["total_texts"]:
            raise ValueError("Normalized cache text count mismatch")
        self.ner = self
        self.methods = Counter()
        self.display_names = {}
        total = 0
        for text, payload in self.db.execute("SELECT text, spans FROM predictions"):
            for span in json.loads(payload):
                name = span["normalized_skill_name"]
                key = (span["label"], unicodedata.normalize("NFC", name.casefold()))
                self.display_names[key] = min(name, self.display_names.get(key, name))
                total += 1
        if total != meta["accepted_spans"]:
            raise ValueError("Normalized cache span count mismatch")

    def enable_incremental(self, path, mapping_dir):
        import sqlite3
        self.incremental_path = Path(path).resolve()
        if self.incremental_path == self.path:
            raise ValueError("Incremental cache must differ from V4 cache")
        self.incremental_path.parent.mkdir(parents=True, exist_ok=True)
        self.incremental_db = sqlite3.connect(self.incremental_path, timeout=30)
        self.incremental_db.execute("CREATE TABLE IF NOT EXISTS cache (signature TEXT, text TEXT, spans TEXT, PRIMARY KEY(signature,text))")
        self.incremental_db.commit()
        self.incremental_recovery = SkillRecovery(mapping_dir / 'skill_recovery_rules.csv')
        self.incremental_mapping = HybridSkillMapping(mapping_dir / 'pipeline_skill_mapping_updated.csv')
        self.incremental_model = None
        self.incremental_checkpoint = resolve_ner_checkpoint()
        model_hash = file_hash(Path(self.incremental_checkpoint) / 'model.safetensors')
        if model_hash != self.metadata['source_ner_metadata']['model_sha256']:
            raise ValueError('Incremental NER model differs from V4 model')
        self.incremental_signature = canonical_hash([self.digest, model_hash,
            self.incremental_recovery.digest, self.incremental_mapping.digest,
            file_hash(Path(__file__)), self.min_confidence,
            os.getenv('JOBS_NER_AGGREGATION','first')])
        self.surface_names = {}
        for text, payload in self.db.execute('SELECT text, spans FROM predictions'):
            for span in json.loads(payload):
                key = (span['label'], SkillRecovery.key(span['text']))
                self.surface_names.setdefault(key,set()).add(span['normalized_skill_name'])
        self.incremental_counts = Counter()

    def _normalize_new(self, text, spans):
        accepted = []
        for span in spans:
            raw, issue = validate_skill_span(text, span, self.min_confidence)
            if issue:
                self.incremental_counts['REJECTED'] += 1
                continue
            label = span['label']
            recovered, targeted = self.incremental_recovery.resolve('TEXT_CACHE', text, span, raw)
            key = (label, SkillRecovery.key(raw))
            names = self.surface_names.get(key, set())
            rules = self.incremental_mapping.groups.get(key, [])
            if recovered:
                candidates = recovered
            elif key in self.incremental_recovery.rules or targeted:
                candidates = []
            elif len(names) == 1 and not any(r['quality_status'] != 'TRIAL_ACCEPTED' for r in rules):
                candidates = list(names)
            else:
                candidates = []
            resolved = []
            for name in candidates:
                canonical = self.display_names.get((label, unicodedata.normalize('NFC', name.casefold())))
                if canonical:
                    resolved.append(dict(span, normalized_skill_name=canonical,
                        normalization_method='INCREMENTAL_CONTEXT' if recovered else 'INCREMENTAL_EXACT_V4',
                        quality_status='TRIAL_ACCEPTED'))
            if not resolved:
                self.incremental_counts['NEEDS_REVIEW'] += 1
                accepted.append(dict(span, quality_status='NEEDS_REVIEW'))
            else:
                accepted.extend(resolved)
        return accepted

    def predict_batch(self, texts):
        result = {}
        missing = []
        for text in dict.fromkeys(texts):
            row = self.db.execute("SELECT spans FROM predictions WHERE text=?", (text,)).fetchone()
            if row is not None:
                result[text] = json.loads(row[0])
                continue
            if not hasattr(self, 'incremental_db'):
                raise RuntimeError("Missing normalized cache text: " + hashlib.sha256(text.encode("utf-8")).hexdigest())
            row = self.incremental_db.execute('SELECT spans FROM cache WHERE signature=? AND text=?', (self.incremental_signature,text)).fetchone()
            if row is None:
                missing.append(text)
            else:
                result[text] = json.loads(row[0])
                self.incremental_counts['CACHE_HIT'] += 1
        if missing:
            if self.incremental_model is None:
                from jobs.nlp.ner import SkillNER
                self.incremental_model = SkillNER(self.incremental_checkpoint)
            predictions = self.incremental_model.predict_batch(missing)
            if len(predictions) != len(missing):
                raise RuntimeError('Incremental NER output count mismatch')
            with self.incremental_db:
                for text, spans in zip(missing,predictions):
                    result[text] = self._normalize_new(text,spans)
                    self.incremental_db.execute('INSERT INTO cache VALUES (?,?,?)', (self.incremental_signature,text,json.dumps(result[text],ensure_ascii=False)))
                    self.incremental_counts['NEW_TEXT'] += 1
        return [result[t] for t in texts]

    def predict(self, text):
        return self.predict_batch([text])[0]

    def extract(self, job_id, texts):
        selected = {}
        for text in texts:
            if not text:
                continue
            spans = self.prefetched[text] if text in self.prefetched else self.predict(text)
            self.cache_hits += 1
            for span in spans:
                if span.get("quality_status") == "NEEDS_REVIEW" and hasattr(self, "incremental_db"):
                    self.rejected_skills.append(dict(job_id=job_id, reason="INCREMENTAL_NEEDS_REVIEW", span_repr=repr(span), source_text_sha256=hashlib.sha256(text.encode("utf-8")).hexdigest()))
                    continue
                raw, issue = validate_skill_span(text, span, self.min_confidence)
                name = span["normalized_skill_name"]
                if issue or not valid_skill_name(name) or span["quality_status"] != "TRIAL_ACCEPTED":
                    raise RuntimeError("Invalid normalized cache span: " + str(issue))
                label = span["label"]
                name = self.display_names[(label, unicodedata.normalize("NFC", name.casefold()))]
                sid = canonical_hash(["ner-skill-v1", label, unicodedata.normalize("NFC", name.casefold())])
                a,b = span["start"],span["end"]
                row = dict(job_id=job_id, skill_id=sid, skill_name=name, skill_type=label,
                           extracted_skill_name=raw, raw_skill_text=text[max(0,a-100):b+100],
                           confidence_score=float(span["score"]), similarity_score=1.0)
                self.methods[span["normalization_method"]] += 1
                self.skills[sid] = dict(skill_id=sid, skill_name=name, skill_type=label)
                if sid not in selected or row["confidence_score"] > selected[sid]["confidence_score"]:
                    selected[sid] = row
        return [selected[k] for k in sorted(selected)]


class HybridSkillMapping:
    """Conservative trial: exact surface lookup; never infer missing context."""
    def __init__(self, path):
        self.path = Path(path)
        self.digest = file_hash(self.path)
        self.counts = Counter()
        self.audit = []
        self.groups = {}
        self.display = {}
        self.recovery_names = {}
        for r in read_csv(self.path, ['skill_type','skill_text_recovered','previous_skill_name','final_skill_name','final_method','quality_status']):
            key = (r['skill_type'], self.key(r['skill_text_recovered']))
            self.groups.setdefault(key, []).append(r)
        for key, rows in self.groups.items():
            for r in rows:
                name = r['final_skill_name']
                if r['quality_status'] == 'TRIAL_ACCEPTED' and valid_skill_name(name):
                    k = (key[0], self.key(name))
                    self.display[k] = min(name, self.display.get(k, name))

    @staticmethod
    def key(name):
        return normalize_whitespace(unicodedata.normalize('NFC', name)).casefold()

    def resolve(self, row, previous):
        label = row['skill_type']
        raw = row['extracted_skill_name']
        if row.get('_recovered_name'):
            self.counts['CONTEXT_RECOVERED'] += 1
            return row['_recovered_name']
        exact = self.recovery_names.get((label, self.key(raw)))
        if exact:
            self.counts['RECOVERY_EXACT_NAME'] += 1
            return exact
        rows = self.groups.get((label, self.key(raw)), [])
        names = {r['final_skill_name'] for r in rows}
        if rows and len(names) == 1 and all(r['quality_status'] == 'TRIAL_ACCEPTED' for r in rows) and valid_skill_name(next(iter(names))):
            name = next(iter(names))
            status = 'MAPPED_TRIAL'
        else:
            # Keep original evidence, not a potentially incorrect SBERT merge.
            name = raw
            status = 'NEEDS_REVIEW' if rows else 'UNMAPPED'
            self.audit.append(dict(job_id=row['job_id'], skill_type=label, extracted_skill_name=raw, previous_skill_name=previous, reason=status, raw_skill_text=row['raw_skill_text']))
        key = (label, self.key(name))
        self.counts[status] += 1
        return self.display.get(key, key[1])


def normalize_skills_sbert(entries, extractor, previous_dir, hybrid=None):
    """Deterministic representative matching, restricted to the same NER type."""
    import numpy as np
    from sentence_transformers import SentenceTransformer
    threshold = float(os.getenv('JOBS_SBERT_THRESHOLD', '0.85'))
    if not 0 <= threshold <= 1:
        raise ValueError('Invalid SBERT threshold')
    frequencies = Counter((r['skill_type'], r['skill_name']) for entry in entries for r in entry[3])
    candidates = set(frequencies)
    if not candidates:
        return entries
    # Retain only prior representatives independently observed in this run.
    # This prevents an obsolete malformed name from attracting fresh candidates.
    prior = set()
    if previous_dir is not None:
        import pyarrow.parquet as pq
        path = previous_dir / 'job_skills.parquet'
        if path.exists() and {'skill_type', 'skill_name', 'similarity_score'}.issubset(pq.read_schema(path).names):
            prior = {(r['skill_type'], r['skill_name']) for r in pq.read_table(path, columns=['skill_type','skill_name']).to_pylist()}
    prior = {(typ, unicodedata.normalize('NFC', name.casefold())) for typ, name in prior}
    prior &= candidates
    model = SentenceTransformer(os.getenv('JOBS_SBERT_MODEL', 'sentence-transformers/paraphrase-multilingual-mpnet-base-v2'), device='cpu')
    keys = sorted(candidates | prior)
    names = sorted({name for _, name in keys})
    vectors = model.encode(names, batch_size=int(os.getenv('JOBS_SBERT_BATCH_SIZE','32')), normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=True)
    if not np.isfinite(vectors).all():
        raise ValueError('Invalid SBERT embeddings')
    index = {name:i for i,name in enumerate(names)}
    mapping = {}
    for label in ('HARD_SKILL','SOFT_SKILL'):
        reps = sorted(name for typ,name in prior if typ == label)
        rep_set = set(reps)
        matrix = np.empty((len(keys), vectors.shape[1]), dtype=vectors.dtype)
        for i,name in enumerate(reps): matrix[i] = vectors[index[name]]
        for name in sorted((n for t,n in candidates if t == label),
                           key=lambda n: (-frequencies[label,n], n)):
            if name in rep_set:
                mapping[label,name] = (name,1.0)
                continue
            score = -1.0
            if reps:
                scores = matrix[:len(reps)] @ vectors[index[name]]
                best = int(np.argmax(scores))
                score = float(np.clip(scores[best],-1,1))
            if score >= threshold:
                mapping[label,name] = (reps[best],score)
            else:
                matrix[len(reps)] = vectors[index[name]]
                reps.append(name); rep_set.add(name)
                mapping[label,name] = (name,1.0)
    extractor.skills.clear()
    result = []
    for job, company, locs, rows, envelope in entries:
        selected = {}
        for row in rows:
            label = row['skill_type']
            name, score = mapping[label,row['skill_name']]
            if hybrid is not None:
                name = hybrid.resolve(row, name)
            sid = canonical_hash(['ner-skill-v1',label,unicodedata.normalize('NFC',name.casefold())])
            r = dict(row,skill_id=sid,skill_name=name,similarity_score=score)
            r.pop('_recovered_name', None)
            if row.get('_recovered_name'):
                r['similarity_score'] = 1.0  # Exact phrase recovery, not SBERT similarity.
            extractor.skills[sid] = dict(skill_id=sid,skill_name=name,skill_type=label)
            if sid not in selected or (r['confidence_score'],r['similarity_score']) > (selected[sid]['confidence_score'],selected[sid]['similarity_score']):
                selected[sid] = r
        result.append((job,company,locs,[selected[k] for k in sorted(selected)],envelope))
    return result


def job_skill_texts(payload):
    # All candidates, including source-provided skill labels, must pass NER.
    texts = [clean_multiline(payload.get(k, payload.get(k+'_raw')))
             for k in ('requirements', 'description')]
    texts.extend(clean_array(payload.get('skills', payload.get('skills_raw'))) or [])
    return texts


def extract_job_info(job_id, payload, extractor):
    return extractor.extract(job_id, job_skill_texts(payload))

class LocationNormalizer:
    def __init__(self, dictionary, aliases, policy="strict"):
        if policy not in {"strict", "reference"}: raise ValueError("Unknown location policy")
        self.policy = policy
        self.locations = {}
        self.aliases = {}
        for row in read_csv(dictionary, ["location_id", "province_code", "location_name", "location_name_normalized", "location_type"]):
            lid = row["location_id"]
            if not lid or lid in self.locations: raise ValueError("location_id trùng/rỗng")
            self.locations[lid] = row
        for row in read_csv(aliases, ["alias", "location_id"]):
            if row['location_id'] not in self.locations: raise ValueError("Unknown location_id")
            if as_bool(row.get('requires_context')): continue
            key = clean_text(row['alias'])
            if not key: raise ValueError("Location alias empty")
            self.aliases.setdefault(key.casefold(), set()).add(row['location_id'])

    def lookup(self, text, crawl_date):
        text = clean_text(text)
        if not text: return None
        candidates = []
        for lid in self.aliases.get(text.casefold(), set()):
            row = self.locations[lid]
            if self.policy == 'strict':
                if not crawl_date:
                    continue
                valid_from = row.get('valid_from')
                valid_to = row.get('valid_to')
                reference_date = row.get('reference_date')
                if valid_from:
                    if crawl_date < valid_from or (valid_to and crawl_date > valid_to):
                        continue
                elif reference_date:
                    if crawl_date != reference_date:
                        continue
                # Nếu dictionary không có mốc hiệu lực thì mặc định chấp nhận alias.
            candidates.append(lid)
        return candidates[0] if len(candidates) == 1 else None

    def resolve(self, job_id, value, work_location, crawl_date):
        flags = []
        structured = None
        if work_location is not None:
            if not isinstance(work_location, dict): raise ValueError("work_location phải là object")
            structured = clean_text(work_location.get('province'))
        if value is not None and not isinstance(value, str): raise ValueError("location phải là string")
        tokens = [t for item in re.split(r"[,;\n|]+", value or "") if (t := clean_text(item))]
        if structured: tokens.append(structured)
        ids = {}
        unresolved = []
        for token in tokens:
            lid = self.lookup(token, crawl_date)
            if lid: ids[lid] = self.locations[lid]
            else: unresolved.append(token)
        primary = self.lookup(structured, crawl_date) if structured else None
        if primary is None and not structured and len(ids) == 1 and not unresolved:
            primary = next(iter(ids))
        if structured and len(tokens) == 2 and tokens[0].casefold() != structured.casefold():
            flags.append("LOCATION_CONFLICT")
        if unresolved or not tokens: flags.append("LOCATION_UNRESOLVED")
        if self.policy == 'reference' and ids: flags.append("LOCATION_REFERENCE_VINTAGE")
        rows = [dict(job_id=job_id, location_id=lid, location_name=r['location_name'])
                for lid, r in sorted(ids.items())]
        return rows, primary, unresolved, flags

def identify(envelope):
    payload = envelope['raw_payload']
    source = normalize_source(payload.get('source_name'))
    sid = payload.get('job_id')
    if isinstance(sid, int) and not isinstance(sid, bool): sid = str(sid)
    sid = clean_text(sid)
    title = clean_text(payload.get('job_title', payload.get('job_title_raw')))
    if not title: raise ValueError("JOB_TITLE_MISSING")
    url = normalize_url(payload.get('job_url'))
    return job_identity(source, sid, url), source, sid, title, url

def version_rank(envelope):
    p, m = envelope['raw_payload'], envelope['_metadata']
    return (parse_timestamp(p.get('crawled_at')) or '',
            parse_date(p.get('updated_at',p.get('updated_at_raw'))) or '',
            parse_timestamp(m.get('ingested_at')) or '',
            canonical_hash([m.get('source_file_sha256'),m.get('row_number'),m.get('record_sha256')]),
            canonical_hash(envelope))

def deduplicate_jobs(envelopes):
    winners, duplicates, quarantine = {}, [], []
    for envelope in envelopes:
        try:
            key = identify(envelope)[0]
            # Validate types for rank now; malformed row is reviewable, not fatal to batch.
            rank = version_rank(envelope)
        except (ValueError, TypeError, KeyError) as exc:
            quarantine.append(dict(reason=str(exc), bronze_record=envelope))
            continue
        old = winners.get(key)
        if old is not None:
            if rank > version_rank(old):
                loser, winners[key] = old, envelope
            else:
                loser = envelope
            duplicates.append(dict(job_id=key, loser_metadata=loser['_metadata']))
        else:
            winners[key] = envelope
    return winners, duplicates, quarantine

COMMON = {
    'job_postings': {
        'job_id':'string!', 'source_name':'string!', 'source_job_id':'string', 'job_title':'string!',
        'occupation_id':'string', 'company_id':'string', 'primary_location_id':'string',
        'salary_min_vnd':'decimal(18,2)', 'salary_max_vnd':'decimal(18,2)', 'salary_midpoint_vnd':'decimal(18,2)',
        'salary_type':'string!', 'salary_currency':'string',
        'experience_min_years':'decimal(5,2)', 'experience_max_years':'decimal(5,2)', 'experience_type':'string!',
        'education_level':'string', 'job_level':'string', 'employment_type':'string', 'working_model':'string',
        'working_time':'string', 'job_description':'string', 'job_requirements':'string',
        'posted_date':'date', 'expiration_date':'date', 'source_updated_date':'date', 'source_url':'string',
        'record_status':'string!', 'crawled_at':'timestamp', 'processed_at':'timestamp!',
        'category_name':'string', 'source_industry_labels':'array', 'source_field_labels':'array',
        'source_requirement_items':'array', 'raw_id':'string!', 'ingestion_batch_id':'string!', 'source_file':'string!',
        'source_record_index':'int!', 'ingested_at':'timestamp', 'data_quality_flags':'array!',
        'unresolved_location_labels':'array!', 'business_hash':'string!',
        'gold_process':'boolean!', 'gold_content_hash':'string!', 'gold_processed_at':'timestamp',
    },
    'companies': {'company_id':'string!', 'company_name':'string!', 'normalized_name':'string!', 'source_name':'string!', 'identity_status':'string!'},
    'job_locations': {'job_id':'string!', 'location_id':'string!', 'location_name':'string!'},
    'job_skills': {'job_id':'string!', 'skill_id':'string!', 'skill_name':'string!',
                   'skill_type':'string!', 'extracted_skill_name':'string!', 'raw_skill_text':'string!',
                   'confidence_score':'double!', 'similarity_score':'double!'},
}
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.table_catalog import table_spec
PRIMARY_KEYS = {name: table_spec(name)['primary_key'] for name in COMMON}

def validate_tables(tables, skill_ids, location_ids):
    from decimal import Decimal
    jobs = {r['job_id']:r for r in tables['job_postings']}
    companies = {r['company_id'] for r in tables['companies']}
    for name, columns in COMMON.items():
        keys = set()
        for row in tables[name]:
            if set(row) != set(columns):
                missing_columns = sorted(set(columns) - set(row))
                extra_columns = sorted(set(row) - set(columns))

                raise ValueError(
                    f"Schema field mismatch: {name}\n"
                    f"Missing columns: {missing_columns}\n"
                    f"Extra columns: {extra_columns}\n"
                    f"Expected columns: {columns}\n"
                    f"Actual columns: {list(row.keys())}"
                )
            key = tuple(row[k] for k in PRIMARY_KEYS[name])
            if key in keys: raise ValueError('Duplicate key: ' + name)
            keys.add(key)
            for col, spec in columns.items():
                v = row[col]
                if spec.endswith('!') and (v is None or v == ''):
                    raise ValueError('Required value missing: ' + name + '.' + col)
                if v is None: continue
                typ = spec.rstrip('!')
                if typ in {'string','date','timestamp'} and not isinstance(v,str): raise ValueError('String expected: '+col)
                if typ == 'boolean' and type(v) is not bool: raise ValueError('Boolean expected: '+col)
                if typ == 'int' and type(v) is not int: raise ValueError('Int expected: '+col)
                if typ == 'array' and (not isinstance(v,list) or any(not isinstance(x,str) for x in v)): raise ValueError('String array expected: '+col)
                if typ.startswith('decimal') and Decimal(v) < 0: raise ValueError('Negative decimal: '+col)
    source_keys = [(r['source_name'],r['source_job_id']) for r in jobs.values() if r['source_job_id']]
    if len(source_keys) != len(set(source_keys)): raise ValueError('Duplicate source job')
    for r in jobs.values():
        if r['company_id'] and r['company_id'] not in companies: raise ValueError('Company FK failed')
        if r['salary_currency'] != 'VND' and any(r[k] is not None for k in ['salary_min_vnd','salary_max_vnd','salary_midpoint_vnd']): raise ValueError('Non-VND salary')
        for prefix,suffix in [('salary','vnd'),('experience','years')]:
            lo,hi = r[f'{prefix}_min_{suffix}'],r[f'{prefix}_max_{suffix}']
            if lo is not None and hi is not None and Decimal(lo)>Decimal(hi): raise ValueError('Reversed range')
    locations = {(r['job_id'], r['location_id']) for r in tables['job_locations']}
    for r in tables['job_locations']:
        if r['job_id'] not in jobs or r['location_id'] not in location_ids: raise ValueError('Location FK failed')
    for r in jobs.values():
        if r['primary_location_id'] and (r['job_id'], r['primary_location_id']) not in locations: raise ValueError('Primary location absent')
    for r in tables['job_skills']:
        if r['job_id'] not in jobs or r['skill_id'] not in skill_ids: raise ValueError('Skill FK failed')
        if not valid_skill_name(r['skill_name']) or not valid_skill_name(r['extracted_skill_name']): raise ValueError('Invalid skill name')
        if r['skill_type'] not in {'HARD_SKILL', 'SOFT_SKILL'}: raise ValueError('Invalid skill type')
        if r['skill_id'] != canonical_hash(['ner-skill-v1', r['skill_type'], unicodedata.normalize('NFC',r['skill_name'].casefold())]): raise ValueError('Skill identity mismatch')
        if not -1 <= r['similarity_score'] <= 1: raise ValueError('Invalid similarity')
        if r['confidence_score'] is not None and not 0 <= r['confidence_score'] <= 1: raise ValueError('Invalid confidence')

def write_parquet(path, rows, columns):
    try:
        import pyarrow as pa
        import pyarrow.parquet as pq
    except ImportError as exc:
        raise RuntimeError('Parquet cần pyarrow; cài requirements-silver.txt hoặc dùng --format jsonl') from exc
    from datetime import date, datetime
    from decimal import Decimal
    import re
    types = {'string':pa.string(), 'date':pa.date32(), 'timestamp':pa.timestamp('us',tz='UTC'),
             'boolean':pa.bool_(), 'int':pa.int32(), 'double':pa.float64(), 'array':pa.list_(pa.string())}
    fields, typed = [], []
    for name,spec in columns.items():
        typ = spec.rstrip('!')
        dec = re.fullmatch(r'decimal\((\d+),(\d+)\)',typ)
        fields.append(pa.field(name,pa.decimal128(int(dec[1]),int(dec[2])) if dec else types[typ],nullable=not spec.endswith('!')))
    for row in rows:
        record = {}
        for name,spec in columns.items():
            val = row[name]
            if val is not None:
                if spec.startswith('decimal'): val = Decimal(val)
                elif spec.rstrip('!') == 'date': val = date.fromisoformat(val)
                elif spec.rstrip('!') == 'timestamp': val = datetime.fromisoformat(val.replace('Z','+00:00'))
            record[name] = val
        typed.append(record)
    pq.write_table(pa.Table.from_pylist(typed,schema=pa.schema(fields)),path,compression='snappy')

def file_hash(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''): digest.update(chunk)
    return digest.hexdigest()

def write_json(path,value):
    Path(path).write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')

def write_jsonl(path,rows):
    with Path(path).open('w',encoding='utf-8',newline='\n') as stream:
        for row in rows:
            stream.write(json.dumps(row,ensure_ascii=False,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n')

def read_jsonl(path):
    with Path(path).open(encoding='utf-8-sig') as stream:
        for index,line in enumerate(stream,1):
            if not line.strip(): continue
            try:
                row = json.loads(line)
            except ValueError as exc: raise ValueError(f'{path}:{index}: JSONL hỏng') from exc
            if not isinstance(row,dict) or not isinstance(row.get('raw_payload'),dict) or not isinstance(row.get('_metadata'),dict):
                raise ValueError(f'{path}:{index}: cần raw_payload object + _metadata object')
            yield row

def safe_child(root,relative):
    root = Path(root).resolve()
    path = (root/relative).resolve()
    if not path.is_relative_to(root) or path == root: raise ValueError('Đường dẫn manifest không hợp lệ')
    return path

def read_bronze(root):
    root = Path(root).resolve()
    if not root.is_dir(): raise FileNotFoundError('Không có thư mục Bronze: '+str(root))
    manifests = sorted(root.rglob('manifest.json'))
    records,inputs = [],[]
    for path in manifests:
        if any(part.startswith('.') for part in path.relative_to(root).parts): continue
        manifest = json.loads(path.read_text(encoding='utf-8'))
        if manifest.get('status') != 'completed' or manifest.get('dataset') != 'bronze.job_posting': continue
        count = 0
        for item in manifest['files']:
            data_path = safe_child(path.parent,item['records_path'])
            if file_hash(data_path) != item['records_sha256']: raise ValueError('Bronze checksum mismatch: '+str(data_path))
            rows = list(read_jsonl(data_path))
            if len(rows) != item['record_count']: raise ValueError('Bronze record_count mismatch')
            for row in rows:
                m = row['_metadata']
                if m.get('run_id') != manifest['run_id']: raise ValueError('Bronze run_id mismatch')
                if canonical_hash(row['raw_payload']) != m.get('record_sha256'): raise ValueError('Bronze payload checksum mismatch')
            records.extend(rows)
            count += len(rows)
        if count != manifest['total_records']: raise ValueError('Bronze total_records mismatch')
        inputs.append(dict(path=str(path),sha256=file_hash(path),run_id=manifest['run_id'],records=count))
    if not inputs: raise ValueError('Không tìm thấy Bronze manifest completed; chạy ingest_job_posting.py trước')
    return records,inputs

def minio_client():
    try:
        from minio import Minio
    except ImportError as exc: raise RuntimeError('Cần pip install minio khi dùng MinIO') from exc
    endpoint = os.getenv('MINIO_ENDPOINT','').strip()
    access = os.getenv('MINIO_ACCESS_KEY') or os.getenv('MINIO_ROOT_USER')
    secret = os.getenv('MINIO_SECRET_KEY') or os.getenv('MINIO_ROOT_PASSWORD')
    if not endpoint or not access or not secret: raise ValueError('Thiếu biến môi trường MINIO_ENDPOINT/ACCESS_KEY/SECRET_KEY')
    secure_text = os.getenv('MINIO_SECURE','true').strip().lower()
    if secure_text not in {'true','false','1','0'}: raise ValueError('MINIO_SECURE phải là true/false')
    secure = secure_text in {'true','1'}
    if '://' in endpoint:
        url = urlsplit(endpoint)
        if url.scheme not in {'http','https'} or not url.hostname or url.path not in {'','/'} or url.query or url.fragment or url.username or url.password:
            raise ValueError('MINIO_ENDPOINT không hợp lệ')
        secure,endpoint = url.scheme == 'https',url.netloc
    return Minio(endpoint,access_key=access,secret_key=secret,secure=secure)

def download_bronze(uri,destination):
    url = urlsplit(uri)
    if url.scheme != 's3' or not url.netloc or url.query or url.fragment: raise ValueError('Dùng s3://bucket/prefix')
    prefix = url.path.strip('/')
    if any(p in {'.','..'} for p in prefix.split('/')): raise ValueError('Unsafe S3 prefix')
    prefix = prefix+'/' if prefix else ''
    client = minio_client()
    found = False
    for obj in client.list_objects(url.netloc,prefix=prefix,recursive=True):
        if obj.object_name != f"{prefix}manifest.json": 
            continue
        relative = obj.object_name[len(prefix):]
        manifest_path = safe_child(destination,relative)
        manifest_path.parent.mkdir(parents=True,exist_ok=True)
        client.fget_object(url.netloc,obj.object_name,str(manifest_path))
        manifest = json.loads(manifest_path.read_text())
        if manifest.get('status') != 'completed' or manifest.get('dataset') != 'bronze.job_posting':
            manifest_path.unlink()
            continue
        base = obj.object_name.rsplit('/',1)[0]
        for item in manifest['files']:
            target = safe_child(manifest_path.parent,item['records_path'])
            target.parent.mkdir(parents=True,exist_ok=True)
            client.fget_object(url.netloc,base+'/'+item['records_path'],str(target))
        found = True
    if not found: raise ValueError('Không có Bronze completed trong '+uri)

def _upload_legacy_snapshot(snapshot, bucket, prefix, pointer, create_bucket=False):
    """Lưu snapshot và cập nhật các đường dẫn ổn định dưới current/."""
    snapshot = Path(snapshot)
    prefix = prefix.strip('/')
    if not prefix or any(p in {'','.','..'} for p in prefix.split('/')): raise ValueError('Unsafe MinIO prefix')

    manifest_path = snapshot / 'manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    output_format = manifest['format']
    formats = {'jsonl': ('jsonl',), 'parquet': ('parquet',), 'both': ('jsonl', 'parquet')}
    if output_format not in formats:
        raise ValueError('Định dạng Silver trong manifest không hợp lệ')
    table_files = [f'{table}.{ext}' for table in COMMON for ext in formats[output_format]]
    for filename in table_files:
        if filename not in manifest['files'] or not (snapshot / filename).is_file():
            raise ValueError(f'Snapshot Silver thiếu bảng {filename}')

    client = minio_client()
    if not client.bucket_exists(bucket):
        if not create_bucket: raise ValueError('Bucket Silver chưa tồn tại; tạo bucket hoặc dùng --create-bucket')
        client.make_bucket(bucket)

    def put_file(path, key):
        client.fput_object(bucket, key, str(path))
        if client.stat_object(bucket, key).size != path.stat().st_size:
            raise RuntimeError(f'MinIO size verification failed: {key}')

    def put_json(key, value):
        payload = json.dumps(value, ensure_ascii=False).encode('utf-8')
        client.put_object(bucket, key, io.BytesIO(payload), len(payload), content_type='application/json')

    base = f'{prefix}/snapshots/{snapshot.name}'
    files = sorted(p for p in snapshot.rglob('*') if p.is_file() and p != manifest_path)
    files.append(manifest_path)
    for path in files:
        put_file(path, f'{base}/{path.relative_to(snapshot).as_posix()}')

    current_prefix = f'{prefix}/current/'
    current_manifest = dict(
        dataset=manifest['dataset'], status='updating', snapshot_id=manifest['snapshot_id'],
        snapshot=pointer['snapshot'], processed_at=manifest['processed_at'], format=output_format,
        table_counts=manifest['table_counts'], files={name: manifest['files'][name] for name in table_files},
    )
    # current/ ghi đè từng object. Đánh dấu đang cập nhật trước khi chạm vào bảng.
    put_json(f'{current_prefix}manifest.json', current_manifest)
    for filename in table_files:
        put_file(snapshot / filename, f'{current_prefix}{filename}')

    # Chỉ dọn file bảng thuộc định dạng cũ nếu lần chạy đổi --format.
    stale_keys = {
        f'{current_prefix}{table}.{ext}' for table in COMMON for ext in ('jsonl', 'parquet')
    } - {f'{current_prefix}{name}' for name in table_files}
    if stale_keys:
        stale_objects = [
            item.object_name for item in client.list_objects(bucket, prefix=current_prefix, recursive=False)
            if item.object_name in stale_keys
        ]
        for key in stale_objects:
            client.remove_object(bucket, key)

    current_manifest['status'] = 'completed'
    put_json(f'{current_prefix}manifest.json', current_manifest)
    put_json(f'{prefix}/latest.json', pointer)
    return f's3://{bucket}/{base}'

EDUCATION = {
    'cao đẳng':'COLLEGE', 'đại học':'UNIVERSITY', 'trung cấp':'INTERMEDIATE',
    'thpt':'HIGH_SCHOOL', 'trung học':'HIGH_SCHOOL', 'cử nhân':'UNIVERSITY',
    'sau đại học':'POSTGRADUATE', 'thạc sĩ':'MASTER', 'tiến sĩ':'DOCTORATE',
    'chứng chỉ':'CERTIFICATE', 'không yêu cầu':'NOT_REQUIRED',
}
JOB_LEVEL = {'nhân viên':'STAFF','trưởng phòng':'DEPARTMENT_MANAGER', 'thực tập sinh':'INTERN',
             'trưởng nhóm':'TEAM_LEADER','giám đốc':'DIRECTOR'}
EMPLOYMENT = {'toàn thời gian cố định':'FULL_TIME','toàn thời gian':'FULL_TIME','full-time':'FULL_TIME',
              'bán thời gian':'PART_TIME','part-time':'PART_TIME','thực tập':'INTERNSHIP'}

def lookup(value, dictionary, flags, code):
    text = clean_text(value)
    if not text: return None
    result = dictionary.get(text.casefold())
    if result is None: flags.append(code)
    return result

def labels(value):
    if isinstance(value,str): return [clean_text(value)] if clean_text(value) else []
    return clean_array(value)

def transform_job(envelope, processed_at, skill_normalizer, location_normalizer):
    p, meta = envelope['raw_payload'],envelope['_metadata']
    job_id, source, sid, title, url = identify(envelope)
    flags = []
    if not sid: flags.append('SOURCE_JOB_ID_MISSING')
    if p.get('job_url') and not url: flags.append('SOURCE_URL_INVALID')
    company = normalize_company(source,p.get('company',p.get('company_raw')))
    if not company: flags.append('COMPANY_MISSING')
    row = {name:None for name in COMMON['job_postings']}
    def get(name): return p.get(name,p.get(name+'_raw'))
    crawl = parse_timestamp(p.get('crawled_at'),flags)
    if crawl is None: flags.append('CRAWLED_AT_MISSING')
    posted = parse_date(get('posted_date'), flags, 'POSTED_DATE_PARSE_FAILED')
    if not posted: flags.append('POSTED_DATE_MISSING')
    expiration = parse_date(get('expiration_date'),flags,'EXPIRATION_DATE_PARSE_FAILED')
    updated = parse_date(p.get('updated_at',p.get('updated_at_raw')), flags,'UPDATED_DATE_UNRESOLVED')
    salary,salary_flags = parse_salary(get('salary'))
    experience,experience_flags = parse_experience(get('experience'))
    flags.extend(salary_flags+experience_flags)
    location_rows,primary,unresolved,location_flags = location_normalizer.resolve(job_id,get('location'),p.get('work_location',p.get('work_location_raw')),local_date(crawl))
    flags.extend(location_flags)
    skills = extract_job_info(job_id,p,skill_normalizer)
    if not p.get('skills',p.get('skills_raw')): flags.append('SKILLS_NOT_PROVIDED')
    education = clean_text(get('education'))
    if education: education = education.casefold().removesuffix(' trở lên')
    edu_level = lookup(education,EDUCATION,flags,'EDUCATION_UNMAPPED')
    # Không suy nghề/ngành kinh tế từ tên nhóm tuyển dụng nếu thiếu crosswalk đã duyệt.
    flags.extend(['OCCUPATION_UNRESOLVED','INDUSTRY_UNRESOLVED'])
    model = lookup(p.get('working_model'),{'onsite':'ONSITE','remote':'REMOTE','hybrid':'HYBRID'},flags,'WORKING_MODEL_UNMAPPED')
    if not model: flags.append('WORKING_MODEL_UNKNOWN')
    ingestion_time = parse_timestamp(meta.get('ingested_at'),flags)
    if not meta.get('run_id') or not meta.get('source_file'): raise ValueError('BRONZE_LINEAGE_MISSING')
    if type(meta.get('row_number')) is not int or meta['row_number'] < 1: raise ValueError('BRONZE_ROW_NUMBER_INVALID')
    row.update(job_id=job_id,source_name=source,source_job_id=sid,job_title=title,
        company_id=company['company_id'] if company else None,primary_location_id=primary,
        crawled_at=crawl,processed_at=processed_at,posted_date=posted,expiration_date=expiration,
        source_updated_date=updated,source_url=url,education_level=edu_level,
        job_level=lookup(p.get('position_level',p.get('job_level_raw')),JOB_LEVEL,flags,'JOB_LEVEL_UNMAPPED'),
        employment_type=lookup(p.get('work_type',p.get('employment_type_raw')),EMPLOYMENT,flags,'EMPLOYMENT_TYPE_UNMAPPED'),
        working_time=clean_text(p.get('working_time',p.get('working_time_raw'))),
        job_description=clean_multiline(get('description')),job_requirements=clean_multiline(get('requirements')),
        category_name=clean_text(p.get('category_name') or p.get('category')),
        source_industry_labels=labels(p.get('industry',p.get('industry_raw'))),
        source_field_labels=labels(p.get('field',p.get('field_raw'))),
        source_requirement_items=clean_array(p.get('requirement_items',p.get('requirement_items_raw'))),
        raw_id=canonical_hash([meta.get('source_file_sha256'),meta['row_number']-1]),
        ingestion_batch_id=meta['run_id'],source_file=meta['source_file'],
        source_record_index=meta['row_number']-1,ingested_at=ingestion_time,
        unresolved_location_labels=unresolved,**salary,**experience)
    day = local_date(crawl)
    row['record_status'] = ('EXPIRED' if expiration < day else 'WITHIN_DEADLINE') if expiration and day else 'UNKNOWN'
    row['data_quality_flags'] = sorted(set(flags))
    excluded = {'processed_at','crawled_at','record_status','raw_id','ingestion_batch_id','source_file',
                'source_record_index','ingested_at','business_hash','gold_process','gold_content_hash','gold_processed_at'}
    row['business_hash'] = canonical_hash({k:v for k,v in row.items() if k not in excluded})
    return row,company,location_rows,skills

# Business-level deduplication after normalization. No employer-specific rule.
_RECRUITMENT_CODE = r"[A-Z0-9]+(?:[-_/][A-Z0-9]+)*"


def recruitment_code(payload, title):
    """Accept explicit codes or high-confidence codes in titles, not bare numbers."""
    def valid(value):
        value = value.strip().upper()
        return (5 <= len(value) <= 40 and re.fullmatch(_RECRUITMENT_CODE, value)
                and re.search(r"[A-Z]", value) and len(re.findall(r"[0-9]", value)) >= 3)
    explicit = set()
    for field in ('recruitment_code', 'requisition_id', 'requisition_code', 'vacancy_code', 'job_code'):
        value = payload.get(field)
        if isinstance(value, str) and valid(value): explicit.add(value.strip().upper())
    text = title.upper()
    for value in re.findall(r"(?:MÃ\s+(?:TUYỂN\s+DỤNG|VỊ\s+TRÍ|CÔNG\s+VIỆC)|JOB\s+CODE|REQUISITION\s+(?:ID|CODE))\s*[:#-]?\s*(" + _RECRUITMENT_CODE + r")", text):
        if valid(value): explicit.add(value)
    for value in re.findall(r"\b[0-9]{4}TD[0-9]{3,}\b", text): explicit.add(value)
    # Other parenthesized codes require a letter prefix and at least five digits
    # (or a separated code); avoid interpreting names, years or salary as codes.
    for value in re.findall(r"\((" + _RECRUITMENT_CODE + r")\)", text):
        if valid(value) and (re.fullmatch(r"[A-Z]{2,}[0-9]{5,}", value) or re.fullmatch(r"[A-Z]{2,}-[0-9]{3,}", value)):
            explicit.add(value)
    return next(iter(explicit)) if len(explicit) == 1 else None


def _dedup_text(value):
    return re.sub(r"\s+", " ", value or "").strip().casefold()


def _business_location(job, locs, payload):
    # Keep the entire location set, including unresolved labels. Never group
    # unknown locations merely because their IDs are NULL.
    ids = sorted({r['location_id'] for r in locs})
    unresolved = sorted({_dedup_text(v) for v in job['unresolved_location_labels'] if v})
    if ids or unresolved:
        return [ids, unresolved, job['primary_location_id']]
    return None


def deduplicate_business_jobs(entries):
    """Return canonical entries and audit rows; keep source identities in state.

    Explicit code: same source/company/location. No date in the key.
    No code: exact normalized title + description + requirements + job attributes,
    with overlapping publication windows (or dates at most 7 days apart).
    Cross-source company identity is provisional, so never merge across sources.
    """
    buckets, singles, audit = {}, [], []
    for entry in entries:
        job, company, locs, skills, envelope = entry
        payload = envelope['raw_payload']
        code = recruitment_code(payload, job['job_title'])
        loc = _business_location(job, locs, payload)
        if not company or loc is None:
            singles.append(entry)
            continue
        base = [job['source_name'], job['company_id'], loc]
        if code:
            kind, key = 'recruitment_code', canonical_hash(['recruitment', *base, code])
        else:
            description = _dedup_text(job['job_description'])
            requirements = _dedup_text(job['job_requirements'])
            if not job['posted_date'] or len(description) < 80 or len(requirements) < 40:
                singles.append(entry)
                continue
            attrs = [job[k] for k in ('salary_type','salary_min_vnd','salary_max_vnd','salary_currency',
                     'experience_type','experience_min_years','experience_max_years','education_level',
                     'job_level','employment_type','working_model')]
            kind, key = 'exact_content', canonical_hash(['content', *base, _dedup_text(job['job_title']), description, requirements, attrs])
        buckets.setdefault((kind,key), []).append((entry,code))

    def rank(item):
        job, _, _, _, envelope = item[0]
        return (job['posted_date'] or '', version_rank(envelope), job['job_id'])

    def emit(items, kind, key):
        winner, code = max(items, key=rank)
        if len(items) == 1 and kind != 'recruitment_code':
            singles.append(winner)
            return
        job, company, locs, skills, envelope = winner
        job = dict(job)
        old_id = job['job_id']
        dates = [item[0][0]['posted_date'] for item in items if item[0][0]['posted_date']]
        first = min(dates) if dates else None
        latest = job['posted_date']
        # Code-based ID remains stable when a new source posting is discovered.
        # Content-based groups use a date anchor to distinguish separate campaigns.
        job['job_id'] = key if kind == 'recruitment_code' else canonical_hash(['content_episode', key, first])
        if first: job['posted_date'] = first
        if len(items) > 1:
            job['data_quality_flags'] = sorted(set(job['data_quality_flags']) | {'BUSINESS_DUPLICATE_MERGED'})
        excluded = {'processed_at','crawled_at','record_status','raw_id','ingestion_batch_id','source_file',
                    'source_record_index','ingested_at','business_hash','gold_process','gold_content_hash','gold_processed_at'}
        job['business_hash'] = canonical_hash({k:v for k,v in job.items() if k not in excluded})
        # Latest version only: avoid attributing obsolete skills/locations to it.
        locs = [dict(r, job_id=job['job_id']) for r in locs]
        skills = [dict(r, job_id=job['job_id']) for r in skills]
        singles.append((job, company, locs, skills, envelope))
        for item, _ in items:
            original = item[0]
            audit.append(dict(canonical_job_id=job['job_id'], original_job_id=original['job_id'],
                source_job_id=original['source_job_id'], source_name=original['source_name'],
                source_url=original['source_url'], recruitment_code=code, match_rule=kind,
                first_posted_date=first, latest_posted_date=latest, posted_date=original['posted_date'],
                expiration_date=original['expiration_date'], selected=original['job_id']==old_id,
                original_record_count=len(items), raw_id=original['raw_id']))

    for (kind,key), items in sorted(buckets.items()):
        if kind == 'recruitment_code':
            emit(items,kind,key)
            continue
        # Compare to the first publication of an episode, not a moving chain.
        episode = []
        for item in sorted(items,key=rank):
            if episode:
                anchor = episode[0][0][0]
                current = item[0][0]
                distance = (datetime.fromisoformat(current['posted_date']) - datetime.fromisoformat(anchor['posted_date'])).days
                overlap = anchor['expiration_date'] and current['posted_date'] <= anchor['expiration_date']
                if not overlap and distance > 7:
                    emit(episode,kind,key)
                    episode = []
            episode.append(item)
        if episode: emit(episode,kind,key)
    return sorted(singles,key=lambda item:item[0]['job_id']), audit


ROOT = Path(__file__).resolve().parents[2]
LOG = logging.getLogger('silver.jobs')

# Checkpoint da danh gia o vong 500; duong dan tuong doi voi thu muc project,
# khong phu thuoc vao thu muc lam viec hay duong dan tuyet doi cua Windows.
DEFAULT_NER_CHECKPOINT = ROOT / 'data' / 'nlp' / 'models_ai_trial' / 'round_000500' / 'model'


def resolve_ner_checkpoint():
    """Use the trained local checkpoint by default; allow an explicit override."""
    override = os.getenv('JOBS_NER_MODEL', '').strip()
    checkpoint = Path(override).expanduser() if override else DEFAULT_NER_CHECKPOINT
    if not checkpoint.is_absolute():
        checkpoint = ROOT / checkpoint
    checkpoint = checkpoint.resolve()
    # Fail closed: do not publish Silver with the dictionary fallback by accident.
    if not checkpoint.is_dir() or not (checkpoint / 'config.json').is_file():
        raise FileNotFoundError(
            f'Khong tim thay checkpoint NER hop le: {checkpoint}. '
            'Kiem tra thu muc model va config.json; neu chay Docker, '
            'mount thu muc model vao container. '
            'Co the doi checkpoint bang JOBS_NER_MODEL.'
        )
    return str(checkpoint)


def configure_skill_extractor():
    normalized_path = os.getenv("JOBS_NORMALIZED_CACHE_FILE")
    if normalized_path:
        LOG.info("Using normalized SQLite V4; NER and SBERT disabled")
        return NormalizedCacheExtractor(normalized_path)
    checkpoint = resolve_ner_checkpoint()
    sys.path.insert(0, str(ROOT))
    LOG.info('NER + dynamic SBERT skill extraction: checkpoint=%s', checkpoint)
    cache_path = os.getenv('JOBS_NER_CACHE_FILE')
    if cache_path:
        import sqlite3
        class CachedNER:
            def __init__(self):
                self.db = sqlite3.connect(Path(cache_path).resolve().as_uri() + '?mode=ro', uri=True)
                meta = json.loads(self.db.execute('SELECT value FROM metadata').fetchone()[0])
                expected = {'ner_sha256':file_hash(ROOT/'jobs/nlp/ner.py'), 'normalization_sha256':file_hash(ROOT/'jobs/common/normalization.py'), 'model_sha256':file_hash(Path(checkpoint)/'model.safetensors'), 'confidence':float(os.getenv('JOBS_NER_MIN_CONFIDENCE','0.75')), 'aggregation':os.getenv('JOBS_NER_AGGREGATION','first')}
                if any(meta.get(k)!=v for k,v in expected.items()): raise ValueError('Kaggle cache configuration mismatch')
            def predict(self,text):
                row=self.db.execute('SELECT spans FROM predictions WHERE text=?',(text,)).fetchone()
                if row is None: raise ValueError('Missing Kaggle prediction; refusing CPU fallback')
                return json.loads(row[0])
            def predict_batch(self,texts): return [self.predict(t) for t in texts]
        extractor = NLPSkillExtractor(checkpoint)
        extractor.ner = CachedNER()
        return extractor
    return NLPSkillExtractor(checkpoint)

def spark_session():
    """Local Spark; Delta and Hadoop AWS jars must be supplied by the image."""
    from pyspark.sql import SparkSession
    endpoint = os.environ['MINIO_ENDPOINT']
    if '://' not in endpoint:
        endpoint = ('https://' if os.getenv('MINIO_SECURE', 'true').lower() in ('true','1') else 'http://') + endpoint
    builder = (SparkSession.builder.appName('SilverJobsLocal')
        .master('local[4]')
        .config('spark.driver.memory', os.getenv('JOBS_SPARK_MEMORY', '2g'))
        .config('spark.sql.shuffle.partitions', '8')
        .config('spark.sql.session.timeZone', 'UTC')
        .config('spark.sql.extensions', 'io.delta.sql.DeltaSparkSessionExtension')
        .config('spark.sql.catalog.spark_catalog', 'org.apache.spark.sql.delta.catalog.DeltaCatalog')
        .config('spark.hadoop.fs.s3a.endpoint', endpoint)
        .config('spark.hadoop.fs.s3a.path.style.access', 'true')
        .config('spark.hadoop.fs.s3a.connection.ssl.enabled', str(endpoint.startswith('https://')).lower())
        .config('spark.hadoop.fs.s3a.impl', 'org.apache.hadoop.fs.s3a.S3AFileSystem')
        .config('spark.hadoop.fs.s3a.access.key', os.getenv('MINIO_ACCESS_KEY') or os.environ['MINIO_ROOT_USER'])
        .config('spark.hadoop.fs.s3a.secret.key', os.getenv('MINIO_SECRET_KEY') or os.environ['MINIO_ROOT_PASSWORD']))
    packages = os.getenv('JOBS_SPARK_PACKAGES')
    if packages:
        builder = builder.config('spark.jars.packages', packages)
    return builder.getOrCreate()


class _NoNER:
    def extract(self, job_id, texts):
        return []


def spark_normalize(spark, items, now, locations):
    """Run existing deterministic normalization rules in local Spark tasks."""
    def transform(item):
        _, envelope = item
        try:
            job, company, locs, _ = transform_job(envelope, now, _NoNER(), locations)
            if job['posted_date'] and job['expiration_date'] and job['expiration_date'] < job['posted_date']:
                return False, dict(reason='EXPIRATION_BEFORE_POSTED', posted_date=job['posted_date'],
                    expiration_date=job['expiration_date'], bronze_record=envelope, silver_record=job)
            return True, (job, company, locs, [], envelope)
        except (ValueError, TypeError, KeyError) as exc:
            return False, dict(reason=str(exc), bronze_record=envelope)
    return spark.sparkContext.parallelize(items, 8).map(transform).collect()


def upload_snapshot(snapshot, bucket, prefix, pointer, create_bucket=False):
    """Publish Delta versions first, then the legacy Gold-compatible pointer.

    Single writer required. Readers must pin versions from latest.json.
    Full authoritative source permits deletion of obsolete relationships.
    """
    from delta.tables import DeltaTable
    from pyspark.sql import functions as F
    client = minio_client()
    if not client.bucket_exists(bucket):
        if not create_bucket:
            raise ValueError('Silver bucket does not exist')
        client.make_bucket(bucket)
    spark = spark_session()
    versions = {}
    try:
        for name in COMMON:
            path = f's3a://{bucket}/{prefix.strip("/")}/{name}'
            df = spark.read.parquet(str(Path(snapshot) / (name + '.parquet')))
            keys = PRIMARY_KEYS[name]
            if df.groupBy(*keys).count().filter(F.col('count') > 1).limit(1).count():
                raise ValueError('Duplicate Delta source key: ' + name)
            if DeltaTable.isDeltaTable(spark, path):
                target = DeltaTable.forPath(spark, path)
                if name == 'job_skills' and set(target.toDF().columns) != set(df.columns):
                    # Full authoritative snapshot: replace schema and data atomically for this table.
                    df.write.format('delta').mode('overwrite').option('overwriteSchema', 'true').save(path)
                    target = DeltaTable.forPath(spark, path)
                    versions[name] = dict(path=path, version=int(target.history(1).select('version').first()[0]))
                    continue
                condition = ' AND '.join(f't.`{k}` = s.`{k}`' for k in keys)
                changed = ' OR '.join(f'NOT (t.`{c}` <=> s.`{c}`)' for c in df.columns if c not in keys)
                merge = target.alias('t').merge(df.alias('s'), condition)
                if changed:
                    merge = merge.whenMatchedUpdateAll(condition=changed)
                merge.whenNotMatchedInsertAll().whenNotMatchedBySourceDelete().execute()
            else:
                df.write.format('delta').mode('errorifexists').save(path)
            target = DeltaTable.forPath(spark, path)
            versions[name] = dict(path=path, version=int(target.history(1).select('version').first()[0]))
        pointer['delta_tables'] = versions
        pointer['storage_format'] = 'delta'
        # Compatibility snapshot is retained until Gold is migrated.
        return _upload_legacy_snapshot(snapshot, bucket, prefix, pointer, create_bucket)
    finally:
        spark.stop()


def run_pipeline(bronze_dir=ROOT/'data/bronze/job_posting', output_dir=ROOT/'data/silver/jobs',
                 mapping_dir=ROOT/'configs/mappings', location_policy='strict', output_format='jsonl',
                 upload=False, bucket='silver', prefix='jobs', create_bucket=False, incoming_batch=None):
    output_dir, mapping_dir = Path(output_dir).resolve(),Path(mapping_dir).resolve()
    effective_format = 'parquet' if upload else output_format
    if effective_format not in {'jsonl','parquet','both'}: raise ValueError('Unsupported output format')
    if effective_format != 'jsonl':
        try: import pyarrow  # noqa: F401
        except ImportError as exc: raise RuntimeError('Cài pyarrow trong requirements-silver.txt trước khi xuất Parquet') from exc
    skills = configure_skill_extractor()
    cache_mode = isinstance(skills, NormalizedCacheExtractor)
    incremental_path = os.getenv("JOBS_SKILL_INCREMENTAL_CACHE_FILE")
    if cache_mode and incremental_path:
        skills.enable_incremental(incremental_path, mapping_dir)
    if not cache_mode:
        skills.recovery = SkillRecovery(mapping_dir/'skill_recovery_rules.csv')
    locations = LocationNormalizer(mapping_dir/'location_dictionary.csv',mapping_dir/'location_aliases.csv',location_policy)
    incoming,inputs = read_bronze(bronze_dir) if incoming_batch is None else incoming_batch
    output_dir.mkdir(parents=True,exist_ok=True)
    lock = output_dir/'.writer.lock'
    try: lock.mkdir()
    except FileExistsError as exc: raise RuntimeError('Silver writer đang chạy hoặc còn lock sau crash: '+str(lock)) from exc
    stage = None
    try:
        previous = []
        previous_dir = None
        latest = output_dir/'latest.json'
        if latest.exists():
            pointer = json.loads(latest.read_text())
            previous_dir = safe_child(output_dir,pointer['snapshot'])
            previous_manifest = json.loads((previous_dir/'manifest.json').read_text())
            if previous_manifest.get('status') != 'completed': raise ValueError('Previous Silver snapshot incomplete')
            state_path = previous_dir/'state/winners.jsonl'
            if file_hash(state_path) != previous_manifest['files']['state/winners.jsonl']['sha256']:
                raise ValueError('Previous Silver state checksum mismatch')
            previous = list(read_jsonl(state_path))
        previous_status = prior_status(previous_dir)
        unique = {canonical_hash(row):row for row in previous+incoming}
        winners,duplicates,quarantine = deduplicate_jobs(unique.values())
        LOG.info(
            'Silver Jobs: incoming=%d, previous=%d, winners=%d',
            len(incoming),
            len(previous),
            len(winners)
        )
        now = datetime.now(timezone.utc).isoformat(timespec='microseconds').replace('+00:00','Z')
        snapshot_id = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')+'_'+uuid4().hex[:12]
        snapshots = output_dir/'snapshots'
        snapshots.mkdir(exist_ok=True)
        stage = Path(tempfile.mkdtemp(prefix='.pending_',dir=snapshots))
        tables = {name:[] for name in COMMON}
        company_versions,successful = {},[]

        LOG.info('Bắt đầu làm sạch và trích xuất kỹ năng bằng NLP')

        group_size = int(os.getenv('JOBS_NER_JOB_GROUP_SIZE', '32'))
        if group_size < 1:
            raise ValueError('JOBS_NER_JOB_GROUP_SIZE must be positive')
        items = sorted(winners.items())
        spark = spark_session()
        try:
            normalized = spark_normalize(spark, items, now, locations)
        finally:
            spark.stop()
        valid = []
        for ok, value in normalized:
            if ok:
                valid.append(value)
            else:
                quarantine.append(value)
        with tqdm(total=len(valid), desc="Silver Jobs - NLP", unit="job",
                  dynamic_ncols=True, mininterval=1.0, smoothing=0.1) as progress:
            for start in range(0, len(valid), group_size):
                group = valid[start:start + group_size]
                texts = [t for entry in group for t in job_skill_texts(entry[4]['raw_payload'])]
                skills.prefetch(texts)
                for job, company, locs, _, envelope in group:
                    job_skills = extract_job_info(job['job_id'], envelope['raw_payload'], skills)
                    successful.append((job, company, locs, job_skills, envelope))
                    progress.set_postfix(valid=len(successful), quarantine=len(quarantine),
                                         model_texts=skills.cache_misses, refresh=False)
                    progress.update(1)
                skills.prefetched.clear()

        LOG.info(
            'NLP hoàn tất: valid=%d, quarantine=%d',
            len(successful),
            len(quarantine)
        )

        canonical, business_audit = deduplicate_business_jobs(successful)
        if not cache_mode:
            hybrid = HybridSkillMapping(mapping_dir/'pipeline_skill_mapping_updated.csv')
            hybrid.recovery_names = {(label, hybrid.key(name)): name for (label, _), rules in skills.recovery.rules.items() for _, name in rules}
            hybrid.display.update(hybrid.recovery_names)
            canonical = normalize_skills_sbert(canonical, skills, previous_dir, hybrid)
        for job,company,locs,job_skills,envelope in canonical:
            job_id = job['job_id']
            apply_status(job, company, locs, job_skills, previous_status, canonical_hash)
            tables['job_postings'].append(job)
            tables['job_locations'].extend(locs)
            tables['job_skills'].extend(job_skills)
            if company:
                cid,rank = company['company_id'],(version_rank(envelope),job_id)
                if cid not in company_versions or rank > company_versions[cid][0]:
                    company_versions[cid] = (rank,company)

        tables['companies'] = [company_versions[cid][1] for cid in sorted(company_versions)]
        if not tables['job_postings']: raise ValueError('Không có tin hợp lệ; giữ nguyên latest trước đó')
        validate_tables(tables,set(skills.skills),set(locations.locations))
        for name,rows in tables.items():
            if effective_format in {'jsonl','both'}: write_jsonl(stage/(name+'.jsonl'),rows)
            if effective_format in {'parquet','both'}: write_parquet(stage/(name+'.parquet'),rows,COMMON[name])
        (stage/'state').mkdir()
        # Giữ cả winner lỗi transform để batch cũ không phục hồi phiên bản lỗi thời.
        write_jsonl(stage/'state/winners.jsonl',[winners[k] for k in sorted(winners)])
        write_jsonl(stage/'quarantine.jsonl',quarantine)
        write_jsonl(stage/'duplicates.jsonl',duplicates)
        write_jsonl(stage/'business_deduplication.jsonl',business_audit)
        write_json(stage/'schema.json',dict(version='silver-jobs-v2',tables=COMMON,primary_keys=PRIMARY_KEYS))
        # Đóng băng danh mục/cấu hình dùng trong snapshot để tái lập kết quả.
        (stage/'references').mkdir()
        for name in ['location_dictionary.csv','location_aliases.csv']:
            shutil.copy2(mapping_dir/name,stage/'references'/name)
        if cache_mode:
            write_json(stage/'references'/'normalized_cache_metadata.json', skills.metadata)
            if file_hash(skills.path) != skills.digest:
                raise RuntimeError("Normalized cache changed during run")
            write_jsonl(stage/'skill_recovery_audit.jsonl', [])
            write_jsonl(stage/'skill_mapping_review.jsonl', [])
        else:
            shutil.copy2(hybrid.path, stage/'references'/'pipeline_skill_mapping_updated.csv')
            if file_hash(stage/'references'/'pipeline_skill_mapping_updated.csv') != hybrid.digest: raise ValueError('Mapping changed during run')
            shutil.copy2(skills.recovery.path, stage/'references'/'skill_recovery_rules.csv')
            if file_hash(stage/'references'/'skill_recovery_rules.csv') != skills.recovery.digest: raise ValueError('Recovery rules changed during run')
            write_jsonl(stage/'skill_recovery_audit.jsonl', skills.recovery.audit)
            write_jsonl(stage/'skill_mapping_review.jsonl', hybrid.audit)
        used_skill_ids = sorted({r['skill_id'] for r in tables['job_skills']})
        write_jsonl(stage/'references'/'ner_skills.jsonl', [skills.skills[sid] for sid in used_skill_ids])
        flags = Counter(f for r in tables['job_postings'] for f in r['data_quality_flags'])
        metrics = dict(input_records=len(incoming),previous_state_records=len(previous),
            unique_observations=len(unique),duplicate_observations=len(duplicates),
            business_duplicate_records=len(successful)-len(canonical),
            business_dedup_audit_rows=len(business_audit),
            quarantined_records=len(quarantine),table_counts={k:len(v) for k,v in tables.items()},
            source_counts=dict(Counter(r['source_name'] for r in tables['job_postings'])),
            quality_flags=dict(flags),salary_types=dict(Counter(r['salary_type'] for r in tables['job_postings'])),
            jobs_with_skill_candidates=len({r['job_id'] for r in tables['job_skills']}),
            unique_ner_skills=len(used_skill_ids),
            ner_cache_hits=skills.cache_hits,
            ner_cache_misses=skills.cache_misses)
        write_jsonl(stage/'skill_validation_rejected.jsonl', skills.rejected_skills)
        metrics['skill_recovery_counts'] = {} if cache_mode else dict(skills.recovery.counts)
        metrics['hybrid_mapping_counts'] = dict(skills.methods) if cache_mode else dict(hybrid.counts)
        metrics['skill_validation_rejected_spans'] = len(skills.rejected_skills)
        metrics['skill_validation_reasons'] = dict(Counter(r['reason'] for r in skills.rejected_skills))
        if hasattr(skills, "incremental_counts"):
            metrics["incremental_skill_counts"] = dict(skills.incremental_counts)
            metrics["incremental_skill_signature"] = skills.incremental_signature
            if file_hash(skills.incremental_recovery.path) != skills.incremental_recovery.digest or file_hash(skills.incremental_mapping.path) != skills.incremental_mapping.digest:
                raise RuntimeError("Incremental skill rules changed during run")
            skills.incremental_db.close()
            skills.incremental_model = None
        write_json(stage/'metrics.json',metrics)
        files = {p.relative_to(stage).as_posix():dict(sha256=file_hash(p),bytes=p.stat().st_size)
                 for p in sorted(stage.rglob('*')) if p.is_file()}
        manifest = dict(dataset='silver.jobs',status='completed',snapshot_id=snapshot_id,
            processed_at=now,format=effective_format,location_policy=location_policy,
            skill_extraction='skill-normalized-v4-trial' if cache_mode else 'ner-sbert-hybrid-trial-v3-recovery-v3',skill_recovery_sha256=skills.metadata['recovery_rules_sha256'] if cache_mode else skills.recovery.digest,skill_mapping_sha256=skills.metadata['mapping_sha256'] if cache_mode else hybrid.digest,skill_validation='structural-span-v1',ner_checkpoint=skills.checkpoint,
            ner_aggregation=os.getenv('JOBS_NER_AGGREGATION','first'),
            ner_min_confidence=float(os.getenv('JOBS_NER_MIN_CONFIDENCE','0.75')),
            sbert_threshold=float(os.getenv('JOBS_SBERT_THRESHOLD','0.85')),
            input_manifests=inputs,code_sha256=file_hash(Path(__file__)),
            table_counts=metrics['table_counts'],checks=dict(primary_keys=True,foreign_keys=True,ranges=True),files=files)
        if cache_mode:
            manifest['normalized_cache_sha256'] = skills.digest
            manifest['similarity_score_policy'] = '1.0 placeholder for accepted cache mapping; not cosine similarity'
            metrics['normalized_cache_metadata'] = skills.metadata
            # Metrics already serialized above; refresh checksum after updating.
            write_json(stage/'metrics.json', metrics)
            manifest['files']['metrics.json'] = dict(sha256=file_hash(stage/'metrics.json'),bytes=(stage/'metrics.json').stat().st_size)
        write_json(stage/'manifest.json',manifest)
        final = snapshots/snapshot_id
        stage.rename(final)
        stage = None
        pointer = dict(snapshot='snapshots/'+snapshot_id,manifest='snapshots/'+snapshot_id+'/manifest.json',
                       status='completed',table_counts=metrics['table_counts'])
        if upload:
            uri = upload_snapshot(final,bucket,prefix,pointer,create_bucket)
            LOG.info('MinIO hoàn tất: %s',uri)
            LOG.info('Silver current: s3://%s/%s/ (%s)', bucket, prefix.strip('/'), effective_format)
        temporary_pointer = output_dir/('.latest_'+uuid4().hex+'.json')
        write_json(temporary_pointer,pointer)
        os.replace(temporary_pointer,latest)
        LOG.info('Silver hoàn tất: %s',json.dumps(metrics,ensure_ascii=False))
        return final,metrics
    finally:
        if stage is not None: shutil.rmtree(stage,ignore_errors=True)
        lock.rmdir()

def main(argv=None):
    parser = argparse.ArgumentParser(description='Bronze job_posting → Silver snapshots')
    parser.add_argument('--input-dir',type=Path,default=ROOT/'data/bronze/job_posting')
    parser.add_argument('--output-dir',type=Path,default=ROOT/'data/silver/jobs')
    parser.add_argument('--mapping-dir',type=Path,default=ROOT/'configs/mappings')
    parser.add_argument('--location-policy',choices=['strict','reference'],default='strict')
    parser.add_argument('--format',choices=['jsonl','parquet','both'],default='jsonl')
    parser.add_argument('--bronze-uri',help='Đọc từ s3://bronze/job_posting; thay cho --input-dir')
    parser.add_argument('--reprocess',action='store_true',help='Rebuild from retained state for new NLP model/schema')
    parser.add_argument('--legacy-bronze',action='store_true',help='Read historical JSONL Bronze manifests instead of new Parquet')
    parser.add_argument('--minio',action='store_true',help='Upload snapshot và cập nhật current/ trên MinIO')
    parser.add_argument('--bucket',default='silver')
    parser.add_argument('--prefix',default='jobs')
    parser.add_argument('--create-bucket',action='store_true')
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO,format='%(asctime)s %(levelname)s %(message)s')
    try:
        options = dict(output_dir=args.output_dir,mapping_dir=args.mapping_dir,
            location_policy=args.location_policy,output_format=args.format,upload=args.minio,
            bucket=args.bucket,prefix=args.prefix,create_bucket=args.create_bucket)
        if args.bronze_uri and not args.legacy_bronze:
            from silver import incremental_jobs
            final = incremental_jobs.run(sys.modules[__name__], args.bronze_uri, options, args.reprocess)
        elif args.bronze_uri:
            with tempfile.TemporaryDirectory(prefix='bronze_jobs_') as tmp:
                download_bronze(args.bronze_uri,Path(tmp))
                final,_ = run_pipeline(Path(tmp),**options)
        else:
            final,_ = run_pipeline(args.input_dir,**options)
        print('SUCCESS: '+str(final))
        return 0
    except Exception:
        LOG.exception('Silver thất bại; latest local chưa được chuyển sang snapshot mới')
        return 1

if __name__ == '__main__':
    raise SystemExit(main())