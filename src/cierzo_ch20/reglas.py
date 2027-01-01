"""Reglas de negocio puras: no importan Spark, se prueban sin workspace."""
UMBRAL_CORTO = 10
UMBRAL_LARGO = 30


def clasificar_duracion(minutos: int) -> str:
    """Devuelve 'corto', 'medio' o 'largo' segun la duracion de un viaje en minutos."""
    if minutos < 0:
        raise ValueError(f"duracion negativa: {minutos}")
    if minutos < UMBRAL_CORTO:
        return "corto"
    if minutos < UMBRAL_LARGO:
        return "medio"
    return "largo"