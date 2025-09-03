"""
DAG Airflow pour l'intégration Sqoop avec PostgreSQL, HDFS et Hive.
Ce DAG démontre comment utiliser Sqoop pour importer des données depuis PostgreSQL.
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from airflow.providers.apache.hive.operators.hive import HiveOperator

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
    'sqoop_integration_dag',
    default_args=default_args,
    description='DAG pour tester l\'intégration Sqoop avec PostgreSQL, HDFS et Hive',
    schedule_interval=timedelta(days=1),
    catchup=False,
    tags=['sqoop', 'postgresql', 'hdfs', 'hive'],
)

def check_sqoop_availability():
    """Vérifier que Sqoop est disponible."""
    import subprocess
    try:
        result = subprocess.run(
            ['docker', 'exec', 'sqoop', 'sqoop', 'version'],
            capture_output=True,
            text=True,
            timeout=30
        )
        if result.returncode == 0:
            print("✅ Sqoop est disponible")
            return True
        else:
            print(f"❌ Sqoop n'est pas disponible: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Erreur lors de la vérification de Sqoop: {e}")
        return False

def check_postgresql_connection():
    """Vérifier la connexion PostgreSQL."""
    import subprocess
    try:
        result = subprocess.run([
            'docker', 'exec', 'sqoop', 'sqoop', 'list-databases',
            '--connect', 'jdbc:postgresql://airflow-postgres:5432/airflow',
            '--username', 'airflow',
            '--password', 'airflow',
            '--driver', 'org.postgresql.Driver'
        ], capture_output=True, text=True, timeout=60)
        
        if result.returncode == 0:
            print("✅ Connexion PostgreSQL réussie")
            print(f"Bases de données disponibles: {result.stdout}")
            return True
        else:
            print(f"❌ Échec de la connexion PostgreSQL: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Erreur lors de la vérification PostgreSQL: {e}")
        return False

# Tâches
check_sqoop_task = PythonOperator(
    task_id='check_sqoop_availability',
    python_callable=check_sqoop_availability,
    dag=dag,
)

check_postgresql_task = PythonOperator(
    task_id='check_postgresql_connection',
    python_callable=check_postgresql_connection,
    dag=dag,
)

# Import Sqoop vers HDFS
sqoop_import_hdfs = BashOperator(
    task_id='sqoop_import_to_hdfs',
    bash_command="""
    docker exec sqoop sqoop import \
        --connect jdbc:postgresql://airflow-postgres:5432/airflow \
        --username airflow \
        --password airflow \
        --driver org.postgresql.Driver \
        --table information_schema.tables \
        --target-dir /tmp/sqoop_airflow_import \
        --num-mappers 1 \
        --fields-terminated-by ',' \
        --lines-terminated-by '\\n'
    """,
    dag=dag,
)

# Import Sqoop vers Hive
sqoop_import_hive = BashOperator(
    task_id='sqoop_import_to_hive',
    bash_command="""
    docker exec sqoop sqoop import \
        --connect jdbc:postgresql://airflow-postgres:5432/airflow \
        --username airflow \
        --password airflow \
        --driver org.postgresql.Driver \
        --table information_schema.tables \
        --hive-import \
        --hive-table sqoop_airflow_tables \
        --num-mappers 1 \
        --fields-terminated-by ',' \
        --lines-terminated-by '\\n'
    """,
    dag=dag,
)

# Vérifier les données importées dans HDFS
check_hdfs_import = BashOperator(
    task_id='check_hdfs_import',
    bash_command="""
    docker exec sqoop hdfs dfs -ls /tmp/sqoop_airflow_import
    """,
    dag=dag,
)

# Vérifier les données importées dans Hive
check_hive_import = HiveOperator(
    task_id='check_hive_import',
    hql="""
    SELECT COUNT(*) as row_count FROM sqoop_airflow_tables;
    """,
    hive_cli_conn_id='hive_default',
    dag=dag,
)

# Nettoyer les données temporaires
cleanup_task = BashOperator(
    task_id='cleanup_temp_data',
    bash_command="""
    docker exec sqoop hdfs dfs -rm -r /tmp/sqoop_airflow_import || true
    """,
    dag=dag,
)

# Dépendances des tâches
check_sqoop_task >> check_postgresql_task
check_postgresql_task >> [sqoop_import_hdfs, sqoop_import_hive]
sqoop_import_hdfs >> check_hdfs_import
sqoop_import_hive >> check_hive_import
[check_hdfs_import, check_hive_import] >> cleanup_task 