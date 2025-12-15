from datetime import date

import pytest

from edades import (GENERACIONES, cumple_proximo, dias_para, edad, generacion,
                    tramos)


def test_edad():
    assert edad(date(1990, 3, 15), date(2024, 3, 14)) == 33


def test_edad_el_mismo_dia_del_cumple():
    assert edad(date(1990, 3, 15), date(2024, 3, 15)) == 34


def test_edad_fecha_imposible():
    with pytest.raises(ValueError):
        edad(date(2024, 3, 15), date(1990, 3, 15))


def test_cumple_proximo():
    salida = cumple_proximo(date(1990, 3, 15), date(2024, 3, 16))
    assert salida == date(2025, 3, 15)


def test_cumple_proximo_del_29_de_febrero():
    salida = cumple_proximo(date(1992, 2, 29), date(2025, 1, 1))
    assert salida == date(2025, 3, 1)


def test_cumple_proximo_tipo():
    with pytest.raises(TypeError):
        cumple_proximo("1990-03-15")


def test_dias_para():
    assert dias_para(date(1990, 3, 15), date(2024, 3, 10)) == 5


def test_dias_para_el_mismo_dia():
    assert dias_para(date(1990, 3, 15), date(2024, 3, 15)) == 0


def test_generacion():
    assert generacion(date(1990, 1, 1)) == "millennial"


def test_generacion_la_mas_nueva():
    assert generacion(date(2020, 1, 1)) == "alfa"
    assert generacion(date(1940, 1, 1)) == GENERACIONES[0][1]


def test_tramos():
    gente = [date(2010, 1, 1), date(1990, 1, 1)]
    assert tramos(gente, hoy=date(2024, 1, 1)) == {"0-17": 1, "30-44": 1}


def test_tramos_el_ultimo_es_abierto():
    gente = [date(1940, 1, 1)]
    assert tramos(gente, hoy=date(2024, 1, 1)) == {"65+": 1}
