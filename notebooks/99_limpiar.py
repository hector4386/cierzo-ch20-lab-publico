# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratorio 20 - Limpieza
# MAGIC
# MAGIC Orden: primero `databricks bundle destroy` de los dos targets; despues este notebook.
# MAGIC Un job cuyo catalogo ya no existe sigue vivo y falla en su siguiente ejecucion.
# COMMAND ----------
dbutils.widgets.dropdown("confirmar", "no", ["no", "si"], "Borrar los catalogos del laboratorio")
CATALOGOS = ["cierzo_ch20_dev", "cierzo_ch20_pro"]
# COMMAND ----------
if dbutils.widgets.get("confirmar") != "si":
    print("No se borra nada. Cambia el widget 'confirmar' a 'si' para continuar.")
else:
    for catalogo in CATALOGOS:
        spark.sql(f"DROP CATALOG IF EXISTS {catalogo} CASCADE")
        print("borrado", catalogo)
    quedan = [r["catalog"] for r in spark.sql("SHOW CATALOGS LIKE 'cierzo_ch20*'").collect()]
    assert quedan == [], quedan
    print("comprobado: no queda ningun catalogo cierzo_ch20*")