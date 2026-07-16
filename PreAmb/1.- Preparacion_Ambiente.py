# Databricks notebook source
dbutils.widgets.removeAll()
dbutils.widgets.text("storageName", "adlsproyectodatabricks")

# COMMAND ----------

storageName = dbutils.widgets.get("storageName")

# COMMAND ----------

# MAGIC
# MAGIC %sql
# MAGIC CREATE EXTERNAL LOCATION IF NOT EXISTS `exlt-metastore-proyectodatabricks`
# MAGIC URL 'abfss://metastore@${storageName}.dfs.core.windows.net/'
# MAGIC WITH (STORAGE CREDENTIAL `credentialproyectodatabricks`);
# MAGIC
# MAGIC CREATE EXTERNAL LOCATION IF NOT EXISTS `exlt-raw-proyectodatabricks`
# MAGIC URL 'abfss://raw@${storageName}.dfs.core.windows.net/'
# MAGIC WITH (STORAGE CREDENTIAL `credentialproyectodatabricks`);
# MAGIC
# MAGIC CREATE EXTERNAL LOCATION IF NOT EXISTS `exlt-bronze-proyectodatabricks`
# MAGIC URL 'abfss://bronze@${storageName}.dfs.core.windows.net/'
# MAGIC WITH (STORAGE CREDENTIAL `credentialproyectodatabricks`);
# MAGIC
# MAGIC CREATE EXTERNAL LOCATION IF NOT EXISTS `exlt-silver-proyectodatabricks`
# MAGIC URL 'abfss://silver@${storageName}.dfs.core.windows.net/'
# MAGIC WITH (STORAGE CREDENTIAL `credentialproyectodatabricks`);
# MAGIC
# MAGIC CREATE EXTERNAL LOCATION IF NOT EXISTS `exlt-golden-proyectodatabricks`
# MAGIC URL 'abfss://golden@${storageName}.dfs.core.windows.net/'
# MAGIC WITH (STORAGE CREDENTIAL `credentialproyectodatabricks`);

# COMMAND ----------

# MAGIC %sql
# MAGIC -- 1. Creamos el catálogo apuntando a la locación correcta
# MAGIC CREATE CATALOG IF NOT EXISTS retail_catalog
# MAGIC MANAGED LOCATION 'abfss://metastore@${storageName}.dfs.core.windows.net/';
# MAGIC
# MAGIC USE CATALOG retail_catalog;
# MAGIC
# MAGIC -- 2. Creamos los esquemas de la arquitectura Medallion
# MAGIC CREATE SCHEMA IF NOT EXISTS retail_catalog.raw;
# MAGIC CREATE SCHEMA IF NOT EXISTS retail_catalog.bronze;
# MAGIC CREATE SCHEMA IF NOT EXISTS retail_catalog.silver;
# MAGIC CREATE SCHEMA IF NOT EXISTS retail_catalog.golden;
# MAGIC
# MAGIC -- 3. Creamos las tablas Bronze vacías listas para recibir la data
# MAGIC CREATE TABLE IF NOT EXISTS retail_catalog.bronze.clientes (
# MAGIC   id_cliente integer,
# MAGIC   nombre_completo string,
# MAGIC   email string,
# MAGIC   telefono string,
# MAGIC   pais string,
# MAGIC   segmento string,
# MAGIC   fecha_registro string,
# MAGIC   puntos_acumulados integer,
# MAGIC   ingestion_date timestamp
# MAGIC ) USING DELTA LOCATION 'abfss://bronze@${storageName}.dfs.core.windows.net/clientes';
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS retail_catalog.bronze.ventas (
# MAGIC   id_transaccion string,
# MAGIC   id_cliente integer,
# MAGIC   fecha_venta string,
# MAGIC   monto_total double,
# MAGIC   cantidad_articulos integer,
# MAGIC   metodo_pago string,
# MAGIC   categoria_producto string,
# MAGIC   canal_venta string,
# MAGIC   descuento_aplicado double,
# MAGIC   ingestion_date timestamp
# MAGIC ) USING DELTA LOCATION 'abfss://bronze@${storageName}.dfs.core.windows.net/ventas';