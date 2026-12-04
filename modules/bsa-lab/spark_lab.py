import sys
from pyspark.sql import SparkSession,functions as F
spark=SparkSession.builder.master("local[2]").appName("SyntheticBSA").getOrCreate()
try:
    schema="transaction_id STRING, business_date DATE, channel STRING, direction STRING, amount_cents LONG"
    df=spark.read.option("header",True).option("mode","FAILFAST").schema(schema).csv(sys.argv[1])
    df.groupBy("channel").agg(F.count("*").alias("n"),F.sum("amount_cents").alias("volume_cents")).show()
    df.withColumn("month",F.date_format("business_date","yyyy-MM")).write.mode("errorifexists").partitionBy("month").parquet("outputs/bsa-spark-parquet")
finally:
    spark.stop()
