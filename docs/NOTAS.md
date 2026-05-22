# Notas de diseno

Todas las funciones aceptan `hoy` como argumento. Un modulo que
llama a `date.today()` por dentro no se puede probar sin trampas, y una edad
mal contada solo se ve el dia del cumpleanos.

Los nacidos el 29 de febrero cumplen el 1 de marzo. Es una decision
y no una verdad: la ley cambia segun el pais, pero hay que elegir una para que
`dias_para()` devuelva algo.

Los cortes de `tramos()` son abiertos por arriba: el ultimo sale
como "65+" porque no hay edad maxima razonable que ponerle.
