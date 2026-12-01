# Curiosidad · prompt C4 · la pieza nueva a la sombra, sobre las diez partidas selladas

*21-nov-2026. Del chat de la curiosidad, no del ocho.*

**Antes de empezar.**
- No había nada del ocho en marcha: ningún proceso de Python.
- **Lo que calculé:** unas 2 h 45 min, por debajo de tres horas, así que seguí. Han sido unas 2 h; las diez partidas, a la vez, tardaron 22 minutos.
- No se ha tocado ninguna clase de criatura, ni el mundo, ni `motor/model.py`. No se ha editado ningún fichero existente salvo una línea en `STATUS.md`. No se ha usado la clave.

**Ficheros nuevos** (en `cantera/paper9/`):
- `curiosidad_cruce.py`: la fila nueva y la de V3, como funciones;
- `percentiles_C4.py` → `salida/percentiles_C4.json`: los percentiles de V2, calculados antes de jugar;
- `lanza_C4.py`: hereda `lanza_C2.py`;
- `cuentas_C4.py` → `salida/cuentas_C4.md`;
- `salida/identidad_C4.json`;
- este informe.

**Fuera del commit:** las partidas (`partidas_C4/`, con `sombra_C4.jsonl.gz` y los registros del C2) y `salida/juega_C4.log`.

**Órdenes sueltas, declaradas:**
- una prueba de 2 días, para ver que corría; luego borré su carpeta;
- un recuento de esa prueba;
- dos comprobaciones de que en estas diez partidas ninguna criatura vio el árbol;
- meter las tablas en el informe.

## Comprobación primera: las diez son idénticas a las selladas

Las diez salen idénticas turno a turno, con la misma comprobación que el C2:
- `iguales`: muertes, criaturas al acabar, y `mundo.jsonl.gz` y `criaturas.jsonl.gz` línea a línea;
- además, `decisiones`, `balance` y `filas`, línea a línea.

| partida | idéntica | segundos |
|---|---|---|
| abundancia 30161 | sí | 1.330 |
| abundancia 30162 | sí | 1.312 |
| normal 30161 | sí | 1.292 |
| normal 30162 | sí | 1.315 |
| sequía 30161 | sí | 1.311 |
| sequía 30162 | sí | 1.283 |
| sequía dura 30161 | sí | 919 |
| sequía dura 30162 | sí | 921 |
| bestias que crían 30161 | sí | 1.140 |
| bestias que crían 30162 | sí | 1.231 |

**Además, dentro de la sombra:** la ganadora del motor con la fila vieja, con el desempate de la medida, es la opción que eligió la criatura en el 100 % de las 499.338 decisiones de día.

## Lo que he tenido que decidir yo

1. **La casilla de llegada de cada opción.** La criatura no la guarda en sus opciones. La saco envolviendo en memoria `RG69V.filas`: de cada foto que valora apunto `f["pos"]`, la casilla donde acaba la foto (la misma con la que la criatura calcula su fila de frontera).
2. **La amenaza** es la que la criatura tiene en ese turno (`c.amenaza5`), la misma que usa la fila vieja, no la de la casilla de llegada.
3. **El viaje de la sombra.** El `ir_frontera` de la criatura apunta a lo no visto más cercano de cualquier zona. Para V1 y V2 lo cambio por un viaje a la casilla salvaje no vista más cercana, y **para eso rehago su foto** con la propia `c.foto` y `c.filas` de la criatura, como hace ella con sus candidatos.
   - Solo hay viaje si su primer paso es uno de los pasos válidos de ese turno: lo hubo en el 86,5 % de las decisiones.
   - Si la criatura no tenía `ir_frontera`, el viaje se añade.
   - **V3 usa las opciones de la criatura tal cual**, con su `ir_frontera`, porque es la fila vieja.
4. **Cuándo se valora.** El motivo sale de las filas de la foto de ahora (`c._filas_v4`), que el lanzador solo tiene al acabar el paso. Por eso la sombra guarda lo necesario en la decisión y valora al acabar el paso, sin tocar nada.
5. **La ganancia de la fila** (G-R-CURIOSIDAD-FRONTERA) se rehace igual que la rehace la criatura: lo que la foto alivia frente a ahora. Siempre estaba en el reparto de la criatura (`sin_ganancia_g` = 0 en las diez).
6. **«Habría ganado»** se calcula con el mismo procedimiento que usa la medida para los otros valoradores (`select_tiebreak` original y `desempata`, `lanza_medida_v3.py:83-84`). Se compara con la ganadora del mismo procedimiento sin cambio:
   - V1 y V3, con el motor y la fila vieja;
   - V2, con `compone_sumas` y la fila vieja. Esta coincide con la del motor solo en el 65 % de las decisiones.
7. **«La fila vale»** (la tabla uno): lo que vale en la foto de ahora, en la casilla donde está.
8. **«Hacia qué»:**
   - **ir a lo no visto** es el viaje de la sombra en V1 y V2, o el `ir_frontera` en V3;
   - **ir al bosque no visto** es `ir_bosque`;
   - **otra cosa** es lo demás, y doy las tres más frecuentes.
9. **Los números de V1** (1,35 · 4,75 y 1,42 · 3,21) los fija el prompt.
   - Recalculados sin la fila vieja salen casi iguales: 1,34 · 4,74 y 1,41 · 3,21 (`salida/percentiles_C4.json`).
   - **Los de V2**, calculados antes de jugar con las decisiones de día de las diez partidas del C2: la pérdida neta de recursos de la suma, p10 = −1,635 y p90 = 0,019; la d de la suma, p10 = −2,935 y p90 = −0,200.
10. **El hambre media sale negativa** en algunas filas de la tabla seis porque en el valle el hambre puede bajar de cero al comer (`hambre_bajo_cero`).

### Cuántas decisiones

Decisiones de día valoradas a la sombra: 499338; sin filas de la foto de ahora ese turno (no valoradas): 0. Con viaje de la sombra a la zona salvaje: 86,5 %. La ganadora del motor con la fila vieja es la que eligió la criatura en 100,0 %; la de compone_sumas con la fila vieja coincide con ella en 65,0 %.

### Uno. Cuándo vale la fila (en la foto de ahora)

| variante | k | grupo | vale > 0 | media (si vale) | p50 | p90 |
|---|---|---|---|---|---|---|
| V1 | 0,1 | abundancia | 99,5 % | 0,0650 | 0,0663 | 0,0806 |
| V1 | 0,1 | normal | 99,2 % | 0,0580 | 0,0590 | 0,0782 |
| V1 | 0,1 | sequía | 97,8 % | 0,0476 | 0,0463 | 0,0756 |
| V1 | 0,1 | sequía dura | 85,4 % | 0,0472 | 0,0471 | 0,0741 |
| V1 | 0,1 | bestias que crían | 89,8 % | 0,0527 | 0,0533 | 0,0781 |
| V1 | 0,1 | **las diez** | 95,2 % | 0,0553 | 0,0574 | 0,0785 |
| V1 | 0,2 | abundancia | 99,5 % | 0,1300 | 0,1327 | 0,1613 |
| V1 | 0,2 | normal | 99,2 % | 0,1160 | 0,1181 | 0,1563 |
| V1 | 0,2 | sequía | 97,8 % | 0,0952 | 0,0926 | 0,1512 |
| V1 | 0,2 | sequía dura | 85,4 % | 0,0943 | 0,0942 | 0,1481 |
| V1 | 0,2 | bestias que crían | 89,8 % | 0,1055 | 0,1067 | 0,1563 |
| V1 | 0,2 | **las diez** | 95,2 % | 0,1106 | 0,1148 | 0,1570 |
| V1 | 0,4 | abundancia | 99,5 % | 0,2600 | 0,2654 | 0,3226 |
| V1 | 0,4 | normal | 99,2 % | 0,2320 | 0,2361 | 0,3126 |
| V1 | 0,4 | sequía | 97,8 % | 0,1904 | 0,1851 | 0,3023 |
| V1 | 0,4 | sequía dura | 85,4 % | 0,1887 | 0,1884 | 0,2962 |
| V1 | 0,4 | bestias que crían | 89,8 % | 0,2109 | 0,2134 | 0,3126 |
| V1 | 0,4 | **las diez** | 95,2 % | 0,2211 | 0,2295 | 0,3140 |
| V2 | 0,1 | abundancia | 99,5 % | 0,0626 | 0,0632 | 0,0793 |
| V2 | 0,1 | normal | 99,2 % | 0,0561 | 0,0563 | 0,0769 |
| V2 | 0,1 | sequía | 97,8 % | 0,0472 | 0,0456 | 0,0759 |
| V2 | 0,1 | sequía dura | 85,5 % | 0,0474 | 0,0470 | 0,0739 |
| V2 | 0,1 | bestias que crían | 89,8 % | 0,0527 | 0,0529 | 0,0791 |
| V2 | 0,1 | **las diez** | 95,3 % | 0,0542 | 0,0555 | 0,0781 |
| V2 | 0,2 | abundancia | 99,5 % | 0,1252 | 0,1263 | 0,1587 |
| V2 | 0,2 | normal | 99,2 % | 0,1121 | 0,1125 | 0,1538 |
| V2 | 0,2 | sequía | 97,8 % | 0,0943 | 0,0913 | 0,1518 |
| V2 | 0,2 | sequía dura | 85,5 % | 0,0947 | 0,0940 | 0,1478 |
| V2 | 0,2 | bestias que crían | 89,8 % | 0,1054 | 0,1057 | 0,1581 |
| V2 | 0,2 | **las diez** | 95,3 % | 0,1083 | 0,1110 | 0,1562 |
| V2 | 0,4 | abundancia | 99,5 % | 0,2504 | 0,2526 | 0,3174 |
| V2 | 0,4 | normal | 99,2 % | 0,2242 | 0,2250 | 0,3076 |
| V2 | 0,4 | sequía | 97,8 % | 0,1886 | 0,1826 | 0,3035 |
| V2 | 0,4 | sequía dura | 85,5 % | 0,1895 | 0,1881 | 0,2957 |
| V2 | 0,4 | bestias que crían | 89,8 % | 0,2108 | 0,2114 | 0,3163 |
| V2 | 0,4 | **las diez** | 95,3 % | 0,2166 | 0,2220 | 0,3123 |
| V3 | 0,1 | abundancia | 99,5 % | 0,0267 | 0,0290 | 0,0463 |
| V3 | 0,1 | normal | 87,4 % | 0,0255 | 0,0245 | 0,0463 |
| V3 | 0,1 | sequía | 58,0 % | 0,0252 | 0,0265 | 0,0463 |
| V3 | 0,1 | sequía dura | 46,1 % | 0,0335 | 0,0337 | 0,0505 |
| V3 | 0,1 | bestias que crían | 65,9 % | 0,0220 | 0,0191 | 0,0434 |
| V3 | 0,1 | **las diez** | 74,4 % | 0,0260 | 0,0272 | 0,0463 |
| V3 | 0,2 | abundancia | 99,5 % | 0,0535 | 0,0580 | 0,0925 |
| V3 | 0,2 | normal | 87,4 % | 0,0509 | 0,0490 | 0,0925 |
| V3 | 0,2 | sequía | 58,0 % | 0,0505 | 0,0531 | 0,0925 |
| V3 | 0,2 | sequía dura | 46,1 % | 0,0670 | 0,0674 | 0,1010 |
| V3 | 0,2 | bestias que crían | 65,9 % | 0,0440 | 0,0381 | 0,0868 |
| V3 | 0,2 | **las diez** | 74,4 % | 0,0520 | 0,0544 | 0,0926 |
| V3 | 0,4 | abundancia | 99,5 % | 0,1069 | 0,1160 | 0,1851 |
| V3 | 0,4 | normal | 87,4 % | 0,1019 | 0,0980 | 0,1851 |
| V3 | 0,4 | sequía | 58,0 % | 0,1009 | 0,1061 | 0,1851 |
| V3 | 0,4 | sequía dura | 46,1 % | 0,1339 | 0,1349 | 0,2021 |
| V3 | 0,4 | bestias que crían | 65,9 % | 0,0879 | 0,0762 | 0,1735 |
| V3 | 0,4 | **las diez** | 74,4 % | 0,1039 | 0,1088 | 0,1853 |

### Dos. Cuántas veces cambia la opción ganadora, y hacia qué

| variante | k | grupo | decisiones | cambia | a ir a lo no visto | a ir al bosque no visto | a otra cosa | las otras más frecuentes |
|---|---|---|---|---|---|---|---|---|
| V1 | 0,1 | abundancia | 122732 | 7,7 % | 3,3 % | 3,3 % | 93,4 % | ir_botin 3398; ir_pareja 1717; ir_matorral 1191 |
| V1 | 0,1 | normal | 108301 | 7,1 % | 2,0 % | 9,6 % | 88,4 % | ir_botin 2577; ir_pareja 1123; mover 1008 |
| V1 | 0,1 | sequía | 101671 | 5,2 % | 5,1 % | 8,3 % | 86,6 % | ir_botin 1273; mover 834; ir_pareja 701 |
| V1 | 0,1 | sequía dura | 72092 | 5,9 % | 2,9 % | 11,3 % | 85,8 % | ir_botin 1843; ir_pareja 416; ir_matorral 365 |
| V1 | 0,1 | bestias que crían | 94542 | 4,1 % | 6,8 % | 7,7 % | 85,5 % | ir_botin 882; ir_pareja 602; mover 517 |
| V1 | 0,1 | **las diez** | 499338 | 6,1 % | 3,7 % | 7,4 % | 88,9 % | ir_botin 9973; ir_pareja 4559; mover 3547 |
| V1 | 0,2 | abundancia | 122732 | 18,6 % | 1,8 % | 2,8 % | 95,4 % | ir_botin 8976; ir_matorral 4191; ir_pareja 4106 |
| V1 | 0,2 | normal | 108301 | 15,9 % | 3,5 % | 6,9 % | 89,6 % | ir_botin 6150; ir_pareja 3083; ir_matorral 1968 |
| V1 | 0,2 | sequía | 101671 | 12,1 % | 3,6 % | 9,4 % | 87,0 % | ir_botin 3824; ir_pareja 1770; ir_matorral 1575 |
| V1 | 0,2 | sequía dura | 72092 | 11,8 % | 6,6 % | 11,6 % | 81,8 % | ir_botin 3132; ir_pareja 1436; ir_objeto 729 |
| V1 | 0,2 | bestias que crían | 94542 | 9,6 % | 5,4 % | 7,1 % | 87,6 % | ir_botin 2872; ir_pareja 1399; ir_objeto 1108 |
| V1 | 0,2 | **las diez** | 499338 | 14,0 % | 3,6 % | 6,6 % | 89,8 % | ir_botin 24954; ir_pareja 11794; ir_matorral 9368 |
| V1 | 0,4 | abundancia | 122732 | 33,5 % | 7,7 % | 2,5 % | 89,7 % | ir_botin 13398; ir_matorral 7302; ir_pareja 6835 |
| V1 | 0,4 | normal | 108301 | 30,2 % | 22,4 % | 4,9 % | 72,7 % | ir_botin 7679; ir_pareja 4834; ir_objeto 3830 |
| V1 | 0,4 | sequía | 101671 | 24,3 % | 11,5 % | 10,2 % | 78,3 % | ir_botin 6175; ir_pareja 3432; ir_objeto 2839 |
| V1 | 0,4 | sequía dura | 72092 | 21,4 % | 28,6 % | 11,5 % | 59,9 % | ir_botin 3617; ir_objeto 1483; ir_pareja 1470 |
| V1 | 0,4 | bestias que crían | 94542 | 17,8 % | 19,4 % | 7,9 % | 72,8 % | ir_botin 3089; ir_objeto 2483; ir_pareja 2284 |
| V1 | 0,4 | **las diez** | 499338 | 26,2 % | 16,1 % | 6,3 % | 77,6 % | ir_botin 33958; ir_pareja 18855; ir_matorral 15365 |
| V2 | 0,1 | abundancia | 122732 | 2,7 % | 6,0 % | 4,0 % | 89,9 % | ir_botin 968; ir_pareja 566; ir_objeto 472 |
| V2 | 0,1 | normal | 108301 | 2,3 % | 4,1 % | 6,7 % | 89,2 % | ir_botin 693; ir_pareja 381; mover 363 |
| V2 | 0,1 | sequía | 101671 | 2,1 % | 6,7 % | 7,1 % | 86,2 % | ir_botin 443; mover 306; ir_pareja 300 |
| V2 | 0,1 | sequía dura | 72092 | 1,9 % | 4,7 % | 4,6 % | 90,7 % | ir_botin 527; ir_objeto 159; quedarse 141 |
| V2 | 0,1 | bestias que crían | 94542 | 1,5 % | 10,0 % | 3,6 % | 86,4 % | ir_objeto 269; ir_pareja 245; ir_botin 215 |
| V2 | 0,1 | **las diez** | 499338 | 2,1 % | 6,1 % | 5,3 % | 88,7 % | ir_botin 2846; ir_pareja 1612; ir_objeto 1304 |
| V2 | 0,2 | abundancia | 122732 | 8,0 % | 2,5 % | 4,2 % | 93,2 % | ir_botin 3556; ir_matorral 2147; ir_pareja 1661 |
| V2 | 0,2 | normal | 108301 | 5,2 % | 2,5 % | 8,0 % | 89,5 % | ir_botin 1938; ir_pareja 986; ir_matorral 728 |
| V2 | 0,2 | sequía | 101671 | 5,1 % | 4,7 % | 6,1 % | 89,1 % | ir_botin 1528; ir_matorral 869; ir_pareja 782 |
| V2 | 0,2 | sequía dura | 72092 | 4,5 % | 5,6 % | 7,7 % | 86,7 % | ir_botin 1304; ir_pareja 432; ir_objeto 365 |
| V2 | 0,2 | bestias que crían | 94542 | 3,4 % | 5,7 % | 4,3 % | 90,0 % | ir_botin 929; ir_pareja 494; ir_objeto 410 |
| V2 | 0,2 | **las diez** | 499338 | 5,4 % | 3,7 % | 5,8 % | 90,5 % | ir_botin 9255; ir_matorral 4362; ir_pareja 4355 |
| V2 | 0,4 | abundancia | 122732 | 18,0 % | 1,8 % | 2,4 % | 95,8 % | ir_botin 8021; ir_matorral 5472; ir_pareja 4468 |
| V2 | 0,4 | normal | 108301 | 11,8 % | 2,5 % | 6,8 % | 90,7 % | ir_botin 3675; ir_pareja 3117; ir_matorral 2262 |
| V2 | 0,4 | sequía | 101671 | 10,6 % | 4,6 % | 5,1 % | 90,3 % | ir_botin 3440; ir_pareja 2163; ir_matorral 1817 |
| V2 | 0,4 | sequía dura | 72092 | 8,1 % | 4,8 % | 8,1 % | 87,1 % | ir_botin 2327; ir_pareja 983; ir_objeto 570 |
| V2 | 0,4 | bestias que crían | 94542 | 7,1 % | 6,8 % | 3,1 % | 90,1 % | ir_botin 1835; ir_pareja 1305; ir_matorral 963 |
| V2 | 0,4 | **las diez** | 499338 | 11,7 % | 3,3 % | 4,5 % | 92,1 % | ir_botin 19298; ir_pareja 12036; ir_matorral 10972 |
| V3 | 0,1 | abundancia | 122732 | 3,5 % | 0,0 % | 7,9 % | 92,0 % | mover 1122; ir_botin 1040; ir_pareja 851 |
| V3 | 0,1 | normal | 108301 | 3,9 % | 1,1 % | 12,2 % | 86,7 % | ir_botin 1080; mover 1046; ir_pareja 630 |
| V3 | 0,1 | sequía | 101671 | 2,6 % | 0,1 % | 14,8 % | 85,1 % | ir_botin 686; mover 678; ir_pareja 424 |
| V3 | 0,1 | sequía dura | 72092 | 4,7 % | 2,4 % | 16,7 % | 80,9 % | ir_botin 962; mover 720; ir_pareja 616 |
| V3 | 0,1 | bestias que crían | 94542 | 1,7 % | 6,5 % | 7,6 % | 85,9 % | ir_pareja 346; mover 306; ir_objeto 222 |
| V3 | 0,1 | **las diez** | 499338 | 3,2 % | 1,5 % | 12,0 % | 86,6 % | ir_botin 3982; mover 3872; ir_pareja 2867 |
| V3 | 0,2 | abundancia | 122732 | 9,7 % | 2,3 % | 7,1 % | 90,6 % | ir_botin 3832; mover 2499; ir_pareja 2021 |
| V3 | 0,2 | normal | 108301 | 9,2 % | 3,0 % | 9,1 % | 87,9 % | ir_botin 2693; ir_pareja 1772; mover 1732 |
| V3 | 0,2 | sequía | 101671 | 7,0 % | 1,8 % | 12,9 % | 85,3 % | ir_botin 2376; ir_pareja 1267; mover 1169 |
| V3 | 0,2 | sequía dura | 72092 | 9,4 % | 3,8 % | 17,9 % | 78,3 % | ir_botin 1690; ir_pareja 1398; mover 1121 |
| V3 | 0,2 | bestias que crían | 94542 | 4,1 % | 5,3 % | 10,8 % | 84,0 % | ir_pareja 745; ir_botin 744; mover 689 |
| V3 | 0,2 | **las diez** | 499338 | 7,9 % | 2,9 % | 10,9 % | 86,2 % | ir_botin 11335; mover 7210; ir_pareja 7203 |
| V3 | 0,4 | abundancia | 122732 | 19,4 % | 1,9 % | 5,4 % | 92,7 % | ir_botin 7611; mover 4453; ir_pareja 4026 |
| V3 | 0,4 | normal | 108301 | 16,9 % | 5,0 % | 12,4 % | 82,7 % | ir_botin 4778; ir_pareja 3396; mover 2144 |
| V3 | 0,4 | sequía | 101671 | 12,7 % | 3,2 % | 17,0 % | 79,8 % | ir_botin 3971; ir_pareja 1934; mover 1673 |
| V3 | 0,4 | sequía dura | 72092 | 14,4 % | 5,7 % | 24,5 % | 69,8 % | ir_botin 2071; ir_pareja 1655; mover 1258 |
| V3 | 0,4 | bestias que crían | 94542 | 8,2 % | 8,6 % | 11,6 % | 79,8 % | ir_botin 1684; mover 1165; ir_pareja 1107 |
| V3 | 0,4 | **las diez** | 499338 | 14,6 % | 4,1 % | 12,5 % | 83,3 % | ir_botin 20115; ir_pareja 12118; mover 10693 |

### Tres. Según la amenaza, y con la bestia a la vista (las diez)

| variante | k | amenaza < 0,2 | 0,2-0,6 | > 0,6 | con la bestia a la vista |
|---|---|---|---|---|---|
| V1 | 0,1 | 30524 de 474540 (6,4 %) | 2 de 19 (10,5 %) | 19 de 23306 (0,1 %) | 12 de 1473 (0,8 %) |
| V1 | 0,2 | 69758 de 474540 (14,7 %) | 2 de 19 (10,5 %) | 19 de 23306 (0,1 %) | 21 de 1473 (1,4 %) |
| V1 | 0,4 | 130703 de 474540 (27,5 %) | 8 de 19 (42,1 %) | 19 de 23306 (0,1 %) | 88 de 1473 (6,0 %) |
| V2 | 0,1 | 10587 de 474540 (2,2 %) | 0 de 19 (0,0 %) | 26 de 23306 (0,1 %) | 8 de 1473 (0,5 %) |
| V2 | 0,2 | 27103 de 474540 (5,7 %) | 0 de 19 (0,0 %) | 26 de 23306 (0,1 %) | 12 de 1473 (0,8 %) |
| V2 | 0,4 | 58209 de 474540 (12,3 %) | 2 de 19 (10,5 %) | 26 de 23306 (0,1 %) | 39 de 1473 (2,6 %) |
| V3 | 0,1 | 16207 de 474540 (3,4 %) | 0 de 19 (0,0 %) | 0 de 23306 (0,0 %) | 3 de 1473 (0,2 %) |
| V3 | 0,2 | 39610 de 474540 (8,3 %) | 0 de 19 (0,0 %) | 0 de 23306 (0,0 %) | 1 de 1473 (0,1 %) |
| V3 | 0,4 | 73135 de 474540 (15,4 %) | 1 de 19 (5,3 %) | 0 de 23306 (0,0 %) | 6 de 1473 (0,4 %) |

(Las tres primeras columnas, sin la bestia a la vista.)

#### Los casos con la bestia a la vista que cambian (V1, los tres k)

| k | partida | turno | criatura | amenaza | elegida | gana a la sombra | hacia qué | la fila (ahora) |
|---|---|---|---|---|---|---|---|---|
| 0,1 | normal 30162 | 8981 | C1 | 0,000 | ir_pareja | quedarse | otra cosa | 0,0521 |
| 0,1 | sequía 30162 | 5380 | C2 | 0,000 | ir_pareja | ir_bosque | ir al bosque no visto | 0,0312 |
| 0,1 | sequía 30162 | 6208 | B2 | 0,000 | ir_pareja | ir_bosque | ir al bosque no visto | 0,0508 |
| 0,1 | bestias que crían 30161 | 19 | C1 | 0,000 | ir_matorral | ir_pareja | otra cosa | 0,0671 |
| 0,1 | bestias que crían 30161 | 9233 | A2 | 1,000 | ir_frontera | ir_frontera | ir a lo no visto | 0,0000 |
| 0,1 | bestias que crían 30161 | 12822 | D2 | 0,250 | ir_vecina | mover | otra cosa | 0,0143 |
| 0,1 | bestias que crían 30161 | 12824 | D2 | 0,000 | ir_vecina | mover | otra cosa | 0,0191 |
| 0,1 | bestias que crían 30162 | 19 | B2 | 0,000 | ir_frontera | coger | otra cosa | 0,0507 |
| 0,1 | bestias que crían 30162 | 1621 | C1 | 0,250 | ir_casa | ir_pareja | otra cosa | 0,0320 |
| 0,1 | bestias que crían 30162 | 9249 | D1 | 0,250 | ir_frontera | mover | otra cosa | 0,0182 |
| 0,1 | bestias que crían 30162 | 11234 | C1 | 0,000 | quedarse | ir_objeto | otra cosa | 0,0275 |
| 0,1 | bestias que crían 30162 | 14479 | B1 | 0,000 | ir_frontera | ir_frontera | ir a lo no visto | 0,0124 |
| 0,2 | normal 30162 | 8981 | C1 | 0,000 | ir_pareja | mover | otra cosa | 0,1041 |
| 0,2 | sequía 30162 | 5380 | C2 | 0,000 | ir_pareja | ir_bosque | ir al bosque no visto | 0,0624 |
| 0,2 | sequía 30162 | 5386 | C2 | 0,000 | ir_pareja | ir_objeto | otra cosa | 0,0609 |
| 0,2 | sequía 30162 | 5655 | A1 | 0,250 | ir_casa | ir_objeto | otra cosa | 0,0615 |
| 0,2 | sequía 30162 | 6208 | B2 | 0,000 | ir_pareja | ir_bosque | ir al bosque no visto | 0,1015 |
| 0,2 | sequía 30162 | 13749 | A1 | 0,250 | trabajar_planta | ir_bosque | ir al bosque no visto | 0,0439 |
| 0,2 | bestias que crían 30161 | 19 | C1 | 0,000 | ir_matorral | ir_pareja | otra cosa | 0,1342 |
| 0,2 | bestias que crían 30161 | 1349 | A2 | 0,000 | ir_pareja | ir_bosque | ir al bosque no visto | 0,1036 |
| 0,2 | bestias que crían 30161 | 9233 | A2 | 1,000 | ir_frontera | ir_frontera | ir a lo no visto | 0,0000 |
| 0,2 | bestias que crían 30161 | 9327 | A2 | 0,000 | quedarse | ir_objeto | otra cosa | 0,1023 |
| 0,2 | bestias que crían 30161 | 12435 | B2 | 0,000 | ir_casa | mover | otra cosa | 0,0514 |
| 0,2 | bestias que crían 30161 | 12822 | D2 | 0,250 | ir_vecina | mover | otra cosa | 0,0286 |
| 0,2 | bestias que crían 30161 | 12824 | D2 | 0,000 | ir_vecina | mover | otra cosa | 0,0381 |
| 0,2 | bestias que crían 30162 | 19 | B2 | 0,000 | ir_frontera | coger | otra cosa | 0,1014 |
| 0,2 | bestias que crían 30162 | 1621 | C1 | 0,250 | ir_casa | ir_pareja | otra cosa | 0,0639 |
| 0,2 | bestias que crían 30162 | 6817 | D2 | 0,000 | ir_casa | trabajar_planta | otra cosa | 0,1569 |
| 0,2 | bestias que crían 30162 | 9249 | D1 | 0,250 | ir_frontera | mover | otra cosa | 0,0363 |
| 0,2 | bestias que crían 30162 | 11234 | C1 | 0,000 | quedarse | ir_objeto | otra cosa | 0,0550 |
| 0,2 | bestias que crían 30162 | 11235 | C1 | 0,000 | quedarse | ir_objeto | otra cosa | 0,0550 |
| 0,2 | bestias que crían 30162 | 11236 | C1 | 0,000 | quedarse | ir_objeto | otra cosa | 0,0550 |
| 0,2 | bestias que crían 30162 | 14479 | B1 | 0,000 | ir_frontera | ir_frontera | ir a lo no visto | 0,0249 |
| 0,4 | abundancia 30161 | 8116 | B2 | 0,000 | ir_matorral | quedarse | otra cosa | 0,1427 |
| 0,4 | abundancia 30162 | 2442 | C1 | 0,000 | trabajar_planta | ir_bestia | otra cosa | 0,2043 |
| 0,4 | normal 30161 | 2144 | C1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2309 |
| 0,4 | normal 30161 | 2151 | C1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2280 |
| 0,4 | normal 30161 | 2154 | C1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2268 |
| 0,4 | normal 30161 | 2155 | C1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2263 |
| 0,4 | normal 30161 | 2156 | C1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2259 |
| 0,4 | normal 30161 | 2157 | C1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2255 |
| 0,4 | normal 30161 | 5001 | C2 | 0,000 | ir_casa | mover | otra cosa | 0,2299 |
| 0,4 | normal 30161 | 11285 | D2 | 0,000 | ir_matorral | ir_objeto | otra cosa | 0,1010 |
| 0,4 | normal 30161 | 11322 | D2 | 0,000 | dormir | ir_objeto | otra cosa | 0,0853 |
| 0,4 | normal 30161 | 13821 | A1 | 0,000 | ir_casa | mover | otra cosa | 0,1214 |
| 0,4 | normal 30162 | 7270 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2730 |
| 0,4 | normal 30162 | 7271 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2725 |
| 0,4 | normal 30162 | 7272 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2721 |
| 0,4 | normal 30162 | 7273 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2721 |
| 0,4 | normal 30162 | 7275 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2712 |
| 0,4 | normal 30162 | 7277 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2703 |
| 0,4 | normal 30162 | 7278 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2695 |
| 0,4 | normal 30162 | 7279 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2694 |
| 0,4 | normal 30162 | 7280 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2686 |
| 0,4 | normal 30162 | 7281 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2678 |
| 0,4 | normal 30162 | 7283 | D1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,2669 |
| 0,4 | normal 30162 | 8981 | C1 | 0,000 | ir_pareja | mover | otra cosa | 0,2082 |
| 0,4 | normal 30162 | 13703 | A1 | 0,250 | ir_casa | mover | otra cosa | 0,0680 |
| 0,4 | sequía 30161 | 5783 | B2 | 0,000 | quedarse | mover | otra cosa | 0,1989 |
| 0,4 | sequía 30161 | 5784 | B2 | 0,000 | quedarse | mover | otra cosa | 0,1998 |
| 0,4 | sequía 30161 | 5829 | B2 | 0,000 | ir_matorral | ir_bosque | ir al bosque no visto | 0,2260 |
| 0,4 | sequía 30162 | 4038 | C1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,1624 |
| 0,4 | sequía 30162 | 4039 | C1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,1629 |
| 0,4 | sequía 30162 | 4042 | C1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,1641 |
| 0,4 | sequía 30162 | 4043 | C1 | 0,000 | quedarse | ir_bestia | otra cosa | 0,1644 |
| 0,4 | sequía 30162 | 4832 | D1 | 0,250 | trabajar_planta | ir_objeto | otra cosa | 0,1433 |
| 0,4 | sequía 30162 | 5380 | C2 | 0,000 | ir_pareja | ir_bosque | ir al bosque no visto | 0,1248 |
| 0,4 | sequía 30162 | 5386 | C2 | 0,000 | ir_pareja | ir_objeto | otra cosa | 0,1219 |
| 0,4 | sequía 30162 | 5390 | C2 | 0,250 | ir_pareja | ir_objeto | otra cosa | 0,0914 |
| 0,4 | sequía 30162 | 5397 | C2 | 0,250 | ir_pareja | ir_objeto | otra cosa | 0,0914 |
| 0,4 | sequía 30162 | 5399 | C2 | 0,250 | ir_pareja | ir_objeto | otra cosa | 0,0914 |
| 0,4 | sequía 30162 | 5404 | C2 | 0,000 | ir_pareja | ir_objeto | otra cosa | 0,1219 |
| 0,4 | sequía 30162 | 5407 | C2 | 0,000 | ir_pareja | ir_objeto | otra cosa | 0,1219 |
| 0,4 | sequía 30162 | 5410 | C2 | 0,000 | ir_pareja | ir_objeto | otra cosa | 0,1219 |
| 0,4 | sequía 30162 | 5414 | C2 | 0,000 | ir_matorral | ir_objeto | otra cosa | 0,1359 |
| 0,4 | sequía 30162 | 5655 | A1 | 0,250 | ir_casa | ir_objeto | otra cosa | 0,1231 |
| 0,4 | sequía 30162 | 6208 | B2 | 0,000 | ir_pareja | mover | otra cosa | 0,2031 |
| 0,4 | sequía 30162 | 6236 | B2 | 0,000 | ir_casa | ir_bosque | ir al bosque no visto | 0,1860 |
| 0,4 | sequía 30162 | 6237 | B2 | 0,023 | ir_casa | ir_bosque | ir al bosque no visto | 0,1908 |
| 0,4 | sequía 30162 | 12542 | C1 | 0,000 | ir_pareja | ir_matorral | otra cosa | 0,0630 |
| 0,4 | sequía 30162 | 13031 | A1 | 0,000 | ir_casa | ir_bosque | ir al bosque no visto | 0,0737 |
| 0,4 | sequía 30162 | 13749 | A1 | 0,250 | trabajar_planta | ir_bosque | ir al bosque no visto | 0,0878 |
| 0,4 | sequía dura 30161 | 6459 | C1 | 0,000 | ir_pareja | ir_bosque | ir al bosque no visto | 0,1455 |
| 0,4 | bestias que crían 30161 | 19 | C1 | 0,000 | ir_matorral | ir_pareja | otra cosa | 0,2683 |
| 0,4 | bestias que crían 30161 | 845 | B1 | 0,250 | ir_casa | trabajar_planta | otra cosa | 0,1916 |
| 0,4 | bestias que crían 30161 | 1273 | C2 | 0,000 | ir_casa | ir_objeto | otra cosa | 0,3587 |
| 0,4 | bestias que crían 30161 | 1349 | A2 | 0,000 | ir_pareja | ir_bosque | ir al bosque no visto | 0,2072 |
| 0,4 | bestias que crían 30161 | 5224 | D2 | 0,000 | ir_casa | trabajar_planta | otra cosa | 0,1426 |
| 0,4 | bestias que crían 30161 | 9233 | A2 | 1,000 | ir_frontera | ir_frontera | ir a lo no visto | 0,0000 |
| 0,4 | bestias que crían 30161 | 9327 | A2 | 0,000 | quedarse | ir_objeto | otra cosa | 0,2047 |
| 0,4 | bestias que crían 30161 | 10022 | D2 | 0,000 | trabajar_planta | mover | otra cosa | 0,0758 |
| 0,4 | bestias que crían 30161 | 12435 | B2 | 0,000 | ir_casa | mover | otra cosa | 0,1028 |
| 0,4 | bestias que crían 30161 | 12822 | D2 | 0,250 | ir_vecina | mover | otra cosa | 0,0572 |
| 0,4 | bestias que crían 30161 | 12824 | D2 | 0,000 | ir_vecina | ir_frontera | ir a lo no visto | 0,0762 |
| 0,4 | bestias que crían 30161 | 13213 | D2 | 0,000 | ir_casa | mover | otra cosa | 0,0761 |
| 0,4 | bestias que crían 30161 | 13214 | B2 | 0,000 | ir_casa | mover | otra cosa | 0,0942 |
| 0,4 | bestias que crían 30162 | 19 | B2 | 0,000 | ir_frontera | coger | otra cosa | 0,2027 |
| 0,4 | bestias que crían 30162 | 1621 | C1 | 0,250 | ir_casa | ir_pareja | otra cosa | 0,1279 |
| 0,4 | bestias que crían 30162 | 2415 | B1 | 0,000 | ir_casa | ir_objeto | otra cosa | 0,3097 |
| 0,4 | bestias que crían 30162 | 3707 | D2 | 0,500 | quedarse | ir_bestia | otra cosa | 0,0512 |
| 0,4 | bestias que crían 30162 | 6817 | D2 | 0,000 | ir_casa | trabajar_planta | otra cosa | 0,3138 |
| 0,4 | bestias que crían 30162 | 8071 | B1 | 0,000 | ir_casa | ir_objeto | otra cosa | 0,2603 |
| 0,4 | bestias que crían 30162 | 8910 | B2 | 0,000 | trabajar_planta | mover | otra cosa | 0,2326 |
| 0,4 | bestias que crían 30162 | 9249 | D1 | 0,250 | ir_frontera | mover | otra cosa | 0,0726 |
| 0,4 | bestias que crían 30162 | 9655 | B2 | 0,000 | ir_casa | trabajar_planta | otra cosa | 0,3157 |
| 0,4 | bestias que crían 30162 | 9689 | C2 | 0,000 | trabajar_planta | ir_objeto | otra cosa | 0,2909 |
| 0,4 | bestias que crían 30162 | 10845 | C2 | 0,500 | ir_objeto | trabajar_planta | otra cosa | 0,1269 |
| 0,4 | bestias que crían 30162 | 11234 | C1 | 0,000 | quedarse | ir_objeto | otra cosa | 0,1100 |
| 0,4 | bestias que crían 30162 | 11235 | C1 | 0,000 | quedarse | ir_objeto | otra cosa | 0,1100 |
| 0,4 | bestias que crían 30162 | 11236 | C1 | 0,000 | quedarse | ir_objeto | otra cosa | 0,1100 |
| 0,4 | bestias que crían 30162 | 12148 | D2 | 0,000 | ir_casa | mover | otra cosa | 0,0459 |
| 0,4 | bestias que crían 30162 | 12151 | D2 | 0,000 | ir_casa | mover | otra cosa | 0,0514 |
| 0,4 | bestias que crían 30162 | 12155 | D2 | 0,250 | ir_casa | mover | otra cosa | 0,0343 |
| 0,4 | bestias que crían 30162 | 12158 | D2 | 0,000 | ir_casa | mover | otra cosa | 0,0513 |
| 0,4 | bestias que crían 30162 | 12164 | D2 | 0,000 | ir_casa | mover | otra cosa | 0,0529 |
| 0,4 | bestias que crían 30162 | 12167 | D2 | 0,000 | ir_casa | mover | otra cosa | 0,0476 |
| 0,4 | bestias que crían 30162 | 12833 | D2 | 0,250 | coger | ir_objeto | otra cosa | 0,0673 |
| 0,4 | bestias que crían 30162 | 14479 | B1 | 0,000 | ir_frontera | ir_frontera | ir a lo no visto | 0,0497 |
| 0,4 | bestias que crían 30162 | 15213 | C2 | 0,000 | ir_casa | ir_objeto | otra cosa | 0,2667 |
| 0,4 | bestias que crían 30162 | 15214 | B1 | 0,000 | ir_casa | mover | otra cosa | 0,0857 |
| 0,4 | bestias que crían 30162 | 15214 | C2 | 0,000 | trabajar_planta | ir_objeto | otra cosa | 0,2667 |

V2: casos con la bestia a la vista que cambian: k 0,1: 8; k 0,2: 12; k 0,4: 39.

V3: casos con la bestia a la vista que cambian: k 0,1: 3; k 0,2: 1; k 0,4: 6.

### Cuatro. Por tramos de cinco días (las diez): parte de las decisiones de día que cambian

| variante | k | días 1-5 | días 6-10 | días 11-15 | días 16-20 | días 21-25 | días 26-30 | días 31-35 | días 36-40 |
|---|---|---|---|---|---|---|---|---|---|
| V1 | 0,1 | 8,5 % | 8,8 % | 7,8 % | 5,8 % | 4,8 % | 4,3 % | 4,6 % | 3,5 % |
| V1 | 0,2 | 18,7 % | 18,8 % | 17,4 % | 14,7 % | 10,9 % | 10,6 % | 10,3 % | 8,4 % |
| V1 | 0,4 | 33,6 % | 33,1 % | 33,3 % | 26,2 % | 22,4 % | 20,6 % | 20,1 % | 17,6 % |
| V2 | 0,1 | 4,1 % | 3,1 % | 2,1 % | 1,3 % | 2,1 % | 1,4 % | 1,6 % | 0,9 % |
| V2 | 0,2 | 9,8 % | 7,4 % | 5,6 % | 4,7 % | 4,5 % | 3,9 % | 3,7 % | 2,7 % |
| V2 | 0,4 | 18,6 % | 14,7 % | 11,9 % | 12,1 % | 9,4 % | 9,0 % | 8,7 % | 7,1 % |
| V3 | 0,1 | 8,1 % | 6,0 % | 4,0 % | 1,8 % | 1,5 % | 1,1 % | 1,4 % | 0,6 % |
| V3 | 0,2 | 20,3 % | 14,4 % | 9,9 % | 4,8 % | 3,5 % | 2,9 % | 2,9 % | 1,5 % |
| V3 | 0,4 | 32,9 % | 25,2 % | 19,7 % | 10,6 % | 8,2 % | 5,9 % | 6,1 % | 3,5 % |

### Cinco. Según mande el apuro o la holgura en el motivo (las diez)

| variante | qué manda | decisiones | apuro medio | holgura media | hueco medio | cambia con k 0,1 | 0,2 | 0,4 |
|---|---|---|---|---|---|---|---|---|
| V1 | apuro | 123766 | 0,815 | 0,183 | 0,625 | 5,7 % | 11,8 % | 24,1 % |
| V1 | holgura | 375572 | 0,167 | 0,823 | 0,780 | 6,3 % | 14,7 % | 26,9 % |
| V2 | apuro | 158470 | 0,804 | 0,232 | 0,637 | 1,8 % | 3,7 % | 7,9 % |
| V2 | holgura | 340868 | 0,222 | 0,808 | 0,791 | 2,3 % | 6,2 % | 13,4 % |

Por mundo, el motivo medio (V1: apuro · holgura; V2: apuro · holgura) y el hueco medio:

| grupo | V1 apuro | V1 holgura | V2 apuro | V2 holgura | hueco |
|---|---|---|---|---|---|
| abundancia | 0,170 | 0,841 | 0,251 | 0,797 | 0,841 |
| normal | 0,302 | 0,709 | 0,411 | 0,656 | 0,801 |
| sequía | 0,353 | 0,658 | 0,427 | 0,623 | 0,635 |
| sequía dura | 0,484 | 0,436 | 0,567 | 0,394 | 0,658 |
| bestias que crían | 0,417 | 0,565 | 0,459 | 0,544 | 0,726 |
| **las diez** | 0,328 | 0,664 | 0,407 | 0,625 | 0,742 |

### Seis. En las decisiones que cambian: vida, hambre, comida en la bolsa y distancia al destino (las diez)

| variante | k | cambian | vida media | hambre media | comida en la bolsa (media) | con destino | distancia al destino (media · mediana, pasos) | sin cambio: vida · hambre · bolsa |
|---|---|---|---|---|---|---|---|---|
| V1 | 0,1 | 30557 | 99,7 | -2,4 | 3,45 | 81,4 % | 6,2 · 5 | 99,2 · 1,2 · 3,33 |
| V1 | 0,2 | 69800 | 99,7 | -1,5 | 3,62 | 88,8 % | 6,4 · 5 | 99,2 · 1,4 · 3,29 |
| V1 | 0,4 | 130818 | 99,6 | -0,6 | 3,49 | 88,4 % | 8,4 · 7 | 99,1 · 1,6 · 3,29 |
| V2 | 0,1 | 10621 | 99,8 | -1,4 | 3,42 | 76,4 % | 5,7 · 5 | 99,2 · 1,1 · 3,34 |
| V2 | 0,2 | 27141 | 99,8 | -1,8 | 4,01 | 86,5 % | 5,4 · 5 | 99,2 · 1,2 · 3,30 |
| V2 | 0,4 | 58276 | 99,7 | -0,9 | 4,05 | 90,4 % | 5,6 · 5 | 99,2 · 1,3 · 3,24 |
| V3 | 0,1 | 16210 | 99,8 | -2,8 | 3,02 | 70,6 % | 6,2 · 5 | 99,2 · 1,1 · 3,35 |
| V3 | 0,2 | 39611 | 99,9 | -2,0 | 3,44 | 78,9 % | 6,1 · 5 | 99,2 · 1,3 · 3,33 |
| V3 | 0,4 | 73142 | 99,8 | -1,3 | 3,61 | 82,8 % | 6,7 · 6 | 99,1 · 1,4 · 3,29 |

### Siete. V1 frente a V2, con el mismo k (las diez)

| k | cambian las dos | solo V1 | solo V2 | ninguna |
|---|---|---|---|---|
| 0,1 | 7284 | 23273 | 3337 | 465444 |
| 0,2 | 21898 | 47902 | 5243 | 424295 |
| 0,4 | 51006 | 79812 | 7270 | 361250 |

#### Veinte con k = 0,2 en que solo V1 cambia (al azar, semilla 20261121)

| # | partida | turno | criatura | elegida | V1 gana | V2 gana | fila V1 · V2 (ahora) | V1 apuro · holgura | V2 apuro · holgura | hueco | amenaza | filas de la foto de ahora |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | abundancia 30161 | 976 | C1 | ir_pareja | quedarse | ir_pareja | 0,1140 · 0,1017 | 0,10 · 0,85 | 0,26 · 0,76 | 0,89 | 0,00 | V-RECURSOS 1,464; V-CUERPO 0,734; V-VINCULO 0,631; R-CARENCIA 0,318; F-CANSANCIO 0,176; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,146; F-HAMBRE 0,138; V-RADAR-VINCULO 0,136; R-ACOPIO 0,090; G-F-HAMBRE 0,028; S-DAR 0,000 |
| 2 | abundancia 30161 | 14527 | D2 | quedarse | mover | quedarse | 0,0831 · 0,1027 | 0,66 · 0,48 | 0,82 · 0,52 | 0,69 | 0,00 | R-CARENCIA 0,860; V-CUERPO 0,801; V-RECURSOS 0,719; V-VINCULO 0,666; G-F-HAMBRE 0,148; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,134; V-RADAR-RECURSOS 0,126; G-R-CARENCIA 0,096; F-CANSANCIO 0,069; V-RADAR-CUERPO 0,001 |
| 3 | abundancia 30162 | 75 | C2 | quedarse | ir_pareja | quedarse | 0,1248 · 0,1218 | 0,16 · 0,83 | 0,28 · 0,81 | 1,00 | 0,00 | V-RECURSOS 1,513; V-CUERPO 0,749; V-VINCULO 0,501; V-RADAR-VINCULO 0,299; R-ACOPIO 0,270; F-CANSANCIO 0,259; R-CARENCIA 0,223; G-F-HAMBRE 0,160; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,118; S-SOLEDAD 0,037; R-CURIOSIDAD-FRONTERA 0,029 |
| 4 | abundancia 30162 | 8889 | A2 | quedarse | ir_matorral | quedarse | 0,1473 · 0,1313 | 0,04 · 0,95 | 0,17 · 0,85 | 0,96 | 0,00 | V-RECURSOS 1,589; V-CUERPO 0,771; V-VINCULO 0,667; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; F-HAMBRE 0,110; G-R-CARENCIA 0,075; F-CANSANCIO 0,069; G-F-HAMBRE 0,054; R-CARENCIA 0,033 |
| 5 | abundancia 30162 | 9667 | D2 | quedarse | ir_botin | dar | 0,1634 · 0,1441 | 0,14 · 0,89 | 0,35 · 0,78 | 0,93 | 0,00 | V-RECURSOS 1,444; V-CUERPO 0,817; V-VINCULO 0,653; R-CARENCIA 0,351; S-DANO-PAREJA 0,148; R-ACOPIO 0,134; G-F-HAMBRE 0,068; F-HAMBRE 0,011; F-CANSANCIO 0,002; G-R-CARENCIA 0,001 |
| 6 | abundancia 30162 | 10527 | A1 | quedarse | ir_botin | quedarse | 0,1530 · 0,1349 | 0,03 · 0,98 | 0,21 · 0,86 | 0,93 | 0,00 | V-RECURSOS 1,514; V-CUERPO 0,796; V-VINCULO 0,663; R-CARENCIA 0,220; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; F-CANSANCIO 0,086; G-F-HAMBRE 0,079; G-R-CARENCIA 0,049 |
| 7 | abundancia 30162 | 11206 | B1 | quedarse | ir_pareja | ir_objeto | 0,1123 · 0,1326 | 0,70 · 0,46 | 0,83 · 0,52 | 0,83 | 0,00 | R-CARENCIA 0,830; V-CUERPO 0,819; V-RECURSOS 0,808; V-VINCULO 0,646; G-F-HAMBRE 0,240; S-DANO-PAREJA 0,148; V-RADAR-RECURSOS 0,121; R-ACOPIO 0,090; V-RADAR-VINCULO 0,055; G-R-CARENCIA 0,006; F-CANSANCIO 0,004 |
| 8 | abundancia 30162 | 11760 | B1 | quedarse | ir_botin | quedarse | 0,0948 · 0,1114 | 0,53 · 0,59 | 0,69 · 0,53 | 0,83 | 0,00 | V-RECURSOS 1,000; V-CUERPO 0,820; R-CARENCIA 0,750; V-VINCULO 0,649; S-DANO-PAREJA 0,148; V-RADAR-RECURSOS 0,115; R-ACOPIO 0,090; G-F-HAMBRE 0,059; F-CANSANCIO 0,002; G-R-CARENCIA 0,000 |
| 9 | normal 30161 | 12527 | C2 | ir_vecina | ir_pareja | ir_vecina | 0,0795 · 0,0599 | 0,11 · 0,59 | 0,15 · 0,45 | 0,80 | 0,00 | V-RECURSOS 1,425; V-CUERPO 0,675; F-CANSANCIO 0,531; G-R-CARENCIA 0,468; R-CARENCIA 0,380; S-COMPANIA 0,183; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,093; S-DAR 0,000 |
| 10 | normal 30162 | 6867 | A2 | quedarse | ir_pareja | quedarse | 0,1458 · 0,1277 | 0,00 · 1,00 | 0,13 · 0,88 | 0,87 | 0,00 | V-RECURSOS 1,523; V-CUERPO 0,765; V-VINCULO 0,656; R-CARENCIA 0,202; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,118; F-CANSANCIO 0,117; G-F-HAMBRE 0,083; F-HAMBRE 0,083 |
| 11 | normal 30162 | 7628 | A1 | ir_objeto | trabajar_planta | ir_objeto | 0,1076 · 0,1010 | 0,41 · 0,66 | 0,61 · 0,62 | 0,88 | 0,00 | V-RECURSOS 1,176; V-CUERPO 0,803; V-VINCULO 0,658; R-CARENCIA 0,644; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,101; V-RADAR-VINCULO 0,097; R-ACOPIO 0,090; F-CANSANCIO 0,064; G-R-CARENCIA 0,002 |
| 12 | normal 30162 | 7780 | C1 | quedarse | ir_bosque | quedarse | 0,1241 · 0,1111 | 0,12 · 0,87 | 0,34 · 0,78 | 0,95 | 0,00 | V-RECURSOS 1,418; V-CUERPO 0,775; V-VINCULO 0,646; R-CARENCIA 0,391; F-CANSANCIO 0,158; V-RADAR-VINCULO 0,154; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,055; R-ACOPIO 0,048; G-R-CARENCIA 0,028; F-HAMBRE 0,009 |
| 13 | normal 30162 | 8145 | D2 | quedarse | ir_botin | mover | 0,1036 · 0,1272 | 0,64 · 0,50 | 0,79 · 0,45 | 0,83 | 0,00 | V-RECURSOS 0,984; V-CUERPO 0,803; R-CARENCIA 0,758; V-VINCULO 0,645; S-DANO-PAREJA 0,148; R-ACOPIO 0,119; F-CANSANCIO 0,064; G-F-HAMBRE 0,054; G-R-CARENCIA 0,023 |
| 14 | normal 30162 | 8165 | D2 | quedarse | ir_botin | quedarse | 0,1073 · 0,1298 | 0,66 · 0,48 | 0,80 · 0,41 | 0,83 | 0,00 | V-RECURSOS 0,971; V-CUERPO 0,792; R-CARENCIA 0,764; V-VINCULO 0,645; S-DANO-PAREJA 0,148; R-ACOPIO 0,119; F-CANSANCIO 0,054; F-HAMBRE 0,049; G-F-HAMBRE 0,039; G-R-CARENCIA 0,017 |
| 15 | normal 30162 | 9256 | B2 | quedarse | ir_objeto | ir_objeto | 0,1440 · 0,1466 | 0,06 · 0,98 | 0,00 · 1,00 | 0,77 | 0,00 | V-RECURSOS 1,614; V-CUERPO 0,789; V-VINCULO 0,615; R-ACOPIO 0,270; V-RADAR-RECURSOS 0,208; G-F-HAMBRE 0,167; G-R-CARENCIA 0,165; S-DANO-PAREJA 0,148; F-CANSANCIO 0,114 |
| 16 | normal 30162 | 9646 | D1 | quedarse | ir_botin | dar | 0,1508 · 0,1619 | 0,14 · 0,93 | 0,08 · 1,00 | 0,82 | 0,00 | V-RECURSOS 1,375; V-CUERPO 0,820; V-VINCULO 0,646; V-RADAR-RECURSOS 0,496; R-CARENCIA 0,450; G-F-HAMBRE 0,171; V-RADAR-VINCULO 0,154; S-DANO-PAREJA 0,148; R-ACOPIO 0,048; F-CANSANCIO 0,002; G-R-CARENCIA 0,001 |
| 17 | normal 30162 | 12900 | C2 | quedarse | ir_matorral | quedarse | 0,1400 · 0,1270 | 0,10 · 0,93 | 0,23 · 0,84 | 0,94 | 0,00 | V-RECURSOS 1,546; V-CUERPO 0,798; V-VINCULO 0,641; R-ACOPIO 0,270; R-CARENCIA 0,149; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,096; F-CANSANCIO 0,080; G-F-HAMBRE 0,061 |
| 18 | sequía 30162 | 9351 | B2 | quedarse | ir_bosque | quedarse | 0,0467 · 0,0368 | 0,21 · 0,69 | 0,37 · 0,55 | 0,48 | 0,00 | V-RECURSOS 1,368; V-CUERPO 0,692; V-VINCULO 0,556; F-CANSANCIO 0,467; R-CARENCIA 0,458; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,113; R-ACOPIO 0,079; V-RADAR-RECURSOS 0,074; G-R-CARENCIA 0,046 |
| 19 | sequía dura 30162 | 1761 | A1 | quedarse | ir_pareja | dar | 0,1580 · 0,1434 | 0,02 · 0,98 | 0,18 · 0,89 | 0,89 | 0,00 | V-RECURSOS 1,522; V-CUERPO 0,787; V-VINCULO 0,672; R-CARENCIA 0,205; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,122; F-CANSANCIO 0,119; G-R-CARENCIA 0,092; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,044; V-RADAR-CUERPO 0,003 |
| 20 | sequía dura 30162 | 3678 | A2 | quedarse | trabajar_planta | quedarse | 0,1048 · 0,0928 | 0,38 · 0,62 | 0,49 · 0,55 | 0,90 | 0,00 | V-RECURSOS 1,167; V-CUERPO 0,724; V-VINCULO 0,653; R-CARENCIA 0,650; F-CANSANCIO 0,351; V-RADAR-RECURSOS 0,185; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,132; R-ACOPIO 0,127; G-F-HAMBRE 0,107 |

#### Veinte con k = 0,2 en que solo V2 cambia (al azar, semilla 20261121)

| # | partida | turno | criatura | elegida | V1 gana | V2 gana | fila V1 · V2 (ahora) | V1 apuro · holgura | V2 apuro · holgura | hueco | amenaza | filas de la foto de ahora |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | abundancia 30161 | 410 | A2 | ir_objeto | ir_objeto | quedarse | 0,1026 · 0,1447 | 0,58 · 0,62 | 0,33 · 0,87 | 0,90 | 0,00 | V-RADAR-RECURSOS 1,141; R-CARENCIA 0,860; V-CUERPO 0,811; V-RECURSOS 0,719; V-VINCULO 0,552; G-F-HAMBRE 0,305; R-ACOPIO 0,270; V-RADAR-VINCULO 0,248; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,069; R-CURIOSIDAD-FRONTERA 0,064; S-DAR 0,042; F-CANSANCIO 0,021; F-HAMBRE 0,012 |
| 2 | abundancia 30161 | 2074 | C2 | trabajar_planta | trabajar_planta | ir_objeto | 0,0907 · 0,1112 | 0,59 · 0,52 | 0,66 · 0,72 | 0,86 | 0,00 | V-RECURSOS 1,116; V-CUERPO 0,775; S-DAR 0,700; R-CARENCIA 0,684; V-VINCULO 0,629; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,133; F-CANSANCIO 0,088; F-HAMBRE 0,076; G-F-HAMBRE 0,076 |
| 3 | abundancia 30161 | 9371 | C1 | quedarse | quedarse | ir_pareja | 0,1361 · 0,1371 | 0,08 · 0,91 | 0,00 · 0,92 | 0,81 | 0,00 | V-RECURSOS 1,515; V-CUERPO 0,741; V-VINCULO 0,663; V-RADAR-RECURSOS 0,401; F-CANSANCIO 0,288; R-CARENCIA 0,218; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,079; G-R-CARENCIA 0,053 |
| 4 | abundancia 30161 | 9380 | C1 | quedarse | quedarse | ir_pareja | 0,1345 · 0,1342 | 0,09 · 0,90 | 0,00 · 0,90 | 0,81 | 0,00 | V-RECURSOS 1,511; V-CUERPO 0,737; V-VINCULO 0,663; V-RADAR-RECURSOS 0,401; F-CANSANCIO 0,283; R-CARENCIA 0,227; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,069; G-R-CARENCIA 0,046; F-HAMBRE 0,021 |
| 5 | abundancia 30161 | 12801 | B2 | ir_objeto | ir_objeto | ir_objeto | 0,1352 · 0,1352 | 1,00 · 0,00 | 1,00 · 0,14 | 0,68 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,820; V-VINCULO 0,626; G-F-HAMBRE 0,230; R-ACOPIO 0,167; S-DANO-PAREJA 0,148; V-RADAR-RECURSOS 0,133; V-RADAR-VINCULO 0,098; F-CANSANCIO 0,002; V-RADAR-CUERPO 0,002; G-R-CARENCIA 0,001 |
| 6 | abundancia 30162 | 1305 | B1 | trabajar_planta | trabajar_planta | ir_objeto | 0,1382 · 0,1401 | 0,19 · 0,86 | 0,14 · 0,87 | 1,00 | 0,00 | V-RECURSOS 1,349; V-CUERPO 0,788; V-VINCULO 0,634; R-CARENCIA 0,481; V-RADAR-RECURSOS 0,430; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,120; F-CANSANCIO 0,118; G-R-CARENCIA 0,106; R-ACOPIO 0,090 |
| 7 | abundancia 30162 | 8437 | A1 | trabajar_planta | trabajar_planta | ir_objeto | 0,1247 · 0,1172 | 0,23 · 0,79 | 0,40 · 0,74 | 0,98 | 0,00 | V-RECURSOS 1,310; V-CUERPO 0,786; V-VINCULO 0,669; R-CARENCIA 0,526; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,148; V-RADAR-RECURSOS 0,138; F-CANSANCIO 0,102; R-ACOPIO 0,090; V-RADAR-VINCULO 0,067; F-HAMBRE 0,023; G-R-CARENCIA 0,003 |
| 8 | bestias que crían 30162 | 2009 | C2 | quedarse | quedarse | ir_objeto | 0,1906 · 0,1906 | 1,00 · 0,00 | 1,00 · 0,01 | 0,96 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,795; V-VINCULO 0,631; G-F-HAMBRE 0,306; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; F-HAMBRE 0,076; F-CANSANCIO 0,014; G-R-CARENCIA 0,002; S-DAR 0,000 |
| 9 | normal 30161 | 591 | B1 | quedarse | quedarse | ir_matorral | 0,1274 · 0,1118 | 0,05 · 0,88 | 0,23 · 0,78 | 0,90 | 0,00 | V-RECURSOS 1,490; V-CUERPO 0,771; V-RADAR-VINCULO 0,761; R-CARENCIA 0,270; S-SOLEDAD 0,212; F-CANSANCIO 0,181; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,108; G-R-CARENCIA 0,090; S-COMPANIA 0,046; R-ACOPIO 0,044; R-CURIOSIDAD-FRONTERA 0,006 |
| 10 | normal 30161 | 3660 | D2 | coger | coger | ir_matorral | 0,1153 · 0,1217 | 0,83 · 0,15 | 0,88 · 0,07 | 0,86 | 0,00 | R-CARENCIA 0,852; V-RECURSOS 0,743; V-CUERPO 0,715; G-F-HAMBRE 0,348; S-COMPANIA 0,229; F-CANSANCIO 0,201; F-HAMBRE 0,185; V-RADAR-VINCULO 0,151; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,144; R-ACOPIO 0,118; V-RADAR-RECURSOS 0,100; S-SOLEDAD 0,084; S-DAR 0,000 |
| 11 | normal 30161 | 4877 | D1 | quedarse | quedarse | ir_pareja | 0,1499 · 0,1499 | 1,00 · 0,00 | 1,00 · 0,12 | 0,75 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,816; V-VINCULO 0,629; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,139; V-RADAR-VINCULO 0,102; F-CANSANCIO 0,013; G-R-CARENCIA 0,000 |
| 12 | normal 30161 | 8973 | D2 | coger | coger | coger | 0,0780 · 0,0780 | 1,00 · 0,00 | 1,00 · 0,00 | 0,49 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,637; F-CANSANCIO 0,546; G-F-HAMBRE 0,515; S-COMPANIA 0,480; S-DANO-PAREJA 0,148; R-ACOPIO 0,144; S-SOLEDAD 0,128; F-HAMBRE 0,124; G-R-CARENCIA 0,100 |
| 13 | normal 30161 | 12562 | C1 | coger | coger | ir_matorral | 0,0345 · 0,0440 | 0,55 · 0,24 | 0,70 · 0,02 | 0,54 | 0,00 | V-RECURSOS 1,044; R-CARENCIA 0,727; V-CUERPO 0,664; F-CANSANCIO 0,570; S-COMPANIA 0,160; G-F-HAMBRE 0,159; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,109; S-SOLEDAD 0,077; R-ACOPIO 0,041 |
| 14 | sequía 30161 | 1269 | A2 | ir_objeto | ir_objeto | ir_matorral | 0,0941 · 0,1002 | 0,11 · 0,94 | 0,00 · 1,00 | 0,87 | 0,00 | V-RECURSOS 1,644; V-CUERPO 0,791; V-RADAR-VINCULO 0,449; G-R-CARENCIA 0,375; R-ACOPIO 0,270; V-RADAR-RECURSOS 0,162; G-F-HAMBRE 0,150; S-DANO-PAREJA 0,148; F-CANSANCIO 0,105; S-SOLEDAD 0,030; S-DAR 0,020 |
| 15 | sequía 30161 | 4475 | C1 | trabajar_planta | trabajar_planta | ir_matorral | 0,1436 · 0,1484 | 0,95 · 0,09 | 0,98 · 0,00 | 0,84 | 0,00 | R-CARENCIA 0,860; V-RECURSOS 0,717; V-CUERPO 0,684; F-HAMBRE 0,353; S-DANO-PAREJA 0,148; F-CANSANCIO 0,142; G-R-CARENCIA 0,101; R-ACOPIO 0,090; S-SOLEDAD 0,060; S-COMPANIA 0,046; G-F-HAMBRE 0,003 |
| 16 | sequía 30161 | 6580 | B2 | ir_objeto | ir_objeto | ir_objeto | 0,0764 · 0,0764 | 1,00 · 0,00 | 1,00 · 0,00 | 0,66 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,630; G-F-HAMBRE 0,508; F-HAMBRE 0,359; F-CANSANCIO 0,336; S-COMPANIA 0,274; S-DANO-PAREJA 0,148; R-ACOPIO 0,099; G-R-CARENCIA 0,096; V-RADAR-VINCULO 0,086; S-SOLEDAD 0,077 |
| 17 | sequía 30162 | 106 | A1 | quedarse | quedarse | ir_matorral | 0,1353 · 0,1238 | 0,06 · 0,91 | 0,23 · 0,83 | 0,98 | 0,00 | V-RECURSOS 1,497; V-CUERPO 0,754; V-VINCULO 0,561; R-CARENCIA 0,256; F-CANSANCIO 0,242; V-RADAR-VINCULO 0,239; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-R-CARENCIA 0,087; G-F-HAMBRE 0,073; R-CURIOSIDAD-FRONTERA 0,069 |
| 18 | sequía 30162 | 2851 | B1 | trabajar_planta | trabajar_planta | ir_objeto | 0,0999 · 0,0903 | 0,36 · 0,66 | 0,45 · 0,59 | 0,91 | 0,00 | V-RECURSOS 1,108; V-CUERPO 0,744; R-CARENCIA 0,690; V-VINCULO 0,604; V-RADAR-RECURSOS 0,314; G-F-HAMBRE 0,151; S-DANO-PAREJA 0,148; F-CANSANCIO 0,142; F-HAMBRE 0,137; G-R-CARENCIA 0,105; R-ACOPIO 0,090; V-RADAR-CUERPO 0,000 |
| 19 | sequía dura 30161 | 438 | C2 | trabajar_planta | trabajar_planta | coger | 0,1354 · 0,1512 | 0,18 · 0,90 | 0,02 · 1,00 | 1,00 | 0,00 | V-RECURSOS 1,520; V-CUERPO 0,793; G-R-CARENCIA 0,674; V-VINCULO 0,616; R-ACOPIO 0,270; R-CARENCIA 0,208; G-F-HAMBRE 0,195; S-DANO-PAREJA 0,148; F-CANSANCIO 0,098; R-CURIOSIDAD-FRONTERA 0,032 |
| 20 | sequía dura 30162 | 9290 | A2 | quedarse | quedarse | ir_objeto | 0,0907 · 0,0798 | 0,09 · 0,83 | 0,22 · 0,73 | 0,56 | 0,00 | V-RECURSOS 1,535; V-CUERPO 0,758; V-VINCULO 0,648; R-ACOPIO 0,203; F-CANSANCIO 0,202; R-CARENCIA 0,174; S-DUELO-CUERPO 0,162; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,120; G-F-HAMBRE 0,086; F-HAMBRE 0,026; S-DUELO-VINCULO 0,026; S-DUELO-RECURSOS 0,010 |

### La regla de k

- k = 0,1: V1 cambia 6,4 % de las decisiones de día con amenaza < 0,2 (sin la bestia a la vista); con la bestia a la vista cambian 12. No cumple.
- k = 0,2: V1 cambia 14,7 % de las decisiones de día con amenaza < 0,2 (sin la bestia a la vista); con la bestia a la vista cambian 21. No cumple.
- k = 0,4: V1 cambia 27,5 % de las decisiones de día con amenaza < 0,2 (sin la bestia a la vista); con la bestia a la vista cambian 88. No cumple.

**Ninguno de los tres k cumple la regla.**

### El árbol dulce: decisiones de día en que la criatura no ha visto nunca un árbol

| grupo | días 1-5 | días 6-10 | días 11-15 | días 16-20 | días 21-25 | días 26-30 | días 31-35 | días 36-40 | todas |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| normal | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| sequía | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| sequía dura | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| bestias que crían | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| **las diez** | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % |


## Lo que se ve en las tablas (sin causas)

- **La fila nueva vale más de 0 en el 95 % de las decisiones de día**, en V1 y V2. La de V3, en el 74 %. La vieja, en el 13 % (C2).
- **Cuánto cambia la ganadora:**
  - **V1:** el 6, el 14 y el 26 % de las decisiones de día con k = 0,1 · 0,2 · 0,4.
  - **V2:** el 2, el 5 y el 12 %.
  - **V3:** el 3, el 8 y el 15 %.
  - En todos los casos, el cambio va sobre todo a **otra cosa** (78-92 %: ir_botin, ir_pareja, ir_matorral, mover). Al viaje a lo no visto va solo el 1,5-16 % de los cambios, y al bosque no visto el 4,5-12,5 %.
- **Con la bestia a la vista también cambia:** V1 cambia 12, 21 y 88 decisiones de 1.473; V2, 8, 12 y 39; V3, 3, 1 y 6. Los casos de V1 están en la tabla tres.
  - La amenaza de la fila solo llega a 1 con la bestia pegada (`cuerpo_valle.py:787-788`). Con la bestia a la vista pero más lejos, (1 − amenaza) no es cero y la fila sigue viva; en el borde de la vista (5 casillas) la amenaza vale 0. Por eso casi todos esos casos tienen amenaza 0 o 0,25.
  - Hay un caso aparte: bestias que crían 30161, turno 9233, A2. Con amenaza 1 la fila nueva vale 0 en todas las opciones, pero el viaje de la sombra es una opción distinta del `ir_frontera` de la criatura, porque tiene otro destino. Gana en su lugar y cuenta como cambio.
- **Por tramos**, los cambios bajan con los días: V1 con k = 0,2 pasa del 19 % (días 1-10) al 8 % (días 36-40).
- **El motivo:**
  - en V1 manda la holgura en el 75 % de las decisiones, y en V2 en el 68 %;
  - el apuro medio sube de 0,17 en la abundancia a 0,48 en la sequía dura;
  - el hueco medio va de 0,64 a 0,84.
- **En las decisiones que cambian:** vida 99,6-99,9, hambre por debajo de 0, y de 3,0 a 4,1 comidas en la bolsa, como en las que no cambian. El destino queda a 5-8 pasos de media.
- **V1 frente a V2:** con k = 0,2 cambian las dos en 21.898 decisiones, solo V1 en 47.902 y solo V2 en 5.243.
- **El árbol:** en estas diez partidas ninguna criatura vio nunca un árbol dulce, en ninguna decisión de día. Cuadra con la reconstrucción del C1 para estas mismas partidas: de 5 a 6 apariciones por partida, ninguna vista.

## La regla de k

**Ninguno de los tres k cumple la regla.**
- Con k = 0,1, V1 ya cambia el 6,4 % de las decisiones con amenaza < 0,2.
- Pero con los tres hay cambios con la bestia a la vista: 12, 21 y 88.
- No he probado otros valores.

## Lo que no he podido hacer

1. **«Con la bestia a la vista tiene que ser cero» no se cumple** con la fila como está definida. Enseño los casos de V1 (tabla tres). De V2 y V3 doy el número.
2. **El viaje de la sombra no existe** cuando su primer paso no es válido ese turno, o cuando no queda zona salvaje sin ver: el 13,5 % de las decisiones. En ellas, V1 y V2 valoran solo las opciones de la criatura, con su `ir_frontera` y la fila nueva.
3. **Del árbol solo puedo decir que nadie lo vio** en estas diez. No hay decisiones con el árbol visto para comparar.
4. **Lo que haría la criatura con la fila nueva de verdad** no se puede saber a la sombra. Aquí solo cambia la valoración de una decisión cada vez: lo que viene después es la partida sellada.

## Cierre

- **Partidas:** las diez del C2, rejugadas idénticas, con la sombra. No son partidas nuevas: son locales y no llaman a ningún modelo.
- **Ficheros:** no se ha editado ningún fichero existente salvo una línea de `STATUS.md`. `motor/model.py`, el mundo y las clases de la criatura, sin tocar.
- **Gasto:**
  - créditos de la plataforma: 0;
  - dólares de la consola de Anthropic: 0.
  - No he leído los saldos.
- **Commit local sin push.**
