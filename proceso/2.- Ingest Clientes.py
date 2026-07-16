# Databricks notebook source
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
from pyspark.sql.functions import current_timestamp

dbutils.widgets.removeAll()
dbutils.widgets.text("container", "raw")
dbutils.widgets.text("catalogo", "retail_catalog")
dbutils.widgets.text("esquema", "bronze")
dbutils.widgets.text("storageName", "adlsproyectodatabricks")

# COMMAND ----------

container = dbutils.widgets.get("container")
catalogo = dbutils.widgets.get("catalogo")
esquema = dbutils.widgets.get("esquema")
storageName = dbutils.widgets.get("storageName")

ruta_clientes = f"abfss://{container}@{storageName}.dfs.core.windows.net/clientes_retail.csv"

# COMMAND ----------

clientes_schema = StructType(fields=[
    StructField("id_cliente", IntegerType(), False),
    StructField("nombre_completo", StringType(), True),
    StructField("email", StringType(), True),
    StructField("telefono", StringType(), True),
    StructField("pais", StringType(), True),
    StructField("segmento", StringType(), True),
    StructField("fecha_registro", StringType(), True), # Se lee como texto inicial
    StructField("puntos_acumulados", IntegerType(), True)
])

# COMMAND ----------

# 1. Leer archivo crudo
df_clientes = spark.read \
    .option("header", True) \
    .schema(clientes_schema) \
    .csv(ruta_clientes)

# 2. Agregar marca de tiempo de ingesta
df_clientes_final = df_clientes.withColumn("ingestion_date", current_timestamp())

# 3. Cargar a la tabla Bronze pre-creada
df_clientes_final.write \
    .mode("overwrite") \
    .insertInto(f"{catalogo}.{esquema}.clientes")

# 4. Verificar
display(spark.table(f"{catalogo}.{esquema}.clientes"))