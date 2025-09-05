# Databricks notebook source
# MAGIC %md
# MAGIC - Magic Commands
# MAGIC     - fs
# MAGIC     - r
# MAGIC     - scala
# MAGIC     - sql
# MAGIC     - pyton
# MAGIC     - sh
# MAGIC - Utilities
# MAGIC   - credentials
# MAGIC   - data
# MAGIC   - fs
# MAGIC   - jobs
# MAGIC   - library
# MAGIC   - meta
# MAGIC   - notebook
# MAGIC   - preview
# MAGIC   - secrets
# MAGIC   - widgets
# MAGIC

# COMMAND ----------

# MAGIC %scala
# MAGIC val test = "hello Friends"
# MAGIC print(test)

# COMMAND ----------

# MAGIC %sql
# MAGIC  SELECT "Hello"

# COMMAND ----------

# MAGIC %fs
# MAGIC ls

# COMMAND ----------

# MAGIC %sh
# MAGIC ps

# COMMAND ----------

dbutils.help()

# COMMAND ----------

for files in dbutils.fs.ls('/'):
  print(files.path)

# COMMAND ----------

dbutils.secrets.help()
dbutils.secrets.list("course_secret_scope1")

# COMMAND ----------

dbutils.secrets.listScopes()


# COMMAND ----------

dbutils.widgets.help()

# COMMAND ----------

dbutils.widgets.text("name", "John", "Enter your name")
dbutils.widgets.dropdown("gender", "male", ["male", "female"])


