# Databricks notebook source
from pyspark.sql.functions import col, sum, count, round, current_timestamp
from pyspark.sql.types import *

dbutils.widgets.removeAll()
dbutils.widgets.text("catalogo", "retail_catalog")
dbutils.widgets.text("esquema_source", "silver")
dbutils.widgets.text("esquema_sink", "golden")
dbutils.widgets.text("storageName", "adlsproyectodatabricks")

# COMMAND ----------

catalogo = dbutils.widgets.get("catalogo")
esquema_source = dbutils.widgets.get("esquema_source")
esquema_sink = dbutils.widgets.get("esquema_sink")
storageName = dbutils.widgets.get("storageName")

# COMMAND ----------

df_clientes = spark.table(f"{catalogo}.{esquema_source}.clientes_silver")
df_ventas = spark.table(f"{catalogo}.{esquema_source}.ventas_silver")

# COMMAND ----------

# 1. Unir (Join) Ventas con Clientes usando el id_cliente
df_join = df_ventas.alias("v").join(
    df_clientes.alias("c"), 
    col("v.id_cliente") == col("c.id_cliente"), 
    "inner"
)

# 2. Agrupamos y Calculamos métricas
df_gold = df_join.groupBy(col("c.pais"), col("v.categoria_producto")).agg(
    round(sum(col("v.monto_neto")), 2).alias("ingresos_totales"),
    count(col("v.id_transaccion")).alias("cantidad_ventas")
).orderBy(col("ingresos_totales").desc())

# 3. Agregamos marca de tiempo final
df_gold_final = df_gold.withColumn("ingestion_date", current_timestamp())

display(df_gold_final)

# COMMAND ----------

# Escribimos la tabla agregada en el contenedor Golden y la registramos en el catálogo
df_gold_final.write \
    .format("delta") \
    .mode("overwrite") \
    .option("path", f"abfss://golden@{storageName}.dfs.core.windows.net/resumen_ventas_pais") \
    .saveAsTable(f"{catalogo}.{esquema_sink}.resumen_ventas_pais")


# COMMAND ----------

# 1. Credenciales y configuración de Azure SQL Database
jdbc_hostname = "srv-retail-databricks.database.windows.net"
jdbc_port = "1433"
jdbc_database = "PER_RETAIL"
jdbc_username = "Jhonatan"
jdbc_password = "RivasCure1$"

# 2. Cadena de conexión
jdbc_url = f"jdbc:sqlserver://{jdbc_hostname}:{jdbc_port};database={jdbc_database}"

connection_properties = {
    "user" : jdbc_username,
    "password" : jdbc_password,
    "driver" : "com.microsoft.sqlserver.jdbc.SQLServerDriver"
}

# 3. Escribir el DataFrame final hacia la base de datos
df_gold_final.write \
    .jdbc(url=jdbc_url, table="resumen_ventas_pais", mode="overwrite", properties=connection_properties)

print("¡Carga a Azure SQL Database completada exitosamente! Lista para PowerBI.")