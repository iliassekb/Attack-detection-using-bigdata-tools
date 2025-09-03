#!/bin/bash

echo "=== Hive Data Access Script ==="
echo ""

echo "1. Checking available databases..."
docker exec hive-server hive -e "SHOW DATABASES;"

echo ""
echo "2. Creating cyber_data database if it doesn't exist..."
docker exec hive-server hive -e "CREATE DATABASE IF NOT EXISTS cyber_data;"

echo ""
echo "3. Using cyber_data database..."
docker exec hive-server hive -e "USE cyber_data;"

echo ""
echo "4. Checking tables in cyber_data database..."
docker exec hive-server hive -e "USE cyber_data; SHOW TABLES;"

echo ""
echo "5. Displaying first 10 rows of cicids2017_balanced table..."
docker exec hive-server hive -e "USE cyber_data; SELECT * FROM cicids2017_balanced LIMIT 10;"

echo ""
echo "6. Showing table schema..."
docker exec hive-server hive -e "USE cyber_data; DESCRIBE cicids2017_balanced;"

echo ""
echo "7. Counting total rows..."
docker exec hive-server hive -e "USE cyber_data; SELECT COUNT(*) as total_rows FROM cicids2017_balanced;"

echo ""
echo "=== Script completed ===" 