# 🚀 Proyecto Data Engineering: ETL Retail End-to-End con Azure Databricks

Hola Bienvenido a mi repositorio. Soy Jhonatan Rivas, en este proyecto he implementado un pipeline de datos completo (ETL) utilizando la **Arquitectura Medallion** (Raw, Bronze, Silver, Gold) para un caso de uso del sector Retail. 

Como profesional en desarrollo dentro del ecosistema de datos, mi objetivo con este proyecto fue ir más allá de un simple script, construyendo una solución robusta, escalable y automatizada. Para lograrlo, orquesté todo el procesamiento en la nube, apliqué reglas de negocio mediante PySpark, aseguré el gobierno de los datos y automaticé la ejecución del flujo con un entorno CI/CD.

---

## 🏗️ Arquitectura de la Solución

Para este desarrollo, diseñé una arquitectura moderna de datos en la nube enfocada en el rendimiento y la seguridad:

1. **Ingesta y Almacenamiento (Data Lake):** Utilicé contenedores separados en **Azure Data Lake Storage Gen2** para aislar cada capa de la arquitectura (Raw, Bronze, Silver, Gold).
2. **Procesamiento y Transformación:** Implementé toda la lógica del ETL en **Azure Databricks**, utilizando **PySpark** para garantizar un procesamiento distribuido eficiente.
3. **Gobierno de Datos:** Configuré **Unity Catalog** para gestionar las *External Locations*, controlar los accesos y asegurar que el entorno cumpla con las mejores prácticas de seguridad.
4. **Capa de Consumo:** Para evitar sobrecargar el clúster analítico con consultas de visualización, sincronicé la capa Gold directamente hacia **Azure SQL Database** mediante JDBC.
5. **Visualización:** Conecté **Power BI** a Azure SQL para construir un dashboard interactivo de cara a los usuarios de negocio.
6. **Orquestación (CI/CD):** Automaticé la ejecución de los Databricks Workflows utilizando **GitHub Actions**.

---

## 🛠️ Stack Tecnológico

* **Cloud Provider:** Microsoft Azure
* **Data Lake:** Azure Data Lake Storage Gen2 (ADLS)
* **Procesamiento y ETL:** Azure Databricks (PySpark)
* **Gobierno y Seguridad:** Databricks Unity Catalog
* **Base de Datos Relacional:** Azure SQL Database
* **Orquestación (CI/CD):** GitHub Actions
* **Visualización:** Power BI

---

## 📂 Estructura del Repositorio

He organizado este repositorio siguiendo las mejores prácticas para mantener la separación de responsabilidades:

* 📁 **`datasets/`**: Contiene los archivos fuente `.csv` (clientes y ventas) que simulan la ingesta inicial en la capa cruda.
* 📁 **`proceso/`**: Incluye los 4 notebooks principales de PySpark que construyen el pipeline:
  * `1.- Preparacion_Ambiente`: Configuración inicial de Unity Catalog y esquemas.
  * `2.- Ingest`: Ingesta de archivos planos y escritura en formato Delta (Capa Bronze).
  * `3.- Transform`: Limpieza, casteo de tipos de datos y aplicación de reglas de negocio (Capa Silver).
  * `4.- Load`: Cruce de información (Joins), agregación de KPIs y carga final hacia Azure SQL (Capa Gold).
* 📁 **`seguridad/`**: Contiene el notebook con los scripts DCL (Grants) para otorgar permisos de lectura controlados sobre los catálogos y esquemas.
* 📁 **`reversion/`**: Script `.sql` diseñado como mecanismo de rollback para eliminar limpiamente el entorno en caso de ser necesario.
* 📁 **`.github/workflows/`**: Archivo `pipeline.yml` que contiene las instrucciones para el runner de GitHub Actions.
* 📁 **`dashboard/`**: Archivo `.pbix` con el tablero de inteligencia de negocios conectado a la base de datos.
* 📁 **`evidencias/`**: Capturas de pantalla que validan la correcta ejecución del pipeline automatizado y el resultado final.

---

## ⚙️ Integración y Despliegue Continuo (CI/CD)

Para mantener este pipeline operativo, implementé un flujo automatizado. Cada vez que realizo un `push` a la rama `main` de este repositorio, un Workflow de **GitHub Actions** utiliza mis credenciales seguras (guardadas en los *Secrets* de GitHub) para comunicarse con la API de Azure Databricks. 

Esto dispara un *Job* en la nube que ejecuta todo el pipeline en el orden correcto (Preparación -> Ingesta -> Transformación -> Carga -> Seguridad), asegurando que los datos siempre estén actualizados y listos para ser consumidos en Power BI sin intervención manual.


<img width="1541" height="625" alt="Arquitectura" src="https://github.com/user-attachments/assets/9fbf7d0b-a089-4204-bcfd-194e2ae06888" />

