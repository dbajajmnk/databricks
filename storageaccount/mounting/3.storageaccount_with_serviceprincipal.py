# Databricks notebook source
# MAGIC %md
# MAGIC - Create Configuration
# MAGIC - Mount it
# MAGIC - Use It
# MAGIC - [Link](https://learn.microsoft.com/en-us/azure/databricks/dbfs/mounts)

# COMMAND ----------

client_id=dbutils.secrets.get(scope = "course_secret_scope1", key = "client-id")
tenant_id=dbutils.secrets.get(scope = "course_secret_scope1", key = "tenant-id")
secret =dbutils.secrets.get(scope = "course_secret_scope1", key = "secret")

# COMMAND ----------

configs = {"fs.azure.account.auth.type": "OAuth",
          "fs.azure.account.oauth.provider.type": "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider",
          "fs.azure.account.oauth2.client.id": client_id,
          "fs.azure.account.oauth2.client.secret": secret,
          "fs.azure.account.oauth2.client.endpoint": f"https://login.microsoftonline.com/{tenant_id}/oauth2/token"}
#Optionally, you can add <directory-name> to the source URI of your mount point.


# COMMAND ----------

dbutils.fs.mount(
  source = "abfss://demo@coursepracticedl.dfs.core.windows.net/",
  mount_point = "/mnt/coursepracticedl/demo",
  extra_configs = configs)


# COMMAND ----------

spark.conf.get("fs.azure.account.auth.type.coursepracticedl.dfs.core.windows.net")

# COMMAND ----------

dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net")

# COMMAND ----------

display(spark.read.csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv"))