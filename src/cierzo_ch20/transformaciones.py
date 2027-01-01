"""Transformaciones con Spark. Reciben y devuelven DataFrames: no abren sesiones."""
import pyspark.sql.functions as F
from pyspark.sql import DataFrame, SparkSession

from cierzo_ch20.reglas import UMBRAL_CORTO, UMBRAL_LARGO

FILAS_SINTETICAS = 100


def viajes_sinteticos(spark: SparkSession, filas: int = FILAS_SINTETICAS) -> DataFrame:
    """Viajes deterministas: duraciones entre 1 y 55 minutos."""
    return spark.range(filas).select(
        F.col("id").cast("int").alias("viaje_id"),
        ((F.col("id") * 7) % 55 + 1).cast("int").alias("duracion_min"),
    )


def con_categoria(df: DataFrame) -> DataFrame:
    """Anade la columna 'categoria' con las mismas reglas que reglas.clasificar_duracion."""
    return df.withColumn(
        "categoria",
        F.when(F.col("duracion_min") < UMBRAL_CORTO, "corto")
        .when(F.col("duracion_min") < UMBRAL_LARGO, "medio")
        .otherwise("largo"),
    )