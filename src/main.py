from common.spark_session import create_spark_session
from common.config import load_config
from bronze.bronze_pipeline import run_bronze_pipeline


def main():
    print("=" * 50)
    print("Retail ETL Pipeline Started")
    print("=" * 50)

    spark = create_spark_session()
    config = load_config()

    for dataset in config["datasets"]:
        run_bronze_pipeline(
            spark,
            config,
            dataset
        )

    spark.stop()

    print("Spark Session Closed")


if __name__ == "__main__":
    main()