#!/usr/bin/env python3
"""
Script to initialize Airflow connections to Hadoop, Spark, Hive, and Presto services.
This script should be run after Airflow is fully initialized.
"""

import os
import sys
import time
from airflow import settings
from airflow.models import Connection
from airflow.utils.db import provide_session

# Connection configurations
CONNECTIONS = [
    {
        'conn_id': 'hadoop_default',
        'conn_type': 'hdfs',
        'host': 'namenode',
        'port': 9000,
        'description': 'Hadoop HDFS connection'
    },
    {
        'conn_id': 'spark_default',
        'conn_type': 'spark',
        'host': 'spark-master',
        'port': 7077,
        'description': 'Spark master connection'
    },
    {
        'conn_id': 'hive_default',
        'conn_type': 'hive_server2',
        'host': 'hive-server',
        'port': 10000,
        'login': 'hive',
        'password': 'hive',
        'description': 'Hive server connection'
    },
    {
        'conn_id': 'presto_default',
        'conn_type': 'presto',
        'host': 'presto-coordinator',
        'port': 8089,
        'description': 'Presto coordinator connection'
    },
    {
        'conn_id': 'postgres_default',
        'conn_type': 'postgres',
        'host': 'airflow-postgres',
        'port': 5432,
        'login': 'airflow',
        'password': 'airflow',
        'schema': 'airflow',
        'description': 'Airflow PostgreSQL database'
    },
    {
        'conn_id': 'hive_metastore',
        'conn_type': 'postgres',
        'host': 'hive-metastore-postgresql',
        'port': 5432,
        'login': 'hive',
        'password': 'hive',
        'schema': 'metastore',
        'description': 'Hive metastore PostgreSQL database'
    },
    {
        'conn_id': 'http_default',
        'conn_type': 'http',
        'host': 'http://localhost',
        'description': 'Default HTTP connection'
    }
]

@provide_session
def create_connections(session=None):
    """Create Airflow connections if they don't exist."""
    created_count = 0
    skipped_count = 0
    error_count = 0
    
    for conn_config in CONNECTIONS:
        conn_id = conn_config['conn_id']
        
        try:
            # Check if connection already exists
            existing_conn = session.query(Connection).filter(Connection.conn_id == conn_id).first()
            
            if existing_conn:
                print(f"⏭️  Connection {conn_id} already exists, skipping...")
                skipped_count += 1
                continue
            
            # Create new connection
            conn = Connection(**conn_config)
            session.add(conn)
            session.commit()
            print(f"✅ Created connection: {conn_id}")
            created_count += 1
            
        except Exception as e:
            print(f"❌ Error creating connection {conn_id}: {str(e)}")
            error_count += 1
            session.rollback()
            continue
    
    print(f"\n📊 Summary:")
    print(f"   Created: {created_count}")
    print(f"   Skipped: {skipped_count}")
    print(f"   Errors: {error_count}")
    
    if error_count == 0:
        print("🎉 All connections have been created successfully!")
        return True
    else:
        print(f"⚠️  {error_count} connection(s) failed to create. Check the errors above.")
        return False

def wait_for_airflow():
    """Wait for Airflow to be ready."""
    max_attempts = 30
    attempt = 1
    
    print("⏳ Waiting for Airflow to be ready...")
    while attempt <= max_attempts:
        try:
            # Try to import airflow settings
            from airflow import settings
            print("✅ Airflow is ready!")
            return True
        except Exception as e:
            print(f"Attempt {attempt}/{max_attempts}: Airflow not ready yet...")
            time.sleep(2)
            attempt += 1
    
    print("❌ Airflow failed to start after maximum attempts")
    return False

if __name__ == "__main__":
    try:
        # Wait for Airflow to be ready
        if not wait_for_airflow():
            sys.exit(1)
        
        # Create connections
        success = create_connections()
        
        if success:
            print("\n🔗 You can now use these connections in your DAGs:")
            for conn in CONNECTIONS:
                print(f"   • {conn['conn_id']} ({conn['conn_type']})")
        
        sys.exit(0 if success else 1)
        
    except Exception as e:
        print(f"❌ Fatal error: {str(e)}")
        sys.exit(1) 