# Laboratorio del capítulo 20 · proyecto `cierzo_ch20`

Un proyecto Python empaquetado como wheel y descrito con un bundle de dos targets:
`dev` escribe en el catálogo `cierzo_ch20_dev` y `prod` en `cierzo_ch20_pro`.

## Estructura

- `databricks.yml`: el bundle, las exclusiones de sincronización, la construcción del wheel, las variables y los targets.
- `resources/viajes_job.yml`: el job, con la tarea `transformar` y la tarea puerta `puerta`.
- `setup.py` y `pyproject.toml`: el paquete y la configuración de pytest.
- `src/cierzo_ch20/`: `reglas.py` (Python puro), `transformaciones.py` (Spark) y `trabajos.py` (puntos de entrada).
- `tests/unit/`: pruebas sin Spark. `tests/integration/`: pruebas con Databricks Connect.
- `notebooks/`: crear y borrar los catálogos. Se importan al workspace y no se despliegan.
- `.github/workflows/`: integración y despliegue con GitHub Actions.

## Antes de empezar

Sustituye en `databricks.yml` la URL del workspace y tu correo (paso 0 del laboratorio).
El entorno virtual de Python va fuera de esta carpeta.

Cambio para probar la actualizacion manual del Git folder.
