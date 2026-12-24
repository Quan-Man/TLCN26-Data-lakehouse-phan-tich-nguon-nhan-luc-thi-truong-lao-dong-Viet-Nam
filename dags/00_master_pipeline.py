from datetime import timedelta

import pendulum
from airflow import DAG
from airflow.operators.trigger_dagrun import TriggerDagRunOperator

LOCAL_TZ = pendulum.timezone("Asia/Ho_Chi_Minh")


def trigger_stage(dag_id: str) -> TriggerDagRunOperator:
    return TriggerDagRunOperator(
        task_id=f"trigger_{dag_id}",
        trigger_dag_id=dag_id,
        wait_for_completion=True,
        poke_interval=30,
        allowed_states=["success"],
        failed_states=["failed"],
        reset_dag_run=False,
        retries=0,
        execution_timeout=timedelta(hours=8),
    )


with DAG(
    dag_id="00_master_pipeline",
    description="Điều phối dữ liệu tuyển dụng, tuyển sinh và kinh tế qua Bronze, Silver và Gold.",
    doc_md=__doc__,
    default_args={"owner": "tlcn2026-nhom3", "depends_on_past": False},
    start_date=pendulum.datetime(2026, 9, 1, tz=LOCAL_TZ),
    schedule="0 2 * * *",
    catchup=False,
    max_active_runs=1,
    tags=["master", "lakehouse", "labor-market", "data-engineering"],
) as dag:
    bronze = trigger_stage("01_bronze_ingestion")
    silver = trigger_stage("02_silver_transformation")
    gold = trigger_stage("03_gold_analytics")

    bronze >> silver >> gold