from datetime import date

from edades import edad


def test_edad():
    assert edad(date(1990, 3, 15), date(2024, 3, 14)) == 33


def test_edad_el_mismo_dia_del_cumple():
    assert edad(date(1990, 3, 15), date(2024, 3, 15)) == 34
