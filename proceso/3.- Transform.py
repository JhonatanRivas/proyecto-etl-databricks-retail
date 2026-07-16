# Databricks notebook source
from pyspark.sql.functions import col, initcap, when, lit, to_date, to_timestamp, current_timestamp
from pyspark.sql.types import *

dbutils.widgets.removeAll()
dbutils.widgets.text("catalogo", "retail_catalog")
dbutils.widgets.text("esquema_source", "bronze")
dbutils.widgets.text("esquema_sink", "silver")
dbutils.widgets.text("storageName", "adlsproyectodatabricks")

# COMMAND ----------

catalogo = dbutils.widgets.get("catalogo")
esquema_source = dbutils.widgets.get("esquema_source")
esquema_sink = dbutils.widgets.get("esquema_sink")
storageName = dbutils.widgets.get("storageName")

# COMMAND ----------

df_clientes_bronze = spark.table(f"{catalogo}.{esquema_source}.clientes")
df_ventas_bronze = spark.table(f"{catalogo}.{esquema_source}.ventas")

# COMMAND ----------

df_clientes_silver = df_clientes_bronze \
    .withColumn("pais", initcap(col("pais"))) \
    .withColumn("email", when(col("email").isNull() | (col("email") == ""), lit("no_registrado@email.com")).otherwise(col("email"))) \
    .withColumn("fecha_registro", to_date(col("fecha_registro"), "yyyy-MM-dd")) \
    .withColumn("ingestion_date", current_timestamp()) # Actualizamos la fecha de paso a Silver

display(df_clientes_silver) 

# COMMAND ----------

df_ventas_silver = df_ventas_bronze \
    .withColumn("fecha_venta", to_timestamp(col("fecha_venta"), "yyyy-MM-dd HH:mm:ss")) \
    .withColumn("monto_neto", col("monto_total") - col("descuento_aplicado")) \
    .withColumn("ingestion_date", current_timestamp())

display(df_ventas_silver)

# COMMAND ----------

# Guardar tabla Clientes en Silver
df_clientes_silver.write \
    .format("delta") \
    .mode("overwrite") \
    .option("path", f"abfss://silver@{storageName}.dfs.core.windows.net/clientes_silver") \
    .saveAsTable(f"{catalogo}.{esquema_sink}.clientes_silver")

# Guardar tabla Ventas en Silver
df_ventas_silver.write \
    .format("delta") \
    .mode("overwrite") \
    .option("path", f"abfss://silver@{storageName}.dfs.core.windows.net/ventas_silver") \
    .saveAsTable(f"{catalogo}.{esquema_sink}.ventas_silver")

print("¡Transformación Silver completada con éxito!")