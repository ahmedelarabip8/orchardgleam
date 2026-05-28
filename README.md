# orchardgleam

![tests](https://github.com/ahmedelarabip8/orchardgleam/actions/workflows/tests.yml/badge.svg)

Calcula edades, cumpleanos y tramos desde fechas de nacimiento.

## Uso

```python
from datetime import date

from edades import edad

edad(date(1990, 3, 15), date(2024, 3, 14))  # 33
```

## Estructura

```
edades.py  modulo principal
tests/     tests con pytest
docs/      notas de diseno
```

## API

| funcion | que devuelve |
| --- | --- |
| `edad(nacimiento, hoy)` | los anos cumplidos en la fecha dada |
| `cumple_proximo(nacimiento, hoy)` | la fecha del siguiente cumpleanos, contando hoy |
| `dias_para(nacimiento, hoy)` | los dias que faltan para el siguiente cumpleanos |
| `generacion(nacimiento)` | el nombre de la generacion de ese ano de nacimiento |
| `tramos(nacimientos, cortes, hoy)` | cuantas personas caen en cada tramo de edad |

## Medir

El banco de pruebas vive en `bench/` y se lanza como modulo, siempre desde la raiz del repo:

```
python -m bench.medir
```
