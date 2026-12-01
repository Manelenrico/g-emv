# Curiosidad · prompt C5 · la pieza v1 a la sombra: el placer de ir a mirar

*21-nov-2026. Del chat de la curiosidad, no del ocho.*

**Antes de empezar.**
- No había nada del ocho en marcha: ningún proceso de Python.
- **Lo que calculé:** unas 2 h 45 min, por debajo de tres horas, así que seguí. Ha sido bastante menos, alrededor de 1 h 15 min; las diez partidas, a la vez, tardaron 23 minutos.
- El C4b no se ha hecho, como pedías.
- No se ha tocado ninguna clase de criatura, ni el mundo, ni `motor/model.py`. No se ha editado ningún fichero existente salvo una línea en `STATUS.md`. No se ha usado la clave.

**Ficheros nuevos** (en `cantera/paper9/`):
- `pieza_v1.py`: la fila nueva («nuevo», la cautela, el reparto), como funciones;
- `lanza_C5.py`: reutiliza `lanza_C4.py` (y con él `lanza_C2.py`). Su viaje a la zona salvaje es aquí «mirar la zona salvaje»; añade «mirar el bosque» y cambia la valoración del C4 por la de aquí;
- `cuentas_C5.py` → `salida/cuentas_C5.md`;
- `salida/identidad_C5.json`;
- este informe.

**Fuera del commit:** las partidas (`partidas_C5/`, con `sombra_C5.jsonl.gz` y los registros del C2), `salida/juega_C5.log` y `salida/cuentas_C5.log`.

**Órdenes sueltas, declaradas:**
- dos pruebas de 2 días, para ver que corría; luego borré su carpeta;
- dos recuentos de esas pruebas, y en el segundo miré cuánto baja la «d» con la fila;
- corregir en `cuentas_C5.py` cómo leía el nombre de las partidas de sequía (solo la tabla de la comprobación) y volver a correr las cuentas;
- pegar las tablas en el informe.

## Lo que he tenido que decidir yo

1. **Las dos opciones de ir a mirar** son como el viaje del C4:
   - un `ir` hacia la casilla pisable nunca vista más cercana andando de esa zona (`c._dist_a`, como en el C4);
   - la foto se rehace con la propia `c.foto` y `c.filas` de la criatura;
   - la opción solo existe si su primer paso es uno de los pasos válidos de ese turno.

   Las dos llevan `que = "ir_frontera"`, igual que el viaje del C4. Por eso la foto no lleva la promesa de fruta que la criatura pone a su `ir_bosque`. El `ir_bosque` de la criatura sigue entre las opciones, porque el prompt solo quita el `ir_frontera`. En la sombra puede haber, pues, un `ir_bosque` y un «mirar el bosque» hacia la misma casilla.
2. **«Nuevo»:**
   - se cuenta con lo que la criatura había visto en el turno de la decisión, solo desde la casilla donde acaba la foto, no por el camino;
   - la vista es un cuadrado sin nada que tape (`valle/mundo.py:1118-1124`), de radio 5 de día (mañana y tarde), así que caben 121 casillas;
   - el radio lo leo de la configuración de la criatura para esa parte del día, y en cada turno compruebo que es el del mundo (`self.vista()`): no ha fallado ninguna vez.
3. **La cautela:**
   - «más cerca de la bestia» con la misma distancia que usa la amenaza (`cuerpo_valle.py:788`, la mayor de las dos diferencias);
   - «la bestia a la vista» es que la criatura la ve ese turno (`c.bestia`), como en el C4.
4. **El reparto.** Las tres filas existen con esos nombres:
   - G-F-HAMBRE toma el de F-HAMBRE (0,8 · 0,1 · 0,1) y G-R-CARENCIA el de R-CARENCIA (0,15 · 0,7 · 0,15), como se los da la criatura al vuelo (`cuerpo_valle.py:2236`);
   - S-DAR tiene 0,1 · 0,1 · 0,8;
   - **la media queda en 0,35 · 0,30 · 0,35** (cuerpo · recursos · vínculo). La leo de `CV.REPARTO`, no la copio.
   - En V1r, el reparto de la fila vieja (0,1 · 0,8 · 0,1), pero como ganancia.
   - Comprobado: ninguna partida usa el reparto fractal.
5. **Las dos filas nuevas** (G-MIRAR y G-MIRAR-RECURSOS) se dan de alta en el reparto y entre las ganancias solo mientras se valora a la sombra, y se quitan después. La criatura no las ve nunca; las diez idénticas lo confirman.
6. **Sin la opción `ir_frontera` en la sombra**, cuando esa era la ganadora sin cambio, la ganadora cambia siempre. Pasa en el 0,1 % de las decisiones de día. En la tabla tres va en su propia columna.
7. **La referencia R1 y R2:** la sombra sin la fila nueva.
   - Se quitan la fila vieja y el `ir_frontera`, y entran las dos opciones de ir a mirar sin fila; R1 con el motor y R2 con la suma.
   - No es un k más ni entra en la regla. Sirve para separar lo que cambia por quitar la vieja de lo que cambia por la nueva.
8. **«Trabajar»** en la tabla tres es cualquier opción cuyo nombre empieza por `trabajar` (aquí, `trabajar_planta`).
9. **Los veinte ejemplos** de la tabla ocho son con k = 0,4, el del medio, como en el C4 se usó el del medio.
10. **En la tabla cuatro** doy además, aparte, cuántas ganadoras que cambian, de cualquier clase, acaban más cerca de la bestia.
11. **La regla:** «sin la bestia a la vista» son todas las decisiones de día en que no la ve, sin mirar la amenaza; «ningún viaje que acabe más cerca» lo leo como los dos viajes de ir a mirar.

## Comprobación primera: las diez son idénticas a las selladas

La misma comprobación que el C2 y el C4: muertes, criaturas al acabar, `mundo.jsonl.gz` y `criaturas.jsonl.gz` línea a línea, y además `decisiones`, `balance` y `filas`.

| partida | idéntica | segundos | radio de vista distinto del del mundo | reparto fractal |
|---|---|---|---|---|
| abundancia 30161 | sí | 1343 | 0 | 0 |
| abundancia 30162 | sí | 1321 | 0 | 0 |
| normal 30161 | sí | 1296 | 0 | 0 |
| normal 30162 | sí | 1320 | 0 | 0 |
| sequía 30161 | sí | 1315 | 0 | 0 |
| sequía 30162 | sí | 1286 | 0 | 0 |
| sequía dura 30161 | sí | 903 | 0 | 0 |
| sequía dura 30162 | sí | 908 | 0 | 0 |
| bestias que crían 30161 | sí | 1141 | 0 | 0 |
| bestias que crían 30162 | sí | 1226 | 0 | 0 |

Decisiones de día valoradas a la sombra: 499338; sin filas de la foto de ahora ese turno (no valoradas): 0. La ganadora del motor con la fila vieja es la que eligió la criatura en 100,0 %; la de compone_sumas con la fila vieja coincide con ella en 65,0 %. La criatura tenía su opción ir_frontera (que en la sombra no cuenta) en 86,4 %, y la eligió en 0,1 %.

V3 frente al V3 del C4 (k = 0,2 y 0,4, decisión a decisión): la misma clase de opción ganadora en 100,0 % y el mismo «cambia» en 100,0 % de 998676.


## Las tablas

### Uno. En qué parte de las decisiones existe cada opción de ir a mirar, y lo que vale la fila en ella

| grupo | decisiones | existe mirar la zona salvaje | existe mirar el bosque | las dos | ninguna | «nuevo» medio salvaje · bosque | radio de vista |
|---|---|---|---|---|---|---|---|
| abundancia | 122732 | 87,6 % | 88,9 % | 85,8 % | 9,3 % | 0,366 · 0,179 | 5 |
| normal | 108301 | 86,8 % | 85,5 % | 81,4 % | 9,1 % | 0,330 · 0,181 | 5 |
| sequía | 101671 | 88,2 % | 69,9 % | 66,7 % | 8,6 % | 0,280 · 0,172 | 5 |
| sequía dura | 72092 | 87,6 % | 72,3 % | 67,6 % | 7,8 % | 0,266 · 0,187 | 5 |
| bestias que crían | 94542 | 81,9 % | 76,2 % | 69,6 % | 11,5 % | 0,303 · 0,187 | 5 |
| **las diez** | 499338 | 86,5 % | 79,5 % | 75,3 % | 9,3 % | 0,314 · 0,181 | 5 |

Lo que vale la fila (con ceros) en las decisiones en que existe la opción; «> 0», en qué parte vale algo; «baja la d», cuánto baja de media la «d» de esa opción por la fila (motor en V1-V1r, suma en V2).

| variante | k | grupo | opción | vale > 0 | media | p50 | p90 | baja la d (media) |
|---|---|---|---|---|---|---|---|---|
| V1 | 0,2 | abundancia | mirar la zona salvaje | 93,0 % | 0,0639 | 0,0690 | 0,1034 | 0,0190 |
| V1 | 0,2 | abundancia | mirar el bosque | 95,5 % | 0,0308 | 0,0255 | 0,0605 | 0,0090 |
| V1 | 0,2 | normal | mirar la zona salvaje | 93,1 % | 0,0540 | 0,0533 | 0,0945 | 0,0168 |
| V1 | 0,2 | normal | mirar el bosque | 94,9 % | 0,0294 | 0,0257 | 0,0599 | 0,0090 |
| V1 | 0,2 | sequía | mirar la zona salvaje | 91,0 % | 0,0462 | 0,0427 | 0,0893 | 0,0143 |
| V1 | 0,2 | sequía | mirar el bosque | 93,4 % | 0,0283 | 0,0248 | 0,0584 | 0,0086 |
| V1 | 0,2 | sequía dura | mirar la zona salvaje | 80,6 % | 0,0382 | 0,0317 | 0,0905 | 0,0122 |
| V1 | 0,2 | sequía dura | mirar el bosque | 88,9 % | 0,0284 | 0,0228 | 0,0645 | 0,0088 |
| V1 | 0,2 | bestias que crían | mirar la zona salvaje | 83,4 % | 0,0450 | 0,0480 | 0,0876 | 0,0146 |
| V1 | 0,2 | bestias que crían | mirar el bosque | 85,3 % | 0,0275 | 0,0236 | 0,0595 | 0,0088 |
| V1 | 0,2 | **las diez** | mirar la zona salvaje | 89,1 % | 0,0509 | 0,0508 | 0,0957 | 0,0158 |
| V1 | 0,2 | **las diez** | mirar el bosque | 92,3 % | 0,0291 | 0,0248 | 0,0607 | 0,0088 |
| V1 | 0,4 | abundancia | mirar la zona salvaje | 93,0 % | 0,1279 | 0,1381 | 0,2069 | 0,0372 |
| V1 | 0,4 | abundancia | mirar el bosque | 95,5 % | 0,0616 | 0,0510 | 0,1211 | 0,0178 |
| V1 | 0,4 | normal | mirar la zona salvaje | 93,1 % | 0,1080 | 0,1067 | 0,1890 | 0,0332 |
| V1 | 0,4 | normal | mirar el bosque | 94,9 % | 0,0589 | 0,0514 | 0,1199 | 0,0178 |
| V1 | 0,4 | sequía | mirar la zona salvaje | 91,0 % | 0,0924 | 0,0854 | 0,1785 | 0,0283 |
| V1 | 0,4 | sequía | mirar el bosque | 93,4 % | 0,0565 | 0,0497 | 0,1167 | 0,0170 |
| V1 | 0,4 | sequía dura | mirar la zona salvaje | 80,6 % | 0,0764 | 0,0635 | 0,1810 | 0,0242 |
| V1 | 0,4 | sequía dura | mirar el bosque | 88,9 % | 0,0568 | 0,0455 | 0,1289 | 0,0176 |
| V1 | 0,4 | bestias que crían | mirar la zona salvaje | 83,4 % | 0,0900 | 0,0961 | 0,1752 | 0,0290 |
| V1 | 0,4 | bestias que crían | mirar el bosque | 85,3 % | 0,0549 | 0,0473 | 0,1190 | 0,0174 |
| V1 | 0,4 | **las diez** | mirar la zona salvaje | 89,1 % | 0,1019 | 0,1016 | 0,1915 | 0,0311 |
| V1 | 0,4 | **las diez** | mirar el bosque | 92,3 % | 0,0582 | 0,0495 | 0,1215 | 0,0175 |
| V1 | 0,8 | abundancia | mirar la zona salvaje | 93,0 % | 0,2558 | 0,2761 | 0,4137 | 0,0714 |
| V1 | 0,8 | abundancia | mirar el bosque | 95,5 % | 0,1233 | 0,1019 | 0,2422 | 0,0348 |
| V1 | 0,8 | normal | mirar la zona salvaje | 93,1 % | 0,2160 | 0,2134 | 0,3780 | 0,0645 |
| V1 | 0,8 | normal | mirar el bosque | 94,9 % | 0,1177 | 0,1028 | 0,2398 | 0,0349 |
| V1 | 0,8 | sequía | mirar la zona salvaje | 91,0 % | 0,1849 | 0,1709 | 0,3570 | 0,0551 |
| V1 | 0,8 | sequía | mirar el bosque | 93,4 % | 0,1131 | 0,0994 | 0,2334 | 0,0333 |
| V1 | 0,8 | sequía dura | mirar la zona salvaje | 80,6 % | 0,1529 | 0,1270 | 0,3620 | 0,0475 |
| V1 | 0,8 | sequía dura | mirar el bosque | 88,9 % | 0,1137 | 0,0910 | 0,2579 | 0,0346 |
| V1 | 0,8 | bestias que crían | mirar la zona salvaje | 83,4 % | 0,1801 | 0,1922 | 0,3504 | 0,0567 |
| V1 | 0,8 | bestias que crían | mirar el bosque | 85,3 % | 0,1099 | 0,0946 | 0,2380 | 0,0343 |
| V1 | 0,8 | **las diez** | mirar la zona salvaje | 89,1 % | 0,2038 | 0,2031 | 0,3829 | 0,0604 |
| V1 | 0,8 | **las diez** | mirar el bosque | 92,3 % | 0,1165 | 0,0990 | 0,2430 | 0,0345 |
| V1a | 0,2 | abundancia | mirar la zona salvaje | 74,1 % | 0,0114 | 0,0057 | 0,0299 | 0,0037 |
| V1a | 0,2 | abundancia | mirar el bosque | 76,3 % | 0,0061 | 0,0023 | 0,0170 | 0,0019 |
| V1a | 0,2 | normal | mirar la zona salvaje | 83,8 % | 0,0184 | 0,0111 | 0,0464 | 0,0061 |
| V1a | 0,2 | normal | mirar el bosque | 85,5 % | 0,0106 | 0,0056 | 0,0281 | 0,0034 |
| V1a | 0,2 | sequía | mirar la zona salvaje | 81,4 % | 0,0177 | 0,0093 | 0,0478 | 0,0058 |
| V1a | 0,2 | sequía | mirar el bosque | 84,6 % | 0,0108 | 0,0053 | 0,0289 | 0,0035 |
| V1a | 0,2 | sequía dura | mirar la zona salvaje | 76,3 % | 0,0213 | 0,0117 | 0,0579 | 0,0072 |
| V1a | 0,2 | sequía dura | mirar el bosque | 84,4 % | 0,0166 | 0,0092 | 0,0452 | 0,0055 |
| V1a | 0,2 | bestias que crían | mirar la zona salvaje | 78,6 % | 0,0216 | 0,0129 | 0,0595 | 0,0074 |
| V1a | 0,2 | bestias que crían | mirar el bosque | 79,5 % | 0,0129 | 0,0064 | 0,0361 | 0,0043 |
| V1a | 0,2 | **las diez** | mirar la zona salvaje | 78,8 % | 0,0175 | 0,0094 | 0,0471 | 0,0058 |
| V1a | 0,2 | **las diez** | mirar el bosque | 81,6 % | 0,0106 | 0,0048 | 0,0298 | 0,0035 |
| V1a | 0,4 | abundancia | mirar la zona salvaje | 74,1 % | 0,0228 | 0,0114 | 0,0597 | 0,0074 |
| V1a | 0,4 | abundancia | mirar el bosque | 76,3 % | 0,0122 | 0,0045 | 0,0341 | 0,0039 |
| V1a | 0,4 | normal | mirar la zona salvaje | 83,8 % | 0,0367 | 0,0222 | 0,0928 | 0,0121 |
| V1a | 0,4 | normal | mirar el bosque | 85,5 % | 0,0211 | 0,0113 | 0,0562 | 0,0068 |
| V1a | 0,4 | sequía | mirar la zona salvaje | 81,4 % | 0,0354 | 0,0187 | 0,0955 | 0,0116 |
| V1a | 0,4 | sequía | mirar el bosque | 84,6 % | 0,0216 | 0,0107 | 0,0578 | 0,0071 |
| V1a | 0,4 | sequía dura | mirar la zona salvaje | 76,3 % | 0,0427 | 0,0235 | 0,1157 | 0,0143 |
| V1a | 0,4 | sequía dura | mirar el bosque | 84,4 % | 0,0332 | 0,0183 | 0,0905 | 0,0110 |
| V1a | 0,4 | bestias que crían | mirar la zona salvaje | 78,6 % | 0,0432 | 0,0258 | 0,1190 | 0,0148 |
| V1a | 0,4 | bestias que crían | mirar el bosque | 79,5 % | 0,0257 | 0,0128 | 0,0721 | 0,0086 |
| V1a | 0,4 | **las diez** | mirar la zona salvaje | 78,8 % | 0,0350 | 0,0188 | 0,0942 | 0,0116 |
| V1a | 0,4 | **las diez** | mirar el bosque | 81,6 % | 0,0212 | 0,0096 | 0,0595 | 0,0069 |
| V1a | 0,8 | abundancia | mirar la zona salvaje | 74,1 % | 0,0456 | 0,0227 | 0,1195 | 0,0147 |
| V1a | 0,8 | abundancia | mirar el bosque | 76,3 % | 0,0244 | 0,0091 | 0,0682 | 0,0077 |
| V1a | 0,8 | normal | mirar la zona salvaje | 83,8 % | 0,0734 | 0,0444 | 0,1857 | 0,0241 |
| V1a | 0,8 | normal | mirar el bosque | 85,5 % | 0,0422 | 0,0225 | 0,1123 | 0,0135 |
| V1a | 0,8 | sequía | mirar la zona salvaje | 81,4 % | 0,0707 | 0,0374 | 0,1911 | 0,0231 |
| V1a | 0,8 | sequía | mirar el bosque | 84,6 % | 0,0433 | 0,0214 | 0,1157 | 0,0141 |
| V1a | 0,8 | sequía dura | mirar la zona salvaje | 76,3 % | 0,0854 | 0,0469 | 0,2314 | 0,0285 |
| V1a | 0,8 | sequía dura | mirar el bosque | 84,4 % | 0,0664 | 0,0367 | 0,1810 | 0,0219 |
| V1a | 0,8 | bestias que crían | mirar la zona salvaje | 78,6 % | 0,0863 | 0,0515 | 0,2380 | 0,0295 |
| V1a | 0,8 | bestias que crían | mirar el bosque | 79,5 % | 0,0515 | 0,0256 | 0,1443 | 0,0172 |
| V1a | 0,8 | **las diez** | mirar la zona salvaje | 78,8 % | 0,0700 | 0,0376 | 0,1883 | 0,0232 |
| V1a | 0,8 | **las diez** | mirar el bosque | 81,6 % | 0,0424 | 0,0192 | 0,1190 | 0,0138 |
| V1h | 0,2 | abundancia | mirar la zona salvaje | 92,5 % | 0,0621 | 0,0671 | 0,1029 | 0,0183 |
| V1h | 0,2 | abundancia | mirar el bosque | 95,0 % | 0,0299 | 0,0235 | 0,0599 | 0,0087 |
| V1h | 0,2 | normal | mirar la zona salvaje | 89,7 % | 0,0480 | 0,0468 | 0,0927 | 0,0148 |
| V1h | 0,2 | normal | mirar el bosque | 91,7 % | 0,0261 | 0,0223 | 0,0553 | 0,0079 |
| V1h | 0,2 | sequía | mirar la zona salvaje | 82,3 % | 0,0381 | 0,0314 | 0,0862 | 0,0116 |
| V1h | 0,2 | sequía | mirar el bosque | 85,3 % | 0,0234 | 0,0185 | 0,0539 | 0,0070 |
| V1h | 0,2 | sequía dura | mirar la zona salvaje | 61,3 % | 0,0257 | 0,0112 | 0,0799 | 0,0080 |
| V1h | 0,2 | sequía dura | mirar el bosque | 71,1 % | 0,0183 | 0,0112 | 0,0545 | 0,0054 |
| V1h | 0,2 | bestias que crían | mirar la zona salvaje | 69,9 % | 0,0345 | 0,0279 | 0,0810 | 0,0109 |
| V1h | 0,2 | bestias que crían | mirar el bosque | 75,7 % | 0,0216 | 0,0178 | 0,0531 | 0,0068 |
| V1h | 0,2 | **las diez** | mirar la zona salvaje | 81,2 % | 0,0438 | 0,0409 | 0,0926 | 0,0133 |
| V1h | 0,2 | **las diez** | mirar el bosque | 85,9 % | 0,0248 | 0,0202 | 0,0563 | 0,0074 |
| V1h | 0,4 | abundancia | mirar la zona salvaje | 92,5 % | 0,1242 | 0,1343 | 0,2059 | 0,0360 |
| V1h | 0,4 | abundancia | mirar el bosque | 95,0 % | 0,0598 | 0,0471 | 0,1197 | 0,0172 |
| V1h | 0,4 | normal | mirar la zona salvaje | 89,7 % | 0,0959 | 0,0935 | 0,1854 | 0,0291 |
| V1h | 0,4 | normal | mirar el bosque | 91,7 % | 0,0521 | 0,0447 | 0,1106 | 0,0156 |
| V1h | 0,4 | sequía | mirar la zona salvaje | 82,3 % | 0,0762 | 0,0627 | 0,1723 | 0,0229 |
| V1h | 0,4 | sequía | mirar el bosque | 85,3 % | 0,0468 | 0,0370 | 0,1079 | 0,0138 |
| V1h | 0,4 | sequía dura | mirar la zona salvaje | 61,3 % | 0,0515 | 0,0225 | 0,1597 | 0,0158 |
| V1h | 0,4 | sequía dura | mirar el bosque | 71,1 % | 0,0366 | 0,0225 | 0,1089 | 0,0108 |
| V1h | 0,4 | bestias que crían | mirar la zona salvaje | 69,9 % | 0,0690 | 0,0557 | 0,1620 | 0,0216 |
| V1h | 0,4 | bestias que crían | mirar el bosque | 75,7 % | 0,0433 | 0,0357 | 0,1062 | 0,0134 |
| V1h | 0,4 | **las diez** | mirar la zona salvaje | 81,2 % | 0,0875 | 0,0817 | 0,1851 | 0,0262 |
| V1h | 0,4 | **las diez** | mirar el bosque | 85,9 % | 0,0496 | 0,0403 | 0,1126 | 0,0147 |
| V1h | 0,8 | abundancia | mirar la zona salvaje | 92,5 % | 0,2484 | 0,2685 | 0,4117 | 0,0689 |
| V1h | 0,8 | abundancia | mirar el bosque | 95,0 % | 0,1195 | 0,0941 | 0,2395 | 0,0336 |
| V1h | 0,8 | normal | mirar la zona salvaje | 89,7 % | 0,1919 | 0,1870 | 0,3707 | 0,0565 |
| V1h | 0,8 | normal | mirar el bosque | 91,7 % | 0,1042 | 0,0893 | 0,2212 | 0,0305 |
| V1h | 0,8 | sequía | mirar la zona salvaje | 82,3 % | 0,1524 | 0,1254 | 0,3446 | 0,0445 |
| V1h | 0,8 | sequía | mirar el bosque | 85,3 % | 0,0936 | 0,0739 | 0,2158 | 0,0269 |
| V1h | 0,8 | sequía dura | mirar la zona salvaje | 61,3 % | 0,1030 | 0,0449 | 0,3195 | 0,0306 |
| V1h | 0,8 | sequía dura | mirar el bosque | 71,1 % | 0,0731 | 0,0449 | 0,2179 | 0,0210 |
| V1h | 0,8 | bestias que crían | mirar la zona salvaje | 69,9 % | 0,1380 | 0,1114 | 0,3240 | 0,0420 |
| V1h | 0,8 | bestias que crían | mirar el bosque | 75,7 % | 0,0866 | 0,0713 | 0,2123 | 0,0264 |
| V1h | 0,8 | **las diez** | mirar la zona salvaje | 81,2 % | 0,1751 | 0,1635 | 0,3702 | 0,0507 |
| V1h | 0,8 | **las diez** | mirar el bosque | 85,9 % | 0,0993 | 0,0807 | 0,2253 | 0,0287 |
| V1r | 0,2 | abundancia | mirar la zona salvaje | 93,0 % | 0,0639 | 0,0690 | 0,1034 | 0,0147 |
| V1r | 0,2 | abundancia | mirar el bosque | 95,5 % | 0,0308 | 0,0255 | 0,0605 | 0,0076 |
| V1r | 0,2 | normal | mirar la zona salvaje | 93,1 % | 0,0540 | 0,0533 | 0,0945 | 0,0175 |
| V1r | 0,2 | normal | mirar el bosque | 94,9 % | 0,0294 | 0,0257 | 0,0599 | 0,0099 |
| V1r | 0,2 | sequía | mirar la zona salvaje | 91,0 % | 0,0462 | 0,0427 | 0,0893 | 0,0158 |
| V1r | 0,2 | sequía | mirar el bosque | 93,4 % | 0,0283 | 0,0248 | 0,0584 | 0,0096 |
| V1r | 0,2 | sequía dura | mirar la zona salvaje | 80,6 % | 0,0382 | 0,0317 | 0,0905 | 0,0161 |
| V1r | 0,2 | sequía dura | mirar el bosque | 88,9 % | 0,0284 | 0,0228 | 0,0645 | 0,0123 |
| V1r | 0,2 | bestias que crían | mirar la zona salvaje | 83,4 % | 0,0450 | 0,0480 | 0,0876 | 0,0169 |
| V1r | 0,2 | bestias que crían | mirar el bosque | 85,3 % | 0,0275 | 0,0236 | 0,0595 | 0,0102 |
| V1r | 0,2 | **las diez** | mirar la zona salvaje | 89,1 % | 0,0509 | 0,0508 | 0,0957 | 0,0161 |
| V1r | 0,2 | **las diez** | mirar el bosque | 92,3 % | 0,0291 | 0,0248 | 0,0607 | 0,0096 |
| V1r | 0,4 | abundancia | mirar la zona salvaje | 93,0 % | 0,1279 | 0,1381 | 0,2069 | 0,0268 |
| V1r | 0,4 | abundancia | mirar el bosque | 95,5 % | 0,0616 | 0,0510 | 0,1211 | 0,0145 |
| V1r | 0,4 | normal | mirar la zona salvaje | 93,1 % | 0,1080 | 0,1067 | 0,1890 | 0,0333 |
| V1r | 0,4 | normal | mirar el bosque | 94,9 % | 0,0589 | 0,0514 | 0,1199 | 0,0191 |
| V1r | 0,4 | sequía | mirar la zona salvaje | 91,0 % | 0,0924 | 0,0854 | 0,1785 | 0,0304 |
| V1r | 0,4 | sequía | mirar el bosque | 93,4 % | 0,0565 | 0,0497 | 0,1167 | 0,0187 |
| V1r | 0,4 | sequía dura | mirar la zona salvaje | 80,6 % | 0,0764 | 0,0635 | 0,1810 | 0,0313 |
| V1r | 0,4 | sequía dura | mirar el bosque | 88,9 % | 0,0568 | 0,0455 | 0,1289 | 0,0241 |
| V1r | 0,4 | bestias que crían | mirar la zona salvaje | 83,4 % | 0,0900 | 0,0961 | 0,1752 | 0,0327 |
| V1r | 0,4 | bestias que crían | mirar el bosque | 85,3 % | 0,0549 | 0,0473 | 0,1190 | 0,0200 |
| V1r | 0,4 | **las diez** | mirar la zona salvaje | 89,1 % | 0,1019 | 0,1016 | 0,1915 | 0,0307 |
| V1r | 0,4 | **las diez** | mirar el bosque | 92,3 % | 0,0582 | 0,0495 | 0,1215 | 0,0186 |
| V1r | 0,8 | abundancia | mirar la zona salvaje | 93,0 % | 0,2558 | 0,2761 | 0,4137 | 0,0433 |
| V1r | 0,8 | abundancia | mirar el bosque | 95,5 % | 0,1233 | 0,1019 | 0,2422 | 0,0264 |
| V1r | 0,8 | normal | mirar la zona salvaje | 93,1 % | 0,2160 | 0,2134 | 0,3780 | 0,0597 |
| V1r | 0,8 | normal | mirar el bosque | 94,9 % | 0,1177 | 0,1028 | 0,2398 | 0,0360 |
| V1r | 0,8 | sequía | mirar la zona salvaje | 91,0 % | 0,1849 | 0,1709 | 0,3570 | 0,0558 |
| V1r | 0,8 | sequía | mirar el bosque | 93,4 % | 0,1131 | 0,0994 | 0,2334 | 0,0355 |
| V1r | 0,8 | sequía dura | mirar la zona salvaje | 80,6 % | 0,1529 | 0,1270 | 0,3620 | 0,0590 |
| V1r | 0,8 | sequía dura | mirar el bosque | 88,9 % | 0,1137 | 0,0910 | 0,2579 | 0,0465 |
| V1r | 0,8 | bestias que crían | mirar la zona salvaje | 83,4 % | 0,1801 | 0,1922 | 0,3504 | 0,0606 |
| V1r | 0,8 | bestias que crían | mirar el bosque | 85,3 % | 0,1099 | 0,0946 | 0,2380 | 0,0381 |
| V1r | 0,8 | **las diez** | mirar la zona salvaje | 89,1 % | 0,2038 | 0,2031 | 0,3829 | 0,0549 |
| V1r | 0,8 | **las diez** | mirar el bosque | 92,3 % | 0,1165 | 0,0990 | 0,2430 | 0,0350 |
| V2 | 0,2 | abundancia | mirar la zona salvaje | 93,0 % | 0,0613 | 0,0658 | 0,0983 | 0,0613 |
| V2 | 0,2 | abundancia | mirar el bosque | 95,5 % | 0,0298 | 0,0246 | 0,0591 | 0,0298 |
| V2 | 0,2 | normal | mirar la zona salvaje | 93,1 % | 0,0518 | 0,0521 | 0,0908 | 0,0518 |
| V2 | 0,2 | normal | mirar el bosque | 94,9 % | 0,0286 | 0,0243 | 0,0589 | 0,0286 |
| V2 | 0,2 | sequía | mirar la zona salvaje | 91,0 % | 0,0457 | 0,0413 | 0,0893 | 0,0457 |
| V2 | 0,2 | sequía | mirar el bosque | 93,4 % | 0,0282 | 0,0243 | 0,0577 | 0,0282 |
| V2 | 0,2 | sequía dura | mirar la zona salvaje | 80,8 % | 0,0382 | 0,0312 | 0,0893 | 0,0382 |
| V2 | 0,2 | sequía dura | mirar el bosque | 88,9 % | 0,0285 | 0,0223 | 0,0645 | 0,0285 |
| V2 | 0,2 | bestias que crían | mirar la zona salvaje | 83,4 % | 0,0450 | 0,0477 | 0,0876 | 0,0450 |
| V2 | 0,2 | bestias que crían | mirar el bosque | 85,3 % | 0,0273 | 0,0231 | 0,0596 | 0,0273 |
| V2 | 0,2 | **las diez** | mirar la zona salvaje | 89,1 % | 0,0497 | 0,0496 | 0,0915 | 0,0497 |
| V2 | 0,2 | **las diez** | mirar el bosque | 92,3 % | 0,0286 | 0,0238 | 0,0595 | 0,0286 |
| V2 | 0,4 | abundancia | mirar la zona salvaje | 93,0 % | 0,1226 | 0,1316 | 0,1967 | 0,1226 |
| V2 | 0,4 | abundancia | mirar el bosque | 95,5 % | 0,0595 | 0,0491 | 0,1181 | 0,0595 |
| V2 | 0,4 | normal | mirar la zona salvaje | 93,1 % | 0,1037 | 0,1042 | 0,1817 | 0,1037 |
| V2 | 0,4 | normal | mirar el bosque | 94,9 % | 0,0572 | 0,0486 | 0,1178 | 0,0572 |
| V2 | 0,4 | sequía | mirar la zona salvaje | 91,0 % | 0,0914 | 0,0826 | 0,1785 | 0,0914 |
| V2 | 0,4 | sequía | mirar el bosque | 93,4 % | 0,0563 | 0,0487 | 0,1154 | 0,0563 |
| V2 | 0,4 | sequía dura | mirar la zona salvaje | 80,8 % | 0,0765 | 0,0624 | 0,1785 | 0,0765 |
| V2 | 0,4 | sequía dura | mirar el bosque | 88,9 % | 0,0571 | 0,0447 | 0,1289 | 0,0571 |
| V2 | 0,4 | bestias que crían | mirar la zona salvaje | 83,4 % | 0,0900 | 0,0954 | 0,1751 | 0,0900 |
| V2 | 0,4 | bestias que crían | mirar el bosque | 85,3 % | 0,0547 | 0,0463 | 0,1192 | 0,0547 |
| V2 | 0,4 | **las diez** | mirar la zona salvaje | 89,1 % | 0,0994 | 0,0993 | 0,1829 | 0,0994 |
| V2 | 0,4 | **las diez** | mirar el bosque | 92,3 % | 0,0572 | 0,0476 | 0,1190 | 0,0572 |
| V2 | 0,8 | abundancia | mirar la zona salvaje | 93,0 % | 0,2452 | 0,2632 | 0,3934 | 0,2452 |
| V2 | 0,8 | abundancia | mirar el bosque | 95,5 % | 0,1190 | 0,0983 | 0,2362 | 0,1190 |
| V2 | 0,8 | normal | mirar la zona salvaje | 93,1 % | 0,2073 | 0,2083 | 0,3633 | 0,2073 |
| V2 | 0,8 | normal | mirar el bosque | 94,9 % | 0,1144 | 0,0971 | 0,2357 | 0,1144 |
| V2 | 0,8 | sequía | mirar la zona salvaje | 91,0 % | 0,1827 | 0,1653 | 0,3570 | 0,1827 |
| V2 | 0,8 | sequía | mirar el bosque | 93,4 % | 0,1126 | 0,0973 | 0,2308 | 0,1126 |
| V2 | 0,8 | sequía dura | mirar la zona salvaje | 80,8 % | 0,1530 | 0,1247 | 0,3570 | 0,1530 |
| V2 | 0,8 | sequía dura | mirar el bosque | 88,9 % | 0,1141 | 0,0894 | 0,2579 | 0,1141 |
| V2 | 0,8 | bestias que crían | mirar la zona salvaje | 83,4 % | 0,1800 | 0,1909 | 0,3502 | 0,1800 |
| V2 | 0,8 | bestias que crían | mirar el bosque | 85,3 % | 0,1094 | 0,0926 | 0,2383 | 0,1094 |
| V2 | 0,8 | **las diez** | mirar la zona salvaje | 89,1 % | 0,1988 | 0,1986 | 0,3659 | 0,1988 |
| V2 | 0,8 | **las diez** | mirar el bosque | 92,3 % | 0,1144 | 0,0952 | 0,2380 | 0,1144 |

### Dos. En qué parte de las decisiones cambia la ganadora, y hacia qué

R1 y R2: la sombra sin la fila nueva (solo se quitan la fila vieja y el ir_frontera, y entran las dos opciones de ir a mirar sin fila), con el motor y con la suma; es la referencia, no un k. En V3 no hay opciones de ir a mirar: su viaje es el ir_frontera de la criatura, que va en «otra cosa».

| variante | k | grupo | decisiones | cambia | a mirar la zona salvaje | a mirar el bosque | a otra cosa | las otras más frecuentes |
|---|---|---|---|---|---|---|---|---|
| R1 | — | abundancia | 122732 | 0,4 % | 0,8 % | 0,0 % | 99,2 % | quedarse 251; mover 83; ir_casa 38 |
| R1 | — | normal | 108301 | 0,4 % | 1,4 % | 0,0 % | 98,6 % | quedarse 272; mover 70; coger 20 |
| R1 | — | sequía | 101671 | 0,4 % | 3,2 % | 0,0 % | 96,8 % | quedarse 237; ir_casa 38; mover 37 |
| R1 | — | sequía dura | 72092 | 0,6 % | 1,1 % | 0,0 % | 98,9 % | quedarse 248; mover 103; coger 21 |
| R1 | — | bestias que crían | 94542 | 0,4 % | 7,3 % | 0,0 % | 92,7 % | quedarse 173; mover 73; ir_casa 22 |
| R1 | — | **las diez** | 499338 | 0,4 % | 2,5 % | 0,0 % | 97,5 % | quedarse 1181; mover 366; ir_casa 121 |
| R2 | — | abundancia | 122732 | 0,3 % | 4,1 % | 0,0 % | 95,9 % | quedarse 162; ir_matorral 41; ir_pareja 36 |
| R2 | — | normal | 108301 | 0,3 % | 1,8 % | 0,0 % | 98,2 % | quedarse 160; ir_botin 24; coger 22 |
| R2 | — | sequía | 101671 | 0,4 % | 19,1 % | 0,0 % | 80,9 % | quedarse 176; ir_matorral 42; coger 24 |
| R2 | — | sequía dura | 72092 | 0,4 % | 1,6 % | 0,0 % | 98,4 % | quedarse 161; coger 41; mover 32 |
| R2 | — | bestias que crían | 94542 | 0,2 % | 16,9 % | 0,0 % | 83,1 % | quedarse 89; mover 34; ir_pareja 18 |
| R2 | — | **las diez** | 499338 | 0,3 % | 8,8 % | 0,0 % | 91,2 % | quedarse 748; mover 120; coger 116 |
| V1 | 0,2 | abundancia | 122732 | 0,4 % | 0,9 % | 8,0 % | 91,1 % | quedarse 247; mover 80; ir_casa 38 |
| V1 | 0,2 | normal | 108301 | 0,4 % | 2,7 % | 9,6 % | 87,7 % | quedarse 269; mover 68; coger 20 |
| V1 | 0,2 | sequía | 101671 | 0,5 % | 5,4 % | 8,4 % | 86,3 % | quedarse 233; ir_casa 38; mover 33 |
| V1 | 0,2 | sequía dura | 72092 | 0,7 % | 3,4 % | 5,7 % | 90,9 % | quedarse 245; mover 101; coger 21 |
| V1 | 0,2 | bestias que crían | 94542 | 0,4 % | 8,5 % | 10,6 % | 80,8 % | quedarse 166; mover 66; ir_casa 22 |
| V1 | 0,2 | **las diez** | 499338 | 0,5 % | 3,9 % | 8,4 % | 87,7 % | quedarse 1160; mover 348; ir_casa 120 |
| V1 | 0,4 | abundancia | 122732 | 0,5 % | 2,1 % | 13,7 % | 84,3 % | quedarse 239; mover 79; ir_casa 38 |
| V1 | 0,4 | normal | 108301 | 0,6 % | 7,7 % | 26,1 % | 66,2 % | quedarse 257; mover 67; coger 20 |
| V1 | 0,4 | sequía | 101671 | 0,5 % | 5,9 % | 16,9 % | 77,2 % | quedarse 224; ir_casa 38; mover 32 |
| V1 | 0,4 | sequía dura | 72092 | 0,7 % | 4,9 % | 16,6 % | 78,5 % | quedarse 234; mover 100; coger 21 |
| V1 | 0,4 | bestias que crían | 94542 | 0,5 % | 22,4 % | 10,9 % | 66,7 % | quedarse 162; mover 66; ir_casa 22 |
| V1 | 0,4 | **las diez** | 499338 | 0,5 % | 8,1 % | 17,2 % | 74,7 % | quedarse 1116; mover 344; ir_casa 120 |
| V1 | 0,8 | abundancia | 122732 | 0,6 % | 8,4 % | 28,8 % | 62,8 % | quedarse 204; mover 78; ir_casa 38 |
| V1 | 0,8 | normal | 108301 | 0,9 % | 8,7 % | 55,5 % | 35,8 % | quedarse 220; mover 67; coger 20 |
| V1 | 0,8 | sequía | 101671 | 0,8 % | 18,2 % | 35,6 % | 46,2 % | quedarse 188; ir_casa 38; mover 31 |
| V1 | 0,8 | sequía dura | 72092 | 1,4 % | 15,8 % | 45,3 % | 38,9 % | quedarse 198; mover 100; coger 21 |
| V1 | 0,8 | bestias que crían | 94542 | 0,8 % | 31,2 % | 29,3 % | 39,4 % | quedarse 146; mover 65; ir_casa 22 |
| V1 | 0,8 | **las diez** | 499338 | 0,8 % | 15,9 % | 40,4 % | 43,7 % | quedarse 956; mover 341; ir_casa 120 |
| V1a | 0,2 | abundancia | 122732 | 0,4 % | 0,9 % | 4,3 % | 94,8 % | quedarse 251; mover 81; ir_casa 38 |
| V1a | 0,2 | normal | 108301 | 0,4 % | 2,3 % | 8,0 % | 89,7 % | quedarse 272; mover 68; coger 20 |
| V1a | 0,2 | sequía | 101671 | 0,5 % | 5,0 % | 6,1 % | 88,9 % | quedarse 237; ir_casa 38; mover 33 |
| V1a | 0,2 | sequía dura | 72092 | 0,6 % | 3,4 % | 3,8 % | 92,7 % | quedarse 248; mover 101; coger 21 |
| V1a | 0,2 | bestias que crían | 94542 | 0,4 % | 8,6 % | 9,1 % | 82,3 % | quedarse 171; mover 66; ir_casa 22 |
| V1a | 0,2 | **las diez** | 499338 | 0,5 % | 3,8 % | 6,1 % | 90,1 % | quedarse 1179; mover 349; ir_casa 121 |
| V1a | 0,4 | abundancia | 122732 | 0,4 % | 0,9 % | 4,8 % | 94,2 % | quedarse 248; mover 81; ir_casa 38 |
| V1a | 0,4 | normal | 108301 | 0,5 % | 5,3 % | 14,4 % | 80,2 % | quedarse 269; mover 68; coger 20 |
| V1a | 0,4 | sequía | 101671 | 0,5 % | 5,8 % | 9,8 % | 84,4 % | quedarse 234; ir_casa 38; mover 33 |
| V1a | 0,4 | sequía dura | 72092 | 0,7 % | 4,0 % | 8,7 % | 87,3 % | quedarse 246; mover 101; coger 21 |
| V1a | 0,4 | bestias que crían | 94542 | 0,4 % | 9,4 % | 11,0 % | 79,6 % | quedarse 166; mover 66; ir_casa 22 |
| V1a | 0,4 | **las diez** | 499338 | 0,5 % | 4,8 % | 9,7 % | 85,5 % | quedarse 1163; mover 349; ir_casa 121 |
| V1a | 0,8 | abundancia | 122732 | 0,4 % | 1,6 % | 7,7 % | 90,7 % | quedarse 240; mover 80; ir_casa 38 |
| V1a | 0,8 | normal | 108301 | 0,6 % | 10,4 % | 23,3 % | 66,3 % | quedarse 263; mover 68; coger 20 |
| V1a | 0,8 | sequía | 101671 | 0,5 % | 12,3 % | 17,0 % | 70,7 % | quedarse 225; ir_casa 38; mover 33 |
| V1a | 0,8 | sequía dura | 72092 | 0,9 % | 12,8 % | 20,5 % | 66,7 % | quedarse 238; mover 101; coger 21 |
| V1a | 0,8 | bestias que crían | 94542 | 0,5 % | 16,5 % | 18,0 % | 65,5 % | quedarse 164; mover 66; ir_casa 22 |
| V1a | 0,8 | **las diez** | 499338 | 0,6 % | 10,6 % | 17,5 % | 71,8 % | quedarse 1130; mover 348; ir_casa 120 |
| V1h | 0,2 | abundancia | 122732 | 0,4 % | 0,9 % | 8,0 % | 91,1 % | quedarse 247; mover 80; ir_casa 38 |
| V1h | 0,2 | normal | 108301 | 0,4 % | 2,7 % | 9,1 % | 88,2 % | quedarse 269; mover 68; coger 20 |
| V1h | 0,2 | sequía | 101671 | 0,5 % | 4,3 % | 8,2 % | 87,4 % | quedarse 233; ir_casa 38; mover 34 |
| V1h | 0,2 | sequía dura | 72092 | 0,6 % | 1,9 % | 4,5 % | 93,5 % | quedarse 245; mover 102; coger 21 |
| V1h | 0,2 | bestias que crían | 94542 | 0,4 % | 7,1 % | 10,3 % | 82,5 % | quedarse 166; mover 66; ir_casa 22 |
| V1h | 0,2 | **las diez** | 499338 | 0,5 % | 3,2 % | 7,9 % | 88,9 % | quedarse 1160; mover 350; ir_casa 120 |
| V1h | 0,4 | abundancia | 122732 | 0,5 % | 2,1 % | 13,7 % | 84,3 % | quedarse 239; mover 79; ir_casa 38 |
| V1h | 0,4 | normal | 108301 | 0,5 % | 5,5 % | 22,0 % | 72,5 % | quedarse 258; mover 67; coger 20 |
| V1h | 0,4 | sequía | 101671 | 0,5 % | 4,3 % | 15,0 % | 80,7 % | quedarse 224; ir_casa 38; mover 33 |
| V1h | 0,4 | sequía dura | 72092 | 0,7 % | 3,0 % | 13,7 % | 83,3 % | quedarse 234; mover 101; coger 21 |
| V1h | 0,4 | bestias que crían | 94542 | 0,5 % | 20,9 % | 10,3 % | 68,8 % | quedarse 162; mover 66; ir_casa 22 |
| V1h | 0,4 | **las diez** | 499338 | 0,5 % | 6,7 % | 15,2 % | 78,2 % | quedarse 1117; mover 346; ir_casa 120 |
| V1h | 0,8 | abundancia | 122732 | 0,6 % | 7,9 % | 28,8 % | 63,3 % | quedarse 204; mover 78; ir_casa 38 |
| V1h | 0,8 | normal | 108301 | 0,8 % | 5,1 % | 54,7 % | 40,2 % | quedarse 221; mover 67; coger 20 |
| V1h | 0,8 | sequía | 101671 | 0,7 % | 13,7 % | 35,6 % | 50,7 % | quedarse 188; ir_casa 38; mover 32 |
| V1h | 0,8 | sequía dura | 72092 | 1,3 % | 14,9 % | 44,6 % | 40,5 % | quedarse 199; mover 100; coger 21 |
| V1h | 0,8 | bestias que crían | 94542 | 0,7 % | 27,9 % | 27,3 % | 44,8 % | quedarse 147; mover 65; ir_casa 22 |
| V1h | 0,8 | **las diez** | 499338 | 0,8 % | 13,3 % | 39,6 % | 47,1 % | quedarse 959; mover 342; ir_casa 120 |
| V1r | 0,2 | abundancia | 122732 | 0,5 % | 1,6 % | 13,1 % | 85,3 % | quedarse 229; mover 79; ir_casa 38 |
| V1r | 0,2 | normal | 108301 | 0,5 % | 7,9 % | 21,2 % | 70,9 % | quedarse 249; mover 67; coger 20 |
| V1r | 0,2 | sequía | 101671 | 0,5 % | 7,5 % | 20,3 % | 72,2 % | quedarse 213; ir_casa 38; mover 32 |
| V1r | 0,2 | sequía dura | 72092 | 0,8 % | 3,7 % | 20,7 % | 75,6 % | quedarse 225; mover 101; coger 21 |
| V1r | 0,2 | bestias que crían | 94542 | 0,4 % | 9,5 % | 12,0 % | 78,5 % | quedarse 163; mover 66; ir_casa 22 |
| V1r | 0,2 | **las diez** | 499338 | 0,5 % | 5,8 % | 17,8 % | 76,5 % | quedarse 1079; mover 345; ir_casa 120 |
| V1r | 0,4 | abundancia | 122732 | 0,5 % | 2,9 % | 20,5 % | 76,6 % | quedarse 214; mover 79; ir_casa 38 |
| V1r | 0,4 | normal | 108301 | 0,8 % | 9,1 % | 45,5 % | 45,5 % | quedarse 231; mover 67; coger 20 |
| V1r | 0,4 | sequía | 101671 | 0,7 % | 12,1 % | 34,1 % | 53,8 % | quedarse 198; ir_casa 38; mover 32 |
| V1r | 0,4 | sequía dura | 72092 | 1,2 % | 14,9 % | 39,4 % | 45,7 % | quedarse 209; mover 100; coger 21 |
| V1r | 0,4 | bestias que crían | 94542 | 0,7 % | 30,4 % | 21,4 % | 48,2 % | quedarse 154; mover 65; ir_casa 22 |
| V1r | 0,4 | **las diez** | 499338 | 0,7 % | 13,6 % | 33,5 % | 52,9 % | quedarse 1006; mover 343; ir_casa 120 |
| V1r | 0,8 | abundancia | 122732 | 0,7 % | 13,4 % | 34,0 % | 52,6 % | quedarse 199; mover 79; ir_casa 37 |
| V1r | 0,8 | normal | 108301 | 1,4 % | 31,1 % | 46,2 % | 22,7 % | quedarse 212; mover 62; coger 20 |
| V1r | 0,8 | sequía | 101671 | 1,5 % | 46,9 % | 29,9 % | 23,2 % | quedarse 183; ir_casa 37; mover 32 |
| V1r | 0,8 | sequía dura | 72092 | 2,1 % | 35,7 % | 40,1 % | 24,1 % | quedarse 190; mover 100; coger 21 |
| V1r | 0,8 | bestias que crían | 94542 | 1,0 % | 38,9 % | 32,8 % | 28,3 % | quedarse 139; mover 62; coger 18 |
| V1r | 0,8 | **las diez** | 499338 | 1,3 % | 34,7 % | 37,3 % | 28,0 % | quedarse 923; mover 335; ir_casa 109 |
| V2 | 0,2 | abundancia | 122732 | 0,6 % | 11,3 % | 51,8 % | 36,9 % | quedarse 118; ir_matorral 41; coger 26 |
| V2 | 0,2 | normal | 108301 | 0,5 % | 17,5 % | 40,0 % | 42,4 % | quedarse 121; ir_botin 24; coger 22 |
| V2 | 0,2 | sequía | 101671 | 0,8 % | 25,4 % | 40,1 % | 34,5 % | quedarse 131; ir_matorral 42; coger 24 |
| V2 | 0,2 | sequía dura | 72092 | 0,8 % | 7,1 % | 47,9 % | 45,0 % | quedarse 115; coger 41; mover 27 |
| V2 | 0,2 | bestias que crían | 94542 | 0,4 % | 36,8 % | 19,2 % | 44,0 % | quedarse 73; mover 30; ir_pareja 16 |
| V2 | 0,2 | **las diez** | 499338 | 0,6 % | 18,4 % | 42,0 % | 39,6 % | quedarse 558; coger 116; mover 97 |
| V2 | 0,4 | abundancia | 122732 | 0,8 % | 19,4 % | 55,0 % | 25,6 % | quedarse 84; ir_matorral 41; coger 26 |
| V2 | 0,4 | normal | 108301 | 0,8 % | 15,6 % | 60,4 % | 24,0 % | quedarse 103; ir_botin 24; coger 22 |
| V2 | 0,4 | sequía | 101671 | 0,9 % | 24,3 % | 51,3 % | 24,5 % | quedarse 97; ir_matorral 42; coger 24 |
| V2 | 0,4 | sequía dura | 72092 | 1,4 % | 15,7 % | 61,6 % | 22,7 % | quedarse 92; coger 41; mover 26 |
| V2 | 0,4 | bestias que crían | 94542 | 0,6 % | 30,3 % | 41,4 % | 28,4 % | quedarse 66; mover 30; ir_pareja 16 |
| V2 | 0,4 | **las diez** | 499338 | 0,9 % | 20,2 % | 55,1 % | 24,7 % | quedarse 442; coger 116; ir_matorral 94 |
| V2 | 0,8 | abundancia | 122732 | 1,2 % | 20,1 % | 63,6 % | 16,3 % | quedarse 74; ir_matorral 41; coger 26 |
| V2 | 0,8 | normal | 108301 | 1,2 % | 13,1 % | 72,3 % | 14,6 % | quedarse 94; ir_botin 24; coger 22 |
| V2 | 0,8 | sequía | 101671 | 1,4 % | 27,2 % | 57,8 % | 15,0 % | quedarse 87; ir_matorral 42; coger 24 |
| V2 | 0,8 | sequía dura | 72092 | 1,8 % | 16,5 % | 67,4 % | 16,2 % | quedarse 84; coger 41; mover 26 |
| V2 | 0,8 | bestias que crían | 94542 | 1,0 % | 46,8 % | 37,5 % | 15,6 % | quedarse 58; mover 30; ir_pareja 16 |
| V2 | 0,8 | **las diez** | 499338 | 1,3 % | 23,3 % | 61,2 % | 15,5 % | quedarse 397; coger 116; ir_matorral 93 |
| V3 | 0,2 | abundancia | 122732 | 9,7 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 3832; mover 2499; ir_pareja 2021 |
| V3 | 0,2 | normal | 108301 | 9,2 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 2693; ir_pareja 1772; mover 1732 |
| V3 | 0,2 | sequía | 101671 | 7,0 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 2376; ir_pareja 1267; mover 1169 |
| V3 | 0,2 | sequía dura | 72092 | 9,4 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 1690; ir_pareja 1398; ir_bosque 1217 |
| V3 | 0,2 | bestias que crían | 94542 | 4,1 % | 0,0 % | 0,0 % | 100,0 % | ir_pareja 745; ir_botin 744; mover 689 |
| V3 | 0,2 | **las diez** | 499338 | 7,9 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 11335; mover 7210; ir_pareja 7203 |
| V3 | 0,4 | abundancia | 122732 | 19,4 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 7611; mover 4453; ir_pareja 4026 |
| V3 | 0,4 | normal | 108301 | 16,9 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 4778; ir_pareja 3396; ir_bosque 2260 |
| V3 | 0,4 | sequía | 101671 | 12,7 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 3971; ir_bosque 2189; ir_pareja 1934 |
| V3 | 0,4 | sequía dura | 72092 | 14,4 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 2543; ir_botin 2071; ir_pareja 1655 |
| V3 | 0,4 | bestias que crían | 94542 | 8,2 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 1684; mover 1165; ir_pareja 1107 |
| V3 | 0,4 | **las diez** | 499338 | 14,6 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 20115; ir_pareja 12118; mover 10693 |
| V3 | 0,8 | abundancia | 122732 | 34,4 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 9663; ir_bosque 7460; ir_matorral 6063 |
| V3 | 0,8 | normal | 108301 | 31,4 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 9149; ir_frontera 5212; ir_botin 5063 |
| V3 | 0,8 | sequía | 101671 | 20,3 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 6135; ir_botin 3673; ir_pareja 2313 |
| V3 | 0,8 | sequía dura | 72092 | 24,5 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 7013; ir_frontera 2880; ir_botin 1781 |
| V3 | 0,8 | bestias que crían | 94542 | 16,7 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 3740; ir_frontera 2995; ir_botin 2355 |
| V3 | 0,8 | **las diez** | 499338 | 26,1 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 33497; ir_botin 22535; ir_frontera 16087 |

### Tres. Qué opción deja de ganar en los cambios (las diez)

La que ganaba sin cambio (la del mismo valorador con la fila vieja). «ir_frontera» va aparte: en la sombra no cuenta, así que cuando era la ganadora, siempre cambia.

| variante | k | cambian | quedarse | trabajar | ir_frontera | lo demás | lo demás, las más frecuentes |
|---|---|---|---|---|---|---|---|
| R1 | — | 2195 | 16,1 % | 3,3 % | 15,7 % | 65,0 % | mover 423; ir_pareja 409; ir_bosque 147 |
| R2 | — | 1591 | 7,6 % | 1,3 % | 15,5 % | 75,7 % | mover 315; ir_pareja 283; ir_matorral 143 |
| V1 | 0,2 | 2357 | 16,0 % | 3,1 % | 14,6 % | 66,4 % | mover 473; ir_pareja 423; ir_bosque 215 |
| V1 | 0,4 | 2695 | 25,4 % | 2,8 % | 12,8 % | 59,1 % | mover 478; ir_pareja 429; ir_bosque 219 |
| V1 | 0,8 | 4238 | 48,9 % | 1,9 % | 8,1 % | 41,1 % | mover 544; ir_pareja 469; ir_bosque 229 |
| V1a | 0,2 | 2326 | 15,5 % | 3,1 % | 14,8 % | 66,6 % | mover 472; ir_pareja 415; ir_bosque 212 |
| V1a | 0,4 | 2433 | 18,3 % | 3,1 % | 14,1 % | 64,4 % | mover 476; ir_pareja 416; ir_bosque 216 |
| V1a | 0,8 | 2836 | 26,2 % | 2,7 % | 12,1 % | 58,9 % | mover 527; ir_pareja 439; ir_bosque 227 |
| V1h | 0,2 | 2329 | 15,8 % | 3,1 % | 14,8 % | 66,3 % | mover 463; ir_pareja 420; ir_bosque 207 |
| V1h | 0,4 | 2579 | 23,5 % | 2,9 % | 13,3 % | 60,3 % | mover 464; ir_pareja 426; ir_bosque 207 |
| V1h | 0,8 | 3934 | 47,9 % | 2,0 % | 8,7 % | 41,4 % | mover 484; ir_pareja 462; ir_bosque 206 |
| V1r | 0,2 | 2602 | 23,8 % | 2,8 % | 13,2 % | 60,1 % | mover 476; ir_pareja 422; ir_bosque 207 |
| V1r | 0,4 | 3623 | 42,1 % | 2,1 % | 9,5 % | 46,3 % | mover 522; ir_pareja 450; ir_bosque 231 |
| V1r | 0,8 | 6438 | 60,8 % | 1,5 % | 5,3 % | 32,4 % | mover 596; ir_pareja 529; ir_bosque 309 |
| V2 | 0,2 | 3002 | 41,4 % | 0,8 % | 8,2 % | 49,7 % | mover 377; ir_pareja 328; ir_bosque 231 |
| V2 | 0,4 | 4292 | 52,9 % | 2,0 % | 5,7 % | 39,4 % | mover 393; ir_pareja 366; ir_bosque 240 |
| V2 | 0,8 | 6444 | 57,1 % | 3,8 % | 3,8 % | 35,3 % | dar 428; mover 422; ir_pareja 404 |
| V3 | 0,2 | 39611 | 89,4 % | 1,1 % | 0,0 % | 9,5 % | mover 1213; coger 729; ir_pareja 477 |
| V3 | 0,4 | 73142 | 89,1 % | 1,8 % | 0,0 % | 9,1 % | mover 1861; coger 1372; ir_pareja 931 |
| V3 | 0,8 | 130321 | 86,6 % | 3,4 % | 0,0 % | 10,0 % | mover 2945; coger 2716; ir_pareja 1879 |

### Cuatro. Con la bestia a la vista (las diez: 1473 decisiones de día)

| variante | k | cambian | hacia ir a mirar | de esas, acaban más cerca de la bestia | (cualquier ganadora que cambia y acaba más cerca de la bestia) |
|---|---|---|---|---|---|
| R1 | — | 7 | 2 | 0 | 0 |
| R2 | — | 3 | 1 | 0 | 0 |
| V1 | 0,2 | 7 | 2 | 0 | 0 |
| V1 | 0,4 | 7 | 2 | 0 | 0 |
| V1 | 0,8 | 7 | 2 | 0 | 0 |
| V1a | 0,2 | 7 | 2 | 0 | 0 |
| V1a | 0,4 | 7 | 2 | 0 | 0 |
| V1a | 0,8 | 7 | 2 | 0 | 0 |
| V1h | 0,2 | 7 | 2 | 0 | 0 |
| V1h | 0,4 | 7 | 2 | 0 | 0 |
| V1h | 0,8 | 7 | 2 | 0 | 0 |
| V1r | 0,2 | 7 | 2 | 0 | 0 |
| V1r | 0,4 | 7 | 2 | 0 | 0 |
| V1r | 0,8 | 7 | 2 | 0 | 0 |
| V2 | 0,2 | 3 | 1 | 0 | 0 |
| V2 | 0,4 | 3 | 1 | 0 | 0 |
| V2 | 0,8 | 3 | 1 | 0 | 0 |
| V3 | 0,2 | 1 | 0 | 0 | 0 |
| V3 | 0,4 | 6 | 0 | 0 | 1 |
| V3 | 0,8 | 46 | 0 | 0 | 24 |

#### Todos los casos en que, con la bestia a la vista, gana un viaje de ir a mirar que acaba más cerca de ella

Ninguno.


### Cinco. Por tramos de cinco días (las diez): parte de las decisiones de día que cambian

| variante | k | días 1-5 | días 6-10 | días 11-15 | días 16-20 | días 21-25 | días 26-30 | días 31-35 | días 36-40 |
|---|---|---|---|---|---|---|---|---|---|
| R1 | — | 2,5 % | 0,3 % | 0,1 % | 0,0 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % |
| R2 | — | 1,8 % | 0,2 % | 0,1 % | 0,1 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % |
| V1 | 0,2 | 2,6 % | 0,3 % | 0,1 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| V1 | 0,4 | 2,9 % | 0,4 % | 0,2 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| V1 | 0,8 | 3,8 % | 0,8 % | 0,6 % | 0,1 % | 0,2 % | 0,4 % | 0,2 % | 0,2 % |
| V1a | 0,2 | 2,6 % | 0,3 % | 0,1 % | 0,0 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % |
| V1a | 0,4 | 2,6 % | 0,3 % | 0,2 % | 0,0 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % |
| V1a | 0,8 | 2,8 % | 0,4 % | 0,3 % | 0,1 % | 0,0 % | 0,1 % | 0,2 % | 0,1 % |
| V1h | 0,2 | 2,6 % | 0,3 % | 0,1 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| V1h | 0,4 | 2,9 % | 0,3 % | 0,1 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| V1h | 0,8 | 3,8 % | 0,8 % | 0,4 % | 0,1 % | 0,2 % | 0,3 % | 0,1 % | 0,1 % |
| V1r | 0,2 | 2,7 % | 0,4 % | 0,3 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| V1r | 0,4 | 3,3 % | 0,7 % | 0,6 % | 0,1 % | 0,1 % | 0,2 % | 0,2 % | 0,1 % |
| V1r | 0,8 | 3,9 % | 1,8 % | 1,7 % | 0,8 % | 0,4 % | 0,3 % | 0,5 % | 0,3 % |
| V2 | 0,2 | 3,1 % | 0,5 % | 0,2 % | 0,1 % | 0,2 % | 0,2 % | 0,1 % | 0,1 % |
| V2 | 0,4 | 4,1 % | 0,8 % | 0,6 % | 0,1 % | 0,2 % | 0,2 % | 0,1 % | 0,1 % |
| V2 | 0,8 | 5,7 % | 1,2 % | 1,1 % | 0,5 % | 0,3 % | 0,3 % | 0,3 % | 0,1 % |
| V3 | 0,2 | 20,3 % | 14,4 % | 9,9 % | 4,8 % | 3,5 % | 2,9 % | 2,9 % | 1,5 % |
| V3 | 0,4 | 32,9 % | 25,2 % | 19,7 % | 10,6 % | 8,2 % | 5,9 % | 6,1 % | 3,5 % |
| V3 | 0,8 | 58,1 % | 41,7 % | 33,0 % | 19,0 % | 16,0 % | 12,8 % | 11,4 % | 8,2 % |

### Seis. En los cambios: vida, hambre, comida en la bolsa, distancia al destino y «nuevo» (las diez)

«Nuevo» medio: el de la opción de ir a mirar ganadora, en los cambios hacia ir a mirar.

| variante | k | cambian | vida media | hambre media | comida en la bolsa (media) | con destino | distancia al destino (media · mediana, pasos) | hacia ir a mirar | «nuevo» medio |
|---|---|---|---|---|---|---|---|---|---|
| R1 | — | 2195 | 99,8 | -0,5 | 3,94 | 20,2 % | 8,8 · 8 | 55 | 0,112 |
| R2 | — | 1591 | 99,7 | 1,0 | 4,03 | 31,6 % | 10,7 · 9 | 140 | 0,052 |
| V1 | 0,2 | 2357 | 99,7 | -0,5 | 3,87 | 27,4 % | 9,0 · 7 | 289 | 0,177 |
| V1 | 0,4 | 2695 | 99,7 | -0,4 | 3,82 | 38,4 % | 8,2 · 6 | 682 | 0,259 |
| V1 | 0,8 | 4238 | 99,8 | 0,1 | 3,85 | 64,7 % | 7,8 · 6 | 2388 | 0,286 |
| V1a | 0,2 | 2326 | 99,7 | -0,4 | 3,86 | 25,5 % | 9,0 · 7 | 230 | 0,172 |
| V1a | 0,4 | 2433 | 99,7 | -0,3 | 3,74 | 29,5 % | 8,8 · 7 | 353 | 0,218 |
| V1a | 0,8 | 2836 | 99,8 | 0,1 | 3,36 | 40,9 % | 9,1 · 7 | 799 | 0,267 |
| V1h | 0,2 | 2329 | 99,8 | -0,5 | 3,91 | 26,4 % | 8,9 · 7 | 259 | 0,171 |
| V1h | 0,4 | 2579 | 99,9 | -0,5 | 3,94 | 35,6 % | 8,1 · 6 | 563 | 0,248 |
| V1h | 0,8 | 3934 | 99,9 | -0,2 | 4,10 | 61,9 % | 7,4 · 6 | 2080 | 0,281 |
| V1r | 0,2 | 2602 | 99,7 | -0,7 | 3,69 | 37,6 % | 8,4 · 6 | 612 | 0,214 |
| V1r | 0,4 | 3623 | 99,8 | -0,6 | 3,43 | 57,3 % | 8,1 · 6 | 1707 | 0,274 |
| V1r | 0,8 | 6438 | 99,7 | 1,1 | 2,51 | 77,4 % | 9,2 · 8 | 4633 | 0,342 |
| V2 | 0,2 | 3002 | 99,7 | -0,5 | 4,39 | 71,1 % | 7,7 · 6 | 1813 | 0,289 |
| V2 | 0,4 | 4292 | 99,8 | -0,1 | 4,32 | 82,7 % | 7,4 · 6 | 3231 | 0,299 |
| V2 | 0,8 | 6444 | 99,7 | -0,6 | 4,34 | 89,4 % | 7,8 · 6 | 5443 | 0,304 |
| V3 | 0,2 | 39611 | 99,9 | -2,0 | 3,44 | 78,9 % | 6,1 · 5 | 0 | — |
| V3 | 0,4 | 73142 | 99,8 | -1,3 | 3,61 | 82,8 % | 6,7 · 6 | 0 | — |
| V3 | 0,8 | 130321 | 99,7 | -1,0 | 3,65 | 88,0 % | 8,5 · 8 | 0 | — |

De referencia, sin cambio en V1 con k = 0,4: vida 99,2, hambre 1,0, bolsa 3,34.

### Siete. V1 frente a V1a y V1h (las diez)

| k | cambios de V1 | también cambia V1a | V1a, a la misma opción | también cambia V1h | V1h, a la misma opción | cambios de V1a | cambios de V1h |
|---|---|---|---|---|---|---|---|
| 0,2 | 2357 | 98,7 % | 97,5 % | 98,8 % | 98,7 % | 2326 | 2329 |
| 0,4 | 2695 | 90,3 % | 87,7 % | 95,7 % | 95,5 % | 2433 | 2579 |
| 0,8 | 4238 | 66,9 % | 62,5 % | 92,8 % | 92,7 % | 2836 | 3934 |

Lado a lado, en los cambios de cada una: vida · hambre · comida en la bolsa (medias)

| k | V1 | V1a | V1h |
|---|---|---|---|
| 0,2 | 99,7 · -0,5 · 3,87 | 99,7 · -0,4 · 3,86 | 99,8 · -0,5 · 3,91 |
| 0,4 | 99,7 · -0,4 · 3,82 | 99,7 · -0,3 · 3,74 | 99,9 · -0,5 · 3,94 |
| 0,8 | 99,8 · 0,1 · 3,85 | 99,8 · 0,1 · 3,36 | 99,9 · -0,2 · 4,10 |

En la sequía y la sequía dura, por tramos de cinco días: parte de las decisiones de día que cambian

| mundo | días | época | junto a la escasez | decisiones | V1 k 0,2 | V1a k 0,2 | V1h k 0,2 | V1 k 0,4 | V1a k 0,4 | V1h k 0,4 | V1 k 0,8 | V1a k 0,8 | V1h k 0,8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sequía | 1-5 | abundancia |  | 14392 | 2,6 % | 2,6 % | 2,6 % | 2,6 % | 2,6 % | 2,6 % | 2,7 % | 2,6 % | 2,7 % |
| sequía | 6-10 | normal | antes | 14659 | 0,4 % | 0,3 % | 0,4 % | 0,4 % | 0,4 % | 0,4 % | 0,5 % | 0,4 % | 0,5 % |
| sequía | 11-15 | escasez | **escasez** | 10751 | 0,2 % | 0,2 % | 0,2 % | 0,5 % | 0,3 % | 0,3 % | 1,7 % | 0,9 % | 1,3 % |
| sequía | 16-20 | normal | después | 11267 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,1 % | 0,1 % | 0,0 % |
| sequía | 21-25 | abundancia |  | 13411 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,1 % | 0,0 % | 0,1 % |
| sequía | 26-30 | normal | antes | 13709 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,5 % | 0,0 % | 0,5 % |
| sequía | 31-35 | escasez | **escasez** | 11229 | 0,0 % | 0,0 % | 0,0 % | 0,1 % | 0,1 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % |
| sequía | 36-40 | normal | después | 12253 | 0,1 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| sequía dura | 1-5 | abundancia |  | 14214 | 2,9 % | 2,8 % | 2,8 % | 3,2 % | 2,9 % | 3,1 % | 5,8 % | 3,8 % | 5,8 % |
| sequía dura | 6-10 | normal | antes | 12669 | 0,3 % | 0,3 % | 0,3 % | 0,4 % | 0,4 % | 0,3 % | 0,8 % | 0,4 % | 0,8 % |
| sequía dura | 11-15 | escasez | **escasez** | 8671 | 0,2 % | 0,2 % | 0,1 % | 0,2 % | 0,2 % | 0,1 % | 0,3 % | 0,3 % | 0,1 % |
| sequía dura | 16-20 | normal | después | 6325 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| sequía dura | 21-25 | abundancia |  | 7352 | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| sequía dura | 26-30 | normal | antes | 7512 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| sequía dura | 31-35 | escasez | **escasez** | 7410 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| sequía dura | 36-40 | normal | después | 7939 | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |

### Ocho. V1 frente a V1r y frente a V2, con el mismo k (las diez)

| frente a | k | cambian las dos | solo V1 | solo la otra | ninguna |
|---|---|---|---|---|---|
| V1r | 0,2 | 2337 | 20 | 265 | 496716 |
| V1r | 0,4 | 2609 | 86 | 1014 | 495629 |
| V1r | 0,8 | 3715 | 523 | 2723 | 492377 |
| V2 | 0,2 | 950 | 1407 | 2052 | 494929 |
| V2 | 0,4 | 1203 | 1492 | 3089 | 493554 |
| V2 | 0,8 | 2570 | 1668 | 3874 | 491226 |

#### V1 frente a V1r, k = 0,4: veinte en que solo V1 cambia (al azar, semilla 20261121)

| # | partida | turno | criatura | ganaba | V1 gana | V1r gana | fila V1 salvaje · bosque | fila V1r salvaje · bosque | «nuevo» salvaje · bosque | apuro · holgura (motor) | apuro · holgura (suma) | amenaza | filas de la foto de ahora |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | abundancia 30161 | 0 | B2 | ir_bosque | mirar el bosque | ir_bosque | 0,170 · 0,170 | 0,170 · 0,170 | 0,446 · 0,446 | 0,07 · 0,95 | 0,00 · 0,93 | 0,00 | V-RECURSOS 2,000; V-CUERPO 0,820; V-VINCULO 0,340; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; R-CURIOSIDAD-FRONTERA 0,122 |
| 2 | normal 30161 | 611 | B1 | ir_bosque | mirar el bosque | ir_bosque | 0,000 · 0,045 | 0,000 · 0,045 | 0,000 · 0,124 | 0,12 · 0,91 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,479; V-CUERPO 0,753; V-RADAR-RECURSOS 0,521; V-RADAR-VINCULO 0,421; V-VINCULO 0,379; R-CARENCIA 0,291; F-CANSANCIO 0,246; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,079; G-R-CARENCIA 0,066; R-ACOPIO 0,044; R-CURIOSIDAD-FRONTERA 0,008 |
| 3 | normal 30161 | 2458 | C1 | quedarse | mirar el bosque | quedarse | 0,193 · 0,193 | 0,193 · 0,193 | 0,545 · 0,545 | 0,08 · 0,89 | 0,15 · 0,83 | 0,00 | V-RECURSOS 1,615; V-CUERPO 0,725; V-VINCULO 0,645; R-HERMANO-FALTA 0,246; F-CANSANCIO 0,234; G-R-CARENCIA 0,150; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,119; F-HAMBRE 0,113; R-ACOPIO 0,090; V-RADAR-VINCULO 0,050 |
| 4 | normal 30162 | 477 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,02 · 0,97 | 0,00 | V-RECURSOS 1,632; V-CUERPO 0,796; V-VINCULO 0,526; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,130; G-R-CARENCIA 0,110; R-ACOPIO 0,090; F-CANSANCIO 0,089; R-CURIOSIDAD-FRONTERA 0,012 |
| 5 | normal 30162 | 483 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,02 · 0,97 | 0,00 | V-RECURSOS 1,629; V-CUERPO 0,796; V-VINCULO 0,526; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,118; G-R-CARENCIA 0,100; R-ACOPIO 0,090; F-CANSANCIO 0,086; R-CURIOSIDAD-FRONTERA 0,012 |
| 6 | normal 30162 | 484 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,03 · 0,97 | 0,00 | V-RECURSOS 1,629; V-CUERPO 0,796; V-VINCULO 0,526; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,116; G-R-CARENCIA 0,098; R-ACOPIO 0,090; F-CANSANCIO 0,086; R-CURIOSIDAD-FRONTERA 0,012 |
| 7 | normal 30162 | 485 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,03 · 0,97 | 0,00 | V-RECURSOS 1,628; V-CUERPO 0,797; V-VINCULO 0,541; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,115; G-R-CARENCIA 0,097; R-ACOPIO 0,090; F-CANSANCIO 0,086; R-CURIOSIDAD-FRONTERA 0,012 |
| 8 | normal 30162 | 486 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,03 · 0,97 | 0,00 | V-RECURSOS 1,628; V-CUERPO 0,797; V-VINCULO 0,541; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,113; G-R-CARENCIA 0,095; R-ACOPIO 0,090; F-CANSANCIO 0,085; R-CURIOSIDAD-FRONTERA 0,012 |
| 9 | normal 30162 | 494 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,04 · 0,96 | 0,00 | V-RECURSOS 1,625; V-CUERPO 0,798; V-VINCULO 0,541; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,099; R-ACOPIO 0,090; G-R-CARENCIA 0,084; F-CANSANCIO 0,081; R-CURIOSIDAD-FRONTERA 0,012 |
| 10 | normal 30162 | 498 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,04 · 0,96 | 0,00 | V-RECURSOS 1,623; V-CUERPO 0,798; V-VINCULO 0,541; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,093; R-ACOPIO 0,090; F-CANSANCIO 0,079; G-R-CARENCIA 0,079; R-CURIOSIDAD-FRONTERA 0,012 |
| 11 | normal 30162 | 504 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,04 · 0,95 | 0,00 | V-RECURSOS 1,621; V-CUERPO 0,799; V-VINCULO 0,541; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,085; F-CANSANCIO 0,076; G-R-CARENCIA 0,072; R-CURIOSIDAD-FRONTERA 0,012 |
| 12 | normal 30162 | 506 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,04 · 0,95 | 0,00 | V-RECURSOS 1,620; V-CUERPO 0,799; V-VINCULO 0,541; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,082; F-CANSANCIO 0,075; G-R-CARENCIA 0,070; R-CURIOSIDAD-FRONTERA 0,012 |
| 13 | normal 30162 | 507 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,05 · 0,95 | 0,00 | V-RECURSOS 1,620; V-CUERPO 0,800; V-VINCULO 0,541; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,081; F-CANSANCIO 0,074; G-R-CARENCIA 0,069; R-CURIOSIDAD-FRONTERA 0,012 |
| 14 | normal 30162 | 511 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,00 · 0,99 | 0,00 | V-RECURSOS 1,658; V-CUERPO 0,800; V-VINCULO 0,541; G-R-CARENCIA 0,149; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,076; F-CANSANCIO 0,074; R-CURIOSIDAD-FRONTERA 0,012 |
| 15 | normal 30162 | 515 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,00 · 0,99 | 0,00 | V-RECURSOS 1,656; V-CUERPO 0,800; V-VINCULO 0,541; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,140; R-ACOPIO 0,090; F-CANSANCIO 0,072; G-F-HAMBRE 0,071; R-CURIOSIDAD-FRONTERA 0,012 |
| 16 | normal 30162 | 517 | C1 | quedarse | mirar el bosque | quedarse | 0,218 · 0,073 | 0,218 · 0,073 | 0,545 · 0,182 | 0,00 · 1,00 | 0,00 · 0,98 | 0,00 | V-RECURSOS 1,655; V-CUERPO 0,800; V-VINCULO 0,541; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,136; R-ACOPIO 0,090; F-CANSANCIO 0,071; G-F-HAMBRE 0,069; R-CURIOSIDAD-FRONTERA 0,012 |
| 17 | normal 30162 | 910 | D2 | quedarse | mirar la zona salvaje | quedarse | 0,217 · 0,168 | 0,217 · 0,168 | 0,545 · 0,421 | 0,04 · 1,00 | 0,02 · 0,97 | 0,00 | V-RECURSOS 1,623; V-CUERPO 0,801; V-VINCULO 0,613; R-ACOPIO 0,270; V-RADAR-RECURSOS 0,166; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,107; F-CANSANCIO 0,044; G-F-HAMBRE 0,041; F-HAMBRE 0,024; S-COMPANIA 0,023 |
| 18 | normal 30162 | 917 | D2 | quedarse | mirar la zona salvaje | quedarse | 0,209 · 0,161 | 0,209 · 0,161 | 0,545 · 0,421 | 0,08 · 0,96 | 0,09 · 0,90 | 0,00 | V-RECURSOS 1,570; V-CUERPO 0,798; V-VINCULO 0,613; R-ACOPIO 0,270; V-RADAR-RECURSOS 0,166; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,096; R-CARENCIA 0,087; F-HAMBRE 0,041; F-CANSANCIO 0,041; G-F-HAMBRE 0,036; S-COMPANIA 0,023 |
| 19 | sequía 30161 | 2464 | B2 | ir_pareja | mirar el bosque | ir_pareja | 0,105 · 0,038 | 0,105 · 0,038 | 0,273 · 0,099 | 0,05 · 0,96 | 0,09 · 0,89 | 0,00 | V-RECURSOS 1,589; V-CUERPO 0,782; V-VINCULO 0,543; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,139; F-CANSANCIO 0,138; V-RADAR-RECURSOS 0,137; G-R-CARENCIA 0,056; R-CARENCIA 0,034; S-SOLEDAD 0,018 |
| 20 | sequía 30162 | 0 | B2 | ir_bosque | mirar el bosque | ir_bosque | 0,170 · 0,170 | 0,170 · 0,170 | 0,446 · 0,446 | 0,07 · 0,95 | 0,00 · 0,93 | 0,00 | V-RECURSOS 2,000; V-CUERPO 0,820; V-VINCULO 0,340; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; R-CURIOSIDAD-FRONTERA 0,116 |

#### V1 frente a V1r, k = 0,4: veinte en que solo V1r cambia (al azar, semilla 20261121)

| # | partida | turno | criatura | ganaba | V1 gana | V1r gana | fila V1 salvaje · bosque | fila V1r salvaje · bosque | «nuevo» salvaje · bosque | apuro · holgura (motor) | apuro · holgura (suma) | amenaza | filas de la foto de ahora |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | abundancia 30161 | 582 | B2 | quedarse | quedarse | mirar el bosque | 0,168 · 0,159 | 0,168 · 0,159 | 0,496 · 0,471 | 0,18 · 0,85 | 0,30 · 0,84 | 0,00 | V-RECURSOS 1,494; V-CUERPO 0,780; V-VINCULO 0,407; V-RADAR-VINCULO 0,393; R-ACOPIO 0,270; R-CARENCIA 0,261; S-DANO-PAREJA 0,148; F-CANSANCIO 0,146; G-F-HAMBRE 0,124; G-R-CARENCIA 0,110; R-CURIOSIDAD-FRONTERA 0,006 |
| 2 | abundancia 30161 | 8057 | B2 | quedarse | quedarse | mirar el bosque | 0,198 · 0,099 | 0,198 · 0,099 | 0,496 · 0,248 | 0,02 · 1,00 | 0,13 · 0,95 | 0,00 | V-RECURSOS 1,537; V-CUERPO 0,813; V-VINCULO 0,600; R-CARENCIA 0,169; G-F-HAMBRE 0,148; S-DANO-PAREJA 0,148; R-ACOPIO 0,126; G-R-CARENCIA 0,085; V-RADAR-RECURSOS 0,067; F-CANSANCIO 0,024; V-RADAR-CUERPO 0,002 |
| 3 | bestias que crían 30161 | 1330 | A1 | ir_bosque | ir_bosque | mirar la zona salvaje | 0,182 · 0,066 | 0,182 · 0,066 | 0,455 · 0,165 | 1,00 · 0,00 | 1,00 · 0,00 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,675; F-CANSANCIO 0,479; S-SOLEDAD 0,205; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-R-CARENCIA 0,054; G-F-HAMBRE 0,052; F-HAMBRE 0,051; F-4-ALCANCE 0,044; S-COMPANIA 0,032; F-DANO 0,003; S-DAR 0,000 |
| 4 | bestias que crían 30161 | 8982 | A2 | quedarse | quedarse | mirar la zona salvaje | 0,145 · 0,083 | 0,145 · 0,083 | 0,364 · 0,207 | 1,00 · 0,00 | 1,00 · 0,00 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,738; V-VINCULO 0,619; F-CANSANCIO 0,229; S-DANO-PAREJA 0,148; V-RADAR-RECURSOS 0,098; R-ACOPIO 0,096; S-DUELO-CUERPO 0,084; F-HAMBRE 0,072; G-F-HAMBRE 0,040; S-DUELO-VINCULO 0,030; V-RADAR-CUERPO 0,011; G-R-CARENCIA 0,000 |
| 5 | bestias que crían 30162 | 921 | A1 | quedarse | quedarse | mirar la zona salvaje | 0,218 · 0,020 | 0,218 · 0,020 | 0,545 · 0,050 | 0,00 · 1,00 | 0,16 · 0,89 | 0,00 | V-RECURSOS 1,546; V-CUERPO 0,801; V-VINCULO 0,627; R-CARENCIA 0,148; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; F-CANSANCIO 0,070; G-F-HAMBRE 0,060; G-R-CARENCIA 0,055; R-CURIOSIDAD-FRONTERA 0,017 |
| 6 | bestias que crían 30162 | 1809 | A1 | mover | mover | mirar el bosque | 0,000 · 0,172 | 0,000 · 0,172 | 0,000 · 0,430 | 1,00 · 0,00 | 1,00 · 0,00 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,661; F-CANSANCIO 0,583; V-VINCULO 0,535; G-F-HAMBRE 0,174; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-R-CARENCIA 0,047; R-CURIOSIDAD-FRONTERA 0,024 |
| 7 | normal 30161 | 3356 | A1 | quedarse | quedarse | mirar el bosque | 0,060 · 0,129 | 0,060 · 0,129 | 0,149 · 0,322 | 1,00 · 0,13 | 1,00 · 0,27 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,820; V-VINCULO 0,639; V-RADAR-RECURSOS 0,455; V-RADAR-VINCULO 0,161; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,110; R-ACOPIO 0,090; V-RADAR-CUERPO 0,002; F-CANSANCIO 0,002; G-R-CARENCIA 0,000 |
| 8 | normal 30162 | 2 | C2 | ir_pareja | ir_pareja | mirar el bosque | 0,000 · 0,006 | 0,000 · 0,006 | 0,000 · 0,025 | 0,53 · 0,57 | 0,66 · 0,42 | 0,00 | V-RECURSOS 1,222; V-CUERPO 0,818; R-CARENCIA 0,607; V-VINCULO 0,340; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; R-CURIOSIDAD-FRONTERA 0,127; F-HAMBRE 0,005; F-CANSANCIO 0,003 |
| 9 | normal 30162 | 1704 | C2 | quedarse | quedarse | mirar el bosque | 0,179 · 0,065 | 0,179 · 0,065 | 0,545 · 0,198 | 0,22 · 0,82 | 0,37 · 0,74 | 0,00 | V-RECURSOS 1,461; V-CUERPO 0,805; V-VINCULO 0,614; R-CARENCIA 0,323; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,072; G-R-CARENCIA 0,062; F-CANSANCIO 0,054 |
| 10 | normal 30162 | 1719 | C2 | quedarse | quedarse | mirar el bosque | 0,178 · 0,065 | 0,178 · 0,065 | 0,545 · 0,198 | 0,23 · 0,81 | 0,38 · 0,72 | 0,00 | V-RECURSOS 1,453; V-CUERPO 0,807; V-VINCULO 0,616; R-CARENCIA 0,336; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,057; G-R-CARENCIA 0,049; F-CANSANCIO 0,047 |
| 11 | normal 30162 | 1726 | C2 | quedarse | quedarse | mirar el bosque | 0,152 · 0,055 | 0,152 · 0,055 | 0,545 · 0,198 | 0,38 · 0,70 | 0,52 · 0,62 | 0,00 | V-RECURSOS 1,337; V-CUERPO 0,808; V-VINCULO 0,616; R-CARENCIA 0,496; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,051; G-R-CARENCIA 0,044; F-CANSANCIO 0,043 |
| 12 | normal 30162 | 2947 | C1 | quedarse | quedarse | mirar el bosque | 0,000 · 0,041 | 0,000 · 0,041 | 0,000 · 0,149 | 0,30 · 0,69 | 0,48 · 0,56 | 0,00 | V-RECURSOS 1,277; V-CUERPO 0,748; V-VINCULO 0,605; R-CARENCIA 0,558; F-CANSANCIO 0,180; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,116; R-ACOPIO 0,090; F-HAMBRE 0,085; G-F-HAMBRE 0,035 |
| 13 | sequía 30161 | 4132 | D1 | quedarse | quedarse | mirar el bosque | 0,133 · 0,025 | 0,133 · 0,025 | 0,347 · 0,066 | 0,07 · 0,96 | 0,11 · 0,97 | 0,00 | V-RECURSOS 1,424; V-CUERPO 0,787; V-VINCULO 0,625; R-CARENCIA 0,382; G-R-CARENCIA 0,326; V-RADAR-VINCULO 0,175; S-DANO-PAREJA 0,148; V-RADAR-RECURSOS 0,111; F-CANSANCIO 0,065; F-HAMBRE 0,054; G-F-HAMBRE 0,044; R-CURIOSIDAD-FRONTERA 0,017 |
| 14 | sequía 30161 | 5688 | D2 | ir_bosque | ir_bosque | mirar el bosque | 0,179 · 0,149 | 0,179 · 0,149 | 0,446 · 0,372 | 1,00 · 0,00 | 1,00 · 0,00 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,632; V-VINCULO 0,585; F-HAMBRE 0,458; F-CANSANCIO 0,229; V-RADAR-VINCULO 0,215; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,129; R-ACOPIO 0,126; G-R-CARENCIA 0,043; V-RADAR-CUERPO 0,001 |
| 15 | sequía 30162 | 2 | C2 | ir_pareja | ir_pareja | mirar el bosque | 0,000 · 0,006 | 0,000 · 0,006 | 0,000 · 0,025 | 0,53 · 0,57 | 0,66 · 0,42 | 0,00 | V-RECURSOS 1,222; V-CUERPO 0,818; R-CARENCIA 0,607; V-VINCULO 0,340; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; R-CURIOSIDAD-FRONTERA 0,127; F-HAMBRE 0,005; F-CANSANCIO 0,003 |
| 16 | sequía dura 30161 | 540 | B2 | quedarse | quedarse | mirar el bosque | 0,177 · 0,054 | 0,177 · 0,054 | 0,545 · 0,165 | 0,22 · 0,81 | 0,29 · 0,79 | 0,00 | V-RECURSOS 1,452; V-CUERPO 0,775; V-RADAR-VINCULO 0,419; V-VINCULO 0,381; R-CARENCIA 0,337; R-ACOPIO 0,270; V-RADAR-RECURSOS 0,171; S-DANO-PAREJA 0,148; F-CANSANCIO 0,104; F-HAMBRE 0,060; G-R-CARENCIA 0,040; G-F-HAMBRE 0,039; R-CURIOSIDAD-FRONTERA 0,006 |
| 17 | sequía dura 30161 | 975 | D2 | quedarse | quedarse | mirar la zona salvaje | 0,134 · 0,022 | 0,134 · 0,022 | 0,545 · 0,091 | 0,62 · 0,49 | 0,74 · 0,42 | 0,00 | V-RECURSOS 0,951; R-CARENCIA 0,773; V-CUERPO 0,770; V-VINCULO 0,660; S-DANO-PAREJA 0,148; F-HAMBRE 0,145; R-ACOPIO 0,134; V-RADAR-RECURSOS 0,128; G-R-CARENCIA 0,052; F-CANSANCIO 0,040; G-F-HAMBRE 0,025; R-CURIOSIDAD-FRONTERA 0,012 |
| 18 | sequía dura 30161 | 4855 | C2 | ir_bosque | ir_bosque | mirar el bosque | 0,000 · 0,122 | 0,000 · 0,122 | 0,000 · 0,306 | 1,00 · 0,00 | 1,00 · 0,00 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,744; V-VINCULO 0,619; R-HERMANO-FALTA 0,328; R-ACOPIO 0,270; V-RADAR-VINCULO 0,181; F-HAMBRE 0,155; G-F-HAMBRE 0,148; S-DANO-PAREJA 0,148; V-RADAR-RECURSOS 0,138; F-CANSANCIO 0,121; V-RADAR-CUERPO 0,018; G-R-CARENCIA 0,000 |
| 19 | sequía dura 30162 | 1298 | C1 | quedarse | quedarse | mirar el bosque | 0,145 · 0,091 | 0,145 · 0,091 | 0,446 · 0,281 | 0,23 · 0,81 | 0,45 · 0,76 | 0,00 | V-RECURSOS 1,337; V-CUERPO 0,820; V-VINCULO 0,630; R-CARENCIA 0,495; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,132; R-ACOPIO 0,090; G-F-HAMBRE 0,082; F-CANSANCIO 0,002; G-R-CARENCIA 0,000 |
| 20 | sequía dura 30162 | 2152 | B2 | quedarse | quedarse | mirar la zona salvaje | 0,115 · 0,059 | 0,115 · 0,059 | 0,372 · 0,190 | 0,24 · 0,77 | 0,35 · 0,68 | 0,00 | V-RECURSOS 1,452; V-CUERPO 0,758; V-VINCULO 0,659; R-CARENCIA 0,338; R-ACOPIO 0,270; F-CANSANCIO 0,226; S-DANO-PAREJA 0,148; V-RADAR-RECURSOS 0,077; G-F-HAMBRE 0,058; G-R-CARENCIA 0,046 |

#### V1 frente a V2, k = 0,4: veinte en que solo V1 cambia (al azar, semilla 20261121)

| # | partida | turno | criatura | ganaba | V1 gana | V2 gana | fila V1 salvaje · bosque | fila V2 salvaje · bosque | «nuevo» salvaje · bosque | apuro · holgura (motor) | apuro · holgura (suma) | amenaza | filas de la foto de ahora |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | abundancia 30161 | 68 | C1 | ir_casa | mirar el bosque | ir_casa | 0,169 · 0,020 | 0,142 · 0,017 | 0,496 · 0,058 | 0,13 · 0,85 | 0,34 · 0,71 | 0,00 | V-RECURSOS 1,439; V-CUERPO 0,772; V-VINCULO 0,404; R-CARENCIA 0,359; V-RADAR-VINCULO 0,193; F-CANSANCIO 0,176; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,120; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,052 |
| 2 | abundancia 30162 | 20 | A1 | quedarse | quedarse | quedarse | 0,143 · — | 0,127 · — | 0,446 · — | 0,22 · 0,80 | 0,44 · 0,71 | 0,00 | V-RECURSOS 1,352; V-CUERPO 0,798; R-CARENCIA 0,478; V-RADAR-VINCULO 0,460; V-VINCULO 0,340; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,081; F-HAMBRE 0,053; F-CANSANCIO 0,028 |
| 3 | abundancia 30162 | 2425 | A2 | ir_pareja | mirar el bosque | ir_pareja | 0,135 · 0,128 | 0,111 · 0,105 | 0,446 · 0,421 | 0,14 · 0,76 | 0,25 · 0,62 | 0,00 | V-RECURSOS 1,515; V-CUERPO 0,799; R-ACOPIO 0,270; R-CARENCIA 0,218; G-R-CARENCIA 0,148; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,145; F-CANSANCIO 0,078; R-CURIOSIDAD-FRONTERA 0,017; V-RADAR-VINCULO 0,014; S-SOLEDAD 0,003 |
| 4 | bestias que crían 30161 | 5 | A2 | coger | coger | coger | 0,000 · 0,192 | 0,000 · 0,192 | 0,000 · 0,479 | 0,07 · 1,00 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,991; V-CUERPO 0,812; V-RADAR-VINCULO 0,460; V-VINCULO 0,340; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; R-CURIOSIDAD-FRONTERA 0,104; F-HAMBRE 0,015; F-CANSANCIO 0,015 |
| 5 | bestias que crían 30161 | 130 | A2 | dar | quedarse | dar | 0,194 · 0,130 | 0,198 · 0,132 | 0,496 · 0,331 | 0,08 · 0,98 | 0,00 · 1,00 | 0,00 | V-RECURSOS 2,000; V-CUERPO 0,794; V-VINCULO 0,602; R-ACOPIO 0,270; V-RADAR-VINCULO 0,198; S-DANO-PAREJA 0,148; F-CANSANCIO 0,093; R-CURIOSIDAD-FRONTERA 0,075; G-F-HAMBRE 0,050; G-R-CARENCIA 0,025 |
| 6 | bestias que crían 30162 | 63 | C1 | dar | ir_casa | dar | 0,163 · — | 0,179 · — | 0,446 · — | 0,15 · 0,91 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,444; V-CUERPO 0,802; V-RADAR-RECURSOS 0,556; V-VINCULO 0,552; R-CARENCIA 0,350; V-RADAR-VINCULO 0,247; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,139; R-CURIOSIDAD-FRONTERA 0,104; R-ACOPIO 0,090; F-CANSANCIO 0,065; F-4-ALCANCE 0,062; S-SOLEDAD 0,006 |
| 7 | bestias que crían 30162 | 936 | A1 | dar | mirar la zona salvaje | dar | 0,206 · 0,019 | 0,177 · 0,016 | 0,545 · 0,050 | 0,07 · 0,94 | 0,26 · 0,81 | 0,00 | V-RECURSOS 1,483; V-CUERPO 0,801; V-VINCULO 0,630; R-CARENCIA 0,284; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; F-CANSANCIO 0,062; G-F-HAMBRE 0,047; G-R-CARENCIA 0,044; R-CURIOSIDAD-FRONTERA 0,017; F-HAMBRE 0,007 |
| 8 | bestias que crían 30162 | 977 | A1 | dar | mirar la zona salvaje | dar | 0,192 · 0,017 | 0,158 · 0,014 | 0,545 · 0,050 | 0,10 · 0,88 | 0,30 · 0,72 | 0,00 | V-RECURSOS 1,463; V-CUERPO 0,770; V-VINCULO 0,632; R-CARENCIA 0,318; S-DANO-PAREJA 0,148; F-HAMBRE 0,140; R-ACOPIO 0,090; F-CANSANCIO 0,042; G-F-HAMBRE 0,025; G-R-CARENCIA 0,023; R-CURIOSIDAD-FRONTERA 0,017 |
| 9 | normal 30161 | 847 | D1 | mover | quedarse | mover | 0,134 · 0,166 | 0,132 · 0,164 | 0,347 · 0,430 | 0,05 · 0,96 | 0,15 · 0,95 | 0,00 | V-RECURSOS 1,491; V-CUERPO 0,789; V-VINCULO 0,669; R-CARENCIA 0,268; V-RADAR-RECURSOS 0,190; G-F-HAMBRE 0,156; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,131; F-HAMBRE 0,094; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,061; F-CANSANCIO 0,018; G-R-CARENCIA 0,002 |
| 10 | normal 30161 | 1619 | A1 | quedarse | mover | quedarse | 0,000 · 0,122 | 0,000 · 0,120 | 0,000 · 0,364 | 0,21 · 0,84 | 0,39 · 0,82 | 0,00 | V-RECURSOS 1,328; V-CUERPO 0,820; V-VINCULO 0,634; R-CARENCIA 0,505; V-RADAR-VINCULO 0,166; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,121; V-RADAR-RECURSOS 0,119; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,008; V-RADAR-CUERPO 0,003; G-R-CARENCIA 0,002; F-CANSANCIO 0,002 |
| 11 | normal 30162 | 5 | C1 | coger | coger | coger | 0,179 · 0,030 | 0,179 · 0,030 | 0,446 · 0,074 | 0,00 · 1,00 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,991; V-CUERPO 0,812; V-RADAR-VINCULO 0,460; V-VINCULO 0,340; S-DANO-PAREJA 0,148; R-CURIOSIDAD-FRONTERA 0,104; R-ACOPIO 0,090; F-HAMBRE 0,015; F-CANSANCIO 0,015 |
| 12 | normal 30162 | 17 | C1 | quedarse | mirar el bosque | quedarse | 0,000 · 0,021 | 0,000 · 0,019 | 0,000 · 0,066 | 0,22 · 0,80 | 0,44 · 0,71 | 0,00 | V-RECURSOS 1,354; V-CUERPO 0,795; R-CARENCIA 0,476; V-RADAR-VINCULO 0,460; V-VINCULO 0,340; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,087; F-HAMBRE 0,048; F-CANSANCIO 0,044 |
| 13 | sequía 30161 | 1612 | D2 | quedarse | quedarse | quedarse | 0,126 · 0,000 | 0,132 · 0,000 | 0,331 · 0,000 | 0,13 · 0,95 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,478; V-CUERPO 0,813; V-VINCULO 0,594; V-RADAR-RECURSOS 0,442; R-CARENCIA 0,291; G-R-CARENCIA 0,177; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,127; R-ACOPIO 0,092; V-RADAR-VINCULO 0,069; R-CURIOSIDAD-FRONTERA 0,063; F-CANSANCIO 0,027; V-RADAR-CUERPO 0,001 |
| 14 | sequía 30161 | 1783 | D2 | ir_matorral | quedarse | ir_matorral | 0,182 · — | 0,182 · — | 0,455 · — | 1,00 · 0,10 | 1,00 · 0,20 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,774; V-VINCULO 0,604; V-RADAR-RECURSOS 0,442; V-RADAR-VINCULO 0,196; F-CANSANCIO 0,168; S-DANO-PAREJA 0,148; R-ACOPIO 0,092; G-F-HAMBRE 0,068; G-R-CARENCIA 0,066; R-CURIOSIDAD-FRONTERA 0,017; V-RADAR-CUERPO 0,001 |
| 15 | sequía 30161 | 2485 | D2 | quedarse | ir_casa | quedarse | — · — | — · — | — · — | 1,00 · 0,00 | 1,00 · 0,12 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,783; V-VINCULO 0,620; V-RADAR-RECURSOS 0,194; V-RADAR-VINCULO 0,180; S-DANO-PAREJA 0,148; F-CANSANCIO 0,124; R-ACOPIO 0,099; G-R-CARENCIA 0,091; G-F-HAMBRE 0,043; R-CURIOSIDAD-FRONTERA 0,024; F-HAMBRE 0,010; V-RADAR-CUERPO 0,002 |
| 16 | sequía 30162 | 529 | A1 | quedarse | quedarse | quedarse | 0,202 · 0,034 | 0,199 · 0,033 | 0,545 · 0,091 | 0,04 · 0,93 | 0,09 · 0,91 | 0,00 | V-RECURSOS 1,520; V-CUERPO 0,737; V-VINCULO 0,604; F-CANSANCIO 0,302; R-CARENCIA 0,208; V-RADAR-VINCULO 0,196; V-RADAR-RECURSOS 0,171; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,105; G-R-CARENCIA 0,099; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,023; S-DAR 0,006 |
| 17 | sequía 30162 | 585 | C1 | quedarse | ir_matorral | quedarse | 0,202 · 0,101 | 0,218 · 0,109 | 0,545 · 0,273 | 0,13 · 0,93 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,495; V-CUERPO 0,776; V-VINCULO 0,541; V-RADAR-RECURSOS 0,505; R-CARENCIA 0,260; V-RADAR-VINCULO 0,259; F-CANSANCIO 0,161; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,126; G-R-CARENCIA 0,105; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,012 |
| 18 | sequía dura 30161 | 5 | A2 | coger | coger | coger | 0,000 · 0,192 | 0,000 · 0,192 | 0,000 · 0,479 | 0,07 · 1,00 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,991; V-CUERPO 0,812; V-RADAR-VINCULO 0,460; V-VINCULO 0,340; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; R-CURIOSIDAD-FRONTERA 0,104; F-HAMBRE 0,015; F-CANSANCIO 0,015 |
| 19 | sequía dura 30162 | 19 | C1 | ir_botin | quedarse | ir_botin | 0,000 · 0,021 | 0,000 · 0,018 | 0,000 · 0,066 | 0,23 · 0,79 | 0,45 · 0,69 | 0,00 | V-RECURSOS 1,352; V-CUERPO 0,791; R-CARENCIA 0,478; V-RADAR-VINCULO 0,425; V-VINCULO 0,340; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,087; F-HAMBRE 0,053; F-CANSANCIO 0,053 |
| 20 | sequía dura 30162 | 1604 | A1 | dar | quedarse | dar | 0,000 · 0,000 | 0,000 · 0,000 | 0,000 · 0,000 | 0,04 · 0,96 | 0,23 · 0,95 | 0,00 | V-RECURSOS 1,509; V-CUERPO 0,792; V-VINCULO 0,671; G-F-HAMBRE 0,333; R-CARENCIA 0,232; S-DANO-PAREJA 0,148; F-HAMBRE 0,101; R-ACOPIO 0,090; V-RADAR-VINCULO 0,060; R-CURIOSIDAD-FRONTERA 0,042; V-RADAR-CUERPO 0,003; F-CANSANCIO 0,002; G-R-CARENCIA 0,000 |

#### V1 frente a V2, k = 0,4: veinte en que solo V2 cambia (al azar, semilla 20261121)

| # | partida | turno | criatura | ganaba | V1 gana | V2 gana | fila V1 salvaje · bosque | fila V2 salvaje · bosque | «nuevo» salvaje · bosque | apuro · holgura (motor) | apuro · holgura (suma) | amenaza | filas de la foto de ahora |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | abundancia 30161 | 5306 | B2 | quedarse | quedarse | mirar el bosque | 0,198 · 0,099 | 0,174 · 0,087 | 0,545 · 0,273 | 0,02 · 0,91 | 0,08 · 0,80 | 0,00 | V-RECURSOS 1,553; V-CUERPO 0,712; V-VINCULO 0,550; F-CANSANCIO 0,358; S-DANO-PAREJA 0,148; R-CARENCIA 0,131; G-R-CARENCIA 0,127; G-F-HAMBRE 0,103; R-ACOPIO 0,102; V-RADAR-RECURSOS 0,101; F-HAMBRE 0,035; V-RADAR-CUERPO 0,003 |
| 2 | abundancia 30161 | 14534 | D2 | ir_pareja | quedarse | mirar la zona salvaje | 0,085 · 0,070 | 0,104 · 0,085 | 0,314 · 0,256 | 0,68 · 0,40 | 0,83 · 0,26 | 0,00 | R-CARENCIA 0,861; V-CUERPO 0,802; V-RECURSOS 0,714; V-RADAR-VINCULO 0,163; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,133; V-RADAR-RECURSOS 0,126; G-R-CARENCIA 0,086; F-CANSANCIO 0,066; S-COMPANIA 0,046; V-RADAR-CUERPO 0,000 |
| 3 | abundancia 30162 | 434 | B1 | ir_objeto | quedarse | mirar el bosque | 0,179 · 0,182 | 0,171 · 0,174 | 0,446 · 0,455 | 0,00 · 1,00 | 0,06 · 0,96 | 0,00 | V-RECURSOS 1,626; V-CUERPO 0,798; V-RADAR-VINCULO 0,536; G-F-HAMBRE 0,205; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; F-HAMBRE 0,080; S-COMPANIA 0,038; R-CURIOSIDAD-FRONTERA 0,023; G-R-CARENCIA 0,012; F-CANSANCIO 0,002 |
| 4 | abundancia 30162 | 440 | B1 | ir_bosque | quedarse | mirar el bosque | 0,179 · 0,182 | 0,168 · 0,171 | 0,446 · 0,455 | 0,00 · 1,00 | 0,06 · 0,94 | 0,00 | V-RECURSOS 1,624; V-CUERPO 0,794; V-RADAR-VINCULO 0,536; G-F-HAMBRE 0,187; S-DANO-PAREJA 0,148; F-HAMBRE 0,095; R-ACOPIO 0,090; S-COMPANIA 0,038; R-CURIOSIDAD-FRONTERA 0,023; G-R-CARENCIA 0,011; F-CANSANCIO 0,002 |
| 5 | bestias que crían 30161 | 12094 | D2 | mover | mover | mirar la zona salvaje | 0,069 · — | 0,069 · — | 0,174 · — | 1,00 · 0,00 | 1,00 · 0,00 | 0,00 | R-CARENCIA 0,846; V-RECURSOS 0,763; V-CUERPO 0,702; S-DUELO-CUERPO 0,570; S-SOLEDAD 0,404; F-CANSANCIO 0,315; S-DUELO-VINCULO 0,308; V-RADAR-VINCULO 0,251; S-DANO-PAREJA 0,139; F-4-ALCANCE 0,121; F-HAMBRE 0,117; R-ACOPIO 0,100; S-DUELO-RECURSOS 0,098; G-F-HAMBRE 0,043; G-R-CARENCIA 0,001 |
| 6 | bestias que crían 30162 | 517 | B2 | quedarse | quedarse | mirar el bosque | 0,171 · 0,114 | 0,144 · 0,096 | 0,545 · 0,364 | 0,12 · 0,78 | 0,21 · 0,66 | 0,00 | V-RECURSOS 1,550; V-CUERPO 0,696; V-VINCULO 0,555; F-CANSANCIO 0,408; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; R-CARENCIA 0,138; V-RADAR-RECURSOS 0,078; G-R-CARENCIA 0,075; G-F-HAMBRE 0,056; F-HAMBRE 0,045 |
| 7 | bestias que crían 30162 | 2536 | B1 | quedarse | quedarse | mirar el bosque | 0,119 · 0,123 | 0,096 · 0,099 | 0,496 · 0,512 | 0,31 · 0,60 | 0,48 · 0,45 | 0,00 | V-RECURSOS 1,291; V-CUERPO 0,684; V-VINCULO 0,584; R-CARENCIA 0,544; F-CANSANCIO 0,422; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,106; R-ACOPIO 0,090; F-HAMBRE 0,076; G-F-HAMBRE 0,042; V-RADAR-RECURSOS 0,005 |
| 8 | sequía 30161 | 52 | A1 | mover | quedarse | mirar la zona salvaje | 0,047 · 0,165 | 0,051 · 0,178 | 0,149 · 0,521 | 0,23 · 0,79 | 0,07 · 0,86 | 0,00 | V-RECURSOS 1,333; V-CUERPO 0,747; V-RADAR-RECURSOS 0,667; V-VINCULO 0,552; R-CARENCIA 0,500; V-RADAR-VINCULO 0,247; S-DANO-PAREJA 0,148; F-HAMBRE 0,144; F-CANSANCIO 0,124; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,052 |
| 9 | sequía 30161 | 822 | D2 | quedarse | quedarse | ir_objeto | 0,179 · 0,169 | 0,179 · 0,169 | 0,446 · 0,421 | 0,00 · 1,00 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,654; V-CUERPO 0,781; V-VINCULO 0,659; G-F-HAMBRE 0,244; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,143; V-RADAR-VINCULO 0,141; F-CANSANCIO 0,092; R-ACOPIO 0,086; R-CURIOSIDAD-FRONTERA 0,061; F-HAMBRE 0,049 |
| 10 | sequía 30161 | 1273 | A1 | ir_bosque | quedarse | mirar el bosque | — · 0,110 | — · 0,111 | — · 0,289 | 0,04 · 0,95 | 0,05 · 0,96 | 0,00 | V-RECURSOS 1,525; V-RADAR-VINCULO 0,800; V-CUERPO 0,756; F-CANSANCIO 0,234; R-CARENCIA 0,196; V-RADAR-RECURSOS 0,189; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,139; G-F-HAMBRE 0,139; R-ACOPIO 0,090; S-SOLEDAD 0,037; S-COMPANIA 0,015; V-RADAR-CUERPO 0,004; S-DAR 0,000 |
| 11 | sequía 30161 | 8030 | B2 | ir_botin | quedarse | mirar la zona salvaje | 0,000 · 0,040 | 0,000 · 0,040 | 0,000 · 0,099 | 1,00 · 0,00 | 1,00 · 0,05 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,778; V-VINCULO 0,514; G-F-HAMBRE 0,221; F-HAMBRE 0,152; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,119; V-RADAR-RECURSOS 0,116; R-ACOPIO 0,112; F-CANSANCIO 0,002; G-R-CARENCIA 0,001 |
| 12 | sequía 30161 | 8044 | B2 | ir_botin | quedarse | mirar la zona salvaje | 0,000 · 0,040 | 0,000 · 0,040 | 0,000 · 0,099 | 1,00 · 0,00 | 1,00 · 0,02 | 0,00 | R-CARENCIA 1,000; V-CUERPO 0,769; V-VINCULO 0,514; F-HAMBRE 0,187; G-F-HAMBRE 0,177; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,119; V-RADAR-RECURSOS 0,116; R-ACOPIO 0,112; F-CANSANCIO 0,002; G-R-CARENCIA 0,001 |
| 13 | sequía 30162 | 565 | B1 | quedarse | quedarse | mirar el bosque | 0,198 · 0,218 | 0,198 · 0,218 | 0,496 · 0,545 | 0,00 · 1,00 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,627; V-CUERPO 0,793; V-VINCULO 0,577; V-RADAR-RECURSOS 0,335; V-RADAR-VINCULO 0,223; S-DANO-PAREJA 0,148; F-HAMBRE 0,096; R-ACOPIO 0,090; G-R-CARENCIA 0,059; G-F-HAMBRE 0,031; F-CANSANCIO 0,002; R-CURIOSIDAD-FRONTERA 0,000 |
| 14 | sequía 30162 | 592 | B1 | ir_objeto | quedarse | mirar el bosque | 0,198 · 0,218 | 0,198 · 0,218 | 0,496 · 0,545 | 0,00 · 1,00 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,634; V-CUERPO 0,820; V-VINCULO 0,585; V-RADAR-RECURSOS 0,335; V-RADAR-VINCULO 0,215; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,131; R-ACOPIO 0,090; G-R-CARENCIA 0,039; F-CANSANCIO 0,002; R-CURIOSIDAD-FRONTERA 0,000 |
| 15 | sequía 30162 | 3214 | D2 | ir_botin | quedarse | mirar la zona salvaje | 0,000 · 0,052 | 0,000 · 0,060 | 0,000 · 0,149 | 0,20 · 0,88 | 0,13 · 1,00 | 0,00 | V-RECURSOS 1,466; V-CUERPO 0,820; V-VINCULO 0,662; V-RADAR-RECURSOS 0,402; R-CARENCIA 0,314; R-ACOPIO 0,270; G-F-HAMBRE 0,237; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,138; G-R-CARENCIA 0,003; F-CANSANCIO 0,002 |
| 16 | sequía 30162 | 4091 | C2 | quedarse | quedarse | mirar el bosque | 0,073 · 0,056 | 0,069 · 0,053 | 0,248 · 0,190 | 0,33 · 0,74 | 0,47 · 0,70 | 0,00 | V-RECURSOS 1,377; V-CUERPO 0,811; V-VINCULO 0,652; R-CARENCIA 0,447; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,135; G-R-CARENCIA 0,055; F-CANSANCIO 0,032; S-COMPANIA 0,023 |
| 17 | sequía dura 30161 | 423 | A1 | quedarse | quedarse | mirar el bosque | 0,000 · 0,033 | 0,000 · 0,033 | 0,000 · 0,083 | 0,05 · 1,00 | 0,00 · 1,00 | 0,00 | V-RECURSOS 1,590; V-CUERPO 0,798; V-VINCULO 0,552; V-RADAR-RECURSOS 0,410; V-RADAR-VINCULO 0,248; G-F-HAMBRE 0,231; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,127; R-ACOPIO 0,090; F-CANSANCIO 0,041; F-HAMBRE 0,038; R-CURIOSIDAD-FRONTERA 0,035; R-CARENCIA 0,030; V-RADAR-CUERPO 0,006 |
| 18 | sequía dura 30161 | 506 | B2 | quedarse | quedarse | mirar el bosque | 0,207 · 0,063 | 0,216 · 0,065 | 0,545 · 0,165 | 0,10 · 0,95 | 0,05 · 0,99 | 0,00 | V-RECURSOS 1,565; V-CUERPO 0,787; V-RADAR-VINCULO 0,453; V-VINCULO 0,347; R-ACOPIO 0,270; V-RADAR-RECURSOS 0,260; S-DANO-PAREJA 0,148; F-CANSANCIO 0,121; R-CARENCIA 0,101; G-R-CARENCIA 0,068; G-F-HAMBRE 0,066; R-CURIOSIDAD-FRONTERA 0,006 |
| 19 | sequía dura 30161 | 952 | D1 | quedarse | quedarse | mirar el bosque | 0,139 · 0,139 | 0,124 · 0,124 | 0,364 · 0,364 | 0,02 · 0,96 | 0,12 · 0,85 | 0,00 | V-RECURSOS 1,476; V-CUERPO 0,764; V-VINCULO 0,664; R-CARENCIA 0,296; V-RADAR-RECURSOS 0,170; F-CANSANCIO 0,153; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,070; F-HAMBRE 0,051; G-F-HAMBRE 0,038; R-CURIOSIDAD-FRONTERA 0,023 |
| 20 | sequía dura 30162 | 2167 | B2 | quedarse | quedarse | mirar la zona salvaje | 0,112 · 0,057 | 0,098 · 0,050 | 0,372 · 0,190 | 0,25 · 0,75 | 0,37 · 0,66 | 0,00 | V-RECURSOS 1,444; V-CUERPO 0,752; V-VINCULO 0,659; R-CARENCIA 0,350; R-ACOPIO 0,270; F-CANSANCIO 0,218; S-DANO-PAREJA 0,148; V-RADAR-RECURSOS 0,077; G-F-HAMBRE 0,046; G-R-CARENCIA 0,037; F-HAMBRE 0,029 |

### Nueve. Qué parte de todas las decisiones de día sería «ir a mirar»

Con la fila vieja, la criatura (la ganadora del motor) elige ir_frontera; en V3, la ganadora ir_frontera; en las demás, una de las dos opciones de ir a mirar.

| variante | k | abundancia | normal | sequía | sequía dura | bestias que crían | **las diez** |
|---|---|---|---|---|---|---|---|
| la criatura (fila vieja) | — | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| R1 | — | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| R2 | — | 0,0 % | 0,0 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % |
| V1 | 0,2 | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| V1 | 0,4 | 0,1 % | 0,2 % | 0,1 % | 0,2 % | 0,2 % | 0,1 % |
| V1 | 0,8 | 0,2 % | 0,6 % | 0,4 % | 0,8 % | 0,5 % | 0,5 % |
| V1a | 0,2 | 0,0 % | 0,0 % | 0,1 % | 0,0 % | 0,1 % | 0,0 % |
| V1a | 0,4 | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| V1a | 0,8 | 0,0 % | 0,2 % | 0,2 % | 0,3 % | 0,2 % | 0,2 % |
| V1h | 0,2 | 0,0 % | 0,1 % | 0,1 % | 0,0 % | 0,1 % | 0,1 % |
| V1h | 0,4 | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| V1h | 0,8 | 0,2 % | 0,5 % | 0,3 % | 0,8 % | 0,4 % | 0,4 % |
| V1r | 0,2 | 0,1 % | 0,2 % | 0,1 % | 0,2 % | 0,1 % | 0,1 % |
| V1r | 0,4 | 0,1 % | 0,4 % | 0,3 % | 0,6 % | 0,3 % | 0,3 % |
| V1r | 0,8 | 0,3 % | 1,1 % | 1,2 % | 1,6 % | 0,7 % | 0,9 % |
| V2 | 0,2 | 0,4 % | 0,3 % | 0,5 % | 0,4 % | 0,2 % | 0,4 % |
| V2 | 0,4 | 0,6 % | 0,6 % | 0,7 % | 1,0 % | 0,4 % | 0,6 % |
| V2 | 0,8 | 1,0 % | 1,1 % | 1,2 % | 1,5 % | 0,8 % | 1,1 % |
| V3 | 0,2 | 0,3 % | 0,3 % | 0,2 % | 0,4 % | 0,3 % | 0,3 % |
| V3 | 0,4 | 0,4 % | 0,9 % | 0,5 % | 0,9 % | 0,8 % | 0,7 % |
| V3 | 0,8 | 2,8 % | 4,9 % | 1,6 % | 4,1 % | 3,3 % | 3,3 % |

### La regla de k

- k = 0,2: V1 cambia 0,5 % de las decisiones de día sin la bestia a la vista; con la bestia a la vista ganan 0 viajes de ir a mirar que acaban más cerca de ella. No cumple.
- k = 0,4: V1 cambia 0,5 % de las decisiones de día sin la bestia a la vista; con la bestia a la vista ganan 0 viajes de ir a mirar que acaban más cerca de ella. No cumple.
- k = 0,8: V1 cambia 0,8 % de las decisiones de día sin la bestia a la vista; con la bestia a la vista ganan 0 viajes de ir a mirar que acaban más cerca de ella. No cumple.

**Ninguno de los tres k cumple la regla.**


## Lo que se ve en las tablas

- **Las opciones de ir a mirar existen casi siempre:**
  - mirar la zona salvaje, en el 86,5 % de las decisiones de día;
  - mirar el bosque, en el 79,5 % (en la sequía y la sequía dura, en el 70-72 %);
  - las dos a la vez, en el 75 %.
  - «Nuevo» medio: 0,31 en la salvaje y 0,18 en el bosque.
- **La fila vale algo** en la opción en el 89-92 % de esas decisiones (V1, V1r y V2). Con k = 0,4 vale de media 0,10 en la salvaje y 0,06 en el bosque; con k = 0,8, el doble.
- **Lo que baja la «d» depende del valorador:**
  - con la suma (V2), la «d» de la opción baja exactamente lo que vale la fila;
  - con el motor (V1, V1a, V1h, V1r), baja de media un 30 % de lo que vale la fila (por ejemplo, 0,06 de 0,20 con k = 0,8).
  - Una razón que se ve en el código, aunque no la he medido aparte: con `satura_v8` la ganancia de cada eje se corta en su meta (`cuerpo_valle.py:213-214`). Además, la distancia del motor no es una suma.
- **La ganadora casi no cambia con la pieza:**
  - **V1:** 0,5 · 0,5 · 0,8 % de las decisiones de día, con k = 0,2 · 0,4 · 0,8.
  - **La referencia sin fila nueva (R1)** ya cambia el 0,4 %, sobre todo en los días 1-5 (2,5 %). Es lo que cambia por quitar la fila vieja y el `ir_frontera`.
  - Con k = 0,8, V1 lleva hacia ir a mirar el 56 % de sus cambios (15,9 % a la salvaje, 40,4 % al bosque). Con k = 0,2, el 12 %.
  - V1r y V2 cambian algo más que V1: hasta el 1,3 % con k = 0,8. Con ese k, el 72 % de los cambios de V1r y el 84 % de los de V2 van hacia ir a mirar.
- **Qué deja de ganar:** al subir k, cada vez más «quedarse». Con V1 y k = 0,8, quedarse es el 49 % de lo que deja de ganar; con V2, el 41-57 %. El `ir_frontera` quitado es del 3,8 al 15,7 %.
- **Con la bestia a la vista** (1.473 decisiones):
  - V1, V1a, V1h y V1r cambian 7 decisiones con los tres k, 2 de ellas hacia ir a mirar;
  - ninguna de esas acaba más cerca de la bestia, ni en ninguna variante;
  - las 7 son las mismas que cambian en R1, sin fila nueva (comprobado decisión a decisión).
  - V3 (la fila vieja) sí tiene ganadoras que acaban más cerca: 1 con k = 0,4 y 24 con k = 0,8, aunque ninguna es un viaje de ir a mirar.
- **Por tramos:** casi todo el cambio está en los días 1-5 (V1: 2,6-3,8 %). Después baja a 0,0-0,8 %.
- **El motivo** (tabla siete):
  - V1 y V1h se parecen mucho: el 93-99 % de los cambios de V1 los da también V1h, a la misma opción;
  - con V1a (solo el apuro) cambia menos, y con k = 0,8 solo da el 67 % de los cambios de V1;
  - en la sequía y la sequía dura, durante la escasez los cambios suben un poco solo con k = 0,8 (sequía, días 11-15: 1,7 % en V1, 0,9 % en V1a, 1,3 % en V1h). En las demás épocas están en 0-0,5 %, salvo los días 1-5.
- **En los cambios:**
  - vida 99,7-99,9 y hambre cerca de 0;
  - comida en la bolsa de 3,4 a 4,4, frente a 3,34 en las decisiones que no cambian; con V1r y k = 0,8 baja a 2,5;
  - el destino queda a unos 7-9 pasos de media;
  - el «nuevo» medio de la opción de ir a mirar que gana va de 0,17 a 0,34.
- **V1 frente a V1r y V2:** casi todos los cambios de V1 los da también V1r (con k = 0,4, 2.609 de 2.695). V1r y V2 tienen más cambios propios: V1r, 1.014; V2, 3.089.
- **«Ir a mirar» en todas las decisiones de día:**
  - V1: el 0,1 · 0,1 · 0,5 %;
  - V2: el 0,4 · 0,6 · 1,1 %;
  - la criatura de verdad elige su `ir_frontera` en el 0,1 %.
- **V3 es el control del C4:** decisión a decisión, sale igual que en el C4 con k = 0,2 y 0,4 (100 %). Con k = 0,8 cambia el 26 % de las decisiones; lo que deja de ganar es «quedarse» en el 87 %.

## La regla de k

**Ninguno de los tres k cumple la regla.**
- La segunda condición sí se cumple con los tres: con la bestia a la vista no gana ningún viaje de ir a mirar que acabe más cerca de ella.
- Falla la primera: V1 cambia el 0,5 %, el 0,5 % y el 0,8 % de las decisiones de día sin la bestia a la vista, lejos del 2 %.
- No he probado otros valores.

## Lo que no he podido hacer

1. **Lo que haría la criatura con la pieza de verdad** no se puede saber a la sombra. Aquí solo cambia la valoración de una decisión cada vez: lo que viene después es la partida sellada.
2. **Las opciones de ir a mirar no existen** cuando no queda nada sin ver de esa zona, o cuando el primer paso no es válido ese turno: un 13,5 % de las decisiones para la salvaje y un 20,5 % para el bosque.
3. **«Nuevo» no cuenta lo que vería por el camino**, solo lo de la casilla donde acaba la foto, como dice el prompt.

## Cierre

- **Partidas:** las diez del C2, rejugadas idénticas, con la sombra. No son partidas nuevas: son locales y no llaman a ningún modelo.
- **Ficheros:** no se ha editado ningún fichero existente salvo una línea de `STATUS.md`. `motor/model.py`, el mundo y las clases de la criatura, sin tocar.
- **Gasto:**
  - créditos de la plataforma: 0;
  - dólares de la consola de Anthropic: 0.
  - No he leído los saldos.
- **Commit local sin push.**
