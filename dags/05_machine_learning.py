"""Manual, independent run after 03_gold_analytics.register_trino succeeds."""
from datetime import timedelta

import pendulum
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="05_machine_learning",
    start_date=pendulum.datetime(2026, 9, 1, tz="Asia/Ho_Chi_Minh"),
    schedule=None,
    catchup=False,
    max_active_runs=1,
    default_args={"retries": 0, "execution_timeout": timedelta(hours=2)},
    tags=["ml", "exploratory"],
) as dag:
    run_outlook = BashOperator(
        task_id="forecast_and_publish",
        bash_command=(
            "cd /opt/airflow && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 "
            "python -m jobs.machine_learning.run --publish"
        ),
    )
