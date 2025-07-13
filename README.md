# orchardgleam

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
