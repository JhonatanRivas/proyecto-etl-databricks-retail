# Databricks notebook source
from pyspark.sql.types import StructType, StructField, IntegerType, StringType, DoubleType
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

ruta_ventas = f"abfss://{container}@{storageName}.dfs.core.windows.net/ventas_retail.csv"

# COMMAND ----------

ventas_schema = StructType(fields=[
    StructField("id_transaccion", StringType(), False),
    StructField("id_cliente", IntegerType(), True),
    StructField("fecha_venta", StringType(), True), 
    StructField("monto_total", DoubleType(), True),
    StructField("cantidad_articulos", IntegerType(), True),
    StructField("metodo_pago", StringType(), True),
    StructField("categoria_producto", StringType(), True),
    StructField("canal_venta", StringType(), True),
    StructField("descuento_aplicado", DoubleType(), True)
])

# COMMAND ----------

# 1. Leer archivo crudo
df_ventas = spark.read \
    .option("header", True) \
    .schema(ventas_schema) \
    .csv(ruta_ventas)

# 2. Agregar marca de tiempo de ingesta
df_ventas_final = df_ventas.withColumn("ingestion_date", current_timestamp())

# 3. Cargar a la tabla Bronze pre-creada
df_ventas_final.write \
    .mode("overwrite") \
    .insertInto(f"{catalogo}.{esquema}.ventas")

# 4. Verificar
display(spark.table(f"{catalogo}.{esquema}.ventas"))