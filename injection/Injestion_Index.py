# Databricks notebook source
# MAGIC %md
# MAGIC - Spark Architecture
# MAGIC   - Driver Node
# MAGIC   - Worker Node (Executor)
# MAGIC   - Worker Node (Executor)
# MAGIC - DataFrame
# MAGIC   - Row and Columns
# MAGIC   - Parts 
# MAGIC - Read
# MAGIC   - Data Sources API
# MAGIC   - DataFrame
# MAGIC   - Reader Methods
# MAGIC - Write
# MAGIC   - Data Sources API
# MAGIC   - DataFrame
# MAGIC   - Write Methods
# MAGIC
# MAGIC - Inject Objective
# MAGIC   - Ingest All 8 files into the data lake
# MAGIC   - Ingested data must have the schema applied
# MAGIC   - Ingest data must have audit columns
# MAGIC   - Ingested data must be stored in columnar format
# MAGIC   - Must be able to analze the ingested data via SQL
# MAGIC   - Ingestion logic must be able to handle incremental load
# MAGIC - Data Ingestion Overview
# MAGIC  - DataFrameReader API
# MAGIC  - DataFrame API
# MAGIC   - Data Types
# MAGIC   - Row
# MAGIC   - Column
# MAGIC   - Functions
# MAGIC   - Window 
# MAGIC   - Grouping
# MAGIC - DataFrameWriter API