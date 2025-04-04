from datetime import date

import pytest

from edades import edad


def test_edad():
    assert edad(date(1990, 3, 15), date(2024, 3, 14)) == 33


def test_edad_el_mismo_dia_del_cumple():
    assert edad(date(1990, 3, 15), date(2024, 3, 15)) == 34


def test_edad_fecha_imposible():
    with pytest.raises(ValueError):
        edad(date(2024, 3, 15), date(1990, 3, 15))
