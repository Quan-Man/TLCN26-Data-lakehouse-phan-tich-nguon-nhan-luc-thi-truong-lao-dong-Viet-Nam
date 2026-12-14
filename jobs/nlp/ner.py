from .annotation import BIO_LABELS, SKILL_TYPES

class SkillNER:
    def __init__(self, checkpoint):
        import torch
        from transformers import pipeline, AutoTokenizer, AutoModelForTokenClassification
        tokenizer = AutoTokenizer.from_pretrained(checkpoint,use_fast=True)
        model = AutoModelForTokenClassification.from_pretrained(checkpoint)
        if set(model.config.id2label.values()) != set(BIO_LABELS):
            raise ValueError('A typed HARD_SKILL/SOFT_SKILL NER checkpoint is required; old SKILL checkpoints are not compatible')
        self.pipe=pipeline('token-classification',model=model,tokenizer=tokenizer,
                           aggregation_strategy='simple',stride=64,device=0 if torch.cuda.is_available() else -1)
    def predict(self,text):
        if not text.strip(): 
            return []
        candidates=[]
        for r in self.pipe(text):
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
