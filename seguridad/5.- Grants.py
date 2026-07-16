# Databricks notebook source
# MAGIC %sql
# MAGIC USE CATALOG retail_catalog;
# MAGIC
# MAGIC -- Brindar acceso general al catálogo a todos los usuarios de la cuenta
# MAGIC GRANT USE CATALOG ON CATALOG retail_catalog TO `account users`;
# MAGIC
# MAGIC -- Brindar permisos de uso y lectura en cada capa
# MAGIC GRANT USE SCHEMA, SELECT ON SCHEMA retail_catalog.raw TO `account users`;
# MAGIC GRANT USE SCHEMA, SELECT ON SCHEMA retail_catalog.bronze TO `account users`;
# MAGIC GRANT USE SCHEMA, SELECT ON SCHEMA retail_catalog.silver TO `account users`;
# MAGIC GRANT USE SCHEMA, SELECT ON SCHEMA retail_catalog.golden TO `account users`;
# MAGIC
# MAGIC -- Permisos sobre las external locations
# MAGIC GRANT READ FILES ON EXTERNAL LOCATION `exlt-raw-proyectodatabricks` TO `account users`;
# MAGIC GRANT READ FILES ON EXTERNAL LOCATION `exlt-bronze-proyectodatabricks` TO `account users`;
# MAGIC GRANT READ FILES ON EXTERNAL LOCATION `exlt-silver-proyectodatabricks` TO `account users`;
# MAGIC GRANT READ FILES ON EXTERNAL LOCATION `exlt-golden-proyectodatabricks` TO `account users`;