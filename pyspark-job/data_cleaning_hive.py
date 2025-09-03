# -*- coding: utf-8 -*-
"""
Data Processing, Balancing & Hive Storage - CICIDS2017 (Optimisé)
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lower, trim, when, sum as spark_sum
from pyspark.sql.types import IntegerType, LongType, DoubleType, StringType
import re

# ----------------------
# 1. Fonction utilitaire
# ----------------------
def clean_column_name(column_name):
    """Nettoie les noms de colonnes pour être compatibles Hive"""
    cleaned = re.sub(r'[^a-zA-Z0-9_]', '_', column_name)
    cleaned = re.sub(r'_+', '_', cleaned)
    return cleaned.strip('_')

# ----------------------
# 2. Schéma attendu
# ----------------------
schema = [
    ('Destination_Port', 'int'), ('Flow_Duration', 'bigint'), 
    ('Total_Fwd_Packets', 'int'), ('Total_Length_of_Fwd_Packets', 'int'),
    ('Fwd_Packet_Length_Max', 'int'), ('Fwd_Packet_Length_Min', 'int'),
    ('Fwd_Packet_Length_Mean', 'double'), ('Fwd_Packet_Length_Std', 'double'),
    ('Bwd_Packet_Length_Max', 'int'), ('Bwd_Packet_Length_Min', 'int'),
    ('Bwd_Packet_Length_Mean', 'double'), ('Bwd_Packet_Length_Std', 'double'),
    ('Flow_Bytes_s', 'double'), ('Flow_Packets_s', 'double'), 
    ('Flow_IAT_Mean', 'double'), ('Flow_IAT_Std', 'double'), 
    ('Flow_IAT_Max', 'bigint'), ('Flow_IAT_Min', 'bigint'),
    ('Fwd_IAT_Total', 'bigint'), ('Fwd_IAT_Mean', 'double'), ('Fwd_IAT_Std', 'double'),
    ('Fwd_IAT_Max', 'bigint'), ('Fwd_IAT_Min', 'bigint'),
    ('Bwd_IAT_Total', 'bigint'), ('Bwd_IAT_Mean', 'double'), ('Bwd_IAT_Std', 'double'),
    ('Bwd_IAT_Max', 'bigint'), ('Bwd_IAT_Min', 'bigint'),
    ('Fwd_Header_Length', 'int'), ('Bwd_Header_Length', 'int'),
    ('Fwd_Packets_s', 'double'), ('Bwd_Packets_s', 'double'),
    ('Min_Packet_Length', 'int'), ('Max_Packet_Length', 'int'),
    ('Packet_Length_Mean', 'double'), ('Packet_Length_Std', 'double'),
    ('Packet_Length_Variance', 'double'),
    ('FIN_Flag_Count', 'int'), ('PSH_Flag_Count', 'int'), ('ACK_Flag_Count', 'int'),
    ('Average_Packet_Size', 'double'), ('Subflow_Fwd_Bytes', 'bigint'),
    ('Init_Win_bytes_forward', 'int'), ('Init_Win_bytes_backward', 'int'),
    ('act_data_pkt_fwd', 'int'), ('min_seg_size_forward', 'int'),
    ('Active_Mean', 'double'), ('Active_Max', 'int'), ('Active_Min', 'int'),
    ('Idle_Mean', 'double'), ('Idle_Max', 'int'), ('Idle_Min', 'int'),
    ('Attack_Type', 'string')
]

# ----------------------
# 3. Fonction principale
# ----------------------
def main():
    # Création de la session Spark avec Hive support
    spark = SparkSession.builder \
        .appName("CICIDS2017 Processing") \
        .master("spark://spark-master:7077") \
        .config("spark.sql.warehouse.dir", "hdfs://namenode:9000/user/hive/warehouse") \
        .config("hive.metastore.uris", "thrift://hive-metastore:9083") \
        .config("spark.driver.memory", "8g") \
        .config("spark.executor.memory", "8g") \
        .config("spark.sql.shuffle.partitions", "200") \
        .enableHiveSupport() \
        .getOrCreate()

    print("=== Chargement du fichier CSV ===")
    df = spark.read.csv(
        "hdfs://namenode:9000/user/hive/warehouse/cicids2017_cleaned.csv",
        header=True, sep=";", inferSchema=True
    )

    print("Aperçu initial du dataset :")
    df.show(5, truncate=False)

    # Nettoyage des noms de colonnes
    for col_name in df.columns:
        new_name = clean_column_name(col_name)
        if new_name != col_name:
            df = df.withColumnRenamed(col_name, new_name)

    # Nettoyage dynamique des colonnes selon le schéma
    for col_name, col_type in schema:
        clean_col = col_name + "_clean"
        if col_type == 'int':
            df = df.withColumn(clean_col, when(col(col_name).cast(IntegerType()).isNotNull(), col(col_name).cast(IntegerType())))
        elif col_type == 'bigint':
            df = df.withColumn(clean_col, when(col(col_name).cast(LongType()).isNotNull(), col(col_name).cast(LongType())))
        elif col_type == 'double':
            df = df.withColumn(clean_col, when(col(col_name).cast(DoubleType()).isNotNull(), col(col_name).cast(DoubleType())))
        elif col_type == 'string':
            df = df.withColumn(clean_col, when(col(col_name).cast(StringType()).isNotNull(), lower(trim(col(col_name)))))

    clean_cols = [c + "_clean" for c, _ in schema]
    df = df.dropna(subset=clean_cols).dropDuplicates(subset=clean_cols)

    # Persist pour éviter recalculs
    df = df.persist()

    # Affichage rapide des nulls
    print("=== Nulls par colonne ===")
    df.select([spark_sum(col(c).isNull().cast("int")).alias(c) for c in df.columns]).show()

    # Distribution initiale des classes
    print("=== Distribution initiale ===")
    df.groupBy("Attack_Type_clean").count().orderBy("count", ascending=False).show(20, truncate=False)

    # Sous-échantillonnage pour équilibrer les classes
    fraction_majority = 0.2
    df_majority = df.filter(col("Attack_Type_clean") == "normal_traffic").sample(fraction=fraction_majority, seed=42)
    df_minority = df.filter(col("Attack_Type_clean") != "normal_traffic")
    df_balanced = df_majority.union(df_minority)

    # Persist après équilibrage
    df_balanced = df_balanced.persist()

    print("=== Distribution après sous-échantillonnage ===")
    df_balanced.groupBy("Attack_Type_clean").count().orderBy("count", ascending=False).show(20, truncate=False)

    # Sauvegarde en Parquet dans HDFS
    df_balanced.write.mode("overwrite").parquet(
        "hdfs://namenode:9000/user/hive/warehouse/cicids2017_processed.parquet"
    )

    # Sauvegarde dans Hive
    spark.sql("CREATE DATABASE IF NOT EXISTS cyber_data")
    df_balanced.write.mode("overwrite").saveAsTable("cyber_data.cicids2017_processed")
    print("=== Table Hive créée : cyber_data.cicids2017_processed ===")

    df_balanced.show(10, truncate=False)
    spark.stop()

if __name__ == "__main__":
    main()
