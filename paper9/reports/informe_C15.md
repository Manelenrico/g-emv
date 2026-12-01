# Curiosidad · prompt C15 · la v4 corregida: el alivio mira lo que queda por ver

*27 de noviembre de 2026. Es del nueve. Nada sellado. No se ha editado `cuerpo_c13.py` ni ninguna clase anterior, ni el mundo, ni `cantera/paper8`, ni `motor/model.py`. Todo lo nuevo está en `cantera/paper9/`. Commit local, sin push.*

**En una línea: la regla, fijada antes, no pasa.**
- «No es ciego» cumple.
- «Encuentra más» no cumple.
- «No hace daño» no cumple en las dos sequías.

Por eso **no se han lanzado las 50 partidas de K3**.

**Antes de empezar:** no había nada en marcha.

## Cómo calcula la v2 el alivio del peso en una opción de mirar (antes de construir)

- **El peso del turno**, en la foto de ahora y en las de todas las opciones: `pa = kp × motivo × N × (1 − amenaza)` (`pieza_v2.py:37`; se pone en `cuerpo_c7.py:93` y `:97`).
- **El peso en la foto de una opción de mirar** es `pieza_v2.peso_mirar` (`pieza_v2.py:40-41`, llamado en `cuerpo_c7.py:95-96`):
  - con la cautela (la bestia a la vista y la foto acaba más cerca de ella), el mismo `pa`;
  - sin ella, `kp × motivo × (N − nuevo de esa foto) × (1 − amenaza)`.
- **El alivio no lo pone la pieza.** Lo rehace la criatura, como con toda pérdida (`cuerpo_valle.py:2229-2236`): G-R-SABER-PESO = el peso de ahora − el de esa foto, si pasa de 10⁻⁹.
  - Vale `kp × motivo × nuevo × (1 − amenaza)`, y la fracción alivio / peso es nuevo / N.
  - **Vale cero** con lo nuevo a cero y con la cautela, porque en los dos casos la foto lleva el peso entero.

Así que se construyó la corrección.

## Lo que hay

- **`cuerpo_c15.py`:** la clase hija `RG69VP5` de `cuerpo_c13.RG69VP4`, sin tocarla, con el interruptor `v5_alivio`.
  - **Encendido,** en la foto de una opción de mirar, el alivio de la desilusión pasa a ser la desilusión × la confianza × (el alivio del peso de esa opción / el peso del turno).
  - **El alivio del peso** se calcula como lo rehace la criatura: el peso del turno menos el de esa foto, si pasa de 10⁻⁹.
  - **Si el peso del turno es 0,** el alivio de la desilusión también es 0.
  - **Todo lo demás de la v4 queda igual.**
- **Las criaturas:**
  - **H3:** H2 con `v5_alivio`.
  - **K3:** K con `v5_alivio`, sin jugar porque la regla no pasa.
  - **H3_0:** H3 con `v5_alivio` apagado, para la comprobación uno.
- **`lanza_C15.py`:** el lanzador del C13, importado tal cual, con H3 y K3. Guarda lo mismo que el C13 (`v4_C13.json.gz`) y el GIF de H3.
- **`comprueba_C15.py`:** las comprobaciones dos y tres.
- **`cuentas_C15.py`:** las cuentas, con las del C13 y del C14 importadas.
- **`gif_C15.py`:** el GIF; es el del C13 con H3.
- **Salidas:**
  - `salida/puerta_C15.json`;
  - `comprueba_C15.json` y `.md`;
  - `regla_C15.json`;
  - `cuentas_C15.md` y `.json`;
  - `taller_C15_RG69rvozH3.json`.
- **Fuera del commit:** las partidas (`partidas_C15/` y `partidas_C15_prueba/`), los `.log` y el GIF (`salida/gif_C15_H3_sequia_30201.gif`): el `.gitignore` deja fuera los GIF.

## Las comprobaciones (pasan las tres)

1. **Con el interruptor nuevo apagado, H3 decide igual que H2.** Es la partida del taller del C13 de la sequía 30201, 40 días. Son idénticos, línea a línea, el mundo, las criaturas, las muertes y las 90 967 líneas de `dec_C7`. Tardó 659 s y llegó a 259 MB.
2. **En una partida entera de H3** (sequía 30201, 40 días) se miraron todas las fotos de opciones de mirar: 78 877, en 45 427 decisiones, 31 102 de ellas con desilusión.
   - Donde el alivio del peso vale 0, el de la desilusión también vale 0 en todas.
   - Nunca pasa de la desilusión × la confianza.
   - Vale exactamente la desilusión × la confianza × el alivio del peso / el peso del turno: la mayor diferencia es de 7·10⁻¹⁸.
3. **Diez decisiones de mirar**, con lo nuevo de cada opción, el peso, el alivio del peso, la desilusión, la confianza y el alivio de la desilusión: en las tablas de abajo.

## El taller

- **Las 50 partidas de H3:** semillas 30201 a 30210, los cinco mundos, 40 días, 10 a la vez.
- **El tiempo:** calculé unos 95 minutos (las 50 de H2 del C13 tardaron 94) y tardó 92. Ninguna partida pasó de 1 215 s.
- **La memoria:** el pico fue de 313 MB por proceso, 3,1 GB los diez, por debajo del tercio (5,3 GB).
- **A, B, D, H1, H2 y K** son las ya jugadas.

### La regla (H3 − B, emparejada por partida, con el intervalo del ocho)

| condición | medida | H3 − B | umbral | ¿cumple? |
|---|---|---|---|---|
| no es ciego | viajes que salen con la ilusión a cero, por criatura (sabido, como el C14) | +0,03 [−0,19, +0,26] | la media, menos de 1,6 | **sí** |
| encuentra más | casillas con fruta vistas por primera vez por criatura, en viaje y fuera, como el C14 | +0,14 [−0,42, +0,67] | el intervalo, entero por encima de cero | **no** |
| no hace daño | vivas el día 40: 50 parejas · 20 de las sequías | +0,04 [−0,18, +0,26] · **−0,35 [−0,65, −0,05]** | el del C13: ninguno de los dos, entero por debajo de cero | **no** |

**La regla no pasa.** No se han lanzado las 50 de K3, y no hay K3 − K ni K3 − D.

### Lo demás, sin que sea condición (las cinco aldeas juntas; por mundo, en las tablas de abajo)

| | B | H1 | H2 | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|
| criaturas que ven el árbol (por partida) | 0,88 | 1,16 | 0,62 | 0,62 | −0,26 [−0,54, 0,02] | −0,54 [−0,96, −0,12] | 0,00 [−0,34, 0,34] |
| criaturas que cogen fruta del árbol | 0,76 | 0,86 | 0,48 | 0,52 | −0,24 [−0,48, 0,02] | −0,34 [−0,72, 0,02] | +0,04 [−0,24, 0,32] |
| fruta cogida del árbol | 4,46 | 6,24 | 2,22 | 3,68 | −0,78 [−3,12, 1,60] | −2,56 [−5,44, 0,44] | +1,46 [−0,56, 3,74] |
| viajes de mirar por criatura | 19,26 | 18,68 | 22,39 | 19,06 | −0,20 [−1,23, 0,83] | +0,39 [−0,36, 1,10] | −3,33 [−4,27, −2,39] |
| …con la ilusión mayor que cero | 17,67 | 17,21 | 16,82 | 17,44 | −0,23 [−1,24, 0,76] | +0,23 [−0,51, 0,93] | +0,62 [−0,22, 1,46] |
| …con la ilusión a cero | 1,59 | 1,47 | 5,57 | 1,62 | +0,03 [−0,19, 0,26] | +0,16 [−0,04, 0,36] | −3,94 [−4,34, −3,57] |
| …que no ven ninguna casilla nueva | 3,30 | 2,75 | 5,71 | 2,90 | −0,40 [−0,87, 0,10] | +0,15 [−0,22, 0,52] | −2,80 [−3,26, −2,35] |
| casillas nuevas por viaje | 43,6 | 44,1 | 38,1 | 43,4 | −0,2 [−1,6, 1,2] | −0,7 [−1,9, 0,5] | +5,3 [4,0, 6,6] |
| casillas nuevas en total en viajes | 829 | 820 | 847 | 820 | −9,1 [−39,6, 20,5] | −0,2 [−28,5, 27,2] | −27,6 [−59,4, 4,3] |
| primeras vistas de fruta, en viaje | 3,38 | 3,40 | 3,59 | 3,60 | +0,22 [−0,14, 0,57] | +0,20 [−0,13, 0,52] | +0,01 [−0,32, 0,33] |
| primeras vistas de fruta, fuera de viaje | 14,80 | 15,15 | 14,61 | 14,73 | −0,07 [−0,56, 0,40] | −0,43 [−0,89, 0,04] | +0,12 [−0,34, 0,56] |
| turnos hasta el siguiente viaje con ilusión > 0, racha 1-3 | 102,6 | 88,3 | 123,6 | 84,2 | −18,3 [−48,0, 10,4] | −4,1 [−32,3, 23,8] | −39,3 [−69,9, −10,1] |
| …racha 4-5 | 119,1 | 179,2 | 249,8 | 175,6 | +56,5 [−13,5, 130,8] | −3,6 [−109,4, 87,1] | −74,1 [−193,4, 32,0] |
| …racha 6 o más | 295,7 | 464,4 | 643,7 | 380,3 | +118,6 [−220,6, 507,6] (41) | −20,0 [−485,6, 396,1] (45) | −285,7 [−743,5, 157,6] (47) |
| matorrales salvajes, día 10 | 1,91 | 1,80 | 1,91 | 1,99 | +0,08 [−0,09, 0,25] | +0,18 [0,01, 0,35] | +0,07 [−0,09, 0,25] |
| matorrales salvajes, día 40 | 3,53 | 3,53 | 3,52 | 3,55 | +0,01 [−0,15, 0,17] | +0,01 [−0,18, 0,20] | +0,03 [−0,17, 0,22] |
| mapa visto, día 10 | 0,598 | 0,597 | 0,607 | 0,604 | +0,006 [−0,010, 0,021] | +0,007 [−0,011, 0,026] | −0,003 [−0,021, 0,015] |
| mapa visto, día 40 | 0,849 | 0,848 | 0,845 | 0,850 | +0,001 [−0,012, 0,013] | +0,002 [−0,014, 0,017] | +0,005 [−0,008, 0,018] |
| felicidad de la aldea, con la pieza | 0,648 | 0,650 | 0,655 | 0,646 | −0,002 [−0,018, 0,013] | −0,004 [−0,020, 0,012] | −0,009 [−0,022, 0,004] |
| felicidad de la aldea, sin la pieza | 0,654 | 0,655 | 0,661 | 0,652 | −0,001 [−0,017, 0,014] | −0,003 [−0,019, 0,013] | −0,008 [−0,022, 0,004] |
| balance de cuerpo, con | 0,291 | 0,311 | 0,304 | 0,306 | +0,015 [−0,004, 0,035] | −0,005 [−0,029, 0,018] | +0,002 [−0,019, 0,023] |
| balance de recursos, con | 0,573 | 0,588 | 0,590 | 0,575 | +0,001 [−0,029, 0,032] | −0,014 [−0,042, 0,013] | −0,015 [−0,041, 0,011] |
| balance de recursos, sin | 0,591 | 0,605 | 0,607 | 0,593 | +0,002 [−0,028, 0,032] | −0,011 [−0,039, 0,016] | −0,014 [−0,040, 0,012] |
| balance de vínculo, con | 0,268 | 0,281 | 0,270 | 0,276 | +0,008 [−0,011, 0,025] | −0,005 [−0,022, 0,012] | +0,006 [−0,014, 0,027] |
| daño en la zona salvaje (por partida) | 192,8 | 196,3 | 181,9 | 159,6 | −33,1 [−60,2, −5,7] | −36,7 [−67,4, −6,8] | −22,3 [−57,7, 14,8] |
| llamadas (por partida) | 13 649 | 14 796 | 14 071 | 14 559 | +911 [−488, 2 479] | −237 [−1 494, 1 020] | +488 [−875, 1 900] |
| vivas al acabar | 6,90 | 7,04 | 6,94 | 6,94 | +0,04 [−0,18, 0,26] | −0,10 [−0,32, 0,12] | 0,00 [−0,24, 0,24] |

**Muertes por la bestia** (todas las partidas) y su distancia a casa en pasos (media · mediana):

| | muertes | distancia a casa en pasos |
|---|---|---|
| B | 18 | 18,4 · 18 |
| H1 | 16 | 18,7 · 13 |
| H2 | 15 | 18,0 · 21 |
| H3 | 12 | 18,5 · 19 |

## Lo que he tenido que decidir yo

1. **«El alivio del peso de esa opción»** lo calculo como lo rehace la criatura: el peso del turno menos el de esa foto, si pasa de 10⁻⁹. La comprobación dos confirma que es el mismo número que la criatura pone en la fila G-R-SABER-PESO.
2. **«No es ciego»** se mira con la media de las diferencias: el prompt no pide intervalo.
3. **«Ilusión mayor que cero»** en los turnos hasta el siguiente viaje es lo contrario de «a cero sabido» del C14 (el nuevo > 0 y sin la cautela), porque en B la amenaza no está guardada. Los viajes que no llegan a cerrarse no cuentan, como en el C14.
4. **Un viaje vacío sin otro viaje con la ilusión mayor que cero después no cuenta** en esos turnos. En la racha de 6 o más, eso deja 41, 45 y 47 parejas en lugar de 50.
5. **Vivas el día 40** es vivas al acabar, como en el C13.

## Lo que no se ha podido hacer, y un error mío

- **K3 no se ha jugado:** la regla no pasa, como dice el prompt.
- **La ilusión de B al salir** sigue sin la amenaza, que no está guardada (como en el C14).
- **Un error mío al lanzar las comprobaciones:** puse una espera con `pgrep -f`, que se habría encontrado a sí misma y no habría acabado nunca.
  - Lo vi enseguida y paré solo esa shell. Las dos partidas siguieron solas, sin cambiar nada, y esperé a sus ficheros de salida.
  - Ya estaba en la regla de procesos vivos. No volverá a pasar.

## Cierre

- **Gasto:** 0 créditos de la plataforma y 0 dólares de la consola de Anthropic.
- **Procesos:** al acabar, ninguno vivo y ninguna shell en segundo plano.
- **Commit:** local, sin push.

---

# Las tablas

## Las comprobaciones dos y tres (salida/comprueba_C15.md)

### Comprobaciones dos y tres: la partida de H3 de la sequía 30201, 40 días (`partidas_C15_prueba/RG69rvozH3_sequia+sabores_s30201_d40`)

- Fotos de opciones de mirar valoradas: 78877, en 45427 decisiones; con desilusión > 0: 31102.
- Con el alivio del peso a 0 y el de la desilusión > 0: **0**.
- Con el alivio de la desilusión por encima de la desilusión × la confianza: **0**.
- Donde no vale la desilusión × la confianza × el alivio del peso / el peso del turno (más de 1e-9): **0** (la mayor diferencia, 6.9e-18).

### Diez decisiones de mirar

**Turno 10, D1:** N 0,4463; peso del turno 0,0893; desilusión 0,0479; racha 1; confianza 0,700; desilusión × confianza 0,0335.

| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |
|---|---|---|---|---|
| mirar_salvaje | 0,4463 | 0,0000 | 0,0893 | 0,0335 |
| mirar_bosque | 0,3471 | 0,0198 | 0,0694 | 0,0261 |

**Turno 11, D2:** N 0,4463; peso del turno 0,0893; desilusión 0,0014; racha 1; confianza 0,700; desilusión × confianza 0,0010.

| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |
|---|---|---|---|---|
| mirar_salvaje | 0,4463 | 0,0000 | 0,0893 | 0,0010 |
| mirar_bosque | 0,4463 | 0,0000 | 0,0893 | 0,0010 |

**Turno 13, B2:** N 0,4463; peso del turno 0,0893; desilusión 0,0033; racha 1; confianza 0,700; desilusión × confianza 0,0023.

| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |
|---|---|---|---|---|
| mirar_salvaje | 0,4463 | 0,0000 | 0,0893 | 0,0023 |
| mirar_bosque | 0,3306 | 0,0231 | 0,0661 | 0,0017 |

**Turno 13, D1:** N 0,5124; peso del turno 0,1025; desilusión 0,0476; racha 1; confianza 0,700; desilusión × confianza 0,0333.

| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |
|---|---|---|---|---|
| mirar_salvaje | 0,4463 | 0,0132 | 0,0893 | 0,0290 |
| mirar_bosque | 0,5124 | 0,0000 | 0,1025 | 0,0333 |

**Turno 15, C2:** N 0,4463; peso del turno 0,0893; desilusión 0,0014; racha 1; confianza 0,700; desilusión × confianza 0,0010.

| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |
|---|---|---|---|---|
| mirar_salvaje | 0,4463 | 0,0000 | 0,0893 | 0,0010 |
| mirar_bosque | 0,3306 | 0,0231 | 0,0661 | 0,0007 |

**Turno 23, D2:** N 0,4298; peso del turno 0,0678; desilusión 0,0014; racha 1; confianza 0,700; desilusión × confianza 0,0010.

| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |
|---|---|---|---|---|
| mirar_salvaje | 0,0000 | 0,0678 | 0,0000 | 0,0000 |
| mirar_bosque | 0,4298 | 0,0000 | 0,0678 | 0,0010 |

**Turno 29, D2:** N 0,4298; peso del turno 0,0573; desilusión 0,0014; racha 1; confianza 0,700; desilusión × confianza 0,0010.

| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |
|---|---|---|---|---|
| mirar_salvaje | 0,0000 | 0,0573 | 0,0000 | 0,0000 |
| mirar_bosque | 0,4298 | 0,0000 | 0,0573 | 0,0010 |

**Turno 30, A1:** N 0,4959; peso del turno 0,0992; desilusión 0,0282; racha 2; confianza 0,490; desilusión × confianza 0,0138.

| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |
|---|---|---|---|---|
| mirar_salvaje | 0,0000 | 0,0992 | 0,0000 | 0,0000 |
| mirar_bosque | 0,4959 | 0,0000 | 0,0992 | 0,0138 |

**Turno 30, D2:** N 0,0165; peso del turno 0,0022; desilusión 0,0014; racha 1; confianza 0,700; desilusión × confianza 0,0010.

| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |
|---|---|---|---|---|
| mirar_salvaje | 0,0000 | 0,0022 | 0,0000 | 0,0000 |
| mirar_bosque | 0,0165 | 0,0000 | 0,0022 | 0,0010 |

**Turno 31, D2:** N 0,4298; peso del turno 0,0570; desilusión 0,0014; racha 1; confianza 0,700; desilusión × confianza 0,0009.

| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |
|---|---|---|---|---|
| mirar_salvaje | 0,0000 | 0,0570 | 0,0000 | 0,0000 |
| mirar_bosque | 0,4298 | 0,0000 | 0,0570 | 0,0009 |


## Las cuentas, por mundo (salida/cuentas_C15.md)

Partidas leídas: 300 (B, D, H1, H2, K, H3, 50 de cada una).

### La regla (H3 − B), fijada antes

- **No es ciego:** viajes que salen con la ilusión a cero (sabido), por criatura, H3 − B: 0,03 [-0,19, 0,26]. Umbral: menos de 1,6. **Cumple.**
- **Encuentra más:** casillas con fruta vistas por primera vez, por criatura, en toda la partida, H3 − B: 0,14 [-0,42, 0,67]. Umbral: el intervalo entero por encima de cero. **No cumple.**
- **No hace daño:** vivas el día 40, H3 − B: las 50 parejas 0,04 [-0,18, 0,26]; las 20 de las sequías -0,35 [-0,65, -0,05]. Umbral (el del C13): no cumple si alguno queda entero por debajo de cero. **No cumple.**

**La regla no pasa.**

### Lo demás (sin que sea condición)


#### Criaturas que ven el árbol dulce (por partida)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,20 | 0,20 | 0,40 | 0,10 | 0,00 | 0,30 | 0,10 [-0,50, 0,70] (10) | -0,10 [-0,70, 0,50] (10) | 0,20 [-0,20, 0,70] (10) |
| normal | 0,60 | 0,50 | 1,10 | 0,80 | 0,20 | 0,40 | -0,20 [-0,70, 0,30] (10) | -0,70 [-1,30, -0,20] (10) | -0,40 [-1,30, 0,30] (10) |
| sequía | 1,30 | 0,60 | 1,50 | 0,70 | 0,80 | 1,00 | -0,30 [-0,90, 0,20] (10) | -0,50 [-1,60, 0,60] (10) | 0,30 [-0,10, 0,70] (10) |
| sequía dura | 1,10 | 0,20 | 1,50 | 0,50 | 0,90 | 0,40 | -0,70 [-1,20, -0,20] (10) | -1,10 [-2,10, -0,30] (10) | -0,10 [-0,60, 0,50] (10) |
| bestias que crían | 1,20 | 0,50 | 1,30 | 1,00 | 0,30 | 1,00 | -0,20 [-1,00, 0,60] (10) | -0,30 [-1,40, 1,00] (10) | 0,00 [-1,20, 1,10] (10) |
| **las cinco** | 0,88 | 0,40 | 1,16 | 0,62 | 0,44 | 0,62 | -0,26 [-0,54, 0,02] | -0,54 [-0,96, -0,12] | 0,00 [-0,34, 0,34] |

#### Criaturas que cogen fruta del árbol (por partida)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,20 | 0,20 | 0,00 | 0,00 | 0,00 | 0,20 | 0,00 [-0,60, 0,60] (10) | 0,20 [0,00, 0,60] (10) | 0,20 [0,00, 0,60] (10) |
| normal | 0,50 | 0,40 | 0,80 | 0,50 | 0,00 | 0,20 | -0,30 [-0,60, 0,00] (10) | -0,60 [-1,10, -0,10] (10) | -0,30 [-0,80, 0,10] (10) |
| sequía | 1,10 | 0,50 | 1,00 | 0,70 | 0,50 | 0,90 | -0,20 [-0,80, 0,30] (10) | -0,10 [-0,80, 0,70] (10) | 0,20 [-0,20, 0,60] (10) |
| sequía dura | 0,90 | 0,10 | 1,40 | 0,50 | 0,80 | 0,30 | -0,60 [-1,10, -0,10] (10) | -1,10 [-2,10, -0,30] (10) | -0,20 [-0,70, 0,30] (10) |
| bestias que crían | 1,10 | 0,30 | 1,10 | 0,70 | 0,20 | 1,00 | -0,10 [-0,90, 0,60] (10) | -0,10 [-1,10, 1,00] (10) | 0,30 [-0,80, 1,40] (10) |
| **las cinco** | 0,76 | 0,30 | 0,86 | 0,48 | 0,30 | 0,52 | -0,24 [-0,48, 0,02] | -0,34 [-0,72, 0,02] | 0,04 [-0,24, 0,32] |

#### Fruta cogida del árbol (por partida)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,60 | 3,10 | 0,00 | 0,00 | 0,00 | 0,80 | 0,20 [-1,80, 2,40] (10) | 0,80 [0,00, 2,40] (10) | 0,80 [0,00, 2,40] (10) |
| normal | 1,80 | 1,60 | 4,10 | 1,00 | 0,00 | 0,90 | -0,90 [-2,30, 0,00] (10) | -3,20 [-7,90, -0,10] (10) | -0,10 [-1,30, 1,50] (10) |
| sequía | 5,10 | 3,80 | 8,00 | 4,30 | 3,20 | 6,10 | 1,00 [-3,70, 6,30] (10) | -1,90 [-8,10, 4,60] (10) | 1,80 [-2,40, 6,20] (10) |
| sequía dura | 9,40 | 0,90 | 10,20 | 2,60 | 5,30 | 4,60 | -4,80 [-11,70, 0,20] (10) | -5,60 [-13,20, 0,70] (10) | 2,00 [-3,30, 8,20] (10) |
| bestias que crían | 5,40 | 1,70 | 8,90 | 3,20 | 0,20 | 6,00 | 0,60 [-6,10, 9,10] (10) | -2,90 [-11,40, 7,40] (10) | 2,80 [-3,80, 11,30] (10) |
| **las cinco** | 4,46 | 2,22 | 6,24 | 2,22 | 1,74 | 3,68 | -0,78 [-3,12, 1,60] | -2,56 [-5,44, 0,44] | 1,46 [-0,56, 3,74] |

#### Viajes de mirar por criatura

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 15,96 | 13,86 | 17,27 | 18,96 | 20,43 | 16,85 | 0,89 [-0,51, 2,23] (10) | -0,42 [-2,61, 1,62] (10) | -2,11 [-3,99, -0,29] (10) |
| normal | 19,12 | 15,25 | 18,73 | 22,77 | 20,60 | 19,85 | 0,72 [-1,39, 2,67] (10) | 1,12 [-0,41, 2,66] (10) | -2,92 [-4,85, -1,15] (10) |
| sequía | 21,46 | 16,15 | 20,64 | 25,34 | 20,99 | 21,79 | 0,33 [-1,82, 2,66] (10) | 1,15 [-0,09, 2,41] (10) | -3,55 [-5,65, -1,38] (10) |
| sequía dura | 19,49 | 13,89 | 18,59 | 22,86 | 19,24 | 18,34 | -1,15 [-3,38, 0,89] (10) | -0,25 [-1,18, 0,59] (10) | -4,53 [-6,47, -2,56] (10) |
| bestias que crían | 20,26 | 15,15 | 18,15 | 22,00 | 20,93 | 18,49 | -1,77 [-4,71, 1,24] (10) | 0,34 [-1,57, 2,14] (10) | -3,51 [-5,91, -1,24] (10) |
| **las cinco** | 19,26 | 14,86 | 18,68 | 22,39 | 20,43 | 19,06 | -0,20 [-1,23, 0,83] | 0,39 [-0,36, 1,10] | -3,33 [-4,27, -2,39] |

#### Viajes que salen con la ilusión mayor que cero (sabido), por criatura

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 14,86 | 12,93 | 16,44 | 14,47 | 13,93 | 15,62 | 0,76 [-0,69, 2,16] (10) | -0,81 [-2,86, 1,21] (10) | 1,15 [-0,42, 2,85] (10) |
| normal | 17,62 | 13,81 | 17,19 | 17,00 | 14,75 | 18,57 | 0,95 [-1,05, 2,88] (10) | 1,39 [-0,03, 2,83] (10) | 1,57 [-0,25, 3,27] (10) |
| sequía | 19,77 | 14,44 | 19,32 | 19,23 | 13,97 | 20,34 | 0,56 [-1,39, 2,76] (10) | 1,01 [-0,16, 2,21] (10) | 1,11 [-0,47, 2,65] (10) |
| sequía dura | 18,02 | 12,57 | 17,00 | 18,06 | 13,12 | 16,91 | -1,11 [-3,31, 0,99] (10) | -0,09 [-1,24, 0,97] (10) | -1,15 [-2,95, 0,64] (10) |
| bestias que crían | 18,05 | 11,99 | 16,10 | 15,35 | 12,15 | 15,75 | -2,30 [-4,96, 0,33] (10) | -0,35 [-2,02, 1,19] (10) | 0,40 [-1,79, 2,54] (10) |
| **las cinco** | 17,67 | 13,15 | 17,21 | 16,82 | 13,59 | 17,44 | -0,23 [-1,24, 0,76] | 0,23 [-0,51, 0,93] | 0,62 [-0,22, 1,46] |

#### Viajes que salen con la ilusión a cero (sabido), por criatura

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 1,10 | 0,94 | 0,84 | 4,49 | 6,50 | 1,23 | 0,12 [-0,20, 0,45] (10) | 0,39 [0,00, 0,74] (10) | -3,26 [-3,96, -2,60] (10) |
| normal | 1,50 | 1,44 | 1,54 | 5,78 | 5,85 | 1,27 | -0,23 [-0,54, 0,07] (10) | -0,26 [-0,65, 0,05] (10) | -4,50 [-5,22, -3,90] (10) |
| sequía | 1,69 | 1,71 | 1,31 | 6,11 | 7,01 | 1,45 | -0,24 [-0,65, 0,16] (10) | 0,14 [-0,14, 0,41] (10) | -4,66 [-5,81, -3,55] (10) |
| sequía dura | 1,46 | 1,31 | 1,59 | 4,80 | 6,11 | 1,43 | -0,04 [-0,36, 0,31] (10) | -0,16 [-0,59, 0,19] (10) | -3,38 [-3,92, -2,76] (10) |
| bestias que crían | 2,21 | 3,16 | 2,05 | 6,65 | 8,78 | 2,74 | 0,53 [-0,26, 1,35] (10) | 0,69 [0,26, 1,25] (10) | -3,91 [-4,64, -3,20] (10) |
| **las cinco** | 1,59 | 1,71 | 1,47 | 5,57 | 6,85 | 1,62 | 0,03 [-0,19, 0,26] | 0,16 [-0,04, 0,36] | -3,94 [-4,34, -3,57] |

#### Viajes que no ven ninguna casilla nueva, por criatura

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 2,02 | 1,60 | 1,84 | 4,14 | 5,92 | 1,86 | -0,16 [-0,76, 0,34] (10) | 0,03 [-0,62, 0,57] (10) | -2,27 [-3,20, -1,46] (10) |
| normal | 3,29 | 2,15 | 3,04 | 5,71 | 6,11 | 3,21 | -0,07 [-1,05, 1,01] (10) | 0,17 [-0,41, 0,68] (10) | -2,50 [-3,66, -1,26] (10) |
| sequía | 3,61 | 2,56 | 2,80 | 6,58 | 6,58 | 3,25 | -0,36 [-1,51, 0,88] (10) | 0,45 [-0,56, 1,44] (10) | -3,33 [-4,61, -1,98] (10) |
| sequía dura | 3,21 | 2,11 | 2,69 | 5,60 | 6,04 | 2,45 | -0,76 [-1,54, -0,12] (10) | -0,24 [-1,09, 0,56] (10) | -3,15 [-3,73, -2,60] (10) |
| bestias que crían | 4,36 | 3,83 | 3,40 | 6,50 | 8,01 | 3,75 | -0,61 [-2,04, 0,93] (10) | 0,35 [-0,65, 1,41] (10) | -2,75 [-3,58, -1,84] (10) |
| **las cinco** | 3,30 | 2,45 | 2,75 | 5,71 | 6,53 | 2,90 | -0,40 [-0,87, 0,10] | 0,15 [-0,22, 0,52] | -2,80 [-3,26, -2,35] |

#### Casillas nuevas por viaje (media por partida)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 46,8 | 45,6 | 46,9 | 41,4 | 35,1 | 45,9 | -0,9 [-3,4, 1,1] (10) | -1,0 [-3,6, 1,7] (10) | 4,5 [2,1, 7,3] (10) |
| normal | 43,8 | 42,5 | 43,4 | 38,2 | 34,3 | 43,4 | -0,4 [-3,1, 2,4] (10) | 0,0 [-1,8, 2,0] (10) | 5,2 [2,7, 7,6] (10) |
| sequía | 42,2 | 41,4 | 44,5 | 37,2 | 32,8 | 42,0 | -0,2 [-2,7, 2,2] (10) | -2,5 [-5,3, 0,4] (10) | 4,8 [1,6, 8,8] (10) |
| sequía dura | 44,0 | 40,7 | 44,5 | 38,5 | 33,3 | 45,3 | 1,4 [-1,0, 3,7] (10) | 0,8 [-1,1, 2,7] (10) | 6,8 [5,5, 8,2] (10) |
| bestias que crían | 41,0 | 35,8 | 41,2 | 35,2 | 29,1 | 40,3 | -0,7 [-5,7, 3,4] (10) | -1,0 [-4,4, 2,2] (10) | 5,0 [2,0, 8,2] (10) |
| **las cinco** | 43,6 | 41,2 | 44,1 | 38,1 | 32,9 | 43,4 | -0,2 [-1,6, 1,2] | -0,7 [-1,9, 0,5] | 5,3 [4,0, 6,6] |

#### Casillas nuevas vistas en total en viajes, por criatura

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 740,3 | 628,8 | 807,0 | 782,7 | 716,4 | 770,3 | 30,0 [-15,8, 75,4] (10) | -36,7 [-111,5, 47,3] (10) | -12,4 [-77,7, 64,9] (10) |
| normal | 832,5 | 645,3 | 807,5 | 865,8 | 699,7 | 852,2 | 19,7 [-46,0, 85,9] (10) | 44,7 [-19,6, 113,1] (10) | -13,6 [-72,7, 36,1] (10) |
| sequía | 902,6 | 666,6 | 915,2 | 937,4 | 681,9 | 911,5 | 8,8 [-47,5, 69,7] (10) | -3,8 [-33,1, 28,9] (10) | -25,9 [-104,5, 47,3] (10) |
| sequía dura | 849,3 | 565,4 | 822,2 | 875,8 | 635,1 | 827,5 | -21,8 [-91,7, 38,9] (10) | 5,3 [-42,2, 49,9] (10) | -48,4 [-115,6, 16,2] (10) |
| bestias que crían | 819,2 | 540,2 | 747,9 | 774,8 | 605,1 | 737,2 | -82,0 [-155,2, -6,3] (10) | -10,7 [-71,0, 46,5] (10) | -37,6 [-116,5, 47,6] (10) |
| **las cinco** | 828,8 | 609,3 | 820,0 | 847,3 | 667,6 | 819,7 | -9,1 [-39,6, 20,5] | -0,2 [-28,5, 27,2] | -27,6 [-59,4, 4,3] |

#### Primeras vistas de fruta por criatura, en viaje

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 3,45 | 2,64 | 3,75 | 3,52 | 3,30 | 3,90 | 0,45 [-0,60, 1,51] (10) | 0,15 [-0,84, 1,25] (10) | 0,38 [-0,17, 0,94] (10) |
| normal | 3,81 | 2,86 | 3,56 | 4,19 | 3,30 | 3,84 | 0,03 [-0,76, 0,79] (10) | 0,28 [-0,42, 0,97] (10) | -0,35 [-1,11, 0,42] (10) |
| sequía | 3,80 | 2,74 | 3,67 | 3,61 | 2,80 | 4,24 | 0,44 [-0,47, 1,25] (10) | 0,56 [-0,01, 1,15] (10) | 0,62 [-0,07, 1,29] (10) |
| sequía dura | 2,71 | 1,73 | 2,83 | 2,86 | 2,29 | 2,85 | 0,14 [-0,51, 0,76] (10) | 0,03 [-0,79, 0,75] (10) | -0,01 [-0,61, 0,61] (10) |
| bestias que crían | 3,11 | 2,25 | 3,20 | 3,76 | 2,25 | 3,16 | 0,05 [-0,29, 0,38] (10) | -0,04 [-0,36, 0,31] (10) | -0,60 [-1,26, 0,07] (10) |
| **las cinco** | 3,38 | 2,44 | 3,40 | 3,59 | 2,79 | 3,60 | 0,22 [-0,14, 0,57] | 0,20 [-0,13, 0,52] | 0,01 [-0,32, 0,33] |

#### Primeras vistas de fruta por criatura, fuera de viaje

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 12,40 | 9,46 | 12,38 | 12,30 | 10,69 | 12,24 | -0,16 [-1,43, 1,20] (10) | -0,14 [-1,41, 1,27] (10) | -0,06 [-1,27, 1,09] (10) |
| normal | 15,29 | 11,53 | 15,40 | 14,90 | 12,04 | 15,15 | -0,14 [-1,45, 1,01] (10) | -0,25 [-1,35, 0,99] (10) | 0,25 [-1,14, 1,40] (10) |
| sequía | 15,68 | 12,49 | 16,19 | 15,19 | 13,16 | 15,36 | -0,31 [-1,15, 0,34] (10) | -0,82 [-1,71, 0,11] (10) | 0,17 [-0,68, 1,09] (10) |
| sequía dura | 14,11 | 12,59 | 14,44 | 13,69 | 12,54 | 13,57 | -0,54 [-1,23, 0,23] (10) | -0,86 [-1,76, 0,01] (10) | -0,11 [-0,99, 0,72] (10) |
| bestias que crían | 16,54 | 14,49 | 17,38 | 16,96 | 14,80 | 17,31 | 0,78 [-0,11, 1,75] (10) | -0,06 [-0,61, 0,50] (10) | 0,35 [-0,38, 0,89] (10) |
| **las cinco** | 14,80 | 12,11 | 15,15 | 14,61 | 12,64 | 14,73 | -0,07 [-0,56, 0,40] | -0,43 [-0,89, 0,04] | 0,12 [-0,34, 0,56] |

#### Turnos hasta el siguiente viaje con la ilusión mayor que cero, tras un viaje vacío con racha 1-3 (mediana por partida)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 103,3 | 56,9 | 73,2 | 110,0 | 106,3 | 90,5 | -12,8 [-87,2, 60,5] (10) | 17,4 [-72,2, 108,2] (10) | -19,4 [-80,1, 26,9] (10) |
| normal | 141,3 | 64,8 | 98,0 | 148,5 | 120,6 | 66,3 | -75,0 [-131,0, -24,4] (10) | -31,6 [-70,2, -1,6] (10) | -82,2 [-157,4, -19,9] (10) |
| sequía | 110,3 | 99,1 | 55,4 | 119,1 | 152,2 | 87,2 | -23,1 [-98,3, 31,0] (10) | 31,9 [-10,5, 84,0] (10) | -31,9 [-127,8, 61,2] (10) |
| sequía dura | 80,0 | 102,4 | 49,4 | 43,1 | 71,5 | 47,5 | -32,5 [-72,8, -6,8] (10) | -1,9 [-25,4, 30,7] (10) | 4,3 [-12,8, 25,6] (10) |
| bestias que crían | 77,8 | 96,3 | 165,9 | 197,2 | 129,8 | 129,7 | 51,9 [-3,1, 110,2] (10) | -36,3 [-116,0, 34,7] (10) | -67,5 [-120,3, -12,1] (10) |
| **las cinco** | 102,6 | 83,9 | 88,3 | 123,6 | 116,1 | 84,2 | -18,3 [-48,0, 10,4] | -4,1 [-32,3, 23,8] | -39,3 [-69,9, -10,1] |

#### Turnos hasta el siguiente viaje con la ilusión mayor que cero, tras un viaje vacío con racha 4-5 (mediana por partida)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 62,2 | 236,4 | 148,6 | 393,4 | 306,1 | 179,7 | 117,5 [-31,1, 287,8] (10) | 31,1 [-155,6, 237,7] (10) | -213,8 [-663,0, 131,9] (10) |
| normal | 183,2 | 197,2 | 120,0 | 229,6 | 211,1 | 175,4 | -7,8 [-135,7, 112,2] (10) | 55,4 [-0,9, 122,5] (10) | -54,1 [-143,4, 38,6] (10) |
| sequía | 109,4 | 193,7 | 117,7 | 160,7 | 197,3 | 112,8 | 3,4 [-85,8, 89,6] (10) | -4,9 [-106,7, 94,0] (10) | -47,9 [-166,8, 65,0] (10) |
| sequía dura | 105,5 | 76,6 | 127,1 | 122,4 | 199,5 | 169,7 | 64,2 [-132,5, 281,2] (10) | 42,6 [-99,3, 221,8] (10) | 47,3 [-93,2, 217,2] (10) |
| bestias que crían | 135,4 | 74,2 | 382,9 | 342,6 | 207,8 | 240,6 | 105,2 [-64,7, 319,9] (10) | -142,2 [-587,3, 193,6] (10) | -102,0 [-375,4, 216,6] (10) |
| **las cinco** | 119,1 | 155,6 | 179,2 | 249,8 | 224,4 | 175,6 | 56,5 [-13,5, 130,8] | -3,6 [-109,4, 87,1] | -74,1 [-193,4, 32,0] |

#### Turnos hasta el siguiente viaje con la ilusión mayor que cero, tras un viaje vacío con racha 6+ (mediana por partida)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 848,4 | 488,8 | 475,8 | 1190,8 | 738,0 | 116,6 | -737,0 [-1727,6, -61,6] (7) | -359,2 [-944,1, 96,0] (9) | -1187,9 [-2748,3, -60,7] (9) |
| normal | 268,2 | 429,4 | 316,7 | 753,2 | 372,9 | 179,1 | -58,5 [-388,8, 184,5] (8) | -24,2 [-145,2, 92,1] (9) | -635,9 [-1515,2, 1,1] (9) |
| sequía | 143,6 | 1766,0 | 892,0 | 169,1 | 565,0 | 172,6 | 45,2 [-135,9, 282,1] (9) | -719,4 [-2219,4, 153,2] (10) | 3,5 [-136,4, 193,7] (10) |
| sequía dura | 39,3 | 592,5 | 220,7 | 253,2 | 275,6 | 157,2 | 129,8 [29,4, 263,3] (9) | -51,6 [-160,2, 65,4] (9) | -96,1 [-296,6, 79,5] (10) |
| bestias que crían | 240,2 | 1000,5 | 385,8 | 852,0 | 502,8 | 1324,1 | 1114,3 [-74,6, 2619,2] (8) | 1275,8 [75,4, 2720,1] (8) | 434,9 [-1057,8, 2055,0] (9) |
| **las cinco** | 295,7 | 835,5 | 464,4 | 643,7 | 490,9 | 380,3 | 118,6 [-220,6, 507,6] (41) | -20,0 [-485,6, 396,1] (45) | -285,7 [-743,5, 157,6] (47) |

#### Matorrales salvajes conocidos por criatura, día 10

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 1,36 | 0,96 | 1,27 | 1,49 | 1,26 | 1,35 | -0,01 [-0,42, 0,40] (10) | 0,07 [-0,25, 0,40] (10) | -0,14 [-0,49, 0,25] (10) |
| normal | 1,96 | 1,44 | 1,80 | 1,81 | 1,45 | 1,96 | 0,00 [-0,29, 0,28] (10) | 0,16 [-0,29, 0,57] (10) | 0,15 [-0,28, 0,59] (10) |
| sequía | 1,36 | 1,04 | 1,59 | 1,54 | 1,32 | 1,61 | 0,25 [0,00, 0,54] (10) | 0,03 [-0,28, 0,31] (10) | 0,07 [-0,32, 0,51] (10) |
| sequía dura | 2,61 | 1,66 | 2,45 | 2,55 | 1,43 | 2,74 | 0,13 [-0,27, 0,52] (10) | 0,29 [-0,11, 0,73] (10) | 0,19 [-0,16, 0,51] (10) |
| bestias que crían | 2,25 | 1,33 | 1,91 | 2,18 | 1,51 | 2,26 | 0,01 [-0,49, 0,52] (10) | 0,35 [-0,01, 0,71] (10) | 0,08 [-0,26, 0,39] (10) |
| **las cinco** | 1,91 | 1,29 | 1,80 | 1,91 | 1,40 | 1,99 | 0,08 [-0,09, 0,25] | 0,18 [0,01, 0,35] | 0,07 [-0,09, 0,25] |

#### Matorrales salvajes conocidos por criatura, día 40

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 2,43 | 1,61 | 2,54 | 2,64 | 1,88 | 2,52 | 0,09 [-0,29, 0,48] (10) | -0,01 [-0,59, 0,51] (10) | -0,11 [-0,59, 0,38] (10) |
| normal | 3,43 | 2,11 | 3,35 | 3,34 | 2,30 | 3,58 | 0,14 [-0,21, 0,45] (10) | 0,23 [-0,29, 0,78] (10) | 0,23 [-0,24, 0,65] (10) |
| sequía | 3,86 | 2,59 | 3,92 | 3,63 | 2,71 | 3,92 | 0,05 [-0,21, 0,32] (10) | -0,01 [-0,27, 0,25] (10) | 0,29 [0,00, 0,58] (10) |
| sequía dura | 4,02 | 3,34 | 3,96 | 4,04 | 3,23 | 3,91 | -0,11 [-0,54, 0,33] (10) | -0,04 [-0,47, 0,39] (10) | -0,13 [-0,60, 0,35] (10) |
| bestias que crían | 3,91 | 2,86 | 3,90 | 3,95 | 2,57 | 3,80 | -0,11 [-0,39, 0,23] (10) | -0,09 [-0,27, 0,09] (10) | -0,15 [-0,53, 0,22] (10) |
| **las cinco** | 3,53 | 2,50 | 3,53 | 3,52 | 2,54 | 3,55 | 0,01 [-0,15, 0,17] | 0,01 [-0,18, 0,20] | 0,03 [-0,17, 0,22] |

#### Parte del mapa vista, día 10

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,513 | 0,423 | 0,517 | 0,515 | 0,463 | 0,526 | 0,013 [-0,034, 0,055] (10) | 0,009 [-0,031, 0,057] (10) | 0,011 [-0,027, 0,053] (10) |
| normal | 0,597 | 0,475 | 0,579 | 0,604 | 0,531 | 0,593 | -0,003 [-0,032, 0,025] (10) | 0,014 [-0,021, 0,051] (10) | -0,011 [-0,039, 0,015] (10) |
| sequía | 0,543 | 0,449 | 0,559 | 0,555 | 0,489 | 0,541 | -0,002 [-0,029, 0,023] (10) | -0,018 [-0,055, 0,024] (10) | -0,014 [-0,059, 0,037] (10) |
| sequía dura | 0,686 | 0,535 | 0,688 | 0,710 | 0,539 | 0,722 | 0,037 [0,012, 0,063] (10) | 0,035 [-0,003, 0,072] (10) | 0,012 [-0,028, 0,048] (10) |
| bestias que crían | 0,651 | 0,526 | 0,639 | 0,652 | 0,526 | 0,637 | -0,013 [-0,048, 0,021] (10) | -0,002 [-0,039, 0,036] (10) | -0,015 [-0,059, 0,028] (10) |
| **las cinco** | 0,598 | 0,482 | 0,597 | 0,607 | 0,509 | 0,604 | 0,006 [-0,010, 0,021] | 0,007 [-0,011, 0,026] | -0,003 [-0,021, 0,015] |

#### Parte del mapa vista, día 40

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,695 | 0,566 | 0,715 | 0,693 | 0,630 | 0,704 | 0,009 [-0,031, 0,044] (10) | -0,010 [-0,071, 0,048] (10) | 0,012 [-0,025, 0,048] (10) |
| normal | 0,842 | 0,647 | 0,824 | 0,838 | 0,697 | 0,847 | 0,005 [-0,032, 0,038] (10) | 0,022 [-0,008, 0,059] (10) | 0,009 [-0,031, 0,046] (10) |
| sequía | 0,898 | 0,726 | 0,901 | 0,881 | 0,751 | 0,899 | 0,000 [-0,022, 0,024] (10) | -0,003 [-0,026, 0,022] (10) | 0,018 [-0,005, 0,040] (10) |
| sequía dura | 0,913 | 0,817 | 0,907 | 0,912 | 0,800 | 0,903 | -0,010 [-0,026, 0,004] (10) | -0,004 [-0,028, 0,023] (10) | -0,008 [-0,034, 0,015] (10) |
| bestias que crían | 0,896 | 0,733 | 0,893 | 0,900 | 0,758 | 0,897 | 0,001 [-0,020, 0,023] (10) | 0,004 [-0,009, 0,016] (10) | -0,004 [-0,020, 0,013] (10) |
| **las cinco** | 0,849 | 0,698 | 0,848 | 0,845 | 0,727 | 0,850 | 0,001 [-0,012, 0,013] | 0,002 [-0,014, 0,017] | 0,005 [-0,008, 0,018] |

#### Vivas al acabar (de 8)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 7,90 | 8,00 | 8,00 | 8,00 | 8,00 | 8,00 | 0,10 [0,00, 0,30] (10) | 0,00 [0,00, 0,00] (10) | 0,00 [0,00, 0,00] (10) |
| normal | 7,90 | 8,00 | 8,00 | 7,80 | 8,00 | 8,00 | 0,10 [0,00, 0,30] (10) | 0,00 [0,00, 0,00] (10) | 0,20 [0,00, 0,50] (10) |
| sequía | 7,80 | 7,80 | 7,80 | 7,80 | 7,80 | 7,80 | 0,00 [-0,30, 0,30] (10) | 0,00 [-0,30, 0,30] (10) | 0,00 [0,00, 0,00] (10) |
| sequía dura | 4,50 | 3,30 | 4,80 | 4,40 | 3,80 | 3,80 | -0,70 [-1,10, -0,20] (10) | -1,00 [-1,50, -0,40] (10) | -0,60 [-1,40, 0,40] (10) |
| bestias que crían | 6,40 | 6,20 | 6,60 | 6,70 | 6,60 | 7,10 | 0,70 [0,10, 1,30] (10) | 0,50 [-0,10, 1,00] (10) | 0,40 [-0,20, 1,00] (10) |
| **las cinco** | 6,90 | 6,66 | 7,04 | 6,94 | 6,84 | 6,94 | 0,04 [-0,18, 0,26] | -0,10 [-0,32, 0,12] | 0,00 [-0,24, 0,24] |

#### Felicidad de la aldea, como la mide el ocho (con la pieza)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,877 | 0,902 | 0,880 | 0,892 | 0,893 | 0,891 | 0,014 [0,000, 0,030] (10) | 0,011 [-0,016, 0,036] (10) | -0,001 [-0,019, 0,016] (10) |
| normal | 0,763 | 0,806 | 0,752 | 0,763 | 0,783 | 0,741 | -0,022 [-0,054, 0,012] (10) | -0,011 [-0,031, 0,011] (10) | -0,022 [-0,061, 0,014] (10) |
| sequía | 0,682 | 0,703 | 0,674 | 0,685 | 0,677 | 0,689 | 0,007 [-0,016, 0,032] (10) | 0,014 [-0,014, 0,044] (10) | 0,004 [-0,014, 0,020] (10) |
| sequía dura | 0,413 | 0,447 | 0,433 | 0,416 | 0,426 | 0,404 | -0,009 [-0,043, 0,026] (10) | -0,029 [-0,073, 0,017] (10) | -0,012 [-0,043, 0,017] (10) |
| bestias que crían | 0,506 | 0,483 | 0,511 | 0,518 | 0,506 | 0,506 | -0,000 [-0,053, 0,051] (10) | -0,005 [-0,049, 0,037] (10) | -0,012 [-0,046, 0,020] (10) |
| **las cinco** | 0,648 | 0,668 | 0,650 | 0,655 | 0,657 | 0,646 | -0,002 [-0,018, 0,013] | -0,004 [-0,020, 0,012] | -0,009 [-0,022, 0,004] |

#### Felicidad de la aldea sin las filas de la pieza

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,880 | 0,910 | 0,883 | 0,896 | 0,901 | 0,894 | 0,014 [0,000, 0,029] (10) | 0,011 [-0,016, 0,036] (10) | -0,001 [-0,020, 0,016] (10) |
| normal | 0,770 | 0,816 | 0,757 | 0,769 | 0,795 | 0,748 | -0,022 [-0,053, 0,013] (10) | -0,009 [-0,029, 0,013] (10) | -0,021 [-0,060, 0,016] (10) |
| sequía | 0,687 | 0,715 | 0,680 | 0,691 | 0,689 | 0,696 | 0,009 [-0,014, 0,034] (10) | 0,016 [-0,012, 0,046] (10) | 0,005 [-0,013, 0,021] (10) |
| sequía dura | 0,419 | 0,453 | 0,439 | 0,424 | 0,435 | 0,411 | -0,008 [-0,042, 0,027] (10) | -0,028 [-0,071, 0,018] (10) | -0,013 [-0,044, 0,016] (10) |
| bestias que crían | 0,513 | 0,492 | 0,517 | 0,524 | 0,516 | 0,512 | -0,000 [-0,052, 0,050] (10) | -0,004 [-0,048, 0,038] (10) | -0,012 [-0,046, 0,021] (10) |
| **las cinco** | 0,654 | 0,677 | 0,655 | 0,661 | 0,667 | 0,652 | -0,001 [-0,017, 0,014] | -0,003 [-0,019, 0,013] | -0,008 [-0,022, 0,004] |

#### Balance de cuerpo, con la pieza

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,566 | 0,622 | 0,570 | 0,578 | 0,600 | 0,577 | 0,012 [-0,001, 0,023] (10) | 0,007 [-0,021, 0,034] (10) | -0,000 [-0,019, 0,016] (10) |
| normal | 0,478 | 0,566 | 0,471 | 0,479 | 0,544 | 0,463 | -0,015 [-0,045, 0,017] (10) | -0,008 [-0,028, 0,014] (10) | -0,016 [-0,051, 0,019] (10) |
| sequía | 0,410 | 0,479 | 0,411 | 0,412 | 0,451 | 0,425 | 0,015 [-0,017, 0,047] (10) | 0,014 [-0,007, 0,034] (10) | 0,013 [-0,006, 0,029] (10) |
| sequía dura | -0,133 | -0,119 | -0,056 | -0,113 | -0,072 | -0,112 | 0,021 [-0,039, 0,091] (10) | -0,056 [-0,147, 0,037] (10) | 0,001 [-0,068, 0,075] (10) |
| bestias que crían | 0,135 | 0,140 | 0,159 | 0,166 | 0,162 | 0,177 | 0,042 [-0,009, 0,095] (10) | 0,018 [-0,040, 0,065] (10) | 0,011 [-0,048, 0,079] (10) |
| **las cinco** | 0,291 | 0,338 | 0,311 | 0,304 | 0,337 | 0,306 | 0,015 [-0,004, 0,035] | -0,005 [-0,029, 0,018] | 0,002 [-0,019, 0,023] |

#### Balance de recursos, con la pieza

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 1,048 | 1,000 | 1,035 | 1,032 | 1,018 | 1,035 | -0,013 [-0,057, 0,034] (10) | -0,000 [-0,051, 0,046] (10) | 0,003 [-0,042, 0,041] (10) |
| normal | 0,754 | 0,699 | 0,776 | 0,787 | 0,624 | 0,741 | -0,013 [-0,054, 0,029] (10) | -0,035 [-0,060, -0,008] (10) | -0,047 [-0,077, -0,014] (10) |
| sequía | 0,625 | 0,520 | 0,597 | 0,605 | 0,479 | 0,629 | 0,004 [-0,057, 0,060] (10) | 0,031 [-0,015, 0,075] (10) | 0,024 [-0,004, 0,055] (10) |
| sequía dura | 0,115 | 0,149 | 0,195 | 0,153 | 0,080 | 0,152 | 0,037 [-0,017, 0,101] (10) | -0,043 [-0,121, 0,032] (10) | -0,001 [-0,073, 0,074] (10) |
| bestias que crían | 0,325 | 0,161 | 0,339 | 0,370 | 0,197 | 0,318 | -0,007 [-0,114, 0,101] (10) | -0,021 [-0,100, 0,053] (10) | -0,052 [-0,132, 0,024] (10) |
| **las cinco** | 0,573 | 0,506 | 0,588 | 0,590 | 0,479 | 0,575 | 0,001 [-0,029, 0,032] | -0,014 [-0,042, 0,013] | -0,015 [-0,041, 0,011] |

#### Balance de vínculo, con la pieza

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,460 | 0,698 | 0,474 | 0,476 | 0,688 | 0,475 | 0,015 [-0,001, 0,039] (10) | 0,001 [-0,021, 0,021] (10) | -0,001 [-0,019, 0,016] (10) |
| normal | 0,372 | 0,635 | 0,370 | 0,377 | 0,613 | 0,352 | -0,020 [-0,050, 0,014] (10) | -0,018 [-0,035, -0,002] (10) | -0,025 [-0,062, 0,007] (10) |
| sequía | 0,325 | 0,568 | 0,324 | 0,323 | 0,546 | 0,335 | 0,010 [-0,022, 0,039] (10) | 0,010 [-0,011, 0,032] (10) | 0,012 [-0,009, 0,033] (10) |
| sequía dura | -0,023 | 0,121 | 0,006 | -0,037 | 0,180 | -0,022 | 0,002 [-0,065, 0,065] (10) | -0,028 [-0,090, 0,037] (10) | 0,015 [-0,059, 0,092] (10) |
| bestias que crían | 0,208 | 0,401 | 0,231 | 0,210 | 0,424 | 0,240 | 0,032 [0,006, 0,054] (10) | 0,009 [-0,029, 0,043] (10) | 0,031 [-0,008, 0,071] (10) |
| **las cinco** | 0,268 | 0,485 | 0,281 | 0,270 | 0,490 | 0,276 | 0,008 [-0,011, 0,025] | -0,005 [-0,022, 0,012] | 0,006 [-0,014, 0,027] |

#### Balance de recursos, sin las filas de la pieza

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 1,072 | 1,028 | 1,057 | 1,055 | 1,043 | 1,059 | -0,013 [-0,056, 0,033] (10) | 0,002 [-0,049, 0,048] (10) | 0,003 [-0,042, 0,043] (10) |
| normal | 0,773 | 0,723 | 0,794 | 0,806 | 0,647 | 0,760 | -0,013 [-0,054, 0,030] (10) | -0,033 [-0,059, -0,007] (10) | -0,045 [-0,077, -0,011] (10) |
| sequía | 0,643 | 0,545 | 0,613 | 0,623 | 0,501 | 0,647 | 0,004 [-0,056, 0,061] (10) | 0,034 [-0,012, 0,078] (10) | 0,024 [-0,005, 0,056] (10) |
| sequía dura | 0,130 | 0,169 | 0,207 | 0,169 | 0,100 | 0,168 | 0,039 [-0,017, 0,103] (10) | -0,039 [-0,117, 0,035] (10) | -0,001 [-0,073, 0,075] (10) |
| bestias que crían | 0,340 | 0,180 | 0,352 | 0,384 | 0,215 | 0,333 | -0,007 [-0,115, 0,101] (10) | -0,019 [-0,099, 0,055] (10) | -0,051 [-0,133, 0,025] (10) |
| **las cinco** | 0,591 | 0,529 | 0,605 | 0,607 | 0,501 | 0,593 | 0,002 [-0,028, 0,032] | -0,011 [-0,039, 0,016] | -0,014 [-0,040, 0,012] |

#### Daño en la zona salvaje (vida, por partida)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 90,4 | 51,9 | 66,5 | 69,5 | 61,5 | 89,8 | -0,6 [-39,6, 37,9] (10) | 23,3 [-6,5, 55,8] (10) | 20,3 [-13,5, 57,8] (10) |
| normal | 144,9 | 113,9 | 148,8 | 126,0 | 81,0 | 132,8 | -12,1 [-62,0, 38,5] (10) | -16,0 [-68,4, 39,0] (10) | 6,9 [-60,7, 68,7] (10) |
| sequía | 217,2 | 116,1 | 267,8 | 207,1 | 112,3 | 170,0 | -47,3 [-101,4, 0,5] (10) | -97,8 [-151,7, -47,3] (10) | -37,1 [-93,3, 11,7] (10) |
| sequía dura | 212,2 | 144,1 | 221,5 | 233,0 | 141,2 | 196,1 | -16,1 [-87,2, 68,4] (10) | -25,4 [-118,7, 64,9] (10) | -36,9 [-156,7, 95,6] (10) |
| bestias que crían | 299,0 | 145,2 | 277,1 | 273,8 | 150,0 | 209,3 | -89,6 [-148,8, -31,7] (10) | -67,7 [-131,0, -1,3] (10) | -64,5 [-145,8, 17,5] (10) |
| **las cinco** | 192,8 | 114,2 | 196,3 | 181,9 | 109,2 | 159,6 | -33,1 [-60,2, -5,7] | -36,7 [-67,4, -6,8] | -22,3 [-57,7, 14,8] |

#### Llamadas (por partida)

| mundo | B | D | H1 | H2 | K | H3 | H3 − B | H3 − H1 | H3 − H2 |
|---|---|---|---|---|---|---|---|---|---|
| abundancia | 10819,2 | 6369,5 | 10203,6 | 9576,8 | 7292,3 | 9519,1 | -1300,1 [-2672,6, -132,6] (10) | -684,5 [-3055,3, 1770,8] (10) | -57,7 [-1863,2, 1848,3] (10) |
| normal | 13452,8 | 7532,1 | 14844,6 | 13990,8 | 8222,4 | 13397,2 | -55,6 [-2227,6, 2096,3] (10) | -1447,4 [-4026,0, 887,0] (10) | -593,6 [-2731,9, 1474,2] (10) |
| sequía | 14947,0 | 10511,0 | 14690,1 | 14759,8 | 11001,0 | 15982,0 | 1035,0 [-110,0, 2020,5] (10) | 1291,9 [-1243,9, 3784,2] (10) | 1222,2 [-547,6, 3281,8] (10) |
| sequía dura | 11987,2 | 9797,8 | 14396,1 | 13265,7 | 10233,3 | 14437,4 | 2450,2 [-1528,5, 7468,7] (10) | 41,3 [-3142,9, 2912,9] (10) | 1171,7 [-3584,3, 6276,4] (10) |
| bestias que crían | 17036,5 | 13003,3 | 19843,7 | 18759,8 | 12851,6 | 19459,4 | 2422,9 [-2003,3, 7249,1] (10) | -384,3 [-3135,0, 3001,0] (10) | 699,6 [-2731,3, 4343,8] (10) |
| **las cinco** | 13648,5 | 9442,7 | 14795,6 | 14070,6 | 9920,1 | 14559,0 | 910,5 [-487,8, 2479,1] | -236,6 [-1493,9, 1019,9] | 488,4 [-874,8, 1899,9] |

#### Muertes por la bestia y su distancia a casa en pasos (todas las partidas)

| criatura | muertes | a casa en pasos: media · mediana | a más de 10 pasos |
|---|---|---|---|
| B | 18 | 18,4 · 18 | 14 |
| D | 14 | 11,4 · 10 | 6 |
| H1 | 16 | 18,7 · 13 | 10 |
| H2 | 15 | 18,0 · 21 | 10 |
| K | 11 | 8,9 · 9 | 4 |
| H3 | 12 | 18,5 · 19 | 9 |
