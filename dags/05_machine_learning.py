from datetime import timedelta
import pendulum
from airflow import DAG
from airflow.operators.bash import BashOperator

# Run-specific extract so all models consume the same raw inputs.
INPUTS = 'data/ml_inputs/{{ ts_nodash }}'
PREFIX = ('cd /opt/airflow && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 '
          'python -m jobs.machine_learning.run ')

with DAG(dag_id='05_machine_learning',
         start_date=pendulum.datetime(2026, 9, 1, tz='Asia/Ho_Chi_Minh'),
         schedule=None, catchup=False, max_active_runs=1, max_active_tasks=1,
         default_args={'retries': 0, 'execution_timeout': timedelta(hours=2)}) as dag:
    extract_inputs = BashOperator(task_id='extract_inputs',
        bash_command=PREFIX + '--extract-only ' + INPUTS)
    def model_task(model):
        return BashOperator(task_id='train_' + model,
            bash_command=PREFIX + '--inputs ' + INPUTS +
                ' --config configs/ml/config.json --model ' + model +
                ' --publish --skip-insufficient',
            skip_on_exit_code=99)
    train_gap = model_task('gap')
    train_forecast = model_task('forecast')
    train_potential = model_task('potential')
    extract_inputs >> [train_gap, train_forecast, train_potential]

    sync_dashboard = BashOperator(
        task_id='sync_superset_dashboard',
        trigger_rule='none_failed_min_one_success',
        bash_command='cd /opt/airflow && python -m jobs.machine_learning.sync_dashboard',
    )
    [train_gap, train_forecast, train_potential] >> sync_dashboard

