# Curiosidad · prompt C17 · los límites, con las 800 partidas selladas

*28 de noviembre de 2026. Es del nueve.*
- *Solo cuentas sobre las 800 partidas del C16: no se ha jugado ni rejugado nada.*
- *No se ha tocado nada congelado ni el fichero sellado.*
- **Todo lo que hay aquí es observación, no apuesta.**

**Antes de empezar:**
- No había ningún proceso en marcha.
- Calculé hora y media en total; la pasada por las 800 partidas tardó 6 minutos.

**Lo nuevo:**
- `cuentas_C17.py`;
- `salida/cuentas_C17.md`, con las tablas, que van enteras al final;
- `salida/cuentas_C17.json`.

## Lo que sale, punto por punto

### 1. Quién sale a mirar

Es la que sale menos la media de las demás vivas y despiertas de su aldea, en el turno en que decide. Va por partida, con el intervalo del ocho.

- **Los balances son con las filas de la pieza.** El registro del C16 solo guarda sin ellas por día, no por turno.
- **La felicidad sin la pieza** es la de ese turno (0 o 1), del registro.

**En B (31 158 salidas):**
- **Está más lejos de casa:** +1,7 casillas en línea recta y +2,4 en pasos. En la zona salvaje, +2,7 y +4,2.
- **Está más cansada** (+1,4) **y tiene menos hambre** (−2,3).
- **La hermana está a la misma distancia** (−0,07 [−0,15, +0,01]).
- **Tiene la vida casi igual** (+0,2).
- **El balance de recursos, con la pieza, es más bajo** (−0,15). El de cuerpo y el de vínculo, casi igual.
- **La felicidad sin la pieza es más baja** (−0,07). Casi toda la diferencia es de las salidas a la zona salvaje (−0,16) y de los días 11 a 40 (−0,13). En el bosque es −0,01.
- **En valor absoluto,** la que sale está feliz en el 65 % de las salidas: el 77 % al bosque y el 48 % a la zona salvaje.
- **Por encima de la mediana de su aldea** está solo en el 6,8 %.

**En D (23 936 salidas):** también está más lejos de casa (+1,5) y tiene menos hambre (−2,2). Pero lleva algo más de comida (+0,19), tiene el balance de recursos algo más alto (+0,05) y la felicidad, igual (+0,01).

### 2. Cómo mueren

**La tabla por causa y mundo** está abajo. En los cinco mundos, A 203, B 207, C 268 y D 261.
- **La mayor parte es de hambre**, en la sequía dura.
- **La bestia** pesa sobre todo en las bestias que crían: A 41, B 27, C 44, D 36.

**En el mundo normal, A y C no pierden a ninguna.**
- **B pierde 5, las 5 por la bestia.** Cuatro son de noche, fuera de casa esa noche, y a 13-22 pasos de casa. La otra es de tarde, el día 3, en la zona salvaje, a 36 pasos, con la vida en 20.
- **D pierde 5:** 4 por la bestia y 1 de hambre. Esa una muere en su casa, con el hambre a 100.
- **La tabla una por una** está abajo, con si fue a mirar ese día o el anterior y su hambre y su vida 200 turnos antes.

### 3. La medicina

- **Se puede seguir.** Las primeras vistas se sacan del registro siguiendo cada medicina: desde que aparece (evento `aparece`) hasta que la cogen o la dejan. Coincide con los registros de objetos de cada 4 turnos en el 98,7 % de ellos: 3 157 780 de 3 200 000.
- **Por criatura, B ve, coge y usa más que A:**
  - ve 4,23 frente a 2,41;
  - coge 1,32 frente a 0,73;
  - usa 0,55 frente a 0,31.
- **La vida con que la usa:** de media 72 en B y 68 en A.
- **De dónde la conoce B:** de las 1 715 que coge, solo 6 las vio por primera vez dentro de un viaje de mirar; 1 709 fuera.
- **Herida (vida < 70) y sabiendo dónde hay una medicina:**
  - B, en 1 035 episodios, coge una en 52 (5,0 %);
  - A, en 780, coge una en 45 (5,8 %).

### 4. El árbol de fruta dulce (las 200 partidas de cada una)

| | A | B |
|---|---|---|
| criaturas que lo ven | 106 | 186 |
| de ellas, cogen fruta | 83 | 150 |
| fruta cogida | 483 | 981 |
| fruta dulce que sale de su bolsa estando en su casa | 152 | 307 |
| fruta dulce dada | 8 | 18 |
| lo ven por primera vez dentro de un viaje | 3 | 45 |
| … fuera de viaje | 103 | 141 |
| primer día (mediana) | 17 | 17 |

- **De los 20 400 frutos que pone el árbol** en las 200 partidas de cada una, se pierden sin coger 19 917 en A y 19 418 en B: el 98 y el 95 %.
- **En D dan mucho más:** 260 frutas dulces.

### 5. Hasta dónde llega (B)

- **Un viaje dura** una mediana de 6 turnos (percentil 90, 14; máximo, 61).
- **Lo más lejos de casa que llega en un viaje:**
  - en línea recta, una mediana de 13 (percentil 90, 21; máximo, 26);
  - en pasos, 21 (33; 53).
- **El día 40, la aldea de B deja sin ver 41 casillas de 2 304** (A, 175). Casi todas son de la zona salvaje (40) y están en las esquinas (36).
- **Entre todas, la aldea de B ve:**
  - el día 10, el 92,5 % del mapa, frente al 60,9 % de cada una de media;
  - el día 40, el 98,2 %, frente al 85,1 %.
  - En A: 77,1 % frente a 47,7 %, y 92,4 % frente a 73,7 %.

### 6. Lo que sabe y no usa

- **B deja pudrir en la mata algo menos que A,** en los cinco mundos:
  - en los matorrales salvajes, −7,8 por partida [−9,4, −6,3];
  - en los del bosque, −6,9 [−9,9, −3,9].
- **En B, de la fruta que se pudre en los matorrales salvajes,** el 79,8 % estaba en un matorral que alguna criatura viva de la aldea había visto: 24 155 de 30 264.
  - Contada matorral a matorral salen 30 264; el libro del mundo dice 30 156.
  - Va del 72,5 % de la abundancia al 84,0 % de la sequía dura.

### 7. «Sorteadas» en el C16 y el 3,6 % del C6: son dos definiciones distintas

- **En el C6** (`lanza_C6b.py:40-44`, contado en `empates_C6b_C8.py`), «a suertes» es:
  - una decisión en que, después de las reglas de seguir con lo de antes y de quedarse, la ganadora empata exactamente con alguna otra de todas las opciones, y no es quedarse;
  - se cuenta aunque la regla de seguir ya hubiera dejado una sola entre las de la misma acción, que es un caso en que la criatura de verdad no sortea;
  - son decisiones a la sombra: la pieza valorada sobre lo que vivió A en las partidas selladas.
- **En el C16** (`cuentas_C16.py:67-71`, de `dec_C16`), «sorteada» es:
  - una decisión de día en que el propio contador de la criatura sube (`cuerpo_valle.py:2992-2999`), es decir, cuando de verdad elige al azar;
  - eso solo pasa si, después de que la regla de seguir reduzca el empate, quedan dos o más;
  - son decisiones de partidas jugadas.
- **Así que la del C6 cuenta más casos por definición,** y además de otras decisiones.
- **Pasa lo mismo con «empate exacto»:** en el C6 es en la ganadora final, y en el C16, en la que elige `select_tiebreak`, antes de las reglas.

## Lo que he tenido que decidir yo

1. **El estado al decidir** es el registro del mundo del turno anterior. Lo que ve sale de la regla del C14.
2. **«Por encima de la mediana de su aldea»:** la felicidad de ese turno vale 0 o 1, así que la que sale está por encima solo si está feliz y la mediana de las demás es 0 (o 0,5).
3. **La distancia a casa** va de las dos maneras. A la hermana, en línea recta, como en el C8.
4. **La medicina:**
   - si en una casilla hay varias y se coge una, se quita la más vieja;
   - una medicina dejada en el suelo cuenta como nueva;
   - «va a por ella» es cogerla en la racha herida, o en el turno siguiente.
5. **«Lleva a casa»** es fruta dulce que sale de su bolsa (comida, dejada o dada) estando dentro de su casa.
6. **Las esquinas** son las casillas a 12 o menos de dos bordes. «Sin ver por ninguna» incluye lo visto por las que ya habían muerto.
7. **La fruta podrida matorral a matorral:** lo que baja en cada matorral sin que nadie lo coja de un matorral pegado. Si una criatura está pegada a dos, se apunta al primero.

## Lo que no se ha podido calcular

- **Los tres balances sin las filas de la pieza, turno a turno, en el punto 1.** El registro del C16 los guarda solo por día. Doy los de con la pieza.
- **Si de verdad «va a por» una medicina** (que su destino sea esa medicina): el registro no guarda el destino. Doy si la coge.
- **La medicina seguida** no coincide del todo con los registros de objetos: en el 1,3 % de ellos no cuadra, y no he buscado por qué.

## Cierre

- **Gasto:** 0 créditos de la plataforma y 0 dólares de la consola de Anthropic.
- **Procesos:** al acabar, ninguno vivo.
- **Commit:** local, sin push.

---

# Las tablas (salida/cuentas_C17.md)

**Todo esto es observación, no apuesta.** Solo cuentas sobre las partidas ya jugadas.

Comprobación de la medicina seguida: 3157780 de 3200000 registros de objetos (cada 4 turnos) con las mismas medicinas en las mismas casillas.

## 1. Quién sale a mirar

La que sale menos la media de las demás vivas y despiertas de su aldea, en el turno en que decide. Por partida, la media de las diferencias; intervalo del ocho sobre las partidas. Los balances son CON las filas de la pieza (el registro no guarda los de sin ella turno a turno). «Feliz» es la felicidad sin la pieza de ese turno (0 o 1).


### B

| | todas | bosque | salvaje | días 1-10 | días 11-40 | abundancia | normal | sequía | sequía dura | bestias que crían |
|---|---|---|---|---|---|---|---|---|---|---|
| hambre | -2,29 [-2,51, -2,06] (200) | -2,08 [-2,32, -1,85] (200) | -2,62 [-3,02, -2,24] (200) | -1,55 [-1,74, -1,35] (200) | -3,96 [-4,63, -3,33] (200) | -1,40 [-1,69, -1,11] (40) | -1,96 [-2,33, -1,61] (40) | -2,43 [-2,83, -2,01] (40) | -3,57 [-4,16, -2,97] (40) | -2,08 [-2,63, -1,50] (40) |
| comida en la bolsa | -0,16 [-0,20, -0,13] (200) | +0,11 [+0,08, +0,15] (200) | -0,56 [-0,62, -0,50] (200) | -0,02 [-0,06, +0,03] (200) | -0,37 [-0,44, -0,31] (200) | -0,02 [-0,10, +0,05] (40) | -0,23 [-0,30, -0,14] (40) | -0,22 [-0,29, -0,14] (40) | -0,13 [-0,21, -0,06] (40) | -0,22 [-0,30, -0,15] (40) |
| vida | +0,22 [+0,13, +0,32] (200) | +0,22 [+0,14, +0,30] (200) | +0,22 [+0,09, +0,37] (200) | +0,09 [-0,00, +0,19] (200) | +0,62 [+0,38, +0,87] (200) | +0,02 [-0,05, +0,12] (40) | -0,06 [-0,11, +0,00] (40) | +0,15 [-0,03, +0,31] (40) | +0,47 [+0,29, +0,67] (40) | +0,54 [+0,19, +0,90] (40) |
| cansancio | +1,37 [+1,12, +1,63] (200) | +0,03 [-0,24, +0,31] (200) | +3,31 [+2,93, +3,68] (200) | +0,37 [+0,08, +0,65] (200) | +3,05 [+2,53, +3,59] (200) | +1,22 [+0,72, +1,71] (40) | +1,90 [+1,39, +2,40] (40) | +1,60 [+1,11, +2,09] (40) | +0,95 [+0,30, +1,61] (40) | +1,20 [+0,59, +1,89] (40) |
| distancia a casa (recta) | +1,71 [+1,61, +1,82] (200) | +1,07 [+0,97, +1,18] (200) | +2,72 [+2,56, +2,89] (200) | +1,42 [+1,32, +1,52] (200) | +2,18 [+1,98, +2,38] (200) | +1,85 [+1,62, +2,06] (40) | +1,93 [+1,70, +2,15] (40) | +1,94 [+1,74, +2,15] (40) | +1,18 [+0,98, +1,36] (40) | +1,67 [+1,47, +1,89] (40) |
| distancia a casa (pasos) | +2,41 [+2,27, +2,56] (200) | +1,30 [+1,15, +1,45] (200) | +4,15 [+3,92, +4,38] (200) | +2,04 [+1,89, +2,20] (200) | +2,98 [+2,69, +3,28] (200) | +2,52 [+2,17, +2,85] (40) | +2,59 [+2,25, +2,92] (40) | +2,71 [+2,44, +2,99] (40) | +1,75 [+1,51, +1,99] (40) | +2,49 [+2,18, +2,82] (40) |
| distancia a la hermana (recta) | -0,07 [-0,15, +0,01] (200) | -0,21 [-0,30, -0,13] (200) | +0,15 [+0,03, +0,27] (200) | -0,17 [-0,25, -0,09] (200) | +0,06 [-0,11, +0,22] (200) | +0,17 [+0,05, +0,29] (40) | +0,12 [-0,05, +0,28] (40) | -0,06 [-0,25, +0,13] (40) | -0,49 [-0,67, -0,32] (40) | -0,07 [-0,25, +0,12] (40) |
| balance de cuerpo (con) | +0,01 [-0,00, +0,01] (200) | +0,02 [+0,02, +0,03] (200) | -0,02 [-0,03, -0,01] (200) | +0,01 [+0,00, +0,01] (200) | +0,01 [-0,01, +0,03] (200) | -0,00 [-0,01, +0,00] (40) | -0,01 [-0,02, -0,01] (40) | +0,01 [-0,00, +0,02] (40) | +0,04 [+0,02, +0,05] (40) | +0,00 [-0,01, +0,02] (40) |
| balance de recursos (con) | -0,15 [-0,16, -0,13] (200) | -0,06 [-0,07, -0,04] (200) | -0,27 [-0,30, -0,25] (200) | -0,11 [-0,13, -0,10] (200) | -0,18 [-0,21, -0,15] (200) | -0,08 [-0,10, -0,05] (40) | -0,17 [-0,20, -0,14] (40) | -0,16 [-0,19, -0,13] (40) | -0,14 [-0,17, -0,11] (40) | -0,19 [-0,22, -0,16] (40) |
| balance de vínculo (con) | -0,01 [-0,02, -0,00] (200) | +0,01 [+0,01, +0,02] (200) | -0,04 [-0,05, -0,03] (200) | +0,01 [+0,00, +0,01] (200) | -0,04 [-0,05, -0,02] (200) | -0,01 [-0,02, -0,00] (40) | -0,02 [-0,03, -0,00] (40) | -0,02 [-0,03, -0,00] (40) | +0,01 [-0,01, +0,02] (40) | -0,02 [-0,03, -0,00] (40) |
| felicidad sin la pieza (0/1) | -0,07 [-0,08, -0,06] (200) | -0,01 [-0,01, +0,00] (200) | -0,16 [-0,17, -0,15] (200) | -0,03 [-0,04, -0,02] (200) | -0,13 [-0,15, -0,12] (200) | -0,04 [-0,05, -0,03] (40) | -0,08 [-0,10, -0,06] (40) | -0,08 [-0,10, -0,06] (40) | -0,06 [-0,08, -0,05] (40) | -0,09 [-0,11, -0,07] (40) |

- todas: salidas 31158; la que sale está feliz (sin la pieza) en el 65,3 %; por encima de la mediana de su aldea en el 6,8 %; su hambre media 0,6, su vida media 99,3, a 8,0 de casa en línea recta.

- bosque: salidas 18328; la que sale está feliz (sin la pieza) en el 77,3 %; por encima de la mediana de su aldea en el 5,9 %; su hambre media -0,3, su vida media 99,6, a 6,7 de casa en línea recta.

- salvaje: salidas 12830; la que sale está feliz (sin la pieza) en el 48,1 %; por encima de la mediana de su aldea en el 8,0 %; su hambre media 1,8, su vida media 98,9, a 9,9 de casa en línea recta.

- días 1-10: salidas 19962; la que sale está feliz (sin la pieza) en el 77,0 %; por encima de la mediana de su aldea en el 4,6 %; su hambre media -0,7, su vida media 99,6, a 7,5 de casa en línea recta.

- días 11-40: salidas 11196; la que sale está feliz (sin la pieza) en el 44,4 %; por encima de la mediana de su aldea en el 10,7 %; su hambre media 2,8, su vida media 98,8, a 9,1 de casa en línea recta.

### D

| | todas | bosque | salvaje | días 1-10 | días 11-40 | abundancia | normal | sequía | sequía dura | bestias que crían |
|---|---|---|---|---|---|---|---|---|---|---|
| hambre | -2,17 [-2,40, -1,94] (200) | -2,14 [-2,38, -1,91] (200) | -2,21 [-2,69, -1,74] (200) | -1,60 [-1,79, -1,41] (200) | -3,52 [-4,24, -2,78] (200) | -1,69 [-1,94, -1,45] (40) | -1,57 [-1,98, -1,17] (40) | -2,04 [-2,54, -1,54] (40) | -3,09 [-3,78, -2,40] (40) | -2,45 [-2,94, -2,00] (40) |
| comida en la bolsa | +0,19 [+0,16, +0,22] (200) | +0,23 [+0,19, +0,27] (200) | +0,09 [+0,04, +0,15] (200) | +0,25 [+0,21, +0,30] (200) | +0,03 [-0,02, +0,09] (200) | +0,17 [+0,10, +0,24] (40) | +0,20 [+0,14, +0,27] (40) | +0,15 [+0,08, +0,21] (40) | +0,11 [+0,02, +0,20] (40) | +0,31 [+0,25, +0,36] (40) |
| vida | +0,30 [+0,17, +0,43] (200) | +0,30 [+0,18, +0,42] (200) | +0,26 [-0,00, +0,52] (200) | +0,19 [+0,09, +0,30] (200) | +0,75 [+0,26, +1,33] (200) | +0,03 [-0,04, +0,09] (40) | +0,01 [-0,08, +0,09] (40) | +0,16 [+0,02, +0,30] (40) | +0,81 [+0,45, +1,18] (40) | +0,50 [+0,04, +0,93] (40) |
| cansancio | +1,23 [+1,00, +1,48] (200) | +0,53 [+0,29, +0,77] (200) | +3,21 [+2,73, +3,69] (200) | +1,07 [+0,81, +1,35] (200) | +1,39 [+0,79, +1,97] (200) | +1,63 [+1,09, +2,24] (40) | +1,26 [+0,80, +1,72] (40) | +1,34 [+0,72, +1,96] (40) | +0,79 [+0,30, +1,33] (40) | +1,15 [+0,67, +1,64] (40) |
| distancia a casa (recta) | +1,46 [+1,37, +1,55] (200) | +1,07 [+0,98, +1,16] (200) | +2,53 [+2,35, +2,70] (200) | +1,31 [+1,21, +1,42] (200) | +1,69 [+1,46, +1,90] (200) | +1,67 [+1,47, +1,87] (40) | +1,61 [+1,41, +1,82] (40) | +1,57 [+1,41, +1,75] (40) | +1,24 [+1,02, +1,47] (40) | +1,21 [+1,07, +1,36] (40) |
| distancia a casa (pasos) | +2,05 [+1,92, +2,19] (200) | +1,37 [+1,25, +1,50] (200) | +3,91 [+3,65, +4,18] (200) | +2,00 [+1,84, +2,16] (200) | +2,02 [+1,68, +2,33] (200) | +2,35 [+2,02, +2,70] (40) | +2,20 [+1,89, +2,50] (40) | +2,19 [+1,94, +2,46] (40) | +1,74 [+1,44, +2,05] (40) | +1,78 [+1,54, +2,01] (40) |
| distancia a la hermana (recta) | +0,20 [+0,15, +0,24] (200) | +0,09 [+0,04, +0,14] (200) | +0,48 [+0,40, +0,56] (200) | +0,20 [+0,15, +0,25] (200) | +0,19 [+0,08, +0,30] (200) | +0,29 [+0,21, +0,38] (40) | +0,39 [+0,31, +0,47] (40) | +0,17 [+0,06, +0,28] (40) | +0,11 [+0,01, +0,20] (40) | +0,04 [-0,06, +0,14] (40) |
| balance de cuerpo (con) | +0,02 [+0,01, +0,02] (200) | +0,03 [+0,02, +0,03] (200) | -0,00 [-0,01, +0,01] (200) | +0,02 [+0,01, +0,02] (200) | +0,03 [+0,01, +0,06] (200) | +0,00 [-0,00, +0,01] (40) | +0,01 [-0,00, +0,02] (40) | +0,02 [+0,01, +0,03] (40) | +0,05 [+0,03, +0,07] (40) | +0,02 [+0,01, +0,03] (40) |
| balance de recursos (con) | +0,05 [+0,04, +0,06] (200) | +0,06 [+0,05, +0,08] (200) | +0,03 [+0,00, +0,05] (200) | +0,06 [+0,05, +0,07] (200) | +0,04 [+0,01, +0,06] (200) | +0,05 [+0,03, +0,07] (40) | +0,05 [+0,03, +0,08] (40) | +0,04 [+0,02, +0,06] (40) | +0,03 [-0,00, +0,06] (40) | +0,09 [+0,07, +0,12] (40) |
| balance de vínculo (con) | +0,01 [+0,00, +0,01] (200) | +0,02 [+0,01, +0,02] (200) | -0,02 [-0,03, -0,01] (200) | +0,02 [+0,01, +0,02] (200) | -0,02 [-0,03, +0,00] (200) | +0,01 [+0,00, +0,02] (40) | +0,00 [-0,01, +0,02] (40) | +0,01 [+0,00, +0,02] (40) | -0,01 [-0,02, +0,01] (40) | +0,01 [+0,00, +0,03] (40) |
| felicidad sin la pieza (0/1) | +0,01 [+0,00, +0,01] (200) | +0,02 [+0,02, +0,03] (200) | -0,03 [-0,04, -0,02] (200) | +0,02 [+0,01, +0,02] (200) | -0,02 [-0,03, -0,00] (200) | +0,00 [-0,00, +0,01] (40) | +0,01 [+0,00, +0,02] (40) | +0,01 [-0,00, +0,02] (40) | -0,00 [-0,01, +0,01] (40) | +0,02 [+0,01, +0,04] (40) |

- todas: salidas 23936; la que sale está feliz (sin la pieza) en el 79,6 %; por encima de la mediana de su aldea en el 6,1 %; su hambre media 0,8, su vida media 99,0, a 6,7 de casa en línea recta.

- bosque: salidas 17363; la que sale está feliz (sin la pieza) en el 85,3 %; por encima de la mediana de su aldea en el 5,2 %; su hambre media -0,0, su vida media 99,4, a 5,7 de casa en línea recta.

- salvaje: salidas 6573; la que sale está feliz (sin la pieza) en el 64,6 %; por encima de la mediana de su aldea en el 8,6 %; su hambre media 3,1, su vida media 98,2, a 9,1 de casa en línea recta.

- días 1-10: salidas 16837; la que sale está feliz (sin la pieza) en el 90,5 %; por encima de la mediana de su aldea en el 3,5 %; su hambre media -0,9, su vida media 99,6, a 6,3 de casa en línea recta.

- días 11-40: salidas 7099; la que sale está feliz (sin la pieza) en el 53,7 %; por encima de la mediana de su aldea en el 12,4 %; su hambre media 5,0, su vida media 97,7, a 7,4 de casa en línea recta.

## 2. Cómo mueren

| mundo | criatura | hambre | bestia | terreno (heridas) | total |
|---|---|---|---|---|---|
| abundancia | A | 0 | 1 | 0 | 1 |
| abundancia | B | 0 | 0 | 0 | 0 |
| abundancia | C | 0 | 0 | 0 | 0 |
| abundancia | D | 0 | 0 | 0 | 0 |
| normal | A | 0 | 0 | 0 | 0 |
| normal | B | 0 | 5 | 0 | 5 |
| normal | C | 0 | 0 | 0 | 0 |
| normal | D | 1 | 4 | 0 | 5 |
| sequía | A | 2 | 3 | 0 | 5 |
| sequía | B | 9 | 3 | 0 | 12 |
| sequía | C | 14 | 2 | 0 | 16 |
| sequía | D | 6 | 2 | 0 | 8 |
| sequía dura | A | 144 | 4 | 1 | 149 |
| sequía dura | B | 134 | 15 | 1 | 150 |
| sequía dura | C | 174 | 11 | 2 | 187 |
| sequía dura | D | 172 | 10 | 0 | 182 |
| bestias que crían | A | 7 | 41 | 0 | 48 |
| bestias que crían | B | 11 | 27 | 2 | 40 |
| bestias que crían | C | 18 | 44 | 3 | 65 |
| bestias que crían | D | 30 | 36 | 0 | 66 |
| **los cinco** | A | 153 | 49 | 1 | 203 |
| **los cinco** | B | 154 | 50 | 3 | 207 |
| **los cinco** | C | 206 | 57 | 5 | 268 |
| **los cinco** | D | 209 | 52 | 0 | 261 |

### Las muertes de B en el mundo normal (5)

| semilla | criatura | día | turno del día (fase) | causa | dónde (zona) | a casa: recta · pasos | fuera esa noche · la anterior | fue a mirar ese día · el anterior | hambre (200 antes → al final) | vida (200 antes → al final; la menor) |
|---|---|---|---|---|---|---|---|---|---|---|
| 30217 | C2 | 35 | 313 (noche) | bestia | [19, 14] (bosque) | 13 · 22 | sí · no | sí · no | 9,9 → -3,8 | 100,0 → 100,0; 95,0 |
| 30218 | C2 | 20 | 309 (noche) | bestia | [26, 10] (bosque) | 17 · 19 | sí · sí | no · no | -0,4 → 18,3 | 100,0 → 100,0; 100,0 |
| 30228 | A1 | 3 | 140 (tarde) | bestia | [2, 7] (salvaje) | 18 · 36 | — · no | sí · sí | 25,7 → 1,3 | 100,0 → 20,0; 20,0 |
| 30231 | D1 | 12 | 318 (noche) | bestia | [25, 19] (otra) | 8 · 12 | sí · sí | no · sí | 27,6 → 14,9 | 100,0 → 100,0; 100,0 |
| 30239 | C2 | 23 | 307 (noche) | bestia | [25, 40] (otra) | 11 · 18 | sí · no | no · sí | -1,5 → 18,7 | 100,0 → 100,0; 90,0 |

### Las muertes de D en el mundo normal (5)

| semilla | criatura | día | turno del día (fase) | causa | dónde (zona) | a casa: recta · pasos | fuera esa noche · la anterior | fue a mirar ese día · el anterior | hambre (200 antes → al final) | vida (200 antes → al final; la menor) |
|---|---|---|---|---|---|---|---|---|---|---|
| 30220 | A1 | 28 | 203 (tarde) | bestia | [5, 35] (salvaje) | 15 · 29 | — · no | sí · no | -2,3 → -16,3 | 100,0 → 95,0; 95,0 |
| 30221 | A1 | 22 | 392 (noche) | hambre | [22, 22] (otra) | 0 · 0 | no · no | no · no | 100,0 → 100,0 | 100,0 → 10,0; 10,0 |
| 30232 | A2 | 4 | 283 (noche) | bestia | [4, 23] (salvaje) | 16 · 18 | sí · no | sí · no | -5,0 → 14,9 | 100,0 → 96,0; 90,0 |
| 30237 | A1 | 33 | 25 (mañana) | bestia | [3, 23] (salvaje) | 17 · 19 | — · no | no · no | 75,3 → 79,0 | 20,0 → 20,5; 20,0 |
| 30248 | C2 | 1 | 311 (noche) | bestia | [19, 32] (bosque) | 8 · 16 | sí · — | sí · no | -5,8 → 14,9 | 100,0 → 100,0; 100,0 |

## 3. La medicina

| | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| medicinas distintas que ve, por criatura | 2,41 | 4,23 | 1,39 | 2,04 | +1,81 [+1,56, +2,06] (200) | +0,64 [+0,51, +0,78] (200) |
| que coge, por criatura | 0,73 | 1,32 | 0,28 | 0,46 | +0,59 [+0,50, +0,69] (200) | +0,17 [+0,12, +0,23] (200) |
| que usa, por criatura | 0,31 | 0,55 | 0,15 | 0,27 | +0,24 [+0,19, +0,29] (200) | +0,12 [+0,08, +0,16] (200) |
| vida al usarla (media · mediana) | 67,9 · 65,0 | 72,1 · 77,2 | 68,7 · 67,2 | 73,0 · 78,0 | | |

- A: de las medicinas que coge, vistas por primera vez dentro de un viaje de ir_frontera: 1; fuera: 1024; sin haberla visto antes de cogerla (la ve y la coge el mismo turno, o no se pudo seguir): 0.
- A: episodios herida (vida < 70) sabiendo dónde hay una medicina: 780; en 45 (5,8 %) coge una medicina en la racha o el turno siguiente.

- B: de las medicinas que coge, vistas por primera vez dentro de un viaje de mirar: 6; fuera: 1709; sin haberla visto antes de cogerla (la ve y la coge el mismo turno, o no se pudo seguir): 0.
- B: episodios herida (vida < 70) sabiendo dónde hay una medicina: 1035; en 52 (5,0 %) coge una medicina en la racha o el turno siguiente.

## 4. El árbol de fruta dulce

| | A | B | C | D |
|---|---|---|---|---|
| criaturas que lo ven | 106 | 186 | 44 | 77 |
| de ellas, cogen fruta | 83 | 150 | 31 | 57 |
| fruta cogida | 483 | 981 | 162 | 348 |
| fruta dulce que sale de su bolsa en su casa | 152 | 307 | 105 | 202 |
| fruta dulce dada | 8 | 18 | 66 | 260 |
| lo ven por primera vez dentro de un viaje | 3 | 45 | 1 | 5 |
| … fuera de viaje | 103 | 141 | 43 | 72 |
| día en que lo ven por primera vez (mediana) | 17,0 | 17,0 | 18,5 | 17 |
| frutos que pone el árbol (todas las partidas) | 20400 | 20400 | 20400 | 20400 |
| frutos que se pierden sin coger | 19917 | 19418 | 20238 | 20052 |

## 5. Hasta dónde llega (B)

- turnos que dura un viaje: mediana 6,0, percentil 90 14, máximo 61 (31158 viajes).
- distancia máxima a casa en el viaje, en línea recta: mediana 13,0, percentil 90 21, máximo 26 (31158 viajes).
- … en pasos: mediana 21,0, percentil 90 33, máximo 53 (31158 viajes).

| | A | B | C | D |
|---|---|---|---|---|
| casillas sin ver por ninguna el día 40, total (media por partida, de 2 304) | 174,5 | 40,9 | 319,0 | 146,4 |
| casillas sin ver por ninguna el día 40, bosque (media por partida, de 2 304) | 5,9 | 1,0 | 13,5 | 2,7 |
| casillas sin ver por ninguna el día 40, salvaje (media por partida, de 2 304) | 164,0 | 39,6 | 296,7 | 141,2 |
| casillas sin ver por ninguna el día 40, otra (media por partida, de 2 304) | 4,5 | 0,3 | 8,9 | 2,5 |
| casillas sin ver por ninguna el día 40, esquinas (media por partida, de 2 304) | 110,1 | 36,0 | 192,7 | 110,1 |
| mapa visto por la aldea entre todas, día 10 | 0,771 | 0,925 | 0,685 | 0,820 |
| … por cada una de media, día 10 | 0,477 | 0,609 | 0,430 | 0,478 |
| mapa visto por la aldea entre todas, día 40 | 0,924 | 0,982 | 0,862 | 0,936 |
| … por cada una de media, día 40 | 0,737 | 0,851 | 0,643 | 0,712 |

## 6. La fruta que se pudre en la mata

| mundo | sitio | A | B | B − A |
|---|---|---|---|---|
| abundancia | matorral salvaje | 224,5 | 219,8 | -4,7 [-8,0, -1,4] (40) |
| abundancia | matorral bosque | 319,3 | 309,5 | -9,8 [-16,6, -2,9] (40) |
| normal | matorral salvaje | 160,6 | 150,8 | -9,8 [-13,7, -6,2] (40) |
| normal | matorral bosque | 162,2 | 158,2 | -4,0 [-8,9, +1,0] (40) |
| sequía | matorral salvaje | 154,5 | 147,1 | -7,5 [-10,4, -4,3] (40) |
| sequía | matorral bosque | 169,7 | 164,7 | -5,0 [-10,9, +1,1] (40) |
| sequía dura | matorral salvaje | 106,7 | 100,9 | -5,8 [-8,9, -2,7] (40) |
| sequía dura | matorral bosque | 125,9 | 116,5 | -9,4 [-19,1, +0,2] (40) |
| bestias que crían | matorral salvaje | 146,8 | 135,3 | -11,5 [-15,5, -7,7] (40) |
| bestias que crían | matorral bosque | 121,4 | 115,1 | -6,3 [-11,9, -0,9] (40) |
| **los cinco** | matorral salvaje | 158,6 | 150,8 | -7,8 [-9,4, -6,3] (200) |
| **los cinco** | matorral bosque | 179,7 | 172,8 | -6,9 [-9,9, -3,9] (200) |

En B, de la fruta podrida en los matorrales salvajes (30264 contada matorral a matorral; el libro dice 30156), estaba en un matorral que alguna criatura viva de la aldea había visto: 24155 (79,8 %).
- abundancia: 6385 de 8805.
- normal: 5029 de 6053.
- sequía: 4738 de 5891.
- sequía dura: 3412 de 4060.
- bestias que crían: 4591 de 5455.
