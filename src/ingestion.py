from pyspark.sql import DataFrame
from pyspark.sql import SparkSession


def read_csv(spark: SparkSession, path: str, header: bool = True, infer_schema: bool = True) -> DataFrame:
    """
    Lê um arquivo CSV e retorna um DataFrame.

    Parâmetros:
    ----------
    spark : SparkSession
    path : str
        Caminho do arquivo
    header : bool
        Se o CSV possui cabeçalho
    infer_schema : bool
        Inferir automaticamente os tipos

    Retorno:
    -------
    DataFrame
    """

    df = (
        spark.read
        .format("csv")
        .option("header", header)
        .option("inferSchema", infer_schema)
        .load(path)
    )

    return df


def read_parquet(spark: SparkSession, path: str) -> DataFrame:
    """
    Lê arquivos no formato Parquet.
    """

    return spark.read.parquet(path)