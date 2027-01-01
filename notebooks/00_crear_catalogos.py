# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratorio 20 - Crear los catalogos del capitulo
# MAGIC
# MAGIC Crea `cierzo_ch20_dev` y `cierzo_ch20_pro`, cada uno con el schema `silver`.
# MAGIC Se detiene sin tocar nada si falta la base comun o si queda algun catalogo `cierzo_ch*`.
# COMMAND ----------
CATALOGOS = ["cierzo_ch20_dev", "cierzo_ch20_pro"]
existentes = {fila["catalog"] for fila in spark.sql("SHOW CATALOGS").collect()}
# Comprobacion de la base comun: el bootstrap del libro debe haberse ejecutado.
if "cierzo_dev" not in existentes:
    raise RuntimeError("Falta el catalogo cierzo_dev: ejecuta antes el notebook 00_bootstrap del libro.")
# Guardian: cualquier catalogo cierzo_ch* es un resto de otro laboratorio y se revisa a mano.
restos = sorted(c for c in existentes if c.startswith("cierzo_ch"))
if restos:
    raise RuntimeError(f"Quedan catalogos de otro laboratorio: {restos}. Revisa su contenido antes de borrarlos; este notebook no los toca.")
# COMMAND ----------
for catalogo in CATALOGOS:
    spark.sql(f"CREATE CATALOG {catalogo} COMMENT 'Laboratorio del capitulo 20 - desechable'")
    spark.sql(f"CREATE SCHEMA {catalogo}.silver COMMENT 'Salida del job viajes_job'")
    print("creado", catalogo)
# COMMAND ----------
creados = sorted(r["catalog"] for r in spark.sql("SHOW CATALOGS LIKE 'cierzo_ch20*'").collect())
assert creados == CATALOGOS, creados
display(spark.sql("SHOW SCHEMAS IN cierzo_ch20_dev"))