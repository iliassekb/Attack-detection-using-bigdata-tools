# -*- coding: utf-8 -*-
"""
Script pour réinitialiser proprement la session Spark
Utilisez ce script dans une cellule notebook si vous rencontrez des erreurs de session
"""

from pyspark.sql import SparkSession
import gc

def reset_spark_session():
    """
    Réinitialise proprement la session Spark
    """
    try:
        # Récupérer la session existante
        spark = SparkSession.builder.getOrCreate()
        
        # Fermer proprement la session
        spark.stop()
        print("Session Spark fermée proprement")
        
        # Nettoyer la mémoire
        gc.collect()
        
        # Créer une nouvelle session
        spark = SparkSession.builder \
            .appName("JupyterPySpark") \
            .master("spark://spark-master:7077") \
            .config("spark.sql.adaptive.enabled", "true") \
            .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
            .config("spark.sql.adaptive.skewJoin.enabled", "true") \
            .config("spark.sql.adaptive.localShuffleReader.enabled", "true") \
            .getOrCreate()
        
        print("Nouvelle session Spark créée avec succès!")
        print("Version Spark:", spark.version)
        
        return spark
        
    except Exception as e:
        print(f"Erreur lors de la réinitialisation: {str(e)}")
        raise

# Exemple d'utilisation dans un notebook:
# spark = reset_spark_session() 