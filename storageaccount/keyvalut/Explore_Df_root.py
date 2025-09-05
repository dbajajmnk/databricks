# Databricks notebook source
# MAGIC %md
# MAGIC How to enable dbfs on UI
# MAGIC - Click on Profile icon
# MAGIC - Settings
# MAGIC - Advance
# MAGIC - DBFS File Browser
# MAGIC - enable it
# MAGIC

# COMMAND ----------

dbutils.fs.ls("/")

# COMMAND ----------

display(dbutils.fs.ls("/FileStore"))

# COMMAND ----------

display(spark.read.csv("dbfs:/FileStore/circuits.csv"))