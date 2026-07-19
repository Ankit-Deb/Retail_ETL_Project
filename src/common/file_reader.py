
def read_csv(spark, file_path):
    """
    Reads a CSV file and returns a Spark DataFrame.
    """

    df = (
        spark.read
        .format("csv")
        .option("header", True)
        .load(str(file_path))
    )

    return df