from pyspark.sql import DataFrame


def write_delta(df: DataFrame, path: str, mode: str = "overwrite"):
    """
    Escreve um DataFrame no formato Delta.

    Parâmetros:
    ----------
    df : DataFrame
    path : str
        Caminho destino
    mode : str
        overwrite | append
    """

    (
        df.write
        .format("delta")
        .mode(mode)
        .save(path)
    )


def read_delta(spark, path: str) -> DataFrame:
    """
    Lê uma tabela Delta.
    """

    return spark.read.format("delta").load(path)


def upsert_delta(spark, df: DataFrame, path: str, condition: str):
    """
    Realiza um MERGE (UPSERT) em uma tabela Delta.

    IMPORTANTE: requer Delta Lake habilitado.

    Parâmetros:
    ----------
    df : DataFrame origem
    path : caminho da tabela Delta
    condition : condição de merge (ex: "target.id = source.id")
    """

    from delta.tables import DeltaTable

    delta_table = DeltaTable.forPath(spark, path)

    (
        delta_table.alias("target")
        .merge(
            df.alias("source"),
            condition
        )
        .whenMatchedUpdateAll()
        .whenNotMatchedInsertAll()
        .execute()
    )