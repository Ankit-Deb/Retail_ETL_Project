from pyspark.sql import SparkSession

def create_spark_session():

    spark= (
        SparkSession.builder
        .appName("Retail_ETL_Project")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    return spark