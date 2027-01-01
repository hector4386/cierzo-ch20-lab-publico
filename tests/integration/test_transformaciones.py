import pytest
from pyspark.testing import assertDataFrameEqual

from cierzo_ch20.transformaciones import FILAS_SINTETICAS, con_categoria, viajes_sinteticos

pytestmark = pytest.mark.integration


def test_con_categoria_clasifica_los_limites(spark):
    entrada = spark.createDataFrame(
        [(1, 9), (2, 10), (3, 29), (4, 30)], "viaje_id INT, duracion_min INT"
    )
    esperado = spark.createDataFrame(
        [(1, 9, "corto"), (2, 10, "medio"), (3, 29, "medio"), (4, 30, "largo")],
        "viaje_id INT, duracion_min INT, categoria STRING",
    )
    assertDataFrameEqual(con_categoria(entrada), esperado)


def test_viajes_sinteticos_tiene_las_filas_y_las_tres_categorias(spark):
    df = con_categoria(viajes_sinteticos(spark))
    assert df.count() == FILAS_SINTETICAS
    categorias = sorted(r["categoria"] for r in df.select("categoria").distinct().collect())
    assert categorias == ["corto", "largo", "medio"]