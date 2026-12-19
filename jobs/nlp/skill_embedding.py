import logging
import os
from functools import lru_cache
from .ner import SkillNER

LOG=logging.getLogger(__name__)

class SkillMatcher:
    def __init__(self, normalizer):
        import numpy as np
        from sentence_transformers import SentenceTransformer
        self.np=np
        self.normalizer=normalizer
        self.model=SentenceTransformer(os.getenv('JOBS_SBERT_MODEL','sentence-transformers/paraphrase-multilingual-mpnet-base-v2'))
        self.threshold=float(os.getenv('JOBS_SBERT_THRESHOLD','0.85'))
        self.margin=float(os.getenv('JOBS_SBERT_MARGIN','0.05'))
        if not 0<=self.threshold<=1 or not 0<=self.margin<=1: 
            raise ValueError('Invalid SBERT threshold/margin')
        self.ids=[]; texts=[]
        for sid,row in sorted(normalizer.skills.items()):
            if str(row.get('is_active','true')).lower() not in {'true','1','yes','y'}: 
                continue
            self.ids.append(sid); 
            texts.append(row['skill_name'])
        for alias,sid,*_ in normalizer.patterns:
            self.ids.append(sid); 
            texts.append(alias)
        if not texts: 
            raise ValueError('Empty skill dictionary')
        self.vectors=self.model.encode(texts,normalize_embeddings=True,convert_to_numpy=True)
    @lru_cache(maxsize=50000)
    def match(self, text, label):
        exact=self.normalizer.normalize(text)
        def compatible(sid):
            catalog_type = str(self.normalizer.skills[sid].get('skill_type', '')).strip().upper()
            return ('HARD_SKILL' if catalog_type == 'LANGUAGE' else catalog_type) == label
        if exact:
            return (exact, 1.0) if compatible(exact) else (None, 1.0)
        vector=self.model.encode([text],normalize_embeddings=True,convert_to_numpy=True)[0]
        scores=self.vectors@vector
        best={}
        for sid,score in zip(self.ids,scores):
            if compatible(sid): 
                best[sid]=max(float(score),best.get(sid,-1.0))
        if not best: 
            return None,0.0
        ranked=sorted(best.items(),key=lambda x:(-x[1],x[0]))
        sid,score=ranked[0]
        if score<self.threshold or (len(ranked)>1 and score-ranked[1][1]<self.margin): 
            return None,score
        return sid,score

class SkillExtractor:
    def __init__(self, normalizer, checkpoint):
        self.ner=SkillNER(checkpoint)
        self.matcher=SkillMatcher(normalizer)
    def extract(self, job_id, texts):
        selected={}
        for text in texts:
            if not text: continue
            for span in self.ner.predict(text):
                sid,similarity=self.matcher.match(span['text'], span['label'])
                if sid is None:
                    LOG.info('UNRESOLVED_SKILL job_id=%s text=%r label=%s similarity=%.3f',job_id,span['text'],span['label'],similarity)
                    continue
                score=max(0.0,min(1.0,float(span['score'])*similarity))
                a,b=span['start'],span['end']
                row=dict(job_id=job_id,skill_id=sid,raw_skill_text=text[max(0,a-100):min(len(text),b+100)],
                         is_required=None,required_level=None,years_required=None,confidence_score=score)
                if sid not in selected or score>selected[sid]['confidence_score']: 
                    selected[sid]=row
        return [selected[sid] for sid in sorted(selected)]
