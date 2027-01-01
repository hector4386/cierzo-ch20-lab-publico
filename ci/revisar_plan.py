"""Revisa un plan de `databricks bundle plan -o json` y falla si necesita una revision humana."""
import json
import sys

ACCIONES_PERMITIDAS = {"skip", "create", "update"}

ruta = sys.argv[1] if len(sys.argv) > 1 else "plan.json"
with open(ruta, encoding="utf-8-sig") as f:
    plan = json.load(f)["plan"]

avisos = []
for recurso, detalle in plan.items():
    accion = detalle.get("action")
    if accion not in ACCIONES_PERMITIDAS:
        avisos.append(f"{recurso}: accion '{accion}' no permitida sin revision")
    for campo, cambio in detalle.get("changes", {}).items():
        if cambio.get("action") != "update":
            continue
        if "new" not in cambio:
            avisos.append(f"{recurso}: '{campo}' se quito del YAML y volvera a su valor por defecto "
                          f"(ahora vale {cambio.get('remote')})")
        elif cambio.get("remote") != cambio.get("old"):
            avisos.append(f"{recurso}: '{campo}' se cambio fuera del bundle "
                          f"({cambio.get('old')} -> {cambio.get('remote')}); el despliegue lo devolvera a {cambio.get('new')}")

for aviso in avisos:
    print(aviso)
print(f"{len(avisos)} aviso(s)")
sys.exit(1 if avisos else 0)