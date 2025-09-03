#!/bin/bash

# Script d'exemples Sqoop pour tester l'import/export entre PostgreSQL et HDFS/Hive

echo "🚀 Exemples de commandes Sqoop"
echo "=============================="

# Attendre que les services soient prêts
echo "⏳ Attendre que les services soient prêts..."
sleep 10

# Fonction pour exécuter une commande dans le conteneur Sqoop
run_sqoop() {
    echo "🔧 Exécution: $1"
    docker exec -it sqoop bash -c "$1"
    echo ""
}

echo "📋 1. Lister les bases de données PostgreSQL disponibles"
run_sqoop "sqoop list-databases --connect jdbc:postgresql://airflow-postgres:5432/airflow --username airflow --password airflow --driver org.postgresql.Driver"

echo "📋 2. Lister les tables de la base de données airflow"
run_sqoop "sqoop list-tables --connect jdbc:postgresql://airflow-postgres:5432/airflow --username airflow --password airflow --driver org.postgresql.Driver"

echo "📋 3. Importer une table PostgreSQL vers HDFS (exemple avec une table système)"
run_sqoop "sqoop import --connect jdbc:postgresql://airflow-postgres:5432/airflow --username airflow --password airflow --driver org.postgresql.Driver --table information_schema.tables --target-dir /tmp/sqoop_test --driver org.postgresql.Driver --num-mappers 1"

echo "📋 4. Importer une table PostgreSQL vers Hive"
run_sqoop "sqoop import --connect jdbc:postgresql://airflow-postgres:5432/airflow --username airflow --password airflow --driver org.postgresql.Driver --table information_schema.tables --hive-import --hive-table sqoop_test_table --driver org.postgresql.Driver --num-mappers 1"

echo "📋 5. Vérifier les fichiers importés dans HDFS"
run_sqoop "hdfs dfs -ls /tmp/sqoop_test"

echo "📋 6. Vérifier la table créée dans Hive"
run_sqoop "hive -e 'SHOW TABLES LIKE \"sqoop_test_table\"'"

echo "✅ Tests Sqoop terminés !"
echo ""
echo "🔧 Commandes utiles :"
echo "   • Accéder au conteneur: docker exec -it sqoop bash"
echo "   • Voir les logs: docker logs sqoop"
echo "   • Redémarrer: docker-compose restart sqoop" 