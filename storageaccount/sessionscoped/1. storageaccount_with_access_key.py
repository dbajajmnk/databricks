# Databricks notebook source
# Set Spark configuration for Azure Data Lake Storage Gen2 access using Access Key with Core
# spark.conf.set("fs.azure.account.key.coursepracticedl.dfs.core.windows.net","<REDACTED>")
# spark.conf.get("fs.azure.account.key.coursepracticedl.dfs.core.windows.net")
# dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net")
# display(dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net"))
# Set Spark configuration for Azure Data Lake Storage Gen2 access using Access Key with blob
spark.conf.set("fs.azure.account.key.coursepracticedl.dfs.blob.windows.net","<REDACTED>")
spark.conf.get("fs.azure.account.key.coursepracticedl.dfs.blob.windows.net")
dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net")
display(dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net"))








# COMMAND ----------

display(spark.read.csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv"))