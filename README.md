# 🚀 Docker Hadoop Spark - Plateforme Big Data avec ML

Une plateforme complète de Big Data utilisant Docker, Hadoop, Spark, Hive, et Apache Airflow pour l'analyse de données de cybersécurité (CICIDS2017) avec des modèles de Machine Learning.

## 🎯 Vue d'ensemble

Ce projet fournit une stack complète de Big Data pour l'analyse de données de cybersécurité, incluant :

- **Hadoop HDFS** : Stockage distribué
- **Apache Spark** : Traitement distribué  
- **Apache Hive** : Data warehouse
- **Apache Airflow** : Orchestration de workflows
- **PySpark** : Scripts de Machine Learning
- **Jupyter Notebooks** : Environnement de développement

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   NameNode      │    │  ResourceManager│    │   Spark Master  │
│   (HDFS)        │    │   (YARN)        │    │   (Cluster)     │
│   Port: 9870    │    │   Port: 8088    │    │   Port: 8080    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   DataNode      │    │   NodeManager   │    │  Spark Workers  │
│   (HDFS)        │    │   (YARN)        │    │   (Executors)   │
│   Port: 9864    │    │   Port: 8042    │    │   Port: 8081    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                 │
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Hive Server   │    │  Apache Airflow │    │  Jupyter Lab    │
│   Port: 10000   │    │   Port: 8080    │    │   Port: 8888    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 📋 Prérequis

- **Docker** (version 20.10+)
- **Docker Compose** (version 2.0+)
- **8GB RAM minimum** (16GB recommandé)
- **20GB d'espace disque libre**

## 🚀 Installation

### 1. Démarrer les services
```bash
# Démarrer tous les services
docker-compose up -d

# Vérifier le statut des services
docker-compose ps
```

### 2. Vérifier l'installation
```bash
# Vérifier que tous les services sont opérationnels
./check-services.sh
```

## 💻 Utilisation

### Démarrage rapide
```bash
# Accéder à Jupyter Lab
open http://localhost:8888

# Accéder à l'interface Spark
open http://localhost:8080

# Accéder à l'interface HDFS
open http://localhost:9870
```

## 🔧 Scripts PySpark

Le projet inclut deux scripts PySpark principaux :

### 1. `data_cleaning_hive.py` - Nettoyage et stockage
```bash
# Exécuter le script de nettoyage
docker exec spark-master spark-submit \
  --master spark://spark-master:7077 \
  /opt/spark-apps/pyspark-job/data_cleaning_hive.py
```

**Fonctionnalités :**
- Chargement des données depuis HDFS
- Nettoyage des noms de colonnes
- Typage des données selon le schéma CICIDS2017
- Équilibrage des classes par sous-échantillonnage
- Stockage dans Hive et Parquet

### 2. `ml_attack_prediction.py` - Machine Learning
```bash
# Exécuter le script ML complet
docker exec spark-master spark-submit \
  --master spark://spark-master:7077 \
  /opt/spark-apps/pyspark-job/ml_attack_prediction.py
```

**Fonctionnalités :**
- Chargement depuis HDFS
- Préparation des features
- Entraînement de modèles ML (RandomForest, LogisticRegression, DecisionTree, NaiveBayes)
- Évaluation et sélection du meilleur modèle
- Sauvegarde du modèle entraîné

## 🌐 Services disponibles

| Service | URL | Description |
|---------|-----|-------------|
| **HDFS NameNode** | http://localhost:9870 | Interface HDFS |
| **YARN ResourceManager** | http://localhost:8088 | Gestionnaire de ressources |
| **Spark Master** | http://localhost:8080 | Interface Spark |
| **Hive Server** | localhost:10000 | Serveur Hive |
| **Apache Airflow** | http://localhost:8080 | Interface Airflow |
| **Jupyter Lab** | http://localhost:8888 | Environnement de développement |

## 📊 Exemples d'utilisation

### 1. Charger des données dans HDFS
```bash
# Copier un fichier CSV vers HDFS
docker exec namenode hdfs dfs -put /path/to/your/data.csv /user/hive/warehouse/
```

### 2. Exécuter des requêtes Hive
```bash
# Se connecter à Hive
docker exec hive-server beeline -u jdbc:hive2://localhost:10000

# Exécuter une requête
SELECT * FROM cyber_data.cicids2017_processed LIMIT 10;
```

### 3. Utiliser Jupyter Notebooks
```bash
# Accéder à Jupyter Lab
open http://localhost:8888

# Ouvrir un notebook existant
notebooks/mon_notebook_pyspark.ipynb
```

## ⚙️ Configuration

### Variables d'environnement
```bash
# Hadoop
CORE_CONF_fs_defaultFS=hdfs://namenode:9000
HDFS_CONF_dfs_replication=1

# Spark
SPARK_MASTER_URL=spark://spark-master:7077
SPARK_DRIVER_MEMORY=8g
SPARK_EXECUTOR_MEMORY=8g

# Hive
HIVE_METASTORE_URIS=thrift://hive-metastore:9083
```

## 🔧 Dépannage

### Problèmes courants

#### 1. Services ne démarrent pas
```bash
# Vérifier les logs
docker-compose logs [service-name]

# Redémarrer un service
docker-compose restart [service-name]
```

#### 2. Problèmes de mémoire
```bash
# Augmenter la mémoire Docker
# Dans Docker Desktop > Settings > Resources > Memory

# Vérifier l'utilisation des ressources
docker stats
```

#### 3. Problèmes de connectivité HDFS
```bash
# Vérifier le statut HDFS
docker exec namenode hdfs dfsadmin -report

# Vérifier les volumes
docker volume ls
```

### Commandes utiles

```bash
# Nettoyer les volumes Docker
docker-compose down -v

# Reconstruire les images
docker-compose build --no-cache

# Vérifier l'espace disque
docker system df

# Nettoyer les images inutilisées
docker system prune -a
```

## 📁 Structure du projet

```
docker-hadoop-spark-master/
├── pyspark-job/                    # Scripts PySpark
│   ├── data_cleaning_hive.py      # Nettoyage et stockage
│   └── ml_attack_prediction.py    # Machine Learning
├── notebooks/                      # Jupyter Notebooks
│   ├── mon_notebook_pyspark.ipynb
│   ├── pyspark_example.ipynb
│   └── spark_diagnostic.ipynb
├── dags/                          # Workflows Airflow
│   ├── example_integration_dag.py
│   └── sqoop_integration_dag.py
├── conf/                          # Configurations
│   ├── hive-site.xml
│   └── hive-env.sh
├── docker-compose.yml             # Configuration Docker
├── requirements.txt               # Dépendances Python
└── README.md                      # Documentation
```

## 📤 Publier ce projet sur GitHub

Ce dépôt GitHub cible est vide : [`iliassekb/Attack-detection-using-bigdata-tools`](https://github.com/iliassekb/Attack-detection-using-bigdata-tools).

### Étapes (Windows PowerShell)

1. Ouvrir PowerShell dans le dossier racine du projet:
   `C:\Users\ilias\Downloads\docker-hadoop-spark-master - Copie (3)\docker-hadoop-spark-master - Copie`

2. Initialiser Git (si ce n'est pas déjà fait) et configurer l'identité:
   ```bash
   git init
   git config user.name "Votre Nom"
   git config user.email "votre.email@example.com"
   ```

3. Définir la branche par défaut sur `main` et ajouter le dépôt distant:
   ```bash
   git branch -M main
   git remote add origin https://github.com/iliassekb/Attack-detection-using-bigdata-tools.git
   ```

   - Si le remote existe déjà: `git remote set-url origin https://github.com/iliassekb/Attack-detection-using-bigdata-tools.git`

4. Ajouter et valider les fichiers, puis pousser sur GitHub:
   ```bash
   git add .
   git commit -m "Initial commit: Docker Hadoop Spark platform for attack detection"
   git push -u origin main
   ```

### Conseils

- Si une authentification est demandée, utilisez un Personal Access Token (PAT) GitHub comme mot de passe.
- Pour ignorer des fichiers volumineux/temporaire, ajoutez un `.gitignore` adapté (Docker, Python, notebooks).
- En cas d'erreur « remote origin already exists », utilisez la commande `git remote set-url` indiquée plus haut.
- Si de très gros fichiers sont inclus, envisagez Git LFS.

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 📞 Support

Pour toute question ou problème :

- Créer une issue sur GitHub
- Consulter la documentation des services individuels
- Vérifier les logs Docker pour diagnostiquer les problèmes

---

**Développé avec ❤️ pour l'analyse de données de cybersécurité**