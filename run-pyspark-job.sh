#!/bin/bash

# Script pour exécuter un job PySpark
# Usage: ./run-pyspark-job.sh [nom_du_fichier.py]

if [ $# -eq 0 ]; then
    echo "Usage: $0 [nom_du_fichier.py]"
    echo "Exemple: $0 test.py"
    exit 1
fi

PYTHON_FILE=$1

echo "Démarrage des services Docker..."
docker-compose up -d namenode datanode resourcemanager nodemanager1 spark-master spark-worker-1

echo "Attente que les services soient prêts..."
sleep 30

echo "Exécution du job PySpark: $PYTHON_FILE"
docker-compose exec pyspark-submit spark-submit \
    --master spark://spark-master:7077 \
    --deploy-mode client \
    /opt/spark-apps/$PYTHON_FILE

echo "Job terminé!" 