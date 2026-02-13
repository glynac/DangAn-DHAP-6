from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG (
    dag_id="start_extraction",
    start_date=datetime(2026,1,1),
    schedule="@daily",
    catchup=False,
    tags = ["poc"]
) as dag:
    start = EmptyOperator(task_id="start")
    hello_task = BashOperator(
        task_id="hello_world",
        bash_command="echo 'hello world'",
    )
    start >> hello_task