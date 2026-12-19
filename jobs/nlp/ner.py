import os
import math
import unicodedata
from .annotation import BIO_LABELS, SKILL_TYPES


class SkillNER:
    def __init__(self, checkpoint):
        import torch
        from transformers import pipeline, AutoTokenizer, AutoModelForTokenClassification
        self.torch = torch
        self.batch_size = int(os.getenv("JOBS_NER_BATCH_SIZE", "4"))
        threads = int(os.getenv("JOBS_NER_CPU_THREADS", "6"))
        if min(threads, self.batch_size) < 1:
            raise ValueError("NER threads and batch size must be positive")
        torch.set_num_threads(threads)
        try:
            torch.set_num_interop_threads(2)
        except RuntimeError:
            pass
        tokenizer = AutoTokenizer.from_pretrained(checkpoint, use_fast=True)
        model = AutoModelForTokenClassification.from_pretrained(checkpoint)
        if set(model.config.id2label.values()) != set(BIO_LABELS):
            raise ValueError("A typed HARD_SKILL/SOFT_SKILL NER checkpoint is required")
        model.eval()
        self.pipe = pipeline("token-classification", model=model, tokenizer=tokenizer,
                             aggregation_strategy=os.getenv("JOBS_NER_AGGREGATION", "first"), stride=64, device=-1)

    @staticmethod
    def _postprocess(text, results):
        threshold = float(os.getenv("JOBS_NER_MIN_CONFIDENCE", "0.75"))
        if not math.isfinite(threshold) or not 0 <= threshold <= 1:
            raise ValueError("Invalid JOBS_NER_MIN_CONFIDENCE")
        def word_char(ch):
            return ch.isalnum() or unicodedata.category(ch).startswith("M") or ch == "_"
        candidates=[]
        for r in results:
            if r['entity_group'] not in SKILL_TYPES: 
                continue
            a,b=int(r['start']),int(r['end'])
            score = float(r['score'])
            if not (0 <= a < b <= len(text)) or not math.isfinite(score) or not threshold <= score <= 1:
                continue
            while a<b and text[a].isspace(): 
                a+=1
            while a<b and text[b-1].isspace(): 
                b-=1
            if a >= b:
                continue
            # Restore only missing characters inside the same source word.
            # Never cross whitespace or punctuation; reject excessive expansion.
            original_a, original_b = a, b
            while a > 0 and word_char(text[a-1]) and word_char(text[a]):
                a -= 1
            while b < len(text) and word_char(text[b-1]) and word_char(text[b]):
                b += 1
            if original_a - a > 4 or b - original_b > 4:
                continue
            if (original_a - a) + (b - original_b) > original_b - original_a:
                continue
            # Trim sentence punctuation, not meaningful technology symbols.
            # Preserve leading dots (e.g. .NET) and trailing +/# (C++, C#).
            while a < b and (text[a].isspace() or text[a] in ",;:!?()[]{}\"'“”‘’«»"):
                a += 1
            while a < b and (text[b-1].isspace() or text[b-1] in ".,;:!?\"'“”‘’«»"):
                b -= 1
            # Remove unmatched closing brackets, but retain balanced names.
            while a < b and text[b-1] in ")]}":
                closing = text[b-1]
                opening = {")": "(", "]": "[", "}": "{"}[closing]
                if text[a:b].count(closing) <= text[a:b].count(opening):
                    break
                b -= 1
            if not any(ch.isalpha() for ch in text[a:b]):
                continue
            if a<b:
                candidates.append(dict(start=a,end=b,label=r['entity_group'],text=text[a:b],score=float(r['score'])))
        selected=[]
        for r in sorted(candidates,key=lambda x:(-x['score'],-(x['end']-x['start']),x['start'])):
            if not any(r['start']<s['end'] and s['start']<r['end'] for s in selected): 
                selected.append(r)
        return sorted(selected,key=lambda x:x['start'])



    @staticmethod
    def segments(text):
        import re
        # Split only at line breaks or punctuation followed by whitespace.
        # Keep internal dots in technology names and decimal versions.
        start = 0
        for match in re.finditer(r"\r?\n+|(?<=[.!?;])[^\S\r\n]+", text):
            if text[start:match.start()].strip():
                yield start, text[start:match.start()]
            start = match.end()
        if text[start:].strip():
            yield start, text[start:]

    @classmethod
    def predict_segmented(cls, texts, pipe, batch_size=8):
        outputs = [[] for _ in texts]
        parts = [(i, offset, part) for i, text in enumerate(texts)
                 for offset, part in cls.segments(text)]
        parts.sort(key=lambda x: len(x[2]))
        for start in range(0, len(parts), batch_size):
            batch = parts[start:start + batch_size]
            results = pipe([part for _, _, part in batch], batch_size=batch_size, num_workers=0)
            if len(results) != len(batch):
                raise RuntimeError("NER segment output count mismatch")
            for (i, offset, part), raw in zip(batch, results):
                for span in cls._postprocess(part, raw):
                    span['start'] += offset
                    span['end'] += offset
                    outputs[i].append(span)
        return [sorted(spans, key=lambda s: s['start']) for spans in outputs]

    def predict(self, text):
        return self.predict_batch([text])[0]

    def predict_batch(self, texts, batch_size=None):
        size = self.batch_size if batch_size is None else int(batch_size)
        if size < 1:
            raise ValueError("batch_size must be positive")
        with self.torch.inference_mode():
            return self.predict_segmented(list(texts), self.pipe, size)
