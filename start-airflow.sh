#!/bin/bash

# Script to start Airflow and initialize connections
# This script should be run after the Docker Compose services are up

set -e  # Exit on any error

echo "🚀 Starting Airflow initialization..."

# Function to wait for service
wait_for_service() {
    local service_name=$1
    local check_command=$2
    local max_attempts=30
    local attempt=1
    
    echo "⏳ Waiting for $service_name to be ready..."
    while [ $attempt -le $max_attempts ]; do
        if eval "$check_command" >/dev/null 2>&1; then
            echo "✅ $service_name is ready!"
            return 0
        fi
        echo "Attempt $attempt/$max_attempts: $service_name is unavailable - sleeping"
        sleep 2
        attempt=$((attempt + 1))
    done
    
    echo "❌ $service_name failed to start after $max_attempts attempts"
    return 1
}

# Wait for PostgreSQL to be ready
wait_for_service "PostgreSQL" "docker exec airflow-postgres pg_isready -U airflow"

# Wait for Redis to be ready
wait_for_service "Redis" "docker exec airflow-redis redis-cli ping"

# Initialize Airflow database and create admin user
echo "🔧 Initializing Airflow database..."
if ! docker exec airflow-init airflow db upgrade; then
    echo "❌ Failed to upgrade Airflow database"
    exit 1
fi

if ! docker exec airflow-init airflow users create \
    --username admin \
    --firstname Admin \
    --lastname User \
    --role Admin \
    --email admin@example.com \
    --password admin; then
    echo "❌ Failed to create admin user"
    exit 1
fi

echo "✅ Airflow database initialized!"

# Wait for Airflow webserver to be ready
wait_for_service "Airflow webserver" "curl -f http://localhost:8082/health"

# Initialize Airflow connections
echo "🔗 Initializing Airflow connections..."
if ! docker exec airflow-webserver python /opt/airflow/init-airflow-connections.py; then
    echo "⚠️  Warning: Failed to initialize connections. You can do this manually later."
fi

echo "🎉 Airflow setup complete!"
echo ""
echo "📊 Access your services:"
echo "   Airflow Web UI: http://localhost:8082 (admin/admin)"
echo "   Hadoop NameNode: http://localhost:9870"
echo "   Spark Master: http://localhost:8080"
echo "   Hive Server: localhost:10000"
echo "   Presto Coordinator: http://localhost:8089"
echo ""
echo "🔧 To stop all services: docker-compose down"
echo "🔧 To view logs: docker-compose logs -f [service-name]"
echo ""
echo "📝 Troubleshooting:"
echo "   - If Airflow doesn't start, check: docker-compose logs airflow-webserver"
echo "   - If connections fail, run: docker exec airflow-webserver airflow connections list"
echo "   - To restart Airflow: docker-compose restart airflow-webserver airflow-scheduler airflow-worker" 