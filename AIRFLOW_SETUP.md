# 🚀 Guide de démarrage rapide - Airflow avec Hadoop/Spark/Hive/Presto

## ✅ Corrections apportées

- ✅ Suppression des avertissements de dépréciation
- ✅ Configuration robuste des variables d'environnement
- ✅ Scripts de démarrage améliorés avec gestion d'erreurs
- ✅ Scripts de diagnostic et de redémarrage
- ✅ Initialisation automatique des connexions

## 🎯 Démarrage en 3 étapes

### 1. Démarrer tous les services

```bash
# Démarrer la stack complète
docker-compose up -d

# Vérifier que tous les services démarrent
docker-compose ps
```

### 2. Initialiser Airflow

```bash
# Rendre les scripts exécutables
chmod +x start-airflow.sh check-services.sh restart-airflow.sh

# Initialiser Airflow automatiquement
./start-airflow.sh
```

### 3. Vérifier l'état des services

```bash
# Vérifier que tout fonctionne
./check-services.sh
```

## 🌐 Accès aux interfaces

| Service | URL | Credentials |
|---------|-----|-------------|
| **Airflow** | http://localhost:8082 | admin/admin |
| **Hadoop NameNode** | http://localhost:9870 | - |
| **Spark Master** | http://localhost:8080 | - |
| **Presto Coordinator** | http://localhost:8089 | - |
| **Hive Server** | localhost:10000 | - |

## 🔧 Scripts disponibles

### Scripts principaux

- **`start-airflow.sh`** - Initialisation complète d'Airflow
- **`check-services.sh`** - Vérification de l'état de tous les services
- **`restart-airflow.sh`** - Redémarrage propre des services Airflow

### Commandes utiles

```bash
# Voir les logs d'un service
docker-compose logs airflow-webserver

# Redémarrer un service spécifique
docker-compose restart airflow-webserver

# Accéder au shell d'Airflow
docker exec -it airflow-webserver bash

# Lister les connexions Airflow
docker exec airflow-webserver airflow connections list

# Voir les DAGs disponibles
docker exec airflow-webserver airflow dags list
```

## 🚨 Dépannage

### Problème : Airflow ne démarre pas

```bash
# 1. Vérifier les logs
docker-compose logs airflow-webserver

# 2. Redémarrer Airflow
./restart-airflow.sh

# 3. Réinitialiser complètement
docker-compose down
docker-compose up -d
./start-airflow.sh
```

### Problème : Connexions non établies

```bash
# Réinitialiser les connexions manuellement
docker exec airflow-webserver python /opt/airflow/init-airflow-connections.py
```

### Problème : DAGs non visibles

```bash
# Vérifier les permissions
docker-compose exec airflow-webserver ls -la /opt/airflow/dags

# Redémarrer le scheduler
docker-compose restart airflow-scheduler
```

## 📊 Exemple de DAG

Le fichier `dags/example_integration_dag.py` contient un exemple complet qui :

1. ✅ Vérifie l'état de tous les services
2. ✅ Crée des données d'exemple
3. ✅ Exécute des requêtes Hive
4. ✅ Effectue des opérations PostgreSQL
5. ✅ Surveille la santé des services

## 🔗 Connexions automatiques

Airflow est configuré avec ces connexions :

- `hadoop_default` - Accès HDFS
- `spark_default` - Soumission de jobs Spark
- `hive_default` - Requêtes Hive
- `presto_default` - Requêtes Presto
- `postgres_default` - Base de données Airflow
- `http_default` - Appels HTTP

## 📈 Monitoring

### Métriques disponibles

- **Performance des DAGs** : Temps d'exécution, taux de succès
- **État des services** : Disponibilité des connexions
- **Utilisation des ressources** : CPU, mémoire, stockage

### Logs importants

```bash
# Logs Airflow
docker-compose logs airflow-webserver
docker-compose logs airflow-scheduler
docker-compose logs airflow-worker

# Logs des services de données
docker-compose logs namenode
docker-compose logs spark-master
docker-compose logs hive-server
```

## 🎉 Félicitations !

Votre stack de données est maintenant opérationnelle avec :

- ✅ **Hadoop HDFS** pour le stockage distribué
- ✅ **Spark** pour le traitement de données
- ✅ **Hive** pour le data warehousing
- ✅ **Presto** pour les requêtes SQL rapides
- ✅ **Airflow** pour l'orchestration des workflows

Vous pouvez maintenant créer vos propres DAGs dans le dossier `dags/` et orchestrer vos pipelines de données ! 