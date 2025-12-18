import os
from airflow import DAG
from airflow.operators.python import PythonOperator, BranchPythonOperator
from airflow.operators.bash import BashOperator
from airflow.providers.postgres.operators.postgres import PostgresOperator
from airflow.sensors.filesystem import FileSensor
from airflow.utils.task_group import TaskGroup
from airflow.models import Variable
from datetime import datetime, timedelta
import pandas as pd

# Set up base directory - replace with your preferred directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'email': ['your_email@example.com'],
    'email_on_failure': True,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

def extract_order_data():
    orders = pd.read_csv(os.path.join(BASE_DIR, 'raw_orders.csv'))
    orders.to_csv(os.path.join(BASE_DIR, 'extracted_orders.csv'), index=False)

def transform_order_data():
    orders = pd.read_csv(os.path.join(BASE_DIR, 'extracted_orders.csv'))
    orders['total_value'] = orders['quantity'] * orders['unit_price']
    orders.to_csv(os.path.join(BASE_DIR, 'transformed_orders.csv'), index=False)

def check_data_quality():
    orders = pd.read_csv(os.path.join(BASE_DIR, 'transformed_orders.csv'))
    if orders['total_value'].isnull().sum() > 0:
        raise ValueError("Data quality check failed: NULL values in total_value")

def decide_data_source():
    use_backup = Variable.get("use_backup_source", default_var=False)
    if use_backup:
        return 'extract_from_backup'
    return 'extract_from_main'

with DAG(
    'daily_order_processing',
    default_args=default_args,
    description='Daily order processing pipeline',
    schedule_interval='0 1 * * *',
    start_date=datetime(2023, 1, 1),
    catchup=False
) as dag:

    start = BashOperator(
        task_id='start_pipeline',
        bash_command='echo "Starting the pipeline"'
    )

    check_for_data = FileSensor(
        task_id='check_for_data',
        filepath=os.path.join(BASE_DIR, 'raw_orders.csv'),
        poke_interval=10,
        timeout=60,
    )

    choose_source = BranchPythonOperator(
        task_id='choose_data_source',
        python_callable=decide_data_source,
    )

    extract_main = PythonOperator(
        task_id='extract_from_main',
        python_callable=extract_order_data,
    )

    extract_backup = BashOperator(
        task_id='extract_from_backup',
        bash_command=f'cp {os.path.join(BASE_DIR, "backup_orders.csv")} {os.path.join(BASE_DIR, "extracted_orders.csv")}',
    )

    transform = PythonOperator(
        task_id='transform_data',
        python_callable=transform_order_data,
    )

    quality_check = PythonOperator(
        task_id='check_data_quality',
        python_callable=check_data_quality,
    )

    with TaskGroup('load_data') as load_group:
        create_table = PostgresOperator(
            task_id='create_table',
            postgres_conn_id='postgres_default',
            sql="""
                CREATE TABLE IF NOT EXISTS orders (
                    order_id INTEGER PRIMARY KEY,
                    customer_id INTEGER,
                    order_date DATE,
                    product_id INTEGER,
                    quantity INTEGER,
                    unit_price NUMERIC(10,2),
                    total_value NUMERIC(10,2)
                )
            """
        )

        insert_data = PostgresOperator(
            task_id='insert_data',
            postgres_conn_id='postgres_default',
            sql=f"""
                COPY orders FROM '{os.path.join(BASE_DIR, "transformed_orders.csv")}' 
                DELIMITER ',' CSV HEADER;
            """
        )

        create_table >> insert_data

    end = BashOperator(
        task_id='end_pipeline',
        bash_command='echo "Pipeline completed successfully"'
    )

    start >> check_for_data >> choose_source >> [extract_main, extract_backup] >> transform >> quality_check >> load_group >> end