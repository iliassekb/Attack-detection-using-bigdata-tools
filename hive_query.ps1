# Hive Data Access Script for Windows

Write-Host "=== Hive Data Access Script ===" -ForegroundColor Green
Write-Host ""

Write-Host "1. Checking available databases..." -ForegroundColor Yellow
docker exec hive-server hive -e "SHOW DATABASES;"

Write-Host ""
Write-Host "2. Creating cyber_data database if it doesn't exist..." -ForegroundColor Yellow
docker exec hive-server hive -e "CREATE DATABASE IF NOT EXISTS cyber_data;"

Write-Host ""
Write-Host "3. Using cyber_data database..." -ForegroundColor Yellow
docker exec hive-server hive -e "USE cyber_data;"

Write-Host ""
Write-Host "4. Checking tables in cyber_data database..." -ForegroundColor Yellow
docker exec hive-server hive -e "USE cyber_data; SHOW TABLES;"

Write-Host ""
Write-Host "5. Displaying first 10 rows of cicids2017_balanced table..." -ForegroundColor Yellow
docker exec hive-server hive -e "USE cyber_data; SELECT * FROM cicids2017_balanced LIMIT 10;"

Write-Host ""
Write-Host "6. Showing table schema..." -ForegroundColor Yellow
docker exec hive-server hive -e "USE cyber_data; DESCRIBE cicids2017_balanced;"

Write-Host ""
Write-Host "7. Counting total rows..." -ForegroundColor Yellow
docker exec hive-server hive -e "USE cyber_data; SELECT COUNT(*) as total_rows FROM cicids2017_balanced;"

Write-Host ""
Write-Host "=== Script completed ===" -ForegroundColor Green 