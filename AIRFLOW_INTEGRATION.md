# Intégration Apache Airflow avec Hadoop, Spark, Hive et Presto

Ce document décrit l'intégration d'Apache Airflow avec votre stack de données existante comprenant Hadoop, Spark, Hive et Presto.

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Airflow       │    │   Hadoop        │    │   Spark         │
│   (Orchestrator)│    │   (HDFS)        │    │   (Processing)  │
│                 │    │                 │    │                 │
│ • Webserver     │    │ • NameNode      │    │ • Master        │
│ • Scheduler     │    │ • DataNode      │    │ • Worker        │
│ • Worker        │    │ • ResourceMgr   │    │                 │
│ • PostgreSQL    │    │ • NodeManager   │    └─────────────────┘
│ • Redis         │    └─────────────────┘
└─────────────────┘              │
                                 │
                    ┌─────────────────┐    ┌─────────────────┐
                    │   Hive          │    │   Presto        │
                    │   (Data Warehouse)│   │   (Query Engine)│
                    │                 │    │                 │
                    │ • HiveServer    │    │ • Coordinator   │
                    │ • Metastore     │    │                 │
                    │ • PostgreSQL    │    └─────────────────┘
                    └─────────────────┘
```

## 🚀 Démarrage rapide

### 1. Démarrer tous les services

```bash
# Démarrer tous les services
docker-compose up -d

# Vérifier que tous les services sont en cours d'exécution
docker-compose ps
```

### 2. Initialiser Airflow

```bash
# Rendre le script exécutable
chmod +x start-airflow.sh

# Exécuter le script d'initialisation
./start-airflow.sh
```

### 3. Accéder aux interfaces web

- **Airflow Web UI**: http://localhost:8082 (admin/admin)
- **Hadoop NameNode**: http://localhost:9870
- **Spark Master**: http://localhost:8080
- **Presto Coordinator**: http://localhost:8089

## 📋 Services Airflow

### Composants principaux

1. **airflow-webserver** (Port 8082)
   - Interface web pour gérer les DAGs
   - Monitoring des tâches en temps réel
   - Gestion des connexions et variables

2. **airflow-scheduler**
   - Planification automatique des DAGs
   - Déclenchement des tâches selon les dépendances
   - Gestion des retries et des timeouts

3. **airflow-worker**
   - Exécution des tâches en parallèle
   - Support pour différents types d'opérateurs
   - Intégration avec Celery pour la distribution

4. **airflow-postgres**
   - Base de données pour les métadonnées Airflow
   - Stockage des DAGs, tâches, et exécutions
   - Historique des performances

5. **airflow-redis**
   - Broker de messages pour Celery
   - Communication entre scheduler et workers
   - Cache pour les résultats intermédiaires

## 🔗 Connexions intégrées

Airflow est configuré avec les connexions suivantes vers vos services :

| Service | Connection ID | Type | Description |
|---------|---------------|------|-------------|
| Hadoop | `hadoop_default` | HDFS | Accès au système de fichiers distribué |
| Spark | `spark_default` | Spark | Soumission de jobs Spark |
| Hive | `hive_default` | HiveServer2 | Exécution de requêtes Hive |
| Presto | `presto_default` | Presto | Requêtes SQL distribuées |
| PostgreSQL | `postgres_default` | PostgreSQL | Base de données Airflow |

## 📁 Structure des DAGs

```
dags/
├── example_integration_dag.py    # DAG d'exemple avec intégration complète
└── [vos_dags_personnalisés.py]   # Vos DAGs métier
```

## 🛠️ Opérateurs disponibles

### Opérateurs Hadoop/Spark
- `SparkSubmitOperator`: Soumission de jobs Spark
- `HdfsSensor`: Surveillance de fichiers HDFS
- `HdfsOperator`: Opérations sur HDFS

### Opérateurs Hive
- `HiveOperator`: Exécution de requêtes Hive
- `HivePartitionSensor`: Surveillance de partitions

### Opérateurs Presto
- `PrestoOperator`: Exécution de requêtes Presto

### Opérateurs génériques
- `PythonOperator`: Exécution de code Python
- `BashOperator`: Exécution de commandes shell
- `HttpOperator`: Appels HTTP vers les APIs

## 📊 Exemple de DAG

Le fichier `dags/example_integration_dag.py` contient un exemple complet montrant :

1. **Vérification de l'état des services**
2. **Création de données d'exemple**
3. **Exécution de requêtes Hive**
4. **Opérations PostgreSQL**
5. **Surveillance de la santé des services**

## 🔧 Configuration avancée

### Variables d'environnement

Les principales variables d'environnement Airflow sont définies dans `airflow.env` :

```bash
# Exécuteur
AIRFLOW__CORE__EXECUTOR=CeleryExecutor

# Base de données
AIRFLOW__CORE__SQL_ALCHEMY_CONN=postgresql+psycopg2://airflow:airflow@airflow-postgres:5432/airflow

# Broker Celery
AIRFLOW__CELERY__BROKER_URL=redis://airflow-redis:6379/0

# Sécurité
AIRFLOW__CORE__FERNET_KEY=
AIRFLOW__WEBSERVER__SECRET_KEY=your-secret-key-here
```

### Volumes persistants

- `airflow_dags`: DAGs et plugins
- `airflow_logs`: Logs d'exécution
- `airflow_plugins`: Plugins personnalisés
- `airflow_postgres_data`: Base de données Airflow

## 🚨 Dépannage

### Problèmes courants

1. **Airflow ne démarre pas**
   ```bash
   # Vérifier les logs
   docker-compose logs airflow-webserver
   docker-compose logs airflow-scheduler
   ```

2. **Connexions non établies**
   ```bash
   # Réinitialiser les connexions
   docker exec airflow-webserver python /opt/airflow/init-airflow-connections.py
   ```

3. **DAGs non visibles**
   ```bash
   # Vérifier les permissions des volumes
   docker-compose exec airflow-webserver ls -la /opt/airflow/dags
   ```

### Commandes utiles

```bash
# Redémarrer un service spécifique
docker-compose restart airflow-webserver

# Voir les logs en temps réel
docker-compose logs -f airflow-scheduler

# Accéder au shell d'un conteneur
docker-compose exec airflow-webserver bash

# Vérifier l'état des connexions
docker-compose exec airflow-webserver airflow connections list
```

## 📈 Monitoring et alertes

### Métriques disponibles

- **Performance des DAGs**: Temps d'exécution, taux de succès
- **Utilisation des ressources**: CPU, mémoire, stockage
- **État des services**: Disponibilité des connexions
- **Queue des tâches**: Nombre de tâches en attente

### Intégration avec les services

- **Hadoop**: Surveillance de l'espace disque HDFS
- **Spark**: Monitoring des applications Spark
- **Hive**: Performance des requêtes
- **Presto**: Temps de réponse des requêtes

## 🔐 Sécurité

### Authentification

- Interface web protégée par mot de passe (admin/admin)
- Possibilité d'intégrer LDAP/Active Directory
- Support pour l'authentification OAuth

### Chiffrement

- Connexions PostgreSQL chiffrées
- Variables sensibles chiffrées avec Fernet
- Communication inter-services sécurisée

## 📚 Ressources supplémentaires

- [Documentation Apache Airflow](https://airflow.apache.org/docs/)
- [Providers Apache Airflow](https://airflow.apache.org/docs/apache-airflow-providers/)
- [Exemples de DAGs](https://github.com/apache/airflow/tree/main/airflow/example_dags)
- [Guide d'intégration Hadoop](https://airflow.apache.org/docs/apache-airflow-providers-apache-hdfs/)
- [Guide d'intégration Spark](https://airflow.apache.org/docs/apache-airflow-providers-apache-spark/)

## 🤝 Contribution

Pour ajouter de nouveaux DAGs ou fonctionnalités :

1. Créez vos DAGs dans le dossier `dags/`
2. Testez localement avec `docker-compose`
3. Documentez les nouvelles fonctionnalités
4. Mettez à jour ce README si nécessaire 