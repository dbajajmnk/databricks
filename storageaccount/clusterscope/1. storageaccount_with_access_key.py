# Databricks notebook source

# spark.conf.set("fs.azure.account.key.coursepracticedl.dfs.blob.windows.net","<REDACTED>")
# For Clustor Scope this configuration for spark look like fs.azure.account.key.coursepracticedl.dfs.blob.windows.net <REDACTED>
spark.conf.get("fs.azure.account.key.coursepracticedl.dfs.core.windows.net")

display(dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net"))








# COMMAND ----------

display(spark.read.csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv"))