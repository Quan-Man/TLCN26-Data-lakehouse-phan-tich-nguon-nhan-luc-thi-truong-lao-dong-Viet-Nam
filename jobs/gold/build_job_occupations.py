"""Publish a fixed Occupation V3 or V4 release against the current Jobs Gold snapshot.
Run with --dry-run first. Serialize this job with all other Gold writers.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
from datetime import datetime, timezone

from . import build_jobs_gold as jobs
from . import build_shared_dimensions as shared
from .build_fact_job_skill import read_snapshot, assert_version, check_schema

FILES = {'occupation_catalog.csv', 'occupation_reference.csv', 'job_occupations.parquet',
         'occupation_pending_review.parquet', 'occupation_corrections.csv'}
GROUPS = {'AGR', 'ART', 'ECO', 'EDU', 'ENG', 'IT', 'SCI', 'SOC'}
STATUS = {'PROPOSED': 'proposed_jobs', 'UNRESOLVED': 'unresolved_jobs', 'HOLD_REVIEW': 'hold_review_jobs'}
CAT = ['occupation_id', 'occupation_name', 'occupation_family', 'group_code']
MAP = ['job_id', 'job_title', 'occupation_id', 'occupation_name', 'occupation_family',
       'occupation_group_code', 'occupation_status', 'mapping_method']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify_release(root):
    root = Path(root)
    meta = json.loads((root / 'metadata.json').read_text(encoding='utf-8-sig'))
    require(meta['version'] in {'occupation-v3-trial', 'occupation-v4-trial'} and meta['schema_version'] == 1,
            'Unsupported release version')
    require(meta['structural_dq_status'] == 'PASSED', 'Release DQ not passed')
    require(set(meta['files']) == FILES, 'Unexpected release file list')
    for name in sorted(FILES):
        data = (root / name).read_bytes()
        entry = meta['files'][name]
        require(len(data) == entry['size_bytes'] and hashlib.sha256(data).hexdigest() == entry['sha256'],
                f'Release integrity failed: {name}')
    return meta


def load_release(root):
    import pandas as pd
    root = Path(root)
    meta = verify_release(root)
    cat = pd.read_csv(root / 'occupation_catalog.csv', dtype=str, keep_default_na=False)
    mapping = pd.read_parquet(root / 'job_occupations.parquet')
    require(set(CAT) <= set(cat) and set(MAP) <= set(mapping), 'Missing release columns')
    cat, mapping = cat[CAT], mapping[MAP]
    require(len(cat) == meta['catalog_occupations'] and len(mapping) == meta['total_jobs'], 'Release count mismatch')
    require(not cat.occupation_id.duplicated().any() and not mapping.job_id.duplicated().any(), 'Duplicate release keys')
    def nonblank(v):
        return isinstance(v, str) and bool(v.strip())
    require(all(cat[c].map(nonblank).all() for c in CAT), 'Blank catalog field')
    require(set(cat.group_code) <= GROUPS, 'Invalid group code')
    require(all(mapping[c].map(nonblank).all() for c in ['job_id','job_title','occupation_status','mapping_method']), 'Blank mapping field')
    require(mapping.occupation_status.value_counts().to_dict() == {s: meta[k] for s,k in STATUS.items()}, 'Status counts mismatch')
    lookup = cat.set_index('occupation_id').to_dict('index')
    for row in mapping.to_dict('records'):
        oid = row['occupation_id']
        if row['occupation_status'] == 'PROPOSED':
            require(nonblank(oid) and oid in lookup, 'Unknown proposed occupation')
            ref = lookup[oid]
            require(all(row[a] == ref[b] for a,b in [('occupation_name','occupation_name'),('occupation_family','occupation_family'),('occupation_group_code','group_code')]), 'Mapping catalog attributes differ')
        else:
            require(all(pd.isna(row[c]) for c in ['occupation_id','occupation_name','occupation_family','occupation_group_code']), 'Pending row has active occupation')
    require(mapping.loc[mapping.occupation_status == 'PROPOSED','occupation_id'].nunique() == meta['used_occupations'], 'Used occupation count mismatch')
    require(verify_release(root) == meta, 'Release changed during read')
    return meta, cat, mapping



def expected_occupation_bridge(parent, source, release_dir, catalog, version, incremental=False):
    from pyspark.sql import functions as F, types as T
    import pandas as pd
    import unicodedata
    def norm(value):
        return " ".join(unicodedata.normalize("NFC", value).casefold().split()) if isinstance(value, str) else ""
    if not incremental:
        joined = parent.select('job_fact_key','job_id').join(source.drop('job_title'),'job_id','left')
    else:
        ref = pd.read_csv(Path(release_dir)/'occupation_reference.csv', dtype=str, keep_default_na=False)
        require({'reference_text','occupation_id'} <= set(ref), 'Missing alias columns')
        aliases = {}
        for text, oid in zip(ref.reference_text, ref.occupation_id):
            require(oid in set(catalog.occupation_id), 'Unknown alias occupation')
            if norm(text):
                aliases.setdefault(norm(text), set()).add(oid)
        lookup = {k: next(iter(v)) for k,v in aliases.items() if len(v)==1}
        conflicts = {k for k,v in aliases.items() if len(v)>1}
        # Do not promote titles explicitly held or unresolved in the release.
        blocked = {norm(r.job_title) for r in source.where(F.col('occupation_status')!='PROPOSED').select('job_title').collect()}
        def resolve(title):
            key = norm(title)
            if key in blocked or key in conflicts:
                return (None, 'HOLD_REVIEW', 'INCREMENTAL_REVIEW')
            if key in lookup:
                return (lookup[key], 'PROPOSED', 'INCREMENTAL_EXACT_ALIAS')
            return (None, 'UNRESOLVED', 'INCREMENTAL_UNRESOLVED')
        schema = T.StructType([T.StructField('occupation_id',T.StringType()),T.StructField('occupation_status',T.StringType()),T.StructField('mapping_method',T.StringType())])
        classify = F.udf(resolve,schema)
        joined = parent.select('job_fact_key','job_id','job_title','seen_in_silver').join(source,['job_id','job_title'],'left')
        joined = joined.withColumn('_new',classify('job_title'))
        joined = joined.withColumn('_missing', F.col('occupation_status').isNull())
        for c in ['occupation_id','occupation_status','mapping_method']:
            joined = joined.withColumn(c,F.when(F.col('_missing') & F.col('seen_in_silver'),F.col('_new.'+c)).otherwise(F.col(c)))
    return joined.select('job_fact_key','job_id','occupation_id',F.coalesce('occupation_status',F.lit('NOT_EVALUATED')).alias('occupation_status'),F.coalesce('mapping_method',F.lit('NOT_EVALUATED')).alias('mapping_method')).withColumn('mapping_version',F.lit(version))


def build(release_dir, gold_root, dry_run=False, allow_v3_upgrade=False, incremental=False):
    from pyspark.sql import functions as F, types as T
    from delta.tables import DeltaTable
    meta, cat, mapping = load_release(release_dir)
    version = meta['version']
    gold_root = gold_root.rstrip('/')
    spark = shared.make_spark('gold-job-occupations', gold_root.startswith('s3a://'))
    try:
        parent_path = gold_root + '/fact_job_posting'
        parent, parent_version = read_snapshot(spark, parent_path)
        jobs.require_columns(parent, ['job_fact_key','job_id','job_title','seen_in_silver'], 'Gold parent')
        jobs.unique(parent, ['job_id'], 'Gold parent job_id')
        jobs.unique(parent, ['job_fact_key'], 'Gold parent key')
        jobs.fail_if(parent, F.col('job_id').isNull() | F.col('job_fact_key').isNull() | F.col('job_title').isNull() | F.col('seen_in_silver').isNull() | (F.col('job_fact_key') != jobs.job_key(F.col('job_id'))), 'Invalid parent identity')
        def strings(names):
            return T.StructType([T.StructField(n,T.StringType(),True) for n in names])
        dim = spark.createDataFrame(list(cat.itertuples(index=False,name=None)), strings(CAT)).withColumn('mapping_version',F.lit(version))
        cols = ['job_id','job_title','occupation_id','occupation_status','mapping_method']
        rows = [(r.job_id,r.job_title,r.occupation_id if r.occupation_status == 'PROPOSED' else None,r.occupation_status,r.mapping_method) for r in mapping.itertuples(index=False)]
        source = spark.createDataFrame(rows, strings(cols))
        current = parent.where(F.col('seen_in_silver')).select('job_id','job_title')
        if not incremental:
            require(not current.join(source,'job_id','left_anti').limit(1).count(), 'Current jobs missing from release; refresh occupation release')
            require(not source.join(current,'job_id','left_anti').limit(1).count(), 'Release contains jobs outside current snapshot')
            jobs.fail_if(current.alias('p').join(source.alias('s'),'job_id'), ~F.col('p.job_title').eqNullSafe(F.col('s.job_title')), 'Job title differs from release')
        bridge = expected_occupation_bridge(parent, source, release_dir, cat, version, incremental).withColumn("loaded_at", F.lit(datetime.now(timezone.utc)).cast("timestamp"))
        jobs.unique(bridge,['job_fact_key'],'Occupation bridge')
        require(bridge.count() == parent.count(), 'Bridge coverage mismatch')
        counts = {r['occupation_status']:r['count'] for r in bridge.groupBy('occupation_status').count().collect()}
        targets = [(gold_root+'/dim_occupation',dim,'occupation_id'),(gold_root+'/bridge_job_occupation',bridge,'job_fact_key')]
        pinned = []
        for path,frame,key in targets:
            old,v = read_snapshot(spark,path,optional=True)
            if old is not None:
                check_schema(old,frame.schema,path)
                jobs.unique(old,[key],path)
                # Fixed-release loader: never silently replace another release or remove existing identities.
                allowed = [version]
                if allow_v3_upgrade and version == 'occupation-v4-trial':
                    allowed.append('occupation-v3-trial')
                jobs.fail_if(old, F.col('mapping_version').isNull() | ~F.col('mapping_version').isin(*allowed), 'Existing target uses another release')
                if key == 'occupation_id':
                    attrs = [c for c in CAT if c != key]
                    joined = old.alias('o').join(frame.alias('n'), key)
                    mismatch = F.lit(False)
                    for c in attrs:
                        mismatch = mismatch | ~F.col('o.'+c).eqNullSafe(F.col('n.'+c))
                    jobs.fail_if(joined, mismatch, 'Existing occupation attributes changed')
                else:
                    joined = old.alias('o').join(frame.alias('n'), key)
                    mismatch = ~F.col('o.job_id').eqNullSafe(F.col('n.job_id'))
                    for c in ([] if incremental else ['occupation_id','occupation_status','mapping_method']):
                        mismatch = mismatch | ((F.col('o.occupation_status') != 'UNRESOLVED') & ~F.col('o.'+c).eqNullSafe(F.col('n.'+c)))
                    jobs.fail_if(joined, mismatch, 'Existing protected mapping changed')
                require(not old.select(key).join(frame.select(key),key,'left_anti').limit(1).count(), 'Existing target contains identities outside desired snapshot')
            pinned.append((path,frame,key,v))
        require(verify_release(release_dir) == meta, 'Release changed during preflight')
        assert_version(spark,parent_path,parent_version)
        for path,frame,key,v in pinned:
            assert_version(spark,path,v)
        report = {'release':version,'parent_version':parent_version,'dim_rows':dim.count(),'bridge_rows':bridge.count(),'status_counts':counts,'dry_run':dry_run}
        if not dry_run:
            for path,frame,key,v in pinned:
                assert_version(spark,parent_path,parent_version)
                assert_version(spark,path,v)
                if v is None:
                    frame.write.format('delta').mode('errorifexists').save(path)
                else:
                    condition = ' OR '.join(f'NOT (s.`{c}` <=> t.`{c}`)' for c in frame.columns if c not in (key,'loaded_at'))
                    DeltaTable.forPath(spark,path).alias('t').merge(frame.alias('s'),f't.{key} = s.{key}').whenMatchedUpdateAll(condition=condition).whenNotMatchedInsertAll().execute()
                actual = spark.read.format('delta').load(path)
                cols = [c for c in frame.columns if c != 'loaded_at']
                require(not actual.select(*cols).exceptAll(frame.select(*cols)).limit(1).count() and not frame.select(*cols).exceptAll(actual.select(*cols)).limit(1).count(), f'Post-write DQ failed: {path}')
            assert_version(spark,parent_path,parent_version)
        report['status'] = 'PASSED'
        print(json.dumps(report,ensure_ascii=False,indent=2))
        return report
    finally:
        spark.stop()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--release-dir',default=os.getenv('JOBS_OCCUPATION_RELEASE_DIR','/opt/airflow/data/kaggle/occupation_v4'))
    parser.add_argument('--gold-root',default=os.getenv('JOBS_GOLD_ROOT','s3a://gold/jobs'))
    parser.add_argument('--dry-run',action='store_true')
    parser.add_argument('--allow-v3-upgrade',action='store_true')
    parser.add_argument('--incremental', action='store_true', default=os.getenv('JOBS_OCCUPATION_INCREMENTAL','0')=='1')
    build(**vars(parser.parse_args()))


if __name__ == '__main__':
    main()
