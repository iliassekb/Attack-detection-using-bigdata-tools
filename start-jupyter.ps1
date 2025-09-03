# Script PowerShell pour démarrer Jupyter Notebook avec PySpark
# Usage: .\start-jupyter.ps1

Write-Host "Démarrage des services Docker..." -ForegroundColor Green
docker-compose up -d namenode datanode resourcemanager nodemanager1 spark-master spark-worker-1 jupyter-notebook

Write-Host "Attente que les services soient prêts..." -ForegroundColor Yellow
Start-Sleep -Seconds 30

Write-Host "Jupyter Notebook est en cours de démarrage..." -ForegroundColor Green
Write-Host "Accédez à: http://localhost:8888" -ForegroundColor Cyan
Write-Host "Le notebook sera disponible dans quelques secondes..." -ForegroundColor Yellow

Write-Host "Pour arrêter, appuyez sur Ctrl+C" -ForegroundColor Red
Write-Host "Ou utilisez: docker-compose stop jupyter-notebook" -ForegroundColor Gray 