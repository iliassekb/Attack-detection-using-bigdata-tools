# Script PowerShell pour exécuter un job PySpark
# Usage: .\run-pyspark-job.ps1 [nom_du_fichier.py]

param(
    [Parameter(Mandatory=$true)]
    [string]$PythonFile
)


Write-Host "Exécution du job PySpark: $PythonFile" -ForegroundColor Green
docker-compose exec pyspark-submit /spark/bin/spark-submit `
    --master spark://spark-master:7077 `
    --deploy-mode client `
    /opt/spark-apps/$PythonFile

Write-Host "Job terminé!" -ForegroundColor Green 