from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from .annotation import load, validate, typed_approved, BIO_LABELS, SKILL_TYPES

LABELS=BIO_LABELS
BASE='FacebookAI/xlm-roberta-large'


def fingerprint(r):
    data={k:r[k] for k in ('doc_id','text','entities','split')}
    return hashlib.sha256(json.dumps(data,sort_keys=True,ensure_ascii=False).encode()).hexdigest()


def approved(path):
    rows=[r for r in load(path) if typed_approved(r)]
    seen=set(); seen_text=set(); seen_jobs=set()
    for r in rows:
        if r['doc_id'] in seen or r['text'] in seen_text or r['job_id'] in seen_jobs: raise ValueError('Duplicate approved document/job/text')
        seen.add(r['doc_id']); seen_text.add(r['text']); seen_jobs.add(r['job_id'])
        if r['split'] not in {'train','validation','test'}: raise ValueError('Invalid split')
        r['entities']=validate(r['text'],r['entities'])
    return sorted(rows,key=lambda r:(r.get('approved_at',''),r['doc_id']))


def align(offsets, spans):
    labels=[]; last=None
    for a,b in offsets:
        if a==b:
            labels.append(-100); last=None; continue
        overlapping=[i for i,s in enumerate(spans) if a<s['end'] and s['start']<b]
        if len(overlapping)>1: raise ValueError('Token overlaps multiple entities; correct annotation')
        if not overlapping: labels.append(0); last=None
        else:
            i=overlapping[0]
            labels.append(LABELS.index(('I-' if last==i else 'B-') + spans[i]['label']))
            last=i
    return labels


def dataset(rows,tokenizer):
    from datasets import Dataset
    result=[]
    for r in rows:
        tokens=tokenizer(r['text'],truncation=True,max_length=512,return_offsets_mapping=True,
                         return_overflowing_tokens=True,stride=64)
        for i,offsets in enumerate(tokens['offset_mapping']):
            result.append({'input_ids':tokens['input_ids'][i],'attention_mask':tokens['attention_mask'][i],
                           'labels':align(offsets,r['entities'])})
    return Dataset.from_list(result)


def entity_metrics(rows, model):
    counts = {label: [0, 0, 0] for label in SKILL_TYPES}
    for r in rows:
        truth={(s['start'],s['end'],s['label']) for s in r['entities']}
        pred={(s['start'],s['end'],s['label']) for s in model.predict(r['text'])}
        for label in SKILL_TYPES:
            t={s for s in truth if s[2]==label}; p={s for s in pred if s[2]==label}
            counts[label][0]+=len(t&p); counts[label][1]+=len(p-t); counts[label][2]+=len(t-p)
    def scores(tp, fp, fn):
        p=tp/(tp+fp) if tp+fp else 0.0
        r=tp/(tp+fn) if tp+fn else 0.0
        return {'precision':p,'recall':r,'f1':2*p*r/(p+r) if p+r else 0.,'tp':tp,'fp':fp,'fn':fn,'support':tp+fn}
    total=scores(*(sum(x[i] for x in counts.values()) for i in range(3)))
    return {**total, 'documents':len(rows), 'by_type':{k:scores(*v) for k,v in counts.items()}}


def train(args):
    import numpy as np
    import torch
    from transformers import AutoTokenizer,AutoModelForTokenClassification,DataCollatorForTokenClassification,Trainer,TrainingArguments
    from seqeval.metrics import precision_score,recall_score,f1_score
    from .ner import SkillNER
    rows=approved(args.data); root=Path(args.output); root.mkdir(parents=True,exist_ok=True)
    train_rows=[r for r in rows if r['split']=='train']; val=[r for r in rows if r['split']=='validation']; test=[r for r in rows if r['split']=='test']
    if len(train_rows)<500: raise ValueError(f'Need 500 approved train documents; got {len(train_rows)}')
    holdout=root/'holdout.json'
    if holdout.exists():
        saved=json.loads(holdout.read_text())
        if saved.get('labels') != LABELS: raise ValueError('Old label schema; use a new --output directory for typed NER')
        mapping={r['doc_id']:r for r in rows}
        def fixed(name):
            out=[]
            for doc_id,sha in saved[name].items():
                r=mapping.get(doc_id)
                if r is None or fingerprint(r)!=sha: raise ValueError('Frozen holdout changed')
                out.append(r)
            return out
        val,test=fixed('validation'),fixed('test')
    else:
        if not val or not test: raise ValueError('Need approved validation and test documents')
        holdout.write_text(json.dumps({'labels': LABELS, **{k:{r['doc_id']:fingerprint(r) for r in v} for k,v in [('validation',val),('test',test)]}},indent=2))
    def metrics(p):
        preds=np.argmax(p.predictions,axis=-1); refs=[]; guesses=[]
        for pred,ref in zip(preds,p.label_ids):
            refs.append([LABELS[y] for y in ref if y!=-100]); guesses.append([LABELS[x] for x,y in zip(pred,ref) if y!=-100])
        return {'precision':precision_score(refs,guesses,zero_division=0),'recall':recall_score(refs,guesses,zero_division=0),'f1':f1_score(refs,guesses,zero_division=0)}
    previous=BASE
    maximum=min(len(train_rows)//500*500,args.target or len(train_rows)//500*500)
    for count in range(500,maximum+1,500):
        out=root/f'round_{count:06d}'; manifest=out/'training_manifest.json'
        subset=train_rows[:count]
        observed={e['label'] for r in subset for e in r['entities']}
        if not set(SKILL_TYPES)<=observed: raise ValueError(f'Round {count}: train must contain both HARD_SKILL and SOFT_SKILL')
        signatures={r['doc_id']:fingerprint(r) for r in subset}
        if manifest.exists():
            old=json.loads(manifest.read_text())
            if old.get('labels') != LABELS: raise ValueError('Old label schema; use a new --output directory')
            if old['training_documents']!=signatures: raise ValueError('Previously trained data changed; start a new model directory')
            previous=str(out/'model'); continue
        if out.exists(): raise ValueError(f'Incomplete checkpoint {out}; inspect/remove before retry')
        out.mkdir()
        tokenizer=AutoTokenizer.from_pretrained(previous,use_fast=True)
        model=AutoModelForTokenClassification.from_pretrained(previous,num_labels=len(LABELS),id2label=dict(enumerate(LABELS)),label2id={s:i for i,s in enumerate(LABELS)})
        settings=TrainingArguments(output_dir=str(out/'checkpoints'),learning_rate=args.lr,num_train_epochs=args.epochs,
            per_device_train_batch_size=args.batch,per_device_eval_batch_size=args.batch,gradient_accumulation_steps=args.accumulate,
            eval_strategy='epoch',save_strategy='epoch',load_best_model_at_end=True,metric_for_best_model='f1',greater_is_better=True,
            save_total_limit=2,report_to='none',seed=42,fp16=torch.cuda.is_available(),gradient_checkpointing=True)
        trainer=Trainer(model=model,args=settings,train_dataset=dataset(subset,tokenizer),eval_dataset=dataset(val,tokenizer),
                        processing_class=tokenizer,data_collator=DataCollatorForTokenClassification(tokenizer),compute_metrics=metrics)
        trainer.train(); trainer.save_model(str(out/'model')); tokenizer.save_pretrained(str(out/'model'))
        del trainer, model
        if torch.cuda.is_available(): torch.cuda.empty_cache()
        previous=str(out/'model'); validator=SkillNER(previous)
        scores=entity_metrics(val,validator); del validator
        manifest.write_text(json.dumps({'labels':LABELS, 'training_documents':signatures,'parent':str(previous if count==0 else (BASE if count==500 else root/f'round_{count-500:06d}'/'model')),
                                         'validation_exact_span':scores},ensure_ascii=False,indent=2))
        print(count,scores)
    print('Candidate checkpoint:',previous)
    print('Set JOBS_NER_MODEL to a reviewed checkpoint after evaluation; no automatic promotion.')


def main():
    p=argparse.ArgumentParser(description=__doc__); 
    p.add_argument('--data',required=True); 
    p.add_argument('--output',required=True)
    p.add_argument('--target',type=int); 
    p.add_argument('--epochs',type=int,default=3); 
    p.add_argument('--batch',type=int,default=1); 
    p.add_argument('--accumulate',type=int,default=8); 
    p.add_argument('--lr',type=float,default=2e-5)
    p.add_argument('--test-checkpoint',help='Evaluate the frozen test set separately after selecting model')
    a=p.parse_args()
    if a.target is not None and (a.target<500 or a.target%500): 
        p.error('--target must be positive multiple of 500')
    if a.test_checkpoint:
        from .ner import SkillNER
        holdout=json.loads((Path(a.output)/'holdout.json').read_text())
        if holdout.get('labels') != LABELS: raise ValueError('Old holdout label schema')
        frozen=holdout['test']
        mapping={r['doc_id']:r for r in approved(a.data)}
        rows=[]
        for doc_id,sha in frozen.items():
            if doc_id not in mapping or fingerprint(mapping[doc_id])!=sha: raise ValueError('Frozen test set changed')
            rows.append(mapping[doc_id])
        print(json.dumps(entity_metrics(rows,SkillNER(a.test_checkpoint)),indent=2))
    else: train(a)

if __name__=='__main__': main()
