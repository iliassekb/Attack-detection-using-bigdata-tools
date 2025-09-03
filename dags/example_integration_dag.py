"""
Example DAG demonstrating integration with Hadoop, Spark, Hive, and Presto.
This DAG shows how to orchestrate data processing workflows across the entire stack.
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from airflow.providers.apache.hive.operators.hive import HiveOperator
from airflow.providers.postgres.operators.postgres import PostgresOperator
from airflow.providers.http.operators.http import SimpleHttpOperator
from airflow.hooks.base import BaseHook
import requests
import json

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'example_integration_dag',
    default_args=default_args,
    description='Example DAG integrating Hadoop, Spark, Hive, and Presto',
    schedule_interval=timedelta(days=1),
    catchup=False,
    tags=['example', 'integration', 'hadoop', 'spark', 'hive', 'presto'],
)

def check_hadoop_status():
    """Check if Hadoop HDFS is accessible."""
    try:
        # This would typically use the HDFS hook
        print("Checking Hadoop HDFS status...")
        # In a real scenario, you would use HdfsHook
        return "Hadoop HDFS is accessible"
    except Exception as e:
        print(f"Error checking Hadoop status: {e}")
        raise

def check_spark_status():
    """Check if Spark master is accessible."""
    try:
        response = requests.get("http://spark-master:8080", timeout=10)
        if response.status_code == 200:
            print("Spark master is accessible")
            return "Spark master is accessible"
        else:
            raise Exception(f"Spark master returned status code: {response.status_code}")
    except Exception as e:
        print(f"Error checking Spark status: {e}")
        raise

def check_hive_status():
    """Check if Hive server is accessible."""
    try:
        # This would typically use the Hive hook
        print("Checking Hive server status...")
        # In a real scenario, you would use HiveServer2Hook
        return "Hive server is accessible"
    except Exception as e:
        print(f"Error checking Hive status: {e}")
        raise

def check_presto_status():
    """Check if Presto coordinator is accessible."""
    try:
        response = requests.get("http://presto-coordinator:8089/v1/info", timeout=10)
        if response.status_code == 200:
            info = response.json()
            print(f"Presto coordinator is accessible: {info}")
            return f"Presto coordinator is accessible: {info.get('nodeVersion', 'Unknown')}"
        else:
            raise Exception(f"Presto coordinator returned status code: {response.status_code}")
    except Exception as e:
        print(f"Error checking Presto status: {e}")
        raise

def create_sample_data():
    """Create sample data for demonstration."""
    sample_data = [
        {"id": 1, "name": "Product A", "price": 100.0, "category": "Electronics"},
        {"id": 2, "name": "Product B", "price": 200.0, "category": "Electronics"},
        {"id": 3, "name": "Product C", "price": 150.0, "category": "Books"},
        {"id": 4, "name": "Product D", "price": 300.0, "category": "Electronics"},
        {"id": 5, "name": "Product E", "price": 75.0, "category": "Books"},
    ]
    
    # In a real scenario, you would write this to HDFS
    print("Sample data created:")
    for item in sample_data:
        print(f"  {item}")
    
    return "Sample data created successfully"

# Tasks
check_hadoop_task = PythonOperator(
    task_id='check_hadoop_status',
    python_callable=check_hadoop_status,
    dag=dag,
)

check_spark_task = PythonOperator(
    task_id='check_spark_status',
    python_callable=check_spark_status,
    dag=dag,
)

check_hive_task = PythonOperator(
    task_id='check_hive_status',
    python_callable=check_hive_status,
    dag=dag,
)

check_presto_task = PythonOperator(
    task_id='check_presto_status',
    python_callable=check_presto_status,
    dag=dag,
)

create_data_task = PythonOperator(
    task_id='create_sample_data',
    python_callable=create_sample_data,
    dag=dag,
)

# Example Spark job (commented out as it requires actual Spark application)
# spark_job = SparkSubmitOperator(
#     task_id='spark_word_count',
#     application='path/to/wordcount.py',
#     conn_id='spark_default',
#     conf={
#         'spark.driver.memory': '1g',
#         'spark.executor.memory': '1g',
#     },
#     dag=dag,
# )

# Example Hive query
hive_query = HiveOperator(
    task_id='hive_sample_query',
    hql="""
    CREATE TABLE IF NOT EXISTS sample_products (
        id INT,
        name STRING,
        price DOUBLE,
        category STRING
    )
    ROW FORMAT DELIMITED
    FIELDS TERMINATED BY ','
    STORED AS TEXTFILE;
    """,
    hive_cli_conn_id='hive_default',
    dag=dag,
)

# Example PostgreSQL query
postgres_query = PostgresOperator(
    task_id='postgres_sample_query',
    postgres_conn_id='postgres_default',
    sql="""
    CREATE TABLE IF NOT EXISTS airflow_metadata (
        id SERIAL PRIMARY KEY,
        dag_id VARCHAR(250),
        task_id VARCHAR(250),
        execution_date TIMESTAMP,
        status VARCHAR(50),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    dag=dag,
)

# Example HTTP request to check service health
check_services_health = SimpleHttpOperator(
    task_id='check_services_health',
    http_conn_id='http_default',
    endpoint='http://spark-master:8080',
    method='GET',
    headers={},
    dag=dag,
)

# Task dependencies
[check_hadoop_task, check_spark_task, check_hive_task, check_presto_task] >> create_data_task
create_data_task >> [hive_query, postgres_query]
# create_data_task >> spark_job  # Uncomment when you have actual Spark application 