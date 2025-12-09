from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime
from src.extract.products import extract_products_task
from src.extract.users import extract_users_task
from src.extract.carts import extract_carts_task
from src.load.S3 import upload_to_s3
from src.load.postgres import load_to_postgres

with DAG(
    dag_id="fakestore_elt_modern",
    start_date=datetime(2025, 10, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["fakestore", "modern-data-stack"],
) as dag:

    # 1️⃣ Extraction API
    extract_products = PythonOperator(task_id="extract_products", python_callable=extract_products_task)
    extract_users = PythonOperator(task_id="extract_users", python_callable=extract_users_task)
    extract_carts = PythonOperator(task_id="extract_carts", python_callable=extract_carts_task)

    # 2️⃣ Load brut vers S3
    upload_raw = PythonOperator(task_id="upload_to_s3", python_callable=upload_to_s3)

    # 3️⃣ Load vers BigQuery (raw)
    #load_raw = PythonOperator(task_id="load_to_bigquery", python_callable=load_to_bigquery)

    # 3️⃣.1 Load vers Postgres (raw)
    load_raw_postgres = PythonOperator(task_id="load_to_postgres", python_callable=load_to_postgres)

    # 4️⃣ dbt : transformations (staging + marts)
    dbt_deps = BashOperator(
        task_id="dbt_deps",
        bash_command="cd /opt/dbt && dbt deps --profiles-dir /opt/dbt/profiles"
    )

    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command="cd /opt/dbt && dbt build --profiles-dir /opt/dbt/profiles --target prod"
    )

    # Dépendances
    [extract_products, extract_users, extract_carts] >> upload_raw >> load_raw_postgres >> dbt_deps >> dbt_build
