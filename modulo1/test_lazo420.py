import pytest
from lazo420 import ma_a_porcentaje, clasificar_lectura


def test_ma_a_porcentaje_valores_nominales():
    assert ma_a_porcentaje(4.0) == 0.0
    assert ma_a_porcentaje(12.0) == 50.0
    assert ma_a_porcentaje(20.0) == 100.0


def test_ma_a_porcentaje_fuera_de_rango_fisico():
    with pytest.raises(ValueError):
        ma_a_porcentaje(-3.0)
    with pytest.raises(ValueError):
        ma_a_porcentaje(26.0)


def test_ma_a_porcentaje_tipo_invalido():
    with pytest.raises(TypeError):
        ma_a_porcentaje("12.0")
    with pytest.raises(TypeError):
        ma_a_porcentaje(None)
    with pytest.raises(TypeError):
        ma_a_porcentaje(True)


def test_clasificar_lectura():
    assert clasificar_lectura(3.2) == "FALLA: Lazo abierto / bajo rango"
    assert clasificar_lectura(12.0) == "OK"
    assert clasificar_lectura(21.5) == "FALLA: Sobrecorriente / fuera de rango"
