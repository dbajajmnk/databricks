# Databricks notebook source
# MAGIC %md
# MAGIC - Create Configuration
# MAGIC - Mount it
# MAGIC - Use It
# MAGIC - [Link](https://learn.microsoft.com/en-us/azure/databricks/dbfs/mounts)
# MAGIC - how to use function

# COMMAND ----------

client_id=dbutils.secrets.get(scope = "course_secret_scope1", key = "client-id")
tenant_id=dbutils.secrets.get(scope = "course_secret_scope1", key = "tenant-id")
secret =dbutils.secrets.get(scope = "course_secret_scope1", key = "secret")

# COMMAND ----------

def mount_dfs(container, storageAccount):
    # Configuration
    configs = {
        "fs.azure.account.auth.type": "OAuth",
        "fs.azure.account.oauth.provider.type": "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider",
        "fs.azure.account.oauth2.client.id": client_id,
        "fs.azure.account.oauth2.client.secret": secret,
        "fs.azure.account.oauth2.client.endpoint": f"https://login.microsoftonline.com/{tenant_id}/oauth2/token"
    }
    
    # Mount the storage
    dbutils.fs.mount(
        source=f"abfss://{container}@{storageAccount}.dfs.core.windows.net/",
        mount_point=f"/mnt/{storageAccount}/{container}",
        extra_configs=configs
    )
    
    # Refresh mounts if needed
    dbutils.fs.refreshMounts()
    
    # Display the data
    display(spark.read.csv(f"abfss://{container}@{storageAccount}.dfs.core.windows.net/circuits.csv"))

# COMMAND ----------

mount_dfs("demo","coursepracticedl")

# COMMAND ----------

dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net")

# COMMAND ----------

display(spark.read.csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv"))