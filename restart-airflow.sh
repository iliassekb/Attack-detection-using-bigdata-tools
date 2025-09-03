#!/bin/bash

# Script to restart Airflow services cleanly

echo "🔄 Restarting Airflow services..."

# Stop Airflow services
echo "⏹️  Stopping Airflow services..."
docker-compose stop airflow-webserver airflow-scheduler airflow-worker airflow-init

# Wait a moment
sleep 3

# Start Airflow services
echo "▶️  Starting Airflow services..."
docker-compose up -d airflow-webserver airflow-scheduler airflow-worker

# Wait for services to be ready
echo "⏳ Waiting for services to be ready..."
sleep 10

# Check if services are running
echo "🔍 Checking service status..."
docker-compose ps airflow-webserver airflow-scheduler airflow-worker

echo ""
echo "✅ Airflow services restarted!"
echo "🌐 Access Airflow at: http://localhost:8082 (admin/admin)"
echo ""
echo "📝 If you encounter issues:"
echo "   • Check logs: docker-compose logs airflow-webserver"
echo "   • Full restart: ./start-airflow.sh" 