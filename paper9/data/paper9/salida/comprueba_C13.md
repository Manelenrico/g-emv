## Comprobación dos: la ilusión de la v4 tiene el tamaño de la v2

Partida corta de H2 (normal 30201, 2 días): 400 fotos de opciones de mirar valoradas. La suma de las tres filas frente a la ilusión de la v2: diferencia mayor **2.78e-17**. Fotos con la fila de la v2 sin partir: 0.

| turno | criatura | opción | c | t | g | reparto (cuerpo · recursos · vínculo) | filas | suma | v2 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | D1 | mirar_bosque | 0,0000 | 1,0000 | 0,0056 | 0,150 · 0,697 · 0,154 | 0,0287 · 0,1336 · 0,0295 | 0,1917 | 0,1917 |
| 3 | B1 | mirar_bosque | 0,0000 | 0,0872 | 0,0056 | 0,147 · 0,664 · 0,189 | 0,0007 · 0,0030 · 0,0008 | 0,0045 | 0,0045 |
| 3 | C2 | mirar_bosque | 0,0000 | 0,0872 | 0,0056 | 0,147 · 0,664 · 0,189 | 0,0008 · 0,0038 · 0,0011 | 0,0057 | 0,0057 |
| 3 | D2 | mirar_bosque | 0,0000 | 0,0872 | 0,0056 | 0,147 · 0,664 · 0,189 | 0,0008 · 0,0037 · 0,0011 | 0,0056 | 0,0056 |
| 4 | A1 | mirar_bosque | 0,0000 | 0,0870 | 0,0056 | 0,147 · 0,664 · 0,189 | 0,0010 · 0,0046 · 0,0013 | 0,0069 | 0,0069 |
| 19 | A1 | mirar_bosque | 0,0000 | 0,0851 | 0,0056 | 0,147 · 0,663 · 0,190 | 0,0157 · 0,0709 · 0,0203 | 0,1070 | 0,1070 |
| 24 | A2 | mirar_bosque | 0,0000 | 0,0847 | 0,0056 | 0,147 · 0,663 · 0,190 | 0,0004 · 0,0017 · 0,0005 | 0,0026 | 0,0026 |
| 25 | B2 | mirar_bosque | 0,0000 | 0,0847 | 0,0056 | 0,147 · 0,663 · 0,190 | 0,0195 · 0,0882 · 0,0253 | 0,1331 | 0,1331 |
| 27 | D1 | mirar_salvaje | 0,0000 | 0,0843 | 0,0056 | 0,147 · 0,663 · 0,190 | 0,0262 · 0,1183 · 0,0340 | 0,1785 | 0,1785 |
| 41 | A2 | mirar_bosque | 0,0000 | 0,0830 | 0,0056 | 0,147 · 0,662 · 0,191 | 0,0026 · 0,0115 · 0,0033 | 0,0174 | 0,0174 |

## Comprobaciones tres a cinco: la partida de H2 de la sequía 30201, 40 días (`partidas_C13_prueba/RG69rvozH2_sequia+sabores_s30201_d40`)

Diez decisiones de mirar de esta partida (las primeras, por criatura):

| turno | criatura | zona | c | t | g | manda | reparto | ilusión | amenaza | desilusión | racha | confianza |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | A1 | bosque | 0,0000 | 0,0870 | 0,0056 | tener | 0,147 · 0,664 · 0,189 | 0,0069 | 0,00 | 0,0000 | 0 | 1,000 |
| 19 | A1 | bosque | 0,0000 | 0,0851 | 0,0056 | tener | 0,147 · 0,663 · 0,190 | 0,1070 | 0,00 | 0,0017 | 1 | 0,700 |
| 124 | A1 | salvaje | 0,0000 | 0,0907 | 0,0065 | tener | 0,147 · 0,660 · 0,194 | 0,1832 | 0,00 | 0,0240 | 2 | 0,490 |
| 474 | A1 | bosque | 0,0000 | 0,0819 | 0,0073 | tener | 0,146 · 0,651 · 0,203 | 0,0992 | 0,00 | 0,0000 | 0 | 1,000 |
| 480 | A1 | bosque | 0,0000 | 0,0905 | 0,0073 | tener | 0,146 · 0,655 · 0,198 | 0,1188 | 0,00 | 0,0000 | 0 | 1,000 |
| 520 | A1 | salvaje | 0,0000 | 0,1112 | 0,0073 | tener | 0,147 · 0,663 · 0,190 | 0,1258 | 0,00 | 0,0280 | 1 | 0,700 |
| 576 | A1 | salvaje | 0,0000 | 0,1214 | 0,0074 | tener | 0,147 · 0,666 · 0,187 | 0,1289 | 0,00 | 0,0543 | 2 | 0,490 |
| 584 | A1 | bosque | 0,0000 | 0,1200 | 0,0074 | tener | 0,147 · 0,665 · 0,188 | 0,0000 | 1,00 | 0,0857 | 3 | 0,343 |
| 804 | A1 | salvaje | 0,0000 | 0,1330 | 0,0070 | tener | 0,147 · 0,670 · 0,183 | 0,0000 | 0,00 | 0,0586 | 4 | 0,240 |
| 812 | A1 | bosque | 0,0000 | 0,1316 | 0,0070 | tener | 0,147 · 0,670 · 0,183 | 0,1135 | 0,00 | 0,0578 | 5 | 0,168 |

### Comprobación tres: tres viajes vacíos seguidos (A1)

| sale | vuelve (decisión siguiente) | zona | ilusión al salir | desilusión que nace | desilusión sumada después | racha | confianza | alivio en la siguiente foto de mirar |
|---|---|---|---|---|---|---|---|---|
| 4 | 13 | bosque | 0,0069 | 0,0017 | 0,0017 | 1 | 0,700 | 0,0012 |
| 19 | 26 | bosque | 0,1070 | 0,0267 | 0,0284 | 2 | 0,490 | 0,0118 |
| 124 | 132 | salvaje | 0,1832 | 0,0458 | 0,0694 | 3 | 0,343 | 0,0000 |

El hallazgo siguiente de A1: turno 194, 1 casilla(s) con fruta vista(s) por primera vez, de día. Enciende en lo sentido G-F-HAMBRE 0,0000, G-R-CARENCIA 0,0533 y S-DAR 0,0035 (la mitad de c, t y g de ese turno). Quita una desilusión sumada de 0,0624 (a 0) y una racha de 3 (a 0).

### Comprobación cuatro: lo más alto en la partida

- desilusión sumada: **0,1500** (tope 0,15): no pasa; en la serie de cada 20 turnos, 0,1492;
- c 2,0458, t 1,0000, g 0,0078; la ilusión al salir 0,2300; el alivio de la desilusión 0,0507; el premio pequeño 0,0364;
- esta pieza no apunta ninguna creencia (aprende_mirar del C11 va apagado).

### Comprobación cinco: en los turnos 0 y 1 no nace nada

- hallazgos en los turnos 0 y 1: 0; desilusiones nacidas: 0; premios: 0; la desilusión en el turno 0: [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0].
