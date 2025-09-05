# Databricks notebook source
# MAGIC %md
# MAGIC ## Data Ingestion - Circuits
# MAGIC - Process
# MAGIC   - CSV 
# MAGIC     - Read Data - Transform Data - Write Data - Parquet
# MAGIC   - Rename 
# MAGIC     - circuitId - > circuit_id (renamed)
# MAGIC     - circuitRef -> circuit_ref
# MAGIC     - lat - latitude 
# MAGIC     - long - longitude
# MAGIC     - alt  - altitude
# MAGIC   - Drop
# MAGIC     - url
# MAGIC   - new column
# MAGIC     - ingestion_data
# MAGIC   - References 
# MAGIC    - [PyShark Overview](https://spark.apache.org/docs/latest/api/python/index.html)
# MAGIC    - [Api](https://spark.apache.org/docs/latest/api/python/reference/index.html)

# COMMAND ----------

from pyspark.sql.types import StructType, StructField, IntegerType, StringType, DoubleType
schema = StructType([
    StructField("circuitId", IntegerType(), True),
    StructField("circuitRef", StringType(), True),
    StructField("name", StringType(), True),
    StructField("location", StringType(), True),
    StructField("country", StringType(), True),
    StructField("lat", DoubleType(), True),
    StructField("lng", DoubleType(), True),
    StructField("alt", IntegerType(), True),
    StructField("url", StringType(), True)
])


# COMMAND ----------

def connect_to_storage_account(storage_account, container):
    ## Getting Keys from Key vault
    client_id=dbutils.secrets.get(scope = "course_secret_scope1", key = "client-id")
    tenant_id=dbutils.secrets.get(scope = "course_secret_scope1", key = "tenant-id")
    secret =dbutils.secrets.get(scope = "course_secret_scope1", key = "secret")
   ## Set Configuraiton
    spark.conf.set(f"fs.azure.account.auth.type.{storage_account}.dfs.core.windows.net", "OAuth")
    spark.conf.set(f"fs.azure.account.oauth.provider.type.{storage_account}.dfs.core.windows.net", "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider")
    spark.conf.set(f"fs.azure.account.oauth2.client.id.{storage_account}.dfs.core.windows.net",client_id)
    spark.conf.set(f"fs.azure.account.oauth2.client.secret.{storage_account}.dfs.core.windows.net", secret)
    spark.conf.set(f"fs.azure.account.oauth2.client.endpoint.{storage_account}.dfs.core.windows.net", f"https://login.microsoftonline.com/{tenant_id}/oauth2/token")
   

# COMMAND ----------

connect_to_storage_account('coursepracticedl','demo')
#df = spark.read.csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv")
#df = spark.read.option("header",True).csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv")
#df = spark.read.option("header",True).option("inferSchema",True).csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv")
df = spark.read.option("header",True).schema(schema).csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv")
#df.display()
#df.printSchema()
#df.describe().show()
# df.show()

# COMMAND ----------

# MAGIC %md
# MAGIC #Selection of Columns
# MAGIC - With Name
# MAGIC - With Dot Operator
# MAGIC - With Array Index or Bracket []

# COMMAND ----------

# Without Dot
# selected_df = df.select("circuitId", "circuitRef", "name", "location", "country", "lat", "lng", "alt")
# With Dot 
#selected_df = df.select(df.circuitId, df.circuitRef, df.name,df.location,df. country, df.lat,df.lng,df.alt)
# With Array Index or Bracket
# selected_df = df.select(df["circuitId"], df["circuitRef"], df["name"],df["location"],df["country"], df["lat"],df["lng"], df["alt"])
# With col function
from pyspark.sql.functions import col
selected_df = df.select(col("circuitId"), col("circuitRef"), col("name"),col("location"),col("country"), col("lat"),col("lng"), col("alt"))
selected_df.show()


# COMMAND ----------

# MAGIC %md
# MAGIC # Renam Colums
# MAGIC - WithColumnRenamed

# COMMAND ----------

renamed_df = df.withColumnRenamed("circuitId",'circuit_id').withColumnRenamed("circuitRef",'circuit_ref') \
  .withColumnRenamed("name",'circuit_name').withColumnRenamed("lat",'latitude') \
  .withColumnRenamed("lng",'longitude').withColumnRenamed("alt",'altitude')
renamed_df.show()


# COMMAND ----------

dropeddf= df.drop("url")
dropeddf.show()

# COMMAND ----------

from pyspark.sql.functions import current_timestamp
added_df = df.withColumn("race_year",current_timestamp())
added_df.show()