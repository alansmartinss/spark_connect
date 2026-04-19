from pyspark.sql import SparkSession


def get_spark_session(app_name: str = "SparkApp") -> SparkSession:
    """
    Cria e retorna uma SparkSession.

    Parâmetros:
    ----------
    app_name : str
        Nome da aplicação Spark (aparece no Spark UI)

    Retorno:
    -------
    SparkSession
    """

    spark = (
        SparkSession.builder
        .appName(app_name)
        # Configurações importantes podem ser adicionadas aqui
        # .config("spark.sql.shuffle.partitions", "200")
        # .config("spark.databricks.delta.preview.enabled", "true")
        .getOrCreate()
    )

    return spark