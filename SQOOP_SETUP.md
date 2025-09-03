# 🚀 Guide Sqoop - Intégration avec Hadoop, Hive et PostgreSQL

## ✅ Configuration Sqoop terminée

Sqoop est maintenant intégré à votre stack avec :
- ✅ Image Docker personnalisée basée sur Hadoop
- ✅ Connecteur JDBC PostgreSQL
- ✅ Intégration avec HDFS et Hive
- ✅ DAG Airflow pour l'orchestration

## 🎯 Démarrage rapide

### 1. Construire et démarrer Sqoop

```bash
# Construire l'image Sqoop
docker-compose build sqoop

# Démarrer le service
docker-compose up -d sqoop

# Vérifier que Sqoop fonctionne
docker exec -it sqoop sqoop version
```

### 2. Tester les connexions

```bash
# Accéder au conteneur Sqoop
docker exec -it sqoop bash

# Lister les bases de données PostgreSQL
sqoop list-databases \
  --connect jdbc:postgresql://airflow-postgres:5432/airflow \
  --username airflow \
  --password airflow \
  --driver org.postgresql.Driver
```

### 3. Exemples d'utilisation

#### Import PostgreSQL → HDFS
```bash
sqoop import \
  --connect jdbc:postgresql://airflow-postgres:5432/airflow \
  --username airflow \
  --password airflow \
  --driver org.postgresql.Driver \
  --table information_schema.tables \
  --target-dir /tmp/sqoop_test \
  --num-mappers 1
```

#### Import PostgreSQL → Hive
```bash
sqoop import \
  --connect jdbc:postgresql://airflow-postgres:5432/airflow \
  --username airflow \
  --password airflow \
  --driver org.postgresql.Driver \
  --table information_schema.tables \
  --hive-import \
  --hive-table sqoop_test_table \
  --num-mappers 1
```

## 🔧 Scripts disponibles

### Script de test automatique
```bash
# Rendre le script exécutable
chmod +x sqoop-examples.sh

# Exécuter les tests
./sqoop-examples.sh
```

### DAG Airflow
Le fichier `dags/sqoop_integration_dag.py` contient un DAG complet qui :
1. ✅ Vérifie la disponibilité de Sqoop
2. ✅ Teste la connexion PostgreSQL
3. ✅ Importe des données vers HDFS
4. ✅ Importe des données vers Hive
5. ✅ Vérifie les données importées
6. ✅ Nettoie les fichiers temporaires

## 🌐 Accès aux services

| Service | URL | Description |
|---------|-----|-------------|
| **Sqoop Container** | `docker exec -it sqoop bash` | Accès au shell Sqoop |
| **Hadoop NameNode** | http://localhost:9870 | Interface HDFS |
| **Hive Server** | localhost:10000 | Serveur Hive |
| **Airflow** | http://localhost:8082 | Orchestration des workflows |

## 📊 Commandes Sqoop utiles

### Connexions
```bash
# Lister les bases de données
sqoop list-databases --connect jdbc:postgresql://host:port/db --username user --password pass

# Lister les tables
sqoop list-tables --connect jdbc:postgresql://host:port/db --username user --password pass
```

### Imports
```bash
# Import vers HDFS
sqoop import --connect jdbc:postgresql://host:port/db --table table_name --target-dir /path/hdfs

# Import vers Hive
sqoop import --connect jdbc:postgresql://host:port/db --table table_name --hive-import --hive-table hive_table

# Import avec requête personnalisée
sqoop import --connect jdbc:postgresql://host:port/db --query 'SELECT * FROM table WHERE condition' --target-dir /path/hdfs
```

### Exports
```bash
# Export depuis HDFS vers PostgreSQL
sqoop export --connect jdbc:postgresql://host:port/db --table table_name --export-dir /path/hdfs
```

## 🚨 Dépannage

### Problème : Connexion PostgreSQL échoue
```bash
# Vérifier que PostgreSQL est accessible
docker exec sqoop ping airflow-postgres

# Tester la connexion JDBC
docker exec sqoop sqoop list-databases --connect jdbc:postgresql://airflow-postgres:5432/airflow --username airflow --password airflow
```

### Problème : HDFS non accessible
```bash
# Vérifier la configuration Hadoop
docker exec sqoop hdfs dfs -ls /

# Vérifier les variables d'environnement
docker exec sqoop env | grep HADOOP
```

### Problème : Hive non accessible
```bash
# Vérifier que Hive est démarré
docker-compose ps hive-server

# Tester la connexion Hive
docker exec sqoop hive -e "SHOW TABLES"
```

## 📈 Monitoring

### Logs Sqoop
```bash
# Voir les logs du conteneur
docker logs sqoop

# Logs en temps réel
docker logs -f sqoop
```

### Métriques d'import/export
- **Temps d'exécution** : Surveiller la durée des imports/exports
- **Volume de données** : Nombre de lignes traitées
- **Performance** : Utilisation des mappers et de la mémoire

## 🔐 Sécurité

### Variables d'environnement sensibles
- Les mots de passe sont stockés dans les variables d'environnement
- Pour la production, utilisez des secrets Docker ou des variables d'environnement sécurisées

### Permissions HDFS
- Sqoop utilise les permissions HDFS pour l'accès aux fichiers
- Vérifiez les permissions sur les répertoires de destination

## 🎉 Félicitations !

Votre stack de données est maintenant complète avec :

- ✅ **Hadoop HDFS** pour le stockage distribué
- ✅ **Spark** pour le traitement de données
- ✅ **Hive** pour le data warehousing
- ✅ **Presto** pour les requêtes SQL rapides
- ✅ **Airflow** pour l'orchestration des workflows
- ✅ **Sqoop** pour les transferts de données relationnelles

Vous pouvez maintenant :
1. **Importer** des données depuis PostgreSQL vers HDFS/Hive
2. **Exporter** des données depuis HDFS vers PostgreSQL
3. **Orchestrer** ces transferts avec Airflow
4. **Analyser** les données avec Spark, Hive et Presto

La stack est prête pour vos pipelines de données ETL ! 🚀 