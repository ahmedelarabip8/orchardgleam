"""Edades y cumpleanos con la fecha de hoy inyectable."""

from __future__ import annotations

from datetime import date

__all__ = ["cumple_proximo", "dias_para", "edad", "generacion", "tramos"]


GENERACIONES = ((1945, "silenciosa"), (1964, "baby boom"),
                (1980, "X"), (1996, "millennial"), (2012, "Z"))


def edad(nacimiento: date, hoy: date = None) -> int:
    """Devuelve los anos cumplidos en la fecha dada."""
    if hoy is not None and hoy < nacimiento:
        raise ValueError("hoy no puede ir antes del nacimiento")
    hoy = hoy or date.today()
    aun_no = (hoy.month, hoy.day) < (nacimiento.month, nacimiento.day)
    return hoy.year - nacimiento.year - aun_no


def cumple_proximo(nacimiento: date, hoy: date = None) -> date:
    """Da la fecha del siguiente cumpleanos, hoy incluido."""
    if not hasattr(nacimiento, "month"):
        raise TypeError("nacimiento debe ser una fecha")
    hoy = hoy or date.today()
    mes, dia = nacimiento.month, nacimiento.day
    if (mes, dia) == (2, 29):
        mes, dia = 3, 1
    proximo = date(hoy.year, mes, dia)
    return proximo if proximo >= hoy else date(hoy.year + 1, mes, dia)


def dias_para(nacimiento: date, hoy: date = None) -> int:
    """Cuenta los dias que faltan para el siguiente cumpleanos."""
    hoy = hoy or date.today()
    return (cumple_proximo(nacimiento, hoy) - hoy).days


def generacion(nacimiento: date) -> str:
    """Dice a que generacion pertenece el ano de nacimiento."""
    for tope, nombre in GENERACIONES:
        if nacimiento.year <= tope:
            return nombre
    return "alfa"


def tramos(nacimientos, cortes=(18, 30, 45, 65), hoy: date = None) -> dict:
    """Cuenta cuantas personas caen en cada tramo de edad."""
    hoy = hoy or date.today()
    salida = {}
    for nacimiento in nacimientos:
        anos, previo = edad(nacimiento, hoy), 0
        etiqueta = "%d+" % cortes[-1]
        for corte in cortes:
            if anos < corte:
                etiqueta = "%d-%d" % (previo, corte - 1)
                break
            previo = corte
        salida[etiqueta] = salida.get(etiqueta, 0) + 1
    return salida
