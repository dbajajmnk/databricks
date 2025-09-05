# Databricks notebook source
client_id="55993be7-6d51-484a-9b05-4cf87c4cb431"
tenant_id="19afb266-8a27-4907-8523-d95e6e1db413"
secret ="DUMMY_SECRET_VALUE"

# COMMAND ----------

spark.conf.set("fs.azure.account.auth.type.coursepracticedl.dfs.core.windows.net", "OAuth")
spark.conf.set("fs.azure.account.oauth.provider.type.coursepracticedl.dfs.core.windows.net", "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider")
spark.conf.set("fs.azure.account.oauth2.client.id.coursepracticedl.dfs.core.windows.net",client_id)
spark.conf.set("fs.azure.account.oauth2.client.secret.coursepracticedl.dfs.core.windows.net", secret)
spark.conf.set("fs.azure.account.oauth2.client.endpoint.coursepracticedl.dfs.core.windows.net", f"https://login.microsoftonline.com/{tenant_id}/oauth2/token")


# COMMAND ----------

spark.conf.get("fs.azure.account.auth.type.coursepracticedl.dfs.core.windows.net")

# COMMAND ----------

dbutils.fs.ls("abfss://demo@coursepracticedl.dfs.core.windows.net")

# COMMAND ----------

display(spark.read.csv("abfss://demo@coursepracticedl.dfs.core.windows.net/circuits.csv"))