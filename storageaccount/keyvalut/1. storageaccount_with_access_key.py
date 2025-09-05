# Databricks notebook source
# MAGIC %md
# MAGIC - Create Key Vault
# MAGIC - Add screets 
# MAGIC - Set Screte Scope for workspae 
# MAGIC - [Like this link](https://adb-2237089467261174.14.azuredatabricks.net/?o=2237089467261174#secrets/createScope) change your workspace link
# MAGIC - Get Secrets
# MAGIC - Use Scecets
# MAGIC

# COMMAND ----------

access_key = dbutils.secrets.get(scope = "course_secret_scope1", key = "coursepracticedl-access-key")
print(access_key)


# COMMAND ----------

# Set Spark configuration for Azure Data Lake Storage Gen2 access using Access Key with Core
# spark.conf.set("fs.azure.account.key.coursepracticedl.dfs.core.windows.net","DUMMY_ACCESS_KEY==")
# spark.conf.get("fs.azure.account.key.coursepracticedl.dfs.core.windows.net")
# dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net")
# display(dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net"))
# Set Spark configuration for Azure Data Lake Storage Gen2 access using Access Key with blob
spark.conf.set("fs.azure.account.key.coursepracticedl.dfs.core.windows.net",access_key)
spark.conf.get("fs.azure.account.key.coursepracticedl.dfs.core.windows.net")
display(dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net"))








# COMMAND ----------

display(spark.read.csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv"))