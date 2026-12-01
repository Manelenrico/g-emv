# Curiosidad · prompt C13 · la pieza v4 y su taller

*27 de noviembre de 2026. Es del nueve. Nada sellado. No se ha tocado ninguna clase anterior, ni el mundo, ni `cantera/paper8`, ni `motor/model.py`. Todo lo nuevo está en `cantera/paper9/`. Commit local, sin push.*

**En una línea: la regla, fijada antes, pasa.** H2 − B cumple las tres condiciones: insiste, no sabe menos y no hace daño.

**Antes de empezar:**
- **Nada en marcha:** ningún proceso de Python.
- **El documento de la definición** (`claude/curiosidad_pieza_v4_definicion_regla_apuesta_y_prompt_C13_27nov.md`) no estaba en el disco. He trabajado solo con el prompt.

## La parada del paso cero, y p

- **p no se puede saber exacto sin rejugar.** El registro del mundo guarda las bolsas y las acciones, pero no lo que hay en la despensa, el almacén ni el suelo.
  - Las comidas no tienen nombre, y cada una se pudre a su ritmo según dónde esté.
  - Una comida que pasa por la despensa pierde quién la cogió. Pasan muchas: 13 854 dejadas y 13 177 sacadas, en las 50 partidas de B del C7.
- **Paré y se lo dije a Manel** con lo que sí se puede contar (`medida_p_C13.py`, `salida/medida_p_C13.json`).

| mundo | cogidas de matorral, planta o suelo | dadas a otra | dadas / cogidas | dadas que se sabe que eran suyas / cogidas |
|---|---|---|---|---|
| abundancia | 15 390 | 79 | 0,0051 | 0,0037 |
| normal | 13 486 | 87 | 0,0065 | 0,0047 |
| sequía | 13 057 | 149 | 0,0114 | 0,0084 |
| sequía dura | 8 754 | 158 | 0,0180 | 0,0104 |
| bestias que crían | 11 944 | 184 | 0,0154 | 0,0099 |
| **todas** | **62 631** | **657** | **0,0105** | **0,0070** |

- **Manel decidió p = 0,0105**, todas las dadas entre todas las cogidas, sin rejugar para afinarlo. La pieza lo lee de `salida/medida_p_C13.json`.

## Lo que hay

**`cuerpo_c13.py`:** la clase hija `RG69VP4` de `cuerpo_c11.RG69VP3`, sin tocarla. Por ella hereda la del C7, que es la pieza v2. Lleva cuatro interruptores.
- **Uno, `v4_reparto`.**
  - **El tamaño de la ilusión de cada opción de mirar** es el de la v2 (`pieza_v2.placer`).
  - **Su reparto** es la mezcla de los de comer (F-HAMBRE), tener (R-CARENCIA) y dar (S-DAR), pesados por c, t y g y normalizada a uno.
  - **Si las tres valen 0,** queda el reparto de la v2.
  - **Cómo:** como el duelo, con una fila por dimensión (G-SABER-PLACER-CUERPO, -RECURSOS y -VINCULO), cada una entera a la suya. Las tres suman el tamaño de la v2.
  - **El peso y su alivio** no cambian.
- **Dos, `premio_nuevo`:** el premio pequeño del C11, tal cual.
- **Tres, `v4_encuentro`.**
  - **Cuándo:** la primera vez que ve fruta en una casilla (un matorral con fruta o el árbol dulce con fruta), después del turno 1.
  - **Qué enciende:** en lo sentido, G-F-HAMBRE = c/2, G-R-CARENCIA = t/2 y S-DAR = g/2, por el mecanismo de siempre (`cuerpo_valle.py:2287-2290`).
- **Cuatro, `v4_desilusion`.**
  - **Cuándo nace:** un viaje va de la decisión de ir a mirar a la decisión siguiente. Si en ese tiempo no hubo ninguna primera vista de fruta, nace una pérdida.
  - **Su tamaño:** 0,25 × la ilusión de la opción elegida al salir, con el reparto de esa ilusión, en tres filas (R-DESILUSION-<dimensión>).
  - **Tope:** se suman, con tope 0,15 en total.
  - **Se apaga:** a la mitad cada 400 turnos.
  - **El alivio:** las opciones de mirar llevan el alivio imaginado de esa pérdida, la pérdida entera × la confianza (G-DESILUSION-<dimensión>). La confianza es 0,7 ^ la racha.
  - **Cuándo se quita:** una primera vista de fruta de día deja la desilusión y la racha a 0.
- **Con los cuatro apagados** (y los otros dos del C11 apagados) es la criatura B del C7.

**Las criaturas:**
- **H1:** B con uno y dos.
- **H2:** B con los cuatro.
- **K:** D (la gemela que suma, con la pieza v2) con los cuatro.

**Los programas:**
- **`lanza_C13.py`:** el lanzador.
  - Es el del C7, importado tal cual.
  - En «sin la pieza», además, quita el premio pequeño y las filas de la v4.
  - Guarda `v4_C13.json.gz` en cada partida: cada decisión de mirar con c, t, g, la amenaza, la desilusión, la racha y la confianza; y cada viaje, con si fue vacío.
- **`comprueba_C13.py`:** las comprobaciones dos a cinco.
- **`cuentas_C13.py`:** las cuentas.
- **`gif_C13.py`:** el GIF.

**Las salidas:**
- `salida/puerta_C13.json`;
- `comprueba_C13.json` y `.md`;
- `parcial_C13.md`;
- `cuentas_C13.md`;
- `regla_C13.json`;
- `taller_C13_<jugador>.json`.

**Fuera del commit:**
- las partidas: `partidas_C13/` y `partidas_C13_prueba/`;
- los `.log`;
- el GIF (`salida/gif_C13_H2_sequia_30201.gif`): el `.gitignore` deja fuera los GIF y no lo he forzado.

## Las comprobaciones (todas pasan)

1. **Con los cuatro apagados, H decide igual que B.** Sequía 30201, 40 días: idéntica línea a línea (el mundo, las criaturas, las muertes) y las 94 847 líneas de `dec_C7`, iguales. Tardó 720 s.
2. **El tamaño de la ilusión es el de la v2.** En una partida corta de H2 (normal 30201, 2 días) se cogieron las filas de verdad de 400 fotos de opciones de mirar.
   - Las tres filas suman lo de la v2, con una diferencia máxima de 2,8·10⁻¹⁷.
   - Ninguna foto lleva la fila de la v2 sin partir.
   - Diez decisiones, con c, t, g, el reparto y el tamaño, en las tablas de abajo.
3. **Tres viajes vacíos seguidos de A1** (sequía 30201, 40 días):

   | viaje | desilusión sumada | confianza | alivio en la foto de mirar siguiente |
   |---|---|---|---|
   | primero | 0,0017 | 0,70 | 0,0012 |
   | segundo | 0,0284 | 0,49 | 0,0118 |
   | tercero | 0,0694 | 0,34 | 0 |

   - **El alivio del tercero es 0** porque antes de volver a mirar hubo un hallazgo y se quitó todo.
   - **El hallazgo**, en el turno 194, enciende G-R-CARENCIA 0,053 y S-DAR 0,0035, y G-F-HAMBRE 0, porque está harta. Quita una desilusión de 0,062 y una racha de 3.
4. **La desilusión sumada llega como mucho a 0,1500**, el tope justo. Lo más alto de cada número:
   - c, 2,05; t, 1; g, 0,008;
   - la ilusión al salir, 0,23; el alivio, 0,05; el premio pequeño, 0,036.
   - No hay ninguna creencia: `aprende_mirar` va apagado.
5. **En los turnos 0 y 1 no nace nada:** 0 hallazgos, 0 desilusiones y 0 premios; la desilusión en el turno 0 vale 0 en las ocho.

## El taller

**Tiempo y orden:**
- Antes del taller paré porque calculaba unas 5 horas, más de las 3 del prompt.
- **Manel dijo que sí, en este orden:** las 50 de H2; las cuentas de la regla y el árbol (`salida/parcial_C13.md`, dichas en el chat); las 50 de K; y las 50 de H1.

**Cómo fue:**
- **Semillas y mundos:** 30201 a 30210, los cinco mundos, 40 días, 10 a la vez.
- **Lo que tardó:**
  - H2, 1 h 34;
  - K, 1 h 36, y H1, 1 h 35, seguidas;
  - cada partida, de media unos 18 minutos, y como mucho 22.
- **Pico de memoria:** 311 MB por proceso.
- **A, B y D** son las del C7, sin rejugar.

**La regla (H2 − B), con el intervalo del ocho, emparejada por partida:**
- **Insiste:** el intervalo, entero por debajo de cero, en las 50 parejas.
- **No sabe menos y no hace daño:** el umbral de `cuentas_C11`. No sabe menos falla solo si el intervalo queda entero por debajo de cero en las 50 parejas. No hace daño falla si queda entero por debajo de cero en las 50 parejas o en las 20 de las dos sequías.

| condición | medida | H2 − B | ¿cumple? |
|---|---|---|---|
| insiste | tras un viaje vacío con racha de 1 a 3, turnos hasta el siguiente viaje de mirar (mediana por partida) | −26,4 [−48,7, −5,3] (50) | **sí** |
| no sabe menos | matorrales salvajes conocidos el día 10 | 0,00 [−0,15, +0,17] (50) | **sí** |
| no hace daño | vivas el día 40: las 50 parejas · las 20 de las sequías | +0,04 [−0,18, +0,26] · −0,05 [−0,50, +0,30] | **sí** |

**La regla pasa.**

**Lo demás, sin que sea condición** (las cinco aldeas juntas; las tablas enteras, por mundo, al final):

| | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|
| insiste, racha 1-3 (turnos) | 106,1 | 100,0 | 96,7 | 79,8 | 67,0 | −26,4 [−48,7, −5,3] | −33,0 [−59,6, −8,0] | −9,4 [−40,8, +22,1] | −17,0 [−39,7, +4,4] |
| insiste, racha 4-5 | 122,5 | 155,7 | 188,0 | 121,9 | 75,3 | −0,6 [−58,8, +51,5] | −80,3 [−152,9, −19,3] | +65,5 [−15,3, +174,5] | −66,1 [−154,4, +1,7] |
| insiste, racha 6 o más | 223,4 | 624,4 | 307,1 | 222,8 | 180,5 | +21,4 [−84,3, +124,1] (44) | −473,1 [−767,0, −232,9] (42) | +121,4 [−40,2, +293,3] (42) | −76,6 [−244,5, +81,3] (47) |
| viajes de mirar por criatura | 19,3 | 14,9 | 18,7 | 22,4 | 20,4 | +3,1 [2,1, 4,2] | +5,6 [4,6, 6,6] | −0,6 [−1,5, 0,4] | +3,7 [2,8, 4,6] |
| de ellos, vacíos | 16,2 | 12,8 | 15,7 | 19,2 | 18,0 | +3,0 [2,0, 3,9] | +5,2 [4,2, 6,2] | −0,6 [−1,4, 0,3] | +3,5 [2,7, 4,4] |
| parte de viajes vacíos | 0,843 | 0,858 | 0,839 | 0,857 | 0,879 | +0,015 [−0,000, 0,030] | +0,022 [0,010, 0,033] | −0,004 [−0,017, 0,009] | +0,019 [0,006, 0,031] |
| vivas al acabar | 6,90 | 6,66 | 7,04 | 6,94 | 6,84 | +0,04 [−0,18, 0,26] | +0,18 [−0,04, 0,42] | +0,14 [−0,06, 0,36] | −0,10 [−0,30, 0,10] |
| matorrales salvajes, día 10 | 1,91 | 1,29 | 1,80 | 1,91 | 1,40 | 0,00 [−0,15, 0,17] | +0,11 [−0,09, 0,30] | −0,10 [−0,29, 0,07] | +0,11 [−0,06, 0,29] |
| mapa visto, día 10 | 0,598 | 0,482 | 0,597 | 0,607 | 0,509 | +0,009 [−0,010, 0,028] | +0,028 [0,002, 0,054] | −0,001 [−0,020, 0,018] | +0,011 [−0,009, 0,031] |
| felicidad de la aldea, con la pieza | 0,648 | 0,668 | 0,650 | 0,655 | 0,657 | +0,007 [−0,006, 0,019] | −0,011 [−0,029, 0,006] | +0,002 [−0,016, 0,020] | +0,005 [−0,011, 0,020] |
| felicidad de la aldea, sin la pieza | 0,654 | 0,677 | 0,655 | 0,661 | 0,667 | +0,007 [−0,006, 0,020] | −0,010 [−0,028, 0,007] | +0,001 [−0,017, 0,020] | +0,006 [−0,010, 0,021] |
| balance de cuerpo, con | 0,291 | 0,338 | 0,311 | 0,304 | 0,337 | +0,013 [−0,012, 0,037] | −0,001 [−0,031, 0,030] | +0,020 [−0,008, 0,048] | −0,007 [−0,039, 0,023] |
| balance de recursos, con | 0,573 | 0,506 | 0,588 | 0,590 | 0,479 | +0,016 [−0,014, 0,046] | −0,026 [−0,069, 0,016] | +0,015 [−0,016, 0,046] | +0,001 [−0,029, 0,030] |
| balance de recursos, sin | 0,591 | 0,529 | 0,605 | 0,607 | 0,501 | +0,016 [−0,014, 0,046] | −0,028 [−0,071, 0,015] | +0,013 [−0,018, 0,044] | +0,003 [−0,027, 0,032] |
| balance de vínculo, con | 0,268 | 0,485 | 0,281 | 0,270 | 0,490 | +0,001 [−0,017, 0,019] | +0,005 [−0,016, 0,029] | +0,013 [−0,008, 0,034] | −0,011 [−0,035, 0,012] |
| daño en la zona salvaje (por partida) | 192,8 | 114,2 | 196,3 | 181,9 | 109,2 | −10,9 [−41,4, 19,1] | −5,0 [−32,2, 21,0] | +3,6 [−26,3, 33,5] | −14,5 [−42,6, 15,4] |
| llamadas (por partida) | 13 649 | 9 443 | 14 796 | 14 071 | 9 920 | +422 [−724, 1 608] | +477 [−804, 1 853] | +1 147 [−201, 2 619] | −725 [−2 210, 751] |

En A, que no tiene opciones de mirar, la fila de viajes vale 0. Sus `ir_frontera` están en el C12. En las tres filas de insiste, el número entre paréntesis es el de parejas cuando no son las 50.

| | A | B | D | H1 | H2 | K |
|---|---|---|---|---|---|---|
| **el árbol dulce:** criaturas que lo ven | 19 | 44 | 20 | 58 | 31 | 22 |
| el día de la primera vez (mediana) | 17 | 14 | 13,5 | 15 | 15 | 15 |
| criaturas que cogen fruta del árbol | 12 | 38 | 15 | 43 | 24 | 15 |
| fruta cogida | 72 | 223 | 111 | 312 | 111 | 87 |
| **muertes por la bestia** (todas las partidas) | 14 | 18 | 14 | 16 | 15 | 11 |
| su distancia a casa en pasos: media · mediana | 18,8 · 16 | 18,4 · 18 | 11,4 · 10 | 18,7 · 13 | 18,0 · 21 | 8,9 · 9 |

**En cuántas decisiones de mirar manda cada parte** (la mayor de c, t y g):

| | comer | tener | dar |
|---|---|---|---|
| H1 | 393 | 6 866 | 211 |
| H2 | 540 | 8 226 | 189 |
| K | 568 | 7 243 | 364 |

En ninguna decisión valían las tres 0.

## Lo que he tenido que decidir yo (Manel dio por buenas las cinco primeras)

1. **c usa lo que la criatura cree que le quita una comida** (`cree_comida`), como el alivio de F-HAMBRE de su foto de comer, no los 35 de verdad.
2. **Si la hermana ha muerto, g usa la primera vecina viva** (por su nombre). Lo que vale una vecina es el mismo para todas (`familia`).
3. **De noche, las filas de la v4 no están en las fotos**, aunque la desilusión siga apagándose.
4. **Un viaje que acaba en una decisión de noche se cierra igual:** cuenta para la racha y, si es vacío, hace nacer la desilusión.
5. **Si la desilusión sumada pasa de 0,15**, se escala entera hasta 0,15, conservando su reparto.
6. **Las primeras vistas de fruta de noche, o de los turnos 0 y 1,** se apuntan como vistas sin encender nada, como en el C11. Una primera vista de noche hace que el viaje no sea vacío, pero no quita la desilusión ni la racha: de noche la pieza no hace nada.
7. **«Petición oída activa»** es `ayuda_oida` de la hermana, que dura 44 turnos o hasta llegar a su lado.
8. **«Manda»** es la mayor de c, t y g en esa decisión.
9. **En las cuentas, los viajes y las primeras vistas salen del registro,** iguales para todas las criaturas, también B y D, que no los sienten.
   - La fruta de los matorrales se toma del último registro de objetos (cada 4 turnos).
   - **Coincide con lo que apuntó la propia criatura** en el 99,6 % de los viajes: H1, 7 434 de 7 470; H2, 8 924 de 8 955; K, 8 147 de 8 174. En la partida de comprobación, 176 de 176, también en la racha.
10. **En insiste, un viaje vacío sin otro viaje de mirar después no cuenta.** Si la decisión que cierra el viaje vacío es otra vez ir a mirar, cuenta 0 turnos.
11. **La distancia a casa** está en pasos por los caminos del mapa público (`jugadores.Mapa`). El C11 la daba en línea recta.

## Lo que no se ha podido hacer, o se ha hecho a medias

- **p, exacto:** está entre 0,0070 y 0,0105 sin rejugar. Manel eligió 0,0105.
- **Los balances de cuerpo y vínculo sin las filas de la pieza** no están guardados. `lanza_C7` solo guarda cuánto cambia el de recursos. Doy los tres con la pieza, y el de recursos también sin ella.
- **Lo que enciende encontrar** va a las filas de lo sentido de siempre (G-F-HAMBRE, G-R-CARENCIA y S-DAR), así que la felicidad «sin la pieza» lo lleva dentro: no se puede separar.
- **La rejugada del GIF** no ha hecho falta: el GIF sale de lo guardado durante la propia partida del taller.

## Cierre

- **Gasto:** 0 créditos de la plataforma y 0 dólares de la consola de Anthropic.
- **Procesos:** al acabar, ninguno mío vivo y ninguna shell en segundo plano.
- **Commit:** local, sin push.

---

# Las tablas

## Las comprobaciones (salida/comprueba_C13.md)

### Comprobación dos: la ilusión de la v4 tiene el tamaño de la v2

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

### Comprobaciones tres a cinco: la partida de H2 de la sequía 30201, 40 días (`partidas_C13_prueba/RG69rvozH2_sequia+sabores_s30201_d40`)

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

## Las cuentas (salida/cuentas_C13.md)

Partidas leídas: 300 (A 50, B 50, D 50, H1 50, H2 50, K 50).

### La regla (H2 − B), fijada antes

- **Insiste:** tras un viaje vacío con racha de 1 a 3, los turnos hasta el siguiente viaje de mirar (mediana por partida), H2 − B: -26,4 [-48,7, -5,3] (50). Umbral: el intervalo entero por debajo de cero, en las 50 parejas. **Cumple.**
- **No sabe menos:** matorrales salvajes conocidos el día 10, H2 − B: 0,00 [-0,15, 0,17] (50). Umbral (el de cuentas_C11): no cumple solo si el intervalo queda entero por debajo de cero en las 50 parejas. **Cumple.**
- **No hace daño:** vivas el día 40, H2 − B: las 50 parejas 0,04 [-0,18, 0,26] (50); las 20 de las dos sequías -0,05 [-0,50, 0,30] (20). Umbral (el de cuentas_C11): no cumple si alguno de los dos intervalos queda entero por debajo de cero. **Cumple.**

**La regla pasa.**

### El árbol dulce (como el C12)

| criatura | mundo | lo ven | el día (mediana; del primero al último) | cogen fruta | fruta |
|---|---|---|---|---|---|
| A | abundancia | 1 | 27,0; 27-27 | 0 | 0 |
| A | normal | 3 | 19,0; 17-34 | 1 | 2 |
| A | sequía | 8 | 15,0; 10-33 | 7 | 53 |
| A | sequía dura | 4 | 23,5; 10-35 | 4 | 17 |
| A | bestias que crían | 3 | 15,0; 7-17 | 0 | 0 |
| A | **las cinco** | 19 | 17,0; 7-35 | 12 | 72 |
| B | abundancia | 2 | 3,0; 3-3 | 2 | 6 |
| B | normal | 6 | 7,5; 5-17 | 5 | 18 |
| B | sequía | 13 | 15,0; 3-36 | 11 | 51 |
| B | sequía dura | 11 | 11,0; 4-24 | 9 | 94 |
| B | bestias que crían | 12 | 16,0; 7-40 | 11 | 54 |
| B | **las cinco** | 44 | 14,0; 3-40 | 38 | 223 |
| D | abundancia | 2 | 19,0; 19-19 | 2 | 31 |
| D | normal | 5 | 5,0; 4-15 | 4 | 16 |
| D | sequía | 6 | 14,0; 10-33 | 5 | 38 |
| D | sequía dura | 2 | 10,5; 7-14 | 1 | 9 |
| D | bestias que crían | 5 | 15,0; 6-39 | 3 | 17 |
| D | **las cinco** | 20 | 13,5; 4-39 | 15 | 111 |
| H1 | abundancia | 4 | 10,5; 5-35 | 0 | 0 |
| H1 | normal | 11 | 11,0; 5-28 | 8 | 41 |
| H1 | sequía | 15 | 16,0; 5-38 | 10 | 80 |
| H1 | sequía dura | 15 | 13,0; 4-24 | 14 | 102 |
| H1 | bestias que crían | 13 | 28,0; 14-36 | 11 | 89 |
| H1 | **las cinco** | 58 | 15,0; 4-38 | 43 | 312 |
| H2 | abundancia | 1 | 39,0; 39-39 | 0 | 0 |
| H2 | normal | 8 | 36,5; 14-39 | 5 | 10 |
| H2 | sequía | 7 | 14,0; 12-17 | 7 | 43 |
| H2 | sequía dura | 5 | 8,0; 6-20 | 5 | 26 |
| H2 | bestias que crían | 10 | 13,0; 7-27 | 7 | 32 |
| H2 | **las cinco** | 31 | 15,0; 6-39 | 24 | 111 |
| K | abundancia | 0 | — | 0 | 0 |
| K | normal | 2 | 22,0; 5-39 | 0 | 0 |
| K | sequía | 8 | 15,5; 15-34 | 5 | 32 |
| K | sequía dura | 9 | 15,0; 7-39 | 8 | 53 |
| K | bestias que crían | 3 | 5,0; 5-29 | 2 | 2 |
| K | **las cinco** | 22 | 15,0; 5-39 | 15 | 87 |
### Insiste, por rachas (sin que sea condición)


#### Turnos hasta el siguiente viaje de mirar tras un viaje vacío con racha 1-3 (mediana por partida)

| mundo | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 109,6 | 57,0 | 74,8 | 75,0 | 57,4 | -34,5 [-74,7, -0,8] (10) | 0,3 [-30,9, 36,2] (10) | -34,9 [-103,7, 31,0] (10) | 0,3 [-61,8, 50,5] (10) |
| normal | 146,8 | 82,1 | 108,8 | 91,0 | 68,2 | -55,8 [-114,1, -6,5] (10) | -13,8 [-55,0, 31,6] (10) | -38,1 [-110,8, 34,5] (10) | -17,7 [-67,7, 36,8] (10) |
| sequía | 111,9 | 104,5 | 58,4 | 73,0 | 70,0 | -39,0 [-94,2, 10,7] (10) | -34,5 [-117,8, 35,5] (10) | -53,5 [-116,0, -1,9] (10) | 14,6 [-9,0, 40,1] (10) |
| sequía dura | 79,0 | 117,2 | 61,6 | 36,8 | 44,0 | -42,2 [-81,8, -9,7] (10) | -73,2 [-141,1, -23,5] (10) | -17,4 [-60,9, 18,2] (10) | -24,9 [-40,9, -11,8] (10) |
| bestias que crían | 83,2 | 139,1 | 180,2 | 122,9 | 95,3 | 39,7 [9,2, 74,0] (10) | -43,8 [-103,2, 13,6] (10) | 97,0 [29,6, 171,6] (10) | -57,3 [-128,9, 5,5] (10) |
| **las cinco** | 106,1 | 100,0 | 96,7 | 79,8 | 67,0 | -26,4 [-48,7, -5,3] (50) | -33,0 [-59,6, -8,0] (50) | -9,4 [-40,8, 22,1] (50) | -17,0 [-39,7, 4,4] (50) |

#### Turnos hasta el siguiente viaje de mirar tras un viaje vacío con racha 4-5 (mediana por partida)

| mundo | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 76,2 | 281,4 | 144,9 | 99,2 | 100,8 | 22,9 [-60,6, 93,2] (10) | -180,6 [-432,8, 25,9] (10) | 68,7 [-38,2, 196,8] (10) | -45,8 [-185,4, 76,6] (10) |
| normal | 156,7 | 171,7 | 120,0 | 137,1 | 88,0 | -19,6 [-111,3, 66,9] (10) | -83,7 [-212,6, 1,8] (10) | -36,6 [-155,3, 89,9] (10) | 17,1 [-43,0, 73,2] (10) |
| sequía | 127,2 | 164,2 | 118,8 | 92,2 | 63,2 | -34,9 [-116,8, 43,6] (10) | -101,0 [-247,8, 23,4] (10) | -8,3 [-76,0, 52,3] (10) | -26,6 [-103,9, 49,4] (10) |
| sequía dura | 114,8 | 69,1 | 130,8 | 87,0 | 41,5 | -27,7 [-222,3, 111,8] (10) | -27,6 [-92,3, 28,1] (10) | 16,1 [-103,2, 111,0] (10) | -43,8 [-157,6, 65,4] (10) |
| bestias que crían | 137,7 | 92,1 | 425,4 | 193,8 | 83,2 | 56,2 [-104,7, 189,9] (10) | -8,9 [-129,3, 100,2] (10) | 287,7 [-9,2, 729,3] (10) | -231,5 [-584,4, 11,7] (10) |
| **las cinco** | 122,5 | 155,7 | 188,0 | 121,9 | 75,3 | -0,6 [-58,8, 51,5] (50) | -80,3 [-152,9, -19,3] (50) | 65,5 [-15,3, 174,5] (50) | -66,1 [-154,4, 1,7] (50) |

#### Turnos hasta el siguiente viaje de mirar tras un viaje vacío con racha 6+ (mediana por partida)

| mundo | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 489,3 | 488,3 | 387,0 | 360,6 | 240,8 | -56,2 [-418,4, 292,4] (8) | -239,5 [-653,8, 161,7] (6) | 62,9 [-500,6, 720,5] (7) | -4,9 [-602,1, 519,6] (9) |
| normal | 268,2 | 429,4 | 316,7 | 342,9 | 135,7 | 104,7 [-260,4, 434,8] (9) | -306,7 [-690,9, 7,9] (9) | 82,6 [-248,7, 400,8] (9) | 26,1 [-282,2, 307,6] (10) |
| sequía | 130,4 | 604,3 | 237,7 | 102,9 | 237,2 | -21,5 [-103,1, 60,8] (9) | -480,2 [-1029,5, -24,2] (7) | 98,3 [-104,9, 340,8] (9) | -134,8 [-305,6, 11,4] (10) |
| sequía dura | 44,3 | 554,5 | 214,8 | 78,5 | 151,6 | 36,5 [9,1, 68,6] (9) | -402,9 [-814,6, -67,5] (10) | 170,5 [8,4, 341,8] (9) | -134,0 [-298,6, 25,1] (9) |
| bestias que crían | 214,3 | 965,5 | 385,8 | 229,4 | 137,4 | 34,7 [-134,4, 211,4] (9) | -828,0 [-1781,2, -51,9] (10) | 187,1 [-257,0, 716,6] (8) | -140,4 [-678,8, 285,7] (9) |
| **las cinco** | 223,4 | 624,4 | 307,1 | 222,8 | 180,5 | 21,4 [-84,3, 124,1] (44) | -473,1 [-767,0, -232,9] (42) | 121,4 [-40,2, 293,3] (42) | -76,6 [-244,5, 81,3] (47) |

Veces que cuentan (viajes vacíos con siguiente viaje), por criatura y grupo: B: 1-3 4914, 4-5 751, 6+ 500; D: 1-3 4004, 4-5 558, 6+ 197; H1: 1-3 4911, 4-5 687, 6+ 341; H2: 1-3 5407, 4-5 1195, 6+ 747; K: 1-3 4736, 4-5 1176, 6+ 933.

### Los viajes


#### Viajes de mirar por criatura (de día; en A, ir_frontera)

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,0 | 16,0 | 13,9 | 17,3 | 19,0 | 20,4 | 3,0 [0,9, 5,0] (10) | 6,6 [4,7, 8,4] (10) | 1,3 [-0,7, 3,5] (10) | 1,7 [0,1, 3,0] (10) |
| normal | 0,0 | 19,1 | 15,2 | 18,7 | 22,8 | 20,6 | 3,6 [2,1, 5,3] (10) | 5,3 [2,6, 8,0] (10) | -0,4 [-2,5, 1,8] (10) | 4,0 [1,7, 6,1] (10) |
| sequía | 0,0 | 21,5 | 16,1 | 20,6 | 25,3 | 21,0 | 3,9 [1,1, 6,9] (10) | 4,8 [2,6, 7,0] (10) | -0,8 [-1,9, 0,4] (10) | 4,7 [2,5, 7,0] (10) |
| sequía dura | 0,0 | 19,5 | 13,9 | 18,6 | 22,9 | 19,2 | 3,4 [0,4, 5,8] (10) | 5,3 [4,0, 6,7] (10) | -0,9 [-3,1, 1,0] (10) | 4,3 [2,3, 6,2] (10) |
| bestias que crían | 0,0 | 20,3 | 15,2 | 18,1 | 22,0 | 20,9 | 1,7 [-0,5, 3,7] (10) | 5,8 [2,9, 8,4] (10) | -2,1 [-4,7, 0,6] (10) | 3,9 [2,0, 5,5] (10) |
| **las cinco** | 0,0 | 19,3 | 14,9 | 18,7 | 22,4 | 20,4 | 3,1 [2,1, 4,2] (50) | 5,6 [4,6, 6,6] (50) | -0,6 [-1,5, 0,4] (50) | 3,7 [2,8, 4,6] (50) |

#### Viajes vacíos por criatura (sin ninguna primera vista de fruta)

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,0 | 12,9 | 11,6 | 14,1 | 15,9 | 17,6 | 3,0 [1,4, 4,3] (10) | 5,9 [4,3, 7,6] (10) | 1,2 [-0,3, 2,8] (10) | 1,8 [0,7, 2,8] (10) |
| normal | 0,0 | 15,8 | 12,9 | 15,6 | 19,1 | 17,8 | 3,4 [1,8, 5,1] (10) | 4,9 [2,2, 7,4] (10) | -0,2 [-2,0, 1,7] (10) | 3,6 [1,1, 5,8] (10) |
| sequía | 0,0 | 18,1 | 13,7 | 17,4 | 22,1 | 18,5 | 4,0 [1,9, 6,3] (10) | 4,7 [2,6, 6,9] (10) | -0,7 [-1,9, 0,6] (10) | 4,7 [2,8, 6,7] (10) |
| sequía dura | 0,0 | 17,0 | 12,4 | 16,1 | 20,3 | 17,2 | 3,2 [0,3, 5,8] (10) | 4,8 [3,2, 6,2] (10) | -1,0 [-2,9, 0,8] (10) | 4,2 [2,3, 6,1] (10) |
| bestias que crían | 0,0 | 17,5 | 13,2 | 15,3 | 18,7 | 18,9 | 1,2 [-0,8, 3,0] (10) | 5,8 [3,0, 8,3] (10) | -2,2 [-4,7, 0,3] (10) | 3,4 [1,6, 5,1] (10) |
| **las cinco** | 0,0 | 16,2 | 12,8 | 15,7 | 19,2 | 18,0 | 3,0 [2,0, 3,9] (50) | 5,2 [4,2, 6,2] (50) | -0,6 [-1,4, 0,3] (50) | 3,5 [2,7, 4,4] (50) |

#### Parte de los viajes que son vacíos

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | — | 0,811 | 0,839 | 0,816 | 0,839 | 0,860 | 0,029 [-0,016, 0,072] (10) | 0,021 [-0,002, 0,045] (10) | 0,005 [-0,024, 0,033] (10) | 0,024 [-0,013, 0,062] (10) |
| normal | — | 0,823 | 0,844 | 0,830 | 0,838 | 0,861 | 0,015 [-0,018, 0,038] (10) | 0,018 [-0,003, 0,037] (10) | 0,006 [-0,020, 0,032] (10) | 0,008 [-0,025, 0,040] (10) |
| sequía | — | 0,844 | 0,850 | 0,843 | 0,875 | 0,879 | 0,031 [0,000, 0,069] (10) | 0,029 [0,004, 0,054] (10) | -0,001 [-0,034, 0,037] (10) | 0,032 [0,021, 0,044] (10) |
| sequía dura | — | 0,874 | 0,892 | 0,862 | 0,884 | 0,891 | 0,010 [-0,019, 0,038] (10) | -0,001 [-0,029, 0,023] (10) | -0,012 [-0,038, 0,014] (10) | 0,022 [0,002, 0,044] (10) |
| bestias que crían | — | 0,862 | 0,865 | 0,843 | 0,850 | 0,906 | -0,011 [-0,037, 0,014] (10) | 0,041 [0,011, 0,066] (10) | -0,018 [-0,045, 0,006] (10) | 0,007 [-0,014, 0,029] (10) |
| **las cinco** | — | 0,843 | 0,858 | 0,839 | 0,857 | 0,879 | 0,015 [-0,000, 0,030] (50) | 0,022 [0,010, 0,033] (50) | -0,004 [-0,017, 0,009] (50) | 0,019 [0,006, 0,031] (50) |

Viajes vacíos contados aquí frente a los que apuntó la propia criatura (H1, H2, K): H1 7434 de 7470 iguales; H2 8924 de 8955 iguales; K 8147 de 8174 iguales.

### La vida, el saber y el coste


#### Vivas al acabar (de 8)

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 8,00 | 7,90 | 8,00 | 8,00 | 8,00 | 8,00 | 0,10 [0,00, 0,30] (10) | 0,00 [0,00, 0,00] (10) | 0,10 [0,00, 0,30] (10) | 0,00 [0,00, 0,00] (10) |
| normal | 7,90 | 7,90 | 8,00 | 8,00 | 7,80 | 8,00 | -0,10 [-0,30, 0,00] (10) | 0,00 [0,00, 0,00] (10) | 0,10 [0,00, 0,30] (10) | -0,20 [-0,50, 0,00] (10) |
| sequía | 7,50 | 7,80 | 7,80 | 7,80 | 7,80 | 7,80 | 0,00 [-0,30, 0,30] (10) | 0,00 [-0,50, 0,40] (10) | 0,00 [-0,40, 0,40] (10) | 0,00 [-0,30, 0,30] (10) |
| sequía dura | 4,00 | 4,50 | 3,30 | 4,80 | 4,40 | 3,80 | -0,10 [-0,90, 0,60] (10) | 0,50 [0,00, 1,00] (10) | 0,30 [-0,10, 0,80] (10) | -0,40 [-0,90, 0,20] (10) |
| bestias que crían | 6,80 | 6,40 | 6,20 | 6,60 | 6,70 | 6,60 | 0,30 [-0,30, 0,90] (10) | 0,40 [-0,50, 1,30] (10) | 0,20 [-0,50, 1,00] (10) | 0,10 [-0,60, 0,80] (10) |
| **las cinco** | 6,84 | 6,90 | 6,66 | 7,04 | 6,94 | 6,84 | 0,04 [-0,18, 0,26] (50) | 0,18 [-0,04, 0,42] (50) | 0,14 [-0,06, 0,36] (50) | -0,10 [-0,30, 0,10] (50) |

Las dos sequías (20 parejas): H2 − B -0,05 [-0,50, 0,30] (20); K − D 0,25 [-0,10, 0,60] (20); H1 − B 0,15 [-0,15, 0,50] (20); H2 − H1 -0,20 [-0,55, 0,10] (20).


#### Matorrales salvajes conocidos por criatura, día 10

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,65 | 1,36 | 0,96 | 1,27 | 1,49 | 1,26 | 0,12 [-0,10, 0,34] (10) | 0,30 [0,01, 0,57] (10) | -0,09 [-0,34, 0,26] (10) | 0,21 [-0,21, 0,57] (10) |
| normal | 1,21 | 1,96 | 1,44 | 1,80 | 1,81 | 1,45 | -0,15 [-0,41, 0,14] (10) | 0,01 [-0,54, 0,53] (10) | -0,16 [-0,46, 0,15] (10) | 0,01 [-0,36, 0,40] (10) |
| sequía | 0,94 | 1,36 | 1,04 | 1,59 | 1,54 | 1,32 | 0,18 [-0,18, 0,50] (10) | 0,29 [-0,04, 0,68] (10) | 0,23 [-0,01, 0,45] (10) | -0,04 [-0,44, 0,33] (10) |
| sequía dura | 1,16 | 2,61 | 1,66 | 2,45 | 2,55 | 1,43 | -0,06 [-0,56, 0,46] (10) | -0,24 [-0,66, 0,16] (10) | -0,16 [-0,65, 0,24] (10) | 0,10 [-0,25, 0,45] (10) |
| bestias que crían | 1,18 | 2,25 | 1,33 | 1,91 | 2,18 | 1,51 | -0,07 [-0,35, 0,24] (10) | 0,18 [-0,32, 0,68] (10) | -0,34 [-0,93, 0,17] (10) | 0,27 [-0,12, 0,73] (10) |
| **las cinco** | 1,03 | 1,91 | 1,29 | 1,80 | 1,91 | 1,40 | 0,00 [-0,15, 0,17] (50) | 0,11 [-0,09, 0,30] (50) | -0,10 [-0,29, 0,07] (50) | 0,11 [-0,06, 0,29] (50) |

#### Parte del mapa vista por criatura, día 10

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,402 | 0,513 | 0,423 | 0,517 | 0,515 | 0,463 | 0,002 [-0,042, 0,049] (10) | 0,040 [-0,005, 0,090] (10) | 0,004 [-0,047, 0,057] (10) | -0,002 [-0,060, 0,067] (10) |
| normal | 0,496 | 0,597 | 0,475 | 0,579 | 0,604 | 0,531 | 0,007 [-0,031, 0,046] (10) | 0,056 [-0,011, 0,129] (10) | -0,017 [-0,054, 0,022] (10) | 0,024 [-0,013, 0,068] (10) |
| sequía | 0,441 | 0,543 | 0,449 | 0,559 | 0,555 | 0,489 | 0,012 [-0,035, 0,052] (10) | 0,040 [-0,017, 0,098] (10) | 0,016 [-0,014, 0,050] (10) | -0,004 [-0,055, 0,036] (10) |
| sequía dura | 0,555 | 0,686 | 0,535 | 0,688 | 0,710 | 0,539 | 0,024 [-0,016, 0,066] (10) | 0,003 [-0,033, 0,043] (10) | 0,002 [-0,047, 0,050] (10) | 0,022 [-0,006, 0,051] (10) |
| bestias que crían | 0,521 | 0,651 | 0,526 | 0,639 | 0,652 | 0,526 | 0,001 [-0,042, 0,044] (10) | -0,000 [-0,059, 0,059] (10) | -0,011 [-0,044, 0,024] (10) | 0,013 [-0,017, 0,042] (10) |
| **las cinco** | 0,483 | 0,598 | 0,482 | 0,597 | 0,607 | 0,509 | 0,009 [-0,010, 0,028] (50) | 0,028 [0,002, 0,054] (50) | -0,001 [-0,020, 0,018] (50) | 0,011 [-0,009, 0,031] (50) |

#### Felicidad de la aldea, como la mide el ocho (con las filas de la pieza)

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,925 | 0,877 | 0,902 | 0,880 | 0,892 | 0,893 | 0,015 [-0,005, 0,037] (10) | -0,009 [-0,019, 0,001] (10) | 0,004 [-0,025, 0,031] (10) | 0,012 [-0,004, 0,026] (10) |
| normal | 0,788 | 0,763 | 0,806 | 0,752 | 0,763 | 0,783 | 0,000 [-0,027, 0,027] (10) | -0,024 [-0,055, 0,012] (10) | -0,012 [-0,045, 0,025] (10) | 0,012 [-0,024, 0,047] (10) |
| sequía | 0,714 | 0,682 | 0,703 | 0,674 | 0,685 | 0,677 | 0,004 [-0,025, 0,032] (10) | -0,026 [-0,050, -0,000] (10) | -0,007 [-0,045, 0,036] (10) | 0,011 [-0,022, 0,043] (10) |
| sequía dura | 0,431 | 0,413 | 0,447 | 0,433 | 0,416 | 0,426 | 0,003 [-0,023, 0,034] (10) | -0,021 [-0,079, 0,032] (10) | 0,020 [-0,025, 0,065] (10) | -0,017 [-0,062, 0,022] (10) |
| bestias que crían | 0,499 | 0,506 | 0,483 | 0,511 | 0,518 | 0,506 | 0,012 [-0,020, 0,044] (10) | 0,023 [-0,021, 0,069] (10) | 0,005 [-0,038, 0,051] (10) | 0,007 [-0,030, 0,046] (10) |
| **las cinco** | 0,672 | 0,648 | 0,668 | 0,650 | 0,655 | 0,657 | 0,007 [-0,006, 0,019] (50) | -0,011 [-0,029, 0,006] (50) | 0,002 [-0,016, 0,020] (50) | 0,005 [-0,011, 0,020] (50) |

#### Felicidad de la aldea sin las filas de la pieza (sin el peso, el placer, el premio pequeño ni las filas de la v4)

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,925 | 0,880 | 0,910 | 0,883 | 0,896 | 0,901 | 0,015 [-0,005, 0,036] (10) | -0,009 [-0,018, 0,000] (10) | 0,003 [-0,025, 0,031] (10) | 0,012 [-0,003, 0,026] (10) |
| normal | 0,788 | 0,770 | 0,816 | 0,757 | 0,769 | 0,795 | -0,001 [-0,028, 0,026] (10) | -0,021 [-0,052, 0,014] (10) | -0,013 [-0,046, 0,023] (10) | 0,012 [-0,024, 0,048] (10) |
| sequía | 0,714 | 0,687 | 0,715 | 0,680 | 0,691 | 0,689 | 0,004 [-0,025, 0,033] (10) | -0,026 [-0,051, -0,001] (10) | -0,007 [-0,045, 0,037] (10) | 0,011 [-0,021, 0,044] (10) |
| sequía dura | 0,431 | 0,419 | 0,453 | 0,439 | 0,424 | 0,435 | 0,005 [-0,021, 0,036] (10) | -0,018 [-0,077, 0,034] (10) | 0,020 [-0,026, 0,065] (10) | -0,015 [-0,061, 0,024] (10) |
| bestias que crían | 0,499 | 0,513 | 0,492 | 0,517 | 0,524 | 0,516 | 0,012 [-0,021, 0,044] (10) | 0,024 [-0,021, 0,069] (10) | 0,004 [-0,039, 0,051] (10) | 0,008 [-0,029, 0,047] (10) |
| **las cinco** | 0,672 | 0,654 | 0,677 | 0,655 | 0,661 | 0,667 | 0,007 [-0,006, 0,020] (50) | -0,010 [-0,028, 0,007] (50) | 0,001 [-0,017, 0,020] (50) | 0,006 [-0,010, 0,021] (50) |

#### Balance de cuerpo (placer − displacer, alegría − enfado, amor − tristeza), turnos despierta, con la pieza

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,620 | 0,566 | 0,622 | 0,570 | 0,578 | 0,600 | 0,012 [-0,007, 0,032] (10) | -0,022 [-0,035, -0,007] (10) | 0,004 [-0,021, 0,031] (10) | 0,007 [-0,011, 0,026] (10) |
| normal | 0,512 | 0,478 | 0,566 | 0,471 | 0,479 | 0,544 | 0,001 [-0,025, 0,025] (10) | -0,023 [-0,043, -0,003] (10) | -0,007 [-0,041, 0,030] (10) | 0,008 [-0,027, 0,039] (10) |
| sequía | 0,440 | 0,410 | 0,479 | 0,411 | 0,412 | 0,451 | 0,002 [-0,030, 0,032] (10) | -0,028 [-0,084, 0,022] (10) | 0,001 [-0,033, 0,037] (10) | 0,001 [-0,029, 0,030] (10) |
| sequía dura | -0,109 | -0,133 | -0,119 | -0,056 | -0,113 | -0,072 | 0,020 [-0,088, 0,127] (10) | 0,047 [-0,072, 0,155] (10) | 0,076 [-0,037, 0,178] (10) | -0,057 [-0,182, 0,061] (10) |
| bestias que crían | 0,170 | 0,135 | 0,140 | 0,159 | 0,166 | 0,162 | 0,031 [-0,006, 0,069] (10) | 0,022 [-0,044, 0,085] (10) | 0,024 [-0,033, 0,076] (10) | 0,007 [-0,059, 0,079] (10) |
| **las cinco** | 0,327 | 0,291 | 0,338 | 0,311 | 0,304 | 0,337 | 0,013 [-0,012, 0,037] (50) | -0,001 [-0,031, 0,030] (50) | 0,020 [-0,008, 0,048] (50) | -0,007 [-0,039, 0,023] (50) |

#### Balance de recursos (placer − displacer, alegría − enfado, amor − tristeza), turnos despierta, con la pieza

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 1,115 | 1,048 | 1,000 | 1,035 | 1,032 | 1,018 | -0,016 [-0,063, 0,040] (10) | 0,017 [-0,028, 0,065] (10) | -0,013 [-0,054, 0,033] (10) | -0,003 [-0,043, 0,032] (10) |
| normal | 0,785 | 0,754 | 0,699 | 0,776 | 0,787 | 0,624 | 0,033 [-0,001, 0,070] (10) | -0,074 [-0,144, 0,007] (10) | 0,022 [-0,014, 0,057] (10) | 0,012 [-0,016, 0,037] (10) |
| sequía | 0,663 | 0,625 | 0,520 | 0,597 | 0,605 | 0,479 | -0,020 [-0,087, 0,047] (10) | -0,041 [-0,074, -0,008] (10) | -0,028 [-0,112, 0,051] (10) | 0,007 [-0,025, 0,039] (10) |
| sequía dura | 0,202 | 0,115 | 0,149 | 0,195 | 0,153 | 0,080 | 0,039 [-0,055, 0,127] (10) | -0,069 [-0,210, 0,078] (10) | 0,080 [-0,002, 0,156] (10) | -0,041 [-0,149, 0,049] (10) |
| bestias que crían | 0,274 | 0,325 | 0,161 | 0,339 | 0,370 | 0,197 | 0,045 [-0,016, 0,109] (10) | 0,036 [-0,076, 0,152] (10) | 0,014 [-0,057, 0,091] (10) | 0,031 [-0,049, 0,122] (10) |
| **las cinco** | 0,608 | 0,573 | 0,506 | 0,588 | 0,590 | 0,479 | 0,016 [-0,014, 0,046] (50) | -0,026 [-0,069, 0,016] (50) | 0,015 [-0,016, 0,046] (50) | 0,001 [-0,029, 0,030] (50) |

#### Balance de vínculo (placer − displacer, alegría − enfado, amor − tristeza), turnos despierta, con la pieza

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,507 | 0,460 | 0,698 | 0,474 | 0,476 | 0,688 | 0,016 [-0,006, 0,040] (10) | -0,010 [-0,019, -0,003] (10) | 0,014 [-0,014, 0,043] (10) | 0,001 [-0,013, 0,017] (10) |
| normal | 0,401 | 0,372 | 0,635 | 0,370 | 0,377 | 0,613 | 0,005 [-0,022, 0,031] (10) | -0,022 [-0,042, -0,003] (10) | -0,002 [-0,033, 0,032] (10) | 0,007 [-0,025, 0,042] (10) |
| sequía | 0,359 | 0,325 | 0,568 | 0,324 | 0,323 | 0,546 | -0,002 [-0,043, 0,036] (10) | -0,022 [-0,065, 0,018] (10) | -0,001 [-0,032, 0,033] (10) | -0,002 [-0,033, 0,033] (10) |
| sequía dura | -0,007 | -0,023 | 0,121 | 0,006 | -0,037 | 0,180 | -0,014 [-0,077, 0,043] (10) | 0,059 [-0,030, 0,144] (10) | 0,029 [-0,056, 0,114] (10) | -0,043 [-0,135, 0,052] (10) |
| bestias que crían | 0,242 | 0,208 | 0,401 | 0,231 | 0,210 | 0,424 | 0,002 [-0,032, 0,038] (10) | 0,022 [-0,008, 0,054] (10) | 0,023 [0,001, 0,045] (10) | -0,021 [-0,058, 0,019] (10) |
| **las cinco** | 0,300 | 0,268 | 0,485 | 0,281 | 0,270 | 0,490 | 0,001 [-0,017, 0,019] (50) | 0,005 [-0,016, 0,029] (50) | 0,013 [-0,008, 0,034] (50) | -0,011 [-0,035, 0,012] (50) |

#### Balance de recursos sin las filas de la pieza (con lo que guarda lanza_C7)

| mundo | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 1,072 | 1,028 | 1,057 | 1,055 | 1,043 | -0,017 [-0,063, 0,039] (10) | 0,015 [-0,030, 0,063] (10) | -0,015 [-0,055, 0,031] (10) | -0,002 [-0,041, 0,034] (10) |
| normal | 0,773 | 0,723 | 0,794 | 0,806 | 0,647 | 0,033 [-0,002, 0,069] (10) | -0,076 [-0,146, 0,005] (10) | 0,021 [-0,016, 0,057] (10) | 0,012 [-0,016, 0,037] (10) |
| sequía | 0,643 | 0,545 | 0,613 | 0,623 | 0,501 | -0,020 [-0,087, 0,048] (10) | -0,043 [-0,078, -0,010] (10) | -0,030 [-0,115, 0,049] (10) | 0,010 [-0,023, 0,042] (10) |
| sequía dura | 0,130 | 0,169 | 0,207 | 0,169 | 0,100 | 0,040 [-0,055, 0,129] (10) | -0,069 [-0,210, 0,078] (10) | 0,078 [-0,003, 0,153] (10) | -0,038 [-0,145, 0,051] (10) |
| bestias que crían | 0,340 | 0,180 | 0,352 | 0,384 | 0,215 | 0,044 [-0,017, 0,108] (10) | 0,036 [-0,078, 0,153] (10) | 0,012 [-0,059, 0,089] (10) | 0,032 [-0,049, 0,123] (10) |
| **las cinco** | 0,591 | 0,529 | 0,605 | 0,607 | 0,501 | 0,016 [-0,014, 0,046] (50) | -0,028 [-0,071, 0,015] (50) | 0,013 [-0,018, 0,044] (50) | 0,003 [-0,027, 0,032] (50) |

#### Daño recibido en la zona salvaje (vida, por partida)

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 18,0 | 90,4 | 51,9 | 66,5 | 69,5 | 61,5 | -20,9 [-55,3, 8,9] (10) | 9,6 [-20,8, 37,0] (10) | -23,9 [-57,7, 3,0] (10) | 3,0 [-18,5, 22,0] (10) |
| normal | 95,4 | 144,9 | 113,9 | 148,8 | 126,0 | 81,0 | -18,9 [-60,4, 20,1] (10) | -32,9 [-100,8, 26,6] (10) | 3,9 [-30,7, 41,4] (10) | -22,9 [-58,5, 17,8] (10) |
| sequía | 79,7 | 217,2 | 116,1 | 267,8 | 207,1 | 112,3 | -10,1 [-74,6, 68,0] (10) | -3,8 [-47,8, 37,6] (10) | 50,6 [-4,0, 106,7] (10) | -60,7 [-98,5, -25,9] (10) |
| sequía dura | 115,8 | 212,2 | 144,1 | 221,5 | 233,0 | 141,2 | 20,8 [-85,9, 112,3] (10) | -2,9 [-84,7, 76,6] (10) | 9,3 [-100,4, 112,4] (10) | 11,5 [-86,8, 107,2] (10) |
| bestias que crían | 176,1 | 299,0 | 145,2 | 277,1 | 273,8 | 150,0 | -25,2 [-87,5, 35,0] (10) | 4,8 [-67,1, 60,0] (10) | -21,9 [-81,6, 41,4] (10) | -3,2 [-77,2, 86,3] (10) |
| **las cinco** | 97,0 | 192,8 | 114,2 | 196,3 | 181,9 | 109,2 | -10,9 [-41,4, 19,1] (50) | -5,0 [-32,2, 21,0] (50) | 3,6 [-26,3, 33,5] (50) | -14,5 [-42,6, 15,4] (50) |

#### Llamadas (por partida)

| mundo | A | B | D | H1 | H2 | K | H2 − B | K − D | H1 − B | H2 − H1 |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 5901,9 | 10819,2 | 6369,5 | 10203,6 | 9576,8 | 7292,3 | -1242,4 [-2390,2, -97,4] (10) | 922,8 [-427,3, 2332,9] (10) | -615,6 [-2575,9, 1252,4] (10) | -626,8 [-2433,1, 1166,4] (10) |
| normal | 8437,2 | 13452,8 | 7532,1 | 14844,6 | 13990,8 | 8222,4 | 538,0 [-1783,9, 3048,6] (10) | 690,3 [-618,0, 2386,4] (10) | 1391,8 [-1756,2, 4705,0] (10) | -853,8 [-4163,9, 2332,5] (10) |
| sequía | 8671,7 | 14947,0 | 10511,0 | 14690,1 | 14759,8 | 11001,0 | -187,2 [-2458,1, 1750,9] (10) | 490,0 [-1566,2, 2528,0] (10) | -256,9 [-2363,0, 1911,1] (10) | 69,7 [-2780,2, 2908,9] (10) |
| sequía dura | 6127,7 | 11987,2 | 9797,8 | 14396,1 | 13265,7 | 10233,3 | 1278,5 [-2083,5, 4566,1] (10) | 435,5 [-4208,8, 5748,3] (10) | 2408,9 [-387,6, 6367,7] (10) | -1130,4 [-6287,5, 3742,9] (10) |
| bestias que crían | 10490,1 | 17036,5 | 13003,3 | 19843,7 | 18759,8 | 12851,6 | 1723,3 [-1166,2, 4443,6] (10) | -151,7 [-3126,1, 2825,0] (10) | 2807,2 [-1127,6, 7041,8] (10) | -1083,9 [-3682,6, 1683,2] (10) |
| **las cinco** | 7925,7 | 13648,5 | 9442,7 | 14795,6 | 14070,6 | 9920,1 | 422,0 [-723,5, 1608,4] (50) | 477,4 [-803,8, 1853,4] (50) | 1147,1 [-201,4, 2619,2] (50) | -725,0 [-2209,8, 750,8] (50) |

#### Muertes por la bestia y su distancia a casa en pasos (todas las partidas)

| criatura | muertes | a casa en pasos: media · mediana | a más de 10 pasos |
|---|---|---|---|
| A | 14 | 18,8 · 16 | 12 |
| B | 18 | 18,4 · 18 | 14 |
| D | 14 | 11,4 · 10 | 6 |
| H1 | 16 | 18,7 · 13 | 10 |
| H2 | 15 | 18,0 · 21 | 10 |
| K | 11 | 8,9 · 9 | 4 |

#### En cuántas decisiones de mirar manda cada parte (la mayor de c, t y g)

| criatura | comer | tener | dar | ninguna (las tres a 0) |
|---|---|---|---|---|
| H1 | 393 | 6866 | 211 | 0 |
| H2 | 540 | 8226 | 189 | 0 |
| K | 568 | 7243 | 364 | 0 |
