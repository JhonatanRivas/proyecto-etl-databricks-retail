-- 1. Eliminar el catálogo y todo su contenido (esquemas y tablas)
DROP CATALOG IF EXISTS retail_catalog CASCADE;

-- 2. Eliminar las External Locations forzando la limpieza de metadatos
DROP EXTERNAL LOCATION IF EXISTS `exlt-metastore-proyectodatabricks` FORCE;
DROP EXTERNAL LOCATION IF EXISTS `exlt-raw-proyectodatabricks` FORCE;
DROP EXTERNAL LOCATION IF EXISTS `exlt-bronze-proyectodatabricks` FORCE;
DROP EXTERNAL LOCATION IF EXISTS `exlt-silver-proyectodatabricks` FORCE;
DROP EXTERNAL LOCATION IF EXISTS `exlt-golden-proyectodatabricks` FORCE;