import pytest

from cierzo_ch20.reglas import clasificar_duracion

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "minutos, esperado",
    [(0, "corto"), (9, "corto"), (10, "medio"), (29, "medio"), (30, "largo"), (120, "largo")],
)
def test_clasificar_duracion(minutos, esperado):
    assert clasificar_duracion(minutos) == esperado


def test_duracion_negativa_es_un_error():
    with pytest.raises(ValueError):
        clasificar_duracion(-1)