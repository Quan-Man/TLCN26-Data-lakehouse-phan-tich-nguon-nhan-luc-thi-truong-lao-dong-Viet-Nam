import os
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
                             aggregation_strategy="simple", stride=64, device=-1)

    @staticmethod
    def _postprocess(text, results):
        candidates=[]
        for r in results:
            if r['entity_group'] not in SKILL_TYPES: 
                continue
            a,b=int(r['start']),int(r['end'])
            while a<b and text[a].isspace(): 
                a+=1
            while a<b and text[b-1].isspace(): 
                b-=1
            if a<b: 
                candidates.append(dict(start=a,end=b,label=r['entity_group'],text=text[a:b],score=float(r['score'])))
        selected=[]
        for r in sorted(candidates,key=lambda x:(-x['score'],-(x['end']-x['start']),x['start'])):
            if not any(r['start']<s['end'] and s['start']<r['end'] for s in selected): 
                selected.append(r)
        return sorted(selected,key=lambda x:x['start'])


    def predict(self, text):
        if not text.strip():
            return []
        with self.torch.inference_mode():
            return self._postprocess(text, self.pipe(text))

    def predict_batch(self, texts, batch_size=None):
        texts = list(texts)
        size = self.batch_size if batch_size is None else int(batch_size)
        if size < 1:
            raise ValueError("batch_size must be positive")
        positions = {}
        outputs = [[] for _ in texts]
        for i, text in enumerate(texts):
            if text.strip():
                positions.setdefault(text, []).append(i)
        unique = sorted(positions, key=len)
        with self.torch.inference_mode():
            for start in range(0, len(unique), size):
                batch = unique[start:start + size]
                results = self.pipe(batch, batch_size=size, num_workers=0)
                if len(results) != len(batch):
                    raise RuntimeError("NER batch output count mismatch")
                for text, entities in zip(batch, results):
                    spans = self._postprocess(text, entities)
                    for i in positions[text]:
                        outputs[i] = [dict(span) for span in spans]
        return outputs
