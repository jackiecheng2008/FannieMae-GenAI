# Glue ETL Job: raw -> curated/payments partitioned by (year, month, bank)
import sys, os, argparse
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, year, month, lit

def get_spark():
    return (SparkSession.builder
            .appName("fnm-fame-curate-payments")
            .getOrCreate())

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--raw_prefix", required=True, help="e.g., s3://bucket/raw/")
    p.add_argument("--curated_prefix", required=True, help="e.g., s3://bucket/curated/payments/")
    return p.parse_args()

def main():
    args = parse_args()
    spark = get_spark()

    df = spark.read.parquet(args.raw_prefix)
    # Add year/month partitions if not already present as columns (they are in the path)
    df2 = df.withColumn("year", year(col("PaymentDate"))).withColumn("month", month(col("PaymentDate")))

    # Normalize field names
    cols = ["CustomerID","FullName","FakeSSN","Employment","FICO",
            "MortgageTotal","MortgageTermMonths","MonthlyPayment",
            "CurrentPayment","PaymentDate","Bank","year","month"]
    df2.select(*cols).write.mode("overwrite").partitionBy("year","month","Bank").parquet(args.curated_prefix)

    print(f"Wrote curated to {args.curated_prefix}")

if __name__ == "__main__":
    main()
