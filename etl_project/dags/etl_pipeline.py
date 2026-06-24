from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

import subprocess


def run_etl():

    subprocess.run(
        ["python", "run_etl.py"]
    )


with DAG(

    dag_id="futuremind_etl",

    start_date=datetime(
        2025,
        1,
        1
    ),

    schedule="@daily",

    catchup=False

) as dag:

    etl_task = PythonOperator(

        task_id="run_etl_pipeline",

        python_callable=run_etl

    )