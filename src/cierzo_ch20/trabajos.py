"""Puntos de entrada del job: se invocan como tareas python_wheel_task."""
import argparse
import json
import sys

from databricks.connect import DatabricksSession

from cierzo_ch20.transformaciones import FILAS_SINTETICAS, con_categoria, viajes_sinteticos


def _catalogo() -> str:
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalogo", required=True)
    return parser.parse_args().catalogo


def transformar() -> None:
    catalogo = _catalogo()
    spark = DatabricksSession.builder.getOrCreate()
    destino = f"{catalogo}.silver.viajes_demo"
    df = con_categoria(viajes_sinteticos(spark))
    df.write.mode("overwrite").saveAsTable(destino)
    print(json.dumps({"tabla": destino, "filas": df.count()}))


def verificar() -> None:
    """Tarea puerta: falla si la tabla no tiene el contenido esperado."""
    catalogo = _catalogo()
    spark = DatabricksSession.builder.getOrCreate()
    destino = f"{catalogo}.silver.viajes_demo"
    filas = spark.table(destino).count()
    categorias = sorted(
        r["categoria"] for r in spark.table(destino).select("categoria").distinct().collect()
    )
    ok = filas == FILAS_SINTETICAS and categorias == ["corto", "largo", "medio"]
    print(json.dumps({"tabla": destino, "filas": filas, "categorias": categorias, "ok": ok}))
    if not ok:
        sys.exit(1)