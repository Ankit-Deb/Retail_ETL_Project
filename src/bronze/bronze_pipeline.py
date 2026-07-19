from pathlib import Path

from pyspark.sql.functions import current_timestamp

from common.file_reader import read_csv


def run_bronze_pipeline(spark, config, dataset):

    raw_path = (
    Path(config["paths"]["raw"])
    / config["datasets"][dataset]["input"]
    )

    df = read_csv(spark, raw_path)

    df = df.withColumn(
        "ingestion_timestamp",
        current_timestamp()
    )

    bronze_path = (
    Path(config["paths"]["bronze"])
    / dataset
    )
    print(f"Writing {dataset} Bronze Layer...")
    (
        df.write 
        .mode("overwrite") 
        .parquet(str(bronze_path))
    )

    return df