#!/bin/bash

# Script to check the status of all services in the stack

echo "🔍 Checking status of all services..."
echo "=================================="

# Check Docker Compose services
echo "📋 Docker Compose Services:"
docker-compose ps
echo ""

# Check if services are responding
echo "🌐 Service Health Checks:"
echo "------------------------"

# Check Airflow
if curl -f http://localhost:8082/health >/dev/null 2>&1; then
    echo "✅ Airflow Web UI: http://localhost:8082"
else
    echo "❌ Airflow Web UI: Not responding"
fi

# Check Hadoop NameNode
if curl -f http://localhost:9870 >/dev/null 2>&1; then
    echo "✅ Hadoop NameNode: http://localhost:9870"
else
    echo "❌ Hadoop NameNode: Not responding"
fi

# Check Spark Master
if curl -f http://localhost:8080 >/dev/null 2>&1; then
    echo "✅ Spark Master: http://localhost:8080"
else
    echo "❌ Spark Master: Not responding"
fi

# Check Presto Coordinator
if curl -f http://localhost:8089 >/dev/null 2>&1; then
    echo "✅ Presto Coordinator: http://localhost:8089"
else
    echo "❌ Presto Coordinator: Not responding"
fi

# Check Hive Server (port 10000)
if nc -z localhost 10000 2>/dev/null; then
    echo "✅ Hive Server: localhost:10000"
else
    echo "❌ Hive Server: Not responding"
fi

echo ""
echo "📊 Airflow Connections:"
echo "----------------------"

# Check Airflow connections if webserver is running
if curl -f http://localhost:8082/health >/dev/null 2>&1; then
    echo "Checking Airflow connections..."
    docker exec airflow-webserver airflow connections list 2>/dev/null || echo "Could not retrieve connections"
else
    echo "Airflow webserver not available"
fi

echo ""
echo "🔧 Useful Commands:"
echo "------------------"
echo "• View all logs: docker-compose logs"
echo "• View specific service logs: docker-compose logs [service-name]"
echo "• Restart a service: docker-compose restart [service-name]"
echo "• Stop all services: docker-compose down"
echo "• Start all services: docker-compose up -d"
echo "• Access Airflow shell: docker exec -it airflow-webserver bash" 