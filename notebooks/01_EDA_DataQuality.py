# Databricks notebook source
# MAGIC %md
# MAGIC # Customer Lifetime Value
# MAGIC **Mục tiêu**: Dự đoán CLV trong 6 tháng tới dựa trên lịch sử 6 tháng trước.
# MAGIC **Output** là giá trị liên tục (regression).

# COMMAND ----------

# MAGIC %md
# MAGIC What is lifetime value, anyway?
# MAGIC
# MAGIC Lifetime value—also called customer lifetime value (CLTV) or lifetime
# MAGIC customer value (LCV)—tells us the monetary value of any single
# MAGIC customer relationship, based on the individual shopper's future
# MAGIC purchases.
# MAGIC Simply put, LTV is a measure of how much revenue a business can
# MAGIC expect to generate from any given shopper throughout their
# MAGIC "lifetime" as a customer.

# COMMAND ----------

import pyspark
from pyspark.sql.functions import col, sum
from pyspark.sql import functions as F

# Call utils functions
import sys; sys.path.append('/Workspace/Users/anphucturnip@gmail.com/Hightlighed_Works_CLV_project/src'); 
from utils import DataUtils

# COMMAND ----------

# MAGIC %md
# MAGIC # Read all Base Table

# COMMAND ----------

df_2009_2010 = spark.sql("SELECT * FROM workspace.default.online_retail_2009_2010")

df_2009_2010.show(5)

# COMMAND ----------

df_2010_2011 = spark.sql("SELECT * FROM workspace.default.online_retail_2010_2011")

df_2010_2011.show(5)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Combine 2 tables

# COMMAND ----------

df = df_2009_2010.union(df_2010_2011)

df.show(5)

# COMMAND ----------

# MAGIC %md
# MAGIC # EDA

# COMMAND ----------

# MAGIC %md
# MAGIC ## Data Wrangling

# COMMAND ----------

# MAGIC %md
# MAGIC ### Statistics

# COMMAND ----------

df.count()

# COMMAND ----------

df.describe().show()

# COMMAND ----------

# MAGIC %md
# MAGIC **InvoiceNo**: Invoice number. Nominal. A 6-digit integral number uniquely assigned to each transaction. If this code starts with the letter 'c', it indicates a cancellation.\
# MAGIC **StockCode**: Product (item) code. Nominal. A 5-digit integral number uniquely assigned to each distinct product.\
# MAGIC **Description**: Product (item) name. Nominal.\
# MAGIC **Quantity**: The quantities of each product (item) per transaction. Numeric.\
# MAGIC **InvoiceDate**: Invice date and time. Numeric. The day and time when a transaction was generated.\
# MAGIC **UnitPrice**: Unit price. Numeric. Product price per unit in sterling (Â£).\
# MAGIC **CustomerID**: Customer number. Nominal. A 5-digit integral number uniquely assigned to each customer.\
# MAGIC **Country**: Country name. Nominal. The name of the country where a customer resides.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Check Data Type

# COMMAND ----------

df_clean = df
df_clean.printSchema()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Change Data Type

# COMMAND ----------

# Split InvoiceDate and get first part
df_clean = df_clean.withColumn("InvoiceDate", F.split(F.col("InvoiceDate"), " ")[0])

# Change InvoiceDate to date
df_clean = df_clean.withColumn("InvoiceDate", F.to_date("InvoiceDate", "M/d/yyyy"))
df_clean.printSchema()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Check Null

# COMMAND ----------

du = DataUtils(df_clean) 
null_report = du.check_nulls()
null_report.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Check Duplicate

# COMMAND ----------

df_clean.show()

# COMMAND ----------



# COMMAND ----------

# MAGIC %md
# MAGIC ## Data Visualization

# COMMAND ----------



# COMMAND ----------



# COMMAND ----------

# MAGIC %md
# MAGIC Một số điều sẽ làm kế tiếp:
# MAGIC - Tính thêm cột Revenue = Quantity * UnitPrice
# MAGIC - Kiểm tra duplicate của Các cột
# MAGIC - Kiểm tra level: 1 KH có nhiều hoá đơn? 1 hoá đơn có nhiều sản phẩm? 
# MAGIC - Visual: 
# MAGIC     - Top Country / Customer by Revenue
# MAGIC     - Số lượng Sản phẩm / số lượng customer theo thời gian
# MAGIC     

# COMMAND ----------

