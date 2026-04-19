from pyspark.sql import DataFrame
from pyspark.sql.functions import col


def select_columns(df: DataFrame, columns: list) -> DataFrame:
    """
    Seleciona colunas específicas do DataFrame.
    """

    return df.select(*columns)


def filter_data(df: DataFrame, condition: str) -> DataFrame:
    """
    Aplica filtro no DataFrame.

    Exemplo:
    condition = "idade > 18"
    """

    return df.filter(condition)


def rename_column(df: DataFrame, old_name: str, new_name: str) -> DataFrame:
    """
    Renomeia uma coluna.
    """

    return df.withColumnRenamed(old_name, new_name)


def cast_column(df: DataFrame, column_name: str, new_type: str) -> DataFrame:
    """
    Converte o tipo de uma coluna.

    Exemplo:
    new_type = "int"
    """

    return df.withColumn(column_name, col(column_name).cast(new_type))