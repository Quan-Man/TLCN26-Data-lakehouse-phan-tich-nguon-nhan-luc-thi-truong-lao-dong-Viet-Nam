"""Read-only, fixed-release DQ for Jobs Gold occupation tables."""
from __future__ import annotations
import argparse
import json
import os
from jobs.gold import build_jobs_gold as jobs
from jobs.gold import build_shared_dimensions as shared
from jobs.gold.build_fact_job_skill import read_snapshot, assert_version
from jobs.gold.build_job_occupations import load_release, verify_release, CAT, GROUPS, expected_occupation_bridge


def check(release_dir, gold_root, incremental=False):
    from pyspark.sql import functions as F, types as T
    meta, catalog, mapping = load_release(release_dir)
    version = meta['version']
    root = gold_root.rstrip('/')
    spark = shared.make_spark('dq-job-occupation-gold', root.startswith('s3a://'))
    try:
        snapshots = {name: read_snapshot(spark, root + '/' + name) for name in
                     ('fact_job_posting', 'dim_occupation', 'bridge_job_occupation')}
        parent, dim, bridge = [snapshots[n][0] for n in snapshots]
        dc = CAT + ['mapping_version']
        bc = ['job_fact_key','job_id','occupation_id','occupation_status','mapping_method','mapping_version','loaded_at']
        for frame, cols, label in [(parent,['job_fact_key','job_id','job_title','seen_in_silver'],'parent'),(dim,dc,'dimension'),(bridge,bc,'bridge')]:
            jobs.require_columns(frame,cols,label)
        for frame, cols in [(dim,dc),(bridge,bc[:-1]),(parent,['job_fact_key','job_id','job_title'])]:
            for c in cols:
                if not isinstance(frame.schema[c].dataType,T.StringType):
                    raise ValueError('Expected string: '+c)
        if not isinstance(bridge.schema['loaded_at'].dataType,T.TimestampType) or not isinstance(parent.schema['seen_in_silver'].dataType,T.BooleanType):
            raise ValueError('Invalid timestamp or boolean type')
        violations = {}
        def count(name, frame):
            violations[name] = frame.count()
        def blank(frame, cols):
            condition = F.lit(False)
            for c in cols:
                condition = condition | F.col(c).isNull() | (F.length(F.trim(F.col(c))) == 0)
            return frame.where(condition)
        for label,frame,keys in [('parent',parent,['job_id','job_fact_key']),('dimension',dim,['occupation_id']),('bridge',bridge,['job_id','job_fact_key'])]:
            for key in keys:
                count(label+'_duplicate_'+key,frame.groupBy(key).count().where(F.col('count')>1))
        count('parent_invalid_identity',parent.where(F.col('seen_in_silver').isNull() | ~F.col('job_fact_key').eqNullSafe(jobs.job_key(F.col('job_id')))))
        count('parent_blank_fields',blank(parent,['job_fact_key','job_id','job_title']))
        count('dimension_blank_fields',blank(dim,dc))
        count('bridge_blank_fields',blank(bridge,[c for c in bc[:-1] if c!='occupation_id']))
        count('missing_loaded_at',bridge.where(F.col('loaded_at').isNull()))
        count('invalid_group',dim.where(~F.col('group_code').isin(*sorted(GROUPS))))
        count('invalid_status',bridge.where(F.col('occupation_status').isNull() | ~F.col('occupation_status').isin('PROPOSED','UNRESOLVED','HOLD_REVIEW','NOT_EVALUATED')))
        count('invalid_active_id',bridge.where(((F.col('occupation_status')=='PROPOSED') & (F.col('occupation_id').isNull() | (F.length(F.trim('occupation_id'))==0))) | ((F.col('occupation_status')!='PROPOSED') & F.col('occupation_id').isNotNull())))
        count('orphan_jobs',bridge.join(parent,['job_fact_key','job_id'],'left_anti'))
        count('missing_jobs',parent.join(bridge,['job_fact_key','job_id'],'left_anti'))
        count('orphan_occupations',bridge.where(F.col('occupation_id').isNotNull()).join(dim,'occupation_id','left_anti'))
        def strings(cols):
            return T.StructType([T.StructField(c,T.StringType(),True) for c in cols])
        expected_dim = spark.createDataFrame(list(catalog.itertuples(index=False,name=None)),strings(CAT)).withColumn('mapping_version',F.lit(version))
        sc = ['job_id','job_title','occupation_id','occupation_status','mapping_method']
        source = spark.createDataFrame([(r.job_id,r.job_title,r.occupation_id if r.occupation_status=='PROPOSED' else None,r.occupation_status,r.mapping_method) for r in mapping.itertuples(index=False)],strings(sc))
        current = parent.where(F.col('seen_in_silver')).select('job_id','job_title')
        if not incremental:
            count('current_missing_release',current.join(source,'job_id','left_anti'))
            count('release_missing_current',source.join(current,'job_id','left_anti'))
            count('title_mismatch',current.alias('p').join(source.alias('s'),'job_id').where(~F.col('p.job_title').eqNullSafe(F.col('s.job_title'))))
        expected_bridge = expected_occupation_bridge(parent, source, release_dir, catalog, version, incremental)
        for label,actual,expected,cols in [('dimension',dim,expected_dim,dc),('bridge',bridge,expected_bridge,bc[:-1])]:
            count(label+'_unexpected_rows',actual.select(*cols).exceptAll(expected.select(*cols)))
            count(label+'_missing_rows',expected.select(*cols).exceptAll(actual.select(*cols)))
        counts = {r['occupation_status'] or '<NULL>':r['count'] for r in bridge.groupBy('occupation_status').count().collect()}
        current_count = current.count()
        proposed = bridge.where(F.col('occupation_status')=='PROPOSED').join(current,'job_id','inner').select('job_id').distinct().count()
        if verify_release(release_dir)!=meta:
            raise ValueError('Release changed during DQ')
        for name,(_,v) in snapshots.items():
            assert_version(spark,root+'/'+name,v)
        passed = not any(violations.values())
        return {'release':version,'versions':{n:v for n,(_,v) in snapshots.items()},'dim_rows':dim.count(),'bridge_rows':bridge.count(),'current_jobs':current_count,'status_counts':counts,'proposed_coverage_pct':round(100*proposed/current_count,2) if current_count else None,'violations':violations,'publish_allowed':passed,'status':'PASSED' if passed else 'FAILED'}
    finally:
        spark.stop()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--release-dir',default=os.getenv('JOBS_OCCUPATION_RELEASE_DIR','/opt/airflow/data/kaggle/occupation_v4'))
    p.add_argument('--gold-root',default=os.getenv('JOBS_GOLD_ROOT','s3a://gold/jobs'))
    p.add_argument("--incremental",action="store_true",default=os.getenv("JOBS_OCCUPATION_INCREMENTAL","0")=="1")
    try:
        report=check(**vars(p.parse_args()))
    except Exception as exc:
        print(json.dumps({'status':'FAILED','publish_allowed':False,'error':str(exc)},ensure_ascii=False,indent=2))
        raise
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if not report['publish_allowed']:
        raise SystemExit(1)

if __name__=='__main__':
    main()
