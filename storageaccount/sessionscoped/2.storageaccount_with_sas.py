# Databricks notebook source
# Set Spark configuration for Azure Data Lake Storage Gen2 access using Access Key with SAS
# spark.conf.set("fs.azure.account.key.coursepracticedl.dfs.core.windows.net","SAS")
# spark.conf.set("fs.azure.account.key.coursepracticedl.dfs.core.windows.net","SAS")
# spark.conf.set("fs.azure.account.key.coursepracticedl.dfs.core.windows.net","SAS")
# spark.conf.get("fs.azure.account.key.coursepracticedl.dfs.core.windows.net")
# dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net")
# display(dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net"))

spark.conf.set("fs.azure.account.auth.type.coursepracticedl.dfs.core.windows.net","SAS")
spark.conf.set("fs.azure.sas.token.provider.type.coursepracticedl.dfs.core.windows.net","org.apache.hadoop.fs.azurebfs.sas.FixedSASTokenProvider")
spark.conf.set("fs.azure.sas.fixed.token.coursepracticedl.dfs.core.windows.net","sv=2024-11-04&ss=bfqt&srt=sco&sp=rwdlacupyx&se=2025-09-04T10:56:15Z&st=2025-09-04T02:41:15Z&spr=https&sig=MuwPHvd1dSN12qZ5cY8faeZd709mdDWJ48RX%2BpZXjwk%3D")


# COMMAND ----------

spark.conf.get("fs.azure.account.auth.type.coursepracticedl.dfs.core.windows.net")

# COMMAND ----------

spark.conf.get("fs.azure.sas.token.provider.type.coursepracticedl.dfs.core.windows.net")

# COMMAND ----------



spark.conf.get("fs.azure.sas.fixed.token.coursepracticedl.dfs.core.windows.net")

# COMMAND ----------

dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net")


# COMMAND ----------

display(dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net"))

# COMMAND ----------

display(spark.read.csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv"))