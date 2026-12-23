from __future__ import annotations
import argparse
import hashlib
import html
import json
import re
import unicodedata
from collections import Counter, defaultdict, deque
from html.parser import HTMLParser
from pathlib import Path
from itertools import chain
import pyarrow as pa
import pyarrow.parquet as pq

STEPS = range(500, 3001, 500)
SOURCES = ("careerviet", "timviec365")
SEED = "NER-42"
def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def rank(*parts):
    return digest(json.dumps([SEED, *parts], ensure_ascii=False))

def clean_text(v):
    if v is None:
        return None
    v = unicodedata.normalize("NFC", str(v))
    return re.sub(r"[\s\x00-\x1f\x7f-\x9f]+", " ", v).strip() or None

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


def norm(v):
    return (clean_text(v) or "").casefold()

def read_source(path):
    with pq.ParquetFile(path) as data:
        silver = {"job_description","job_requirements","job_id"} <= set(data.schema_arrow.names) and "payload_json" not in data.schema_arrow.names
        rows, counts = defaultdict(list), defaultdict(Counter)
        hints = [s for s in SOURCES if s in path.name.casefold()]
        if not hints:
            hints = [s for s in SOURCES if any(s in part.casefold() for part in path.parent.parts[-3:])]
        for batch in data.iter_batches(256):
            for raw in batch.to_pylist():
                if raw.get("payload_json"):
                    raw.update(json.loads(raw["payload_json"]))
                def get(*keys):
                    return next((raw[k] for k in keys if raw.get(k) not in (None, "")), None)
                source = norm(get("source_name","source")).removesuffix(".vn")
                if not source:
                    source = hints[0] if len(hints) == 1 else ""
                if source not in SOURCES:
                    raise ValueError(f"Nguồn không xác định trong {path.name}")
                counts[source]["rows"] += 1
                category = clean_text(get("category_name", "category"))
                raw_id = clean_text(get("job_id", "source_job_id"))
                url = clean_text(get("job_url", "source_url"))
                description = clean_multiline(get("job_description","description","description_raw"))
                requirements = clean_multiline(get("job_requirements","requirements","requirements_raw"))
                text = "\n".join(x for x in (description, requirements) if x)
                if not text or not category or not (raw_id or url) or (silver and not raw_id):
                    counts[source]["missing"] += 1
                    continue
                identity = ["job", source, "source_id" if raw_id else "url", raw_id or url]
                job_id = raw_id if silver else digest(json.dumps(identity, ensure_ascii=False, separators=(",",":")))
                title = clean_text(get("job_title","title"))
                company = clean_text(get("company","company_name"))
                rows[source].append(dict(job_id=job_id, doc_id=digest(text), source_name=source,
                                 source_job_id=raw_id, category_name=category, job_title=title,
                                 company=company, job_url=url, text=text))
    return rows, counts

def default_input():
    # Tìm gốc dự án kể cả khi chạy từ jobs/nlp hoặc thư mục khác.
    script = Path(__file__).resolve()
    for root in script.parents:
        folder = root / "data" / "jobs"
        if folder.is_dir():
            return folder
        if (root / "jobs").is_dir() and ((root / "configs").is_dir() or (root / "docker-compose.yml").is_file()):
            return folder
    return Path.cwd() / "data" / "job"

def parquet_files(folder):
    folder = folder.resolve()
    if not folder.is_dir():
        raise FileNotFoundError(f"Không tìm thấy thư mục {folder}. Kiểm tra data/job hoặc dùng --input-dir.")
    files = sorted(p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() == ".parquet"
                   and not any(x.startswith((".", "_temporary")) for x in p.relative_to(folder).parts))
    if not files:
        raise FileNotFoundError(f"Không tìm thấy tệp Parquet trong {folder}")
    return files

def dedup(rows, seen, stats):
    pools = defaultdict(list)
    for row in sorted(rows, key=lambda r: rank(r["job_id"], r["doc_id"])):
        keys = [("id",row["job_id"]), ("text",digest(norm(row["text"])))]
        if row["job_url"]:
            keys.append(("url", row["job_url"].split("?")[0].rstrip("/")))
        if row["company"] and row["job_title"]:
            keys.append(("position",norm(row["company"]),norm(row["job_title"])))
        if any(key in seen for key in keys):
            stats["duplicates"] += 1
            continue
        seen.update(keys)
        pools[row["category_name"]].append(row)
    stats["eligible"] = sum(map(len, pools.values()))
    return pools

def fair_order(rows):
    # Ưu tiên nhiều doanh nghiệp khác nhau trong cùng một danh mục.
    employers = defaultdict(deque)
    for r in rows:
        employers[norm(r["company"]) or r["job_id"]].append(r)
    queue = deque(employers.values())
    result = []
    while queue:
        group = queue.popleft()
        result.append(group.popleft())
        if group:
            queue.append(group)
    return result

def allocate(cap, n, salt):
    if sum(cap.values()) < n:
        raise ValueError(f"Chỉ có {sum(cap.values())} tin hợp lệ cho hạn mức {n} ({salt}).")
    result = dict.fromkeys(cap,0)
    keys = sorted(cap,key=lambda k: rank(salt,k))
    while n:
        for k in keys:
            if result[k] < cap[k]:
                result[k] += 1
                n -= 1
                if not n:
                    break
    return result

def holdout_quota(total, cap, salt):
    q = {k:min(cap[k], v*100//sum(total.values())) for k,v in total.items()}
    while sum(q.values()) < 100:
        keys = [k for k in total if q[k] < cap[k]]
        if not keys:
            raise ValueError("Không đủ dữ liệu cho tập đánh giá")
        k = max(keys, key=lambda k: (total[k]*100 - q[k]*sum(total.values()),rank(salt,k)))
        q[k] += 1
    return q

def plan_source(pools, source):
    selected = allocate({k:len(v) for k,v in pools.items()},1700,source)
    remaining = {k:max(0,v-6) for k,v in selected.items()}
    va = holdout_quota(selected,remaining,source+"-val")
    te = holdout_quota(selected,{k:remaining[k]-va[k] for k in selected},source+"-test")
    batches = defaultdict(list)
    queues = {}
    for k,n in selected.items():
        group = sorted(fair_order(pools[k])[:n],key=lambda r:rank("split",r["job_id"]))
        a,b = va[k],va[k]+te[k]
        batches["validation"].extend(group[:a])
        batches["test"].extend(group[a:b])
        queues[k] = deque(fair_order(group[b:]))
    base, extras = {}, [Counter() for _ in STEPS]
    cursor = 0
    for k in sorted(queues, key=lambda k:rank("extra",source,k)):
        base[k], leftover = divmod(len(queues[k]),len(STEPS))
        for _ in range(leftover):
            extras[cursor][k] += 1
            cursor = (cursor+1) % len(STEPS)
    for i,n in enumerate(STEPS):
        for k,q in queues.items():
            batches[n].extend(q.popleft() for _ in range(base[k]+extras[i][k]))
        assert len(batches[n]) == 250
    assert not any(queues.values())
    for name, group in batches.items():
        group.sort(key=lambda r: rank("order",name,r["job_id"]))
        for r in group:
            r["split"] = "train" if isinstance(name,int) else name
    return batches

# Chỉ dùng company, job_title và job_url để lọc trùng và chọn mẫu.
FIELDS = ("doc_id", "job_id", "source_name", "category_name", "text", "split", "entities", "status")
ENTITY_TYPE = pa.struct([
    ("start", pa.int32()), ("end", pa.int32()),
    ("label", pa.string()), ("text", pa.string()),
])
SCHEMA = pa.schema([
    (key, pa.list_(ENTITY_TYPE) if key == "entities" else pa.string())
    for key in FIELDS
])

def export_row(row):
    record = {key: row[key] for key in FIELDS[:6]}
    record.update(entities=[], status="pending")
    return record

def write_jsonl(path,rows):
    with path.open("w",encoding="utf-8",newline="\n") as f:
        for r in rows:
            f.write(json.dumps(export_row(r),ensure_ascii=False)+"\n")

def run(paths,out):
    inputs = {source: ([], Counter()) for source in SOURCES}
    for path in paths:
        print("Đọc", path, flush=True)
        groups, totals = read_source(path)
        for source, counts in totals.items():
            inputs[source][0].extend(groups[source])
            inputs[source][1].update(counts)
    for source, (_, counts) in inputs.items():
        if not counts["rows"]:
            raise ValueError(f"Thiếu dữ liệu nguồn {source} trong các tệp đầu vào.")
    seen, plans = set(), {}
    for s in sorted(inputs,key=lambda k:len(inputs[k][0])):
        rows,counts = inputs[s]
        pools = dedup(rows,seen,counts)
        print(s,dict(counts),flush=True)
        plans[s] = plan_source(pools,s)
    def merge(name):
        pair = [plans[s][name] for s in SOURCES]
        assert len(pair[0]) == len(pair[1])
        return list(chain.from_iterable(zip(*pair)))
    evaluation = merge("validation")+merge("test")
    train = list(chain.from_iterable(merge(n) for n in STEPS))
    everything = evaluation+train
    assert len(everything)==3400 and len(evaluation)==400
    for field in ("job_id","doc_id","text"):
        assert len({r[field] for r in everything})==3400
    if (out / "annotations.jsonl").exists():
        raise FileExistsError(
            "File annotations.jsonl đã tồn tại. Hãy sao lưu hoặc đổi tên trước khi chạy lại.")
    out.mkdir(exist_ok=True,parents=True)
    write_jsonl(out/"annotations.jsonl",everything)
    write_jsonl(out/"holdout.jsonl",evaluation)
    for n in STEPS:
        data = train[:n]
        assert Counter(r["source_name"] for r in data)==dict.fromkeys(SOURCES,n//2)
    print("Đã tạo 6 mốc train cùng 400 tin đánh giá tại",out)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--input-dir", type=Path, help="Thư mục Parquet, mặc định data/job trong dự án")
    group.add_argument("--input", nargs="+", type=Path, metavar="FILE", help="Chỉ đọc các tệp được chỉ định")
    parser.add_argument("--output", type=Path, default=Path("data/nlp"))
    args = parser.parse_args()
    try:
        paths = args.input or parquet_files(args.input_dir or default_input())
        run(paths, args.output)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
