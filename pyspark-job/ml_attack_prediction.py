
# -- coding: utf-8 --
"""
Data Processing, Balancing & Hive Storage - CICIDS2017 (Optimisé, corrigé)
"""

import re
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lower, trim, when, sum as spark_sum
from pyspark.sql.types import IntegerType, LongType, DoubleType, StringType
from pyspark.ml.feature import StringIndexer, VectorAssembler
from pyspark.ml.classification import RandomForestClassifier, LogisticRegression, DecisionTreeClassifier, NaiveBayes
from pyspark.ml.evaluation import MulticlassClassificationEvaluator
from pyspark.ml import Pipeline

# ----------------------
# 1) Utilitaires
# ----------------------
def clean_column_name(column_name: str) -> str:
    """Nettoie les noms de colonnes pour être compatibles Hive"""
    cleaned = re.sub(r'[^a-zA-Z0-9_]+', '_', column_name)
    return cleaned.strip('_')

def prepare_features(df, schema_pairs, target_col="Attack_Type_clean"):
    """
    Construit la pipeline de préparation:
      - StringIndexer pour le label
      - VectorAssembler avec UNIQUEMENT les colonnes numériques *_clean
    """
    # garder seulement les features numériques nettoyées
    numeric_clean_cols = [
        f"{c}_clean" for c, t in schema_pairs
        if t in ("int", "bigint", "double") and f"{c}_clean" in df.columns
    ]
    indexer = StringIndexer(
        inputCol=target_col,
        outputCol="label",
        handleInvalid="keep",              # évite les erreurs si une nouvelle classe apparaît
        stringOrderType="frequencyDesc"    # labels stables (utile pour inference)
    )
    assembler = VectorAssembler(
        inputCols=numeric_clean_cols,
        outputCol="features",
        handleInvalid="keep"               # met NaN si valeur invalide
    )
    prep_pipeline = Pipeline(stages=[indexer, assembler])
    prepared = prep_pipeline.fit(df).transform(df)
    return prepared, prep_pipeline, numeric_clean_cols

# ----------------------
# 2) Schéma attendu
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

def get_models(seed=42):
    return {
        "RandomForest": RandomForestClassifier(featuresCol="features", labelCol="label",
                                               numTrees=100, maxDepth=10, seed=seed),
        "LogisticRegression": LogisticRegression(featuresCol="features", labelCol="label",
                                                 maxIter=100, regParam=0.01),
        "DecisionTree": DecisionTreeClassifier(featuresCol="features", labelCol="label",
                                               maxDepth=10, seed=seed),

    }

# -------------------------------
# 3) Entraînement & évaluation
# -------------------------------
def train_and_evaluate(train, test, models):
    evaluators = {
        'accuracy':  MulticlassClassificationEvaluator(labelCol="label", predictionCol="prediction", metricName="accuracy"),
        'f1':        MulticlassClassificationEvaluator(labelCol="label", predictionCol="prediction", metricName="f1"),
        'precision': MulticlassClassificationEvaluator(labelCol="label", predictionCol="prediction", metricName="weightedPrecision"),
        'recall':    MulticlassClassificationEvaluator(labelCol="label", predictionCol="prediction", metricName="weightedRecall"),
    }
    results, best = {}, (None, None, 0.0)  # (name, fitted_model, score)
    for name, est in models.items():
        fitted = est.fit(train)
        preds = fitted.transform(test)
        metrics = {m: ev.evaluate(preds) for m, ev in evaluators.items()}
        metrics['combined_score'] = (metrics['accuracy']*0.4 +
                                     metrics['f1']*0.3 +
                                     metrics['precision']*0.15 +
                                     metrics['recall']*0.15)
        results[name] = metrics
        if metrics['combined_score'] > best[2]:
            best = (name, fitted, metrics['combined_score'])
    return results, best  # best = (name, model, score)

# ----------------------
# 4) Fonction principale
# ----------------------
def main():
    spark = (SparkSession.builder
        .appName("CICIDS2017 Processing")
        .master("spark://spark-master:7077")
        .config("spark.sql.warehouse.dir", "hdfs://namenode:9000/user/hive/warehouse")
        .config("hive.metastore.uris", "thrift://hive-metastore:9083")
        .config("spark.driver.memory", "8g")
        .config("spark.executor.memory", "8g")
        .config("spark.sql.shuffle.partitions", "200")
        .enableHiveSupport()
        .getOrCreate())

    print("=== Chargement du CSV ===")
    df = spark.read.csv(
        "hdfs://namenode:9000/user/hive/warehouse/cicids2017_cleaned.csv",
        header=True, sep=";", inferSchema=True
    )

    print("Aperçu initial :")
    df.show(5, truncate=False)

    # 1) Nettoyage des noms de colonnes
    for c in df.columns:
        new_c = clean_column_name(c)
        if new_c != c:
            df = df.withColumnRenamed(c, new_c)

    # 2) Casting / nettoyage dynamique selon le schéma
    for col_name, col_type in schema:
        clean_col = f"{col_name}_clean"
        if col_type == 'int':
            df = df.withColumn(clean_col, when(col(col_name).cast(IntegerType()).isNotNull(),
                                               col(col_name).cast(IntegerType())))
        elif col_type == 'bigint':
            df = df.withColumn(clean_col, when(col(col_name).cast(LongType()).isNotNull(),
                                               col(col_name).cast(LongType())))
        elif col_type == 'double':
            df = df.withColumn(clean_col, when(col(col_name).cast(DoubleType()).isNotNull(),
                                               col(col_name).cast(DoubleType())))
        elif col_type == 'string':
            df = df.withColumn(clean_col, when(col(col_name).cast(StringType()).isNotNull(),
                                               lower(trim(col(col_name)))))

    clean_cols = [f"{c}_clean" for c, _ in schema]
    df = df.dropna(subset=clean_cols).dropDuplicates(subset=clean_cols).cache()

    print("=== Nulls par colonne ===")
    df.select([spark_sum(col(c).isNull().cast("int")).alias(c) for c in df.columns]).show()

    print("=== Distribution initiale ===")
    df.groupBy("Attack_Type_clean").count().orderBy("count", ascending=False).show(20, truncate=False)

    # 3) Équilibrage simple: sous-échantillonnage de la majorité
    fraction_majority = 0.2
    df_major = df.filter(col("Attack_Type_clean") == "normal_traffic").sample(fraction=fraction_majority, seed=42)
    df_mino  = df.filter(col("Attack_Type_clean") != "normal_traffic")
    df_balanced = df_major.unionByName(df_mino).cache()

    print("=== Distribution après sous-échantillonnage ===")
    df_balanced.groupBy("Attack_Type_clean").count().orderBy("count", ascending=False).show(20, truncate=False)

    # 4) Sauvegardes HDFS/Hive
    df_balanced.write.mode("overwrite").parquet("hdfs://namenode:9000/user/hive/warehouse/cicids2017_processed.parquet")
    spark.sql("CREATE DATABASE IF NOT EXISTS cyber_data")
    df_balanced.write.mode("overwrite").saveAsTable("cyber_data.cicids2017_processed")
    print("=== Table Hive créée : cyber_data.cicids2017_processed ===")

    # 5) ML
    df_ml = spark.table("cyber_data.cicids2017_processed")
    prepared, prep_pipeline, numeric_cols = prepare_features(df_ml, schema, target_col="Attack_Type_clean")
    train, test = prepared.randomSplit([0.8, 0.2], seed=42)

    results, best = train_and_evaluate(train, test, get_models())
    best_name, best_model, best_score = best

    for name, m in results.items():
        print(f"{name}: Acc={m['accuracy']:.4f}  F1={m['f1']:.4f}  Score={m['combined_score']:.4f}")
    print(f"\n🏆 Meilleur modèle: {best_name} (score={best_score:.4f})")

    # 6) Chaîner prep(stages) + modèle entraîné dans une seule Pipeline, puis sauvegarder
    #    (Une Pipeline est une suite d'Estimators/Transformers)
    from pyspark.ml import Pipeline as MLPipeline
    full_pipeline = MLPipeline(stages=prep_pipeline.getStages() + [best_model])  # best_model est déjà un Transformer
    full_model = full_pipeline.fit(df_ml)  # remet en place l'indexeur/assembleur sur tout le dataset

    model_path = "hdfs://namenode:9000/user/hive/warehouse/models/cicids2017_best_pipeline"
    full_model.write().overwrite().save(model_path)
    print(f"✅ Modèle sauvegardé : {model_path}")

    spark.stop()

if __name__ == "__main__":
    main()