# Notas de diseno

Todas las funciones aceptan `hoy` como argumento. Un modulo que
llama a `date.today()` por dentro no se puede probar sin trampas, y una edad
mal contada solo se ve el dia del cumpleanos.
