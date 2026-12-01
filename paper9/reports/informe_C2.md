# Curiosidad · prompt C2 · diez partidas selladas rejugadas con registro completo

*21-nov-2026. Del chat de la curiosidad, no del ocho.*

**Antes de empezar.** No había nada del ocho en marcha: ningún proceso de Python. No se ha editado ningún fichero existente ni nada de `cantera/paper8`, salvo las dos líneas permitidas en `STATUS.md` (una para el C1 y otra para este C2). No se ha tocado ninguna clase de criatura ni el mundo. No se ha usado la clave.

**Cuánto tarda.**
- **Lo que calculé antes de jugar:** unos 30 minutos para las diez. Las partidas selladas de RG69r+voz tardaron entre 13 y 20 minutos cada una, jugando diez a la vez (`fin.json` → segundos: de 781 a 1.202), y el Mac tiene 10 núcleos. Muy por debajo de tres horas, así que jugué.
- **Lo que tardaron:** las diez, a la vez, en 20 minutos: de 831 a 1.209 s cada una.

**Qué se jugó.** La protagonista RG69r+voz, en los cinco mundos, semillas 30161 y 30162: diez partidas.
- Son partidas ya selladas, rejugadas solo para escribir más registro.
- No cuentan como partidas nuevas, y de ellas no se saca ninguna cifra de vidas.

**Ficheros nuevos** (todo en `cantera/paper9/`):
- `lanza_C2.py`: el lanzador. Hereda el del v6 sin tocarlo.
- `cuentas_C2.py`: las cuentas.
- `salida/cuentas_C2.md`: las tablas.
- `salida/identidad_C2.json` y `salida/juega_C2.log`: la comprobación.
- Este informe.

**Fuera del commit:** las partidas rejugadas (`partidas_C2/`, 218 MB) y `salida/cuentas_C2.json` (los datos partida a partida).

**Órdenes sueltas, declaradas:**
- una partida de prueba de 2 días (`lanza_C2.py prueba`), para ver que los registros se escribían; luego borré su carpeta;
- dos miradas a los ficheros: qué cambiaba en esa prueba frente a la sellada, y qué fila tenían a 0 los turnos de B1 del apartado C;
- meter las tablas en este informe y añadir las dos líneas de `STATUS.md`.

## El lanzador: qué escribe de más

`lanza_C2.py` usa `lanza_experimento_v6.una` tal cual. Solo envuelve en memoria tres funciones, para **leer** más cosas, como ya hacía `lanza_experimento_v5.py:33-58` con `Valle.step`:

1. **Las decisiones.** Envuelve `lanza_medida_v3.pregunta`, la que ya apunta cada decisión de la protagonista. Después de llamarla, y con lo mismo que ella ve (las opciones, sus fotos, sus filas y su valor), apunta en `decisiones_C2.jsonl.gz`:
   - la opción elegida (la misma que casa la medida) y lo que le da el valorador («d»);
   - la segunda mejor y su «d»;
   - cuántas opciones había;
   - **todas las filas de la opción elegida**.
2. **Cada turno, al acabar el paso** (envuelve `Valle.step`):
   - **todas las filas de la foto de ahora** de cada criatura (`c._filas_v4`; el v5 escribía cinco) → `filas_ahora_C2.jsonl.gz`;
   - los frutos nuevos de cada matorral del bosque y salvaje, y las bayas sueltas nuevas (los objetos con un id nuevo en ese paso).
3. **Al acabar cada día**, de cada criatura viva → `dia_C2.jsonl.gz`:
   - el volcado del cuaderno (`cuaderno_P7.volcado`: objetos, creencias, pesos, ignorancia);
   - `self.mat`, `self.frec` y cuántas casillas ha visto;
   - y del mundo, lo podrido por sitio hasta ese día.
4. **Al acabar la partida** → `libro_C2.json`:
   - el libro diario del mundo (`Valle.cuadre` y `Valle.stats`);
   - de cada fila vista, su reparto (cuerpo · recursos · vínculo) y si es de ganancia (`cuerpo_valle.REPARTO` y `APETITIVAS`).

Con eso cada fila guardada lleva su dominio y su signo.

## Comprobación primera: las diez son idénticas a las selladas

Cada partida se comparó con la sellada en estos puntos:
- con `lanza_experimento_v5.iguales`: muertes, criaturas al acabar, y `mundo.jsonl.gz` y `criaturas.jsonl.gz` línea a línea;
- además, `decisiones.jsonl.gz`, `balance.jsonl.gz` y `filas.jsonl.gz`, también línea a línea.

**Las diez salen idénticas, turno a turno** (`salida/identidad_C2.json`; el registro, en `salida/juega_C2.log`):

| partida | idéntica | segundos |
|---|---|---|
| abundancia 30161 | sí | 1.209 |
| abundancia 30162 | sí | 1.194 |
| normal 30161 | sí | 1.185 |
| normal 30162 | sí | 1.194 |
| sequía 30161 | sí | 1.202 |
| sequía 30162 | sí | 1.183 |
| sequía dura 30161 | sí | 831 |
| sequía dura 30162 | sí | 837 |
| bestias que crían 30161 | sí | 1.036 |
| bestias que crían 30162 | sí | 1.127 |

*Un aviso sobre la prueba de 2 días.* Esa prueba no salía igual que la sellada desde el turno 0. En ella cambian el orden de turno y el árbol. El mundo sortea los días del árbol según el largo de la partida (MU:393), así que una partida de 2 días sortea distinto que una de 40. Por eso la comprobación de verdad es la de las diez de 40 días.

## Las cuentas

**Cómo leer las tablas.**
- **A, la calma.** Una decisión es la misma que en el C1: una pareja turno-criatura de `decisiones.jsonl.gz`. Ahora se miran todas las filas de pérdida de la foto de ahora, como en la definición del C1, no solo las cinco que estaban guardadas. Pérdida es lo que no está en APETITIVAS.
- **B, el hambre alta.** «Hambre alta» es la columna de `decisiones.jsonl.gz`: hambre por encima del umbral de flaca de la configuración (`lanza_medida_v3.py:90`). Es la opción más simple, porque ese umbral ya existía.
- **B, la curiosidad.** «Viva» es R-CURIOSIDAD-FRONTERA > 0 en la foto de ahora. «Ya apagada» es después del último turno en que esa criatura la tuvo > 0.
- **D, la vecina.** Es la de la casa siguiente con el mismo número: A1→B1, B1→C1, C1→D1, D1→A1, y lo mismo con las 2.
- **D, la ignorancia.** La del cuaderno es por cosa, todas sus situaciones juntas (CU:95-97). Para matorral|bosque, bestia|noche y dormir|fuera se da también por situación: 1 / (1 + la suma de los pesos de esa situación), con el peso del propio cuaderno (`Cuaderno.peso`, con `heredado_sin_olvido` como en la criatura).
- Las medias de A, B, C y D son de las diez partidas; las de E, de las dos de cada mundo.

### A. La calma con la definición del C1 (todas las filas de pérdida de la foto de ahora y la bestia)

#### Umbral 0,05

| mundo | parte del día | decisiones (2 partidas) | en calma | cota del C1 (mismas partidas) | diferencia (puntos) | ratos | dura de media | mediana | el más largo | quedarse | andar | trabajar | dormir | lo demás |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | mañana | 61918 | 0,0 % | 98,0 % | -98,0 | 0 | — | — | — | — | — | — | — | — |
| abundancia | tarde | 60814 | 0,0 % | 98,1 % | -98,1 | 0 | — | — | — | — | — | — | — | — |
| abundancia | anochecer | 23684 | 0,0 % | 99,3 % | -99,3 | 0 | — | — | — | — | — | — | — | — |
| abundancia | noche | 70602 | 0,0 % | 99,4 % | -99,4 | 0 | — | — | — | — | — | — | — | — |
| normal | mañana | 53015 | 0,0 % | 94,2 % | -94,2 | 0 | — | — | — | — | — | — | — | — |
| normal | tarde | 55286 | 0,0 % | 95,9 % | -95,9 | 0 | — | — | — | — | — | — | — | — |
| normal | anochecer | 22104 | 0,0 % | 97,7 % | -97,7 | 0 | — | — | — | — | — | — | — | — |
| normal | noche | 68993 | 0,0 % | 97,3 % | -97,3 | 0 | — | — | — | — | — | — | — | — |
| sequía | mañana | 51792 | 0,0 % | 94,3 % | -94,3 | 0 | — | — | — | — | — | — | — | — |
| sequía | tarde | 49879 | 0,0 % | 93,3 % | -93,3 | 0 | — | — | — | — | — | — | — | — |
| sequía | anochecer | 20632 | 0,0 % | 97,4 % | -97,4 | 0 | — | — | — | — | — | — | — | — |
| sequía | noche | 67299 | 0,0 % | 96,7 % | -96,7 | 0 | — | — | — | — | — | — | — | — |
| sequía dura | mañana | 35269 | 0,0 % | 45,4 % | -45,4 | 0 | — | — | — | — | — | — | — | — |
| sequía dura | tarde | 36823 | 0,0 % | 40,9 % | -40,9 | 0 | — | — | — | — | — | — | — | — |
| sequía dura | anochecer | 13028 | 0,0 % | 45,7 % | -45,7 | 0 | — | — | — | — | — | — | — | — |
| sequía dura | noche | 44184 | 0,0 % | 45,0 % | -45,0 | 0 | — | — | — | — | — | — | — | — |
| bestias que crían | mañana | 45199 | 0,0 % | 52,2 % | -52,2 | 0 | — | — | — | — | — | — | — | — |
| bestias que crían | tarde | 49343 | 0,0 % | 52,0 % | -52,0 | 0 | — | — | — | — | — | — | — | — |
| bestias que crían | anochecer | 18346 | 0,0 % | 54,1 % | -54,1 | 0 | — | — | — | — | — | — | — | — |
| bestias que crían | noche | 60064 | 0,0 % | 52,5 % | -52,5 | 0 | — | — | — | — | — | — | — | — |

#### Umbral 0,1

| mundo | parte del día | decisiones (2 partidas) | en calma | cota del C1 (mismas partidas) | diferencia (puntos) | ratos | dura de media | mediana | el más largo | quedarse | andar | trabajar | dormir | lo demás |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | mañana | 61918 | 0,0 % | 99,2 % | -99,2 | 1 | 5,0 | 5 | 5 | 100,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| abundancia | tarde | 60814 | 0,0 % | 99,2 % | -99,2 | 0 | — | — | — | — | — | — | — | — |
| abundancia | anochecer | 23684 | 0,0 % | 99,8 % | -99,8 | 0 | — | — | — | — | — | — | — | — |
| abundancia | noche | 70602 | 0,0 % | 99,5 % | -99,5 | 0 | — | — | — | — | — | — | — | — |
| normal | mañana | 53015 | 0,0 % | 96,7 % | -96,7 | 0 | — | — | — | — | — | — | — | — |
| normal | tarde | 55286 | 0,0 % | 97,3 % | -97,3 | 0 | — | — | — | — | — | — | — | — |
| normal | anochecer | 22104 | 0,0 % | 98,4 % | -98,4 | 0 | — | — | — | — | — | — | — | — |
| normal | noche | 68993 | 0,0 % | 97,4 % | -97,4 | 0 | — | — | — | — | — | — | — | — |
| sequía | mañana | 51792 | 0,0 % | 97,0 % | -97,0 | 1 | 5,0 | 5 | 5 | 100,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| sequía | tarde | 49879 | 0,0 % | 96,0 % | -96,0 | 0 | — | — | — | — | — | — | — | — |
| sequía | anochecer | 20632 | 0,0 % | 98,3 % | -98,3 | 0 | — | — | — | — | — | — | — | — |
| sequía | noche | 67299 | 0,0 % | 97,2 % | -97,2 | 0 | — | — | — | — | — | — | — | — |
| sequía dura | mañana | 35269 | 0,0 % | 51,0 % | -51,0 | 0 | — | — | — | — | — | — | — | — |
| sequía dura | tarde | 36823 | 0,0 % | 46,8 % | -46,8 | 0 | — | — | — | — | — | — | — | — |
| sequía dura | anochecer | 13028 | 0,0 % | 53,4 % | -53,4 | 0 | — | — | — | — | — | — | — | — |
| sequía dura | noche | 44184 | 0,0 % | 50,4 % | -50,4 | 0 | — | — | — | — | — | — | — | — |
| bestias que crían | mañana | 45199 | 0,0 % | 72,8 % | -72,8 | 0 | — | — | — | — | — | — | — | — |
| bestias que crían | tarde | 49343 | 0,0 % | 76,2 % | -76,2 | 0 | — | — | — | — | — | — | — | — |
| bestias que crían | anochecer | 18346 | 0,0 % | 75,1 % | -75,1 | 0 | — | — | — | — | — | — | — | — |
| bestias que crían | noche | 60064 | 0,0 % | 70,7 % | -70,7 | 0 | — | — | — | — | — | — | — | — |

#### Umbral 0,2

| mundo | parte del día | decisiones (2 partidas) | en calma | cota del C1 (mismas partidas) | diferencia (puntos) | ratos | dura de media | mediana | el más largo | quedarse | andar | trabajar | dormir | lo demás |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | mañana | 61918 | 29,9 % | 99,7 % | -69,8 | 630 | 31,2 | 14 | 171 | 90,6 % | 3,2 % | 2,6 % | 0,0 % | 3,6 % |
| abundancia | tarde | 60814 | 10,7 % | 99,8 % | -89,1 | 308 | 22,5 | 7 | 314 | 85,0 % | 5,5 % | 2,7 % | 0,0 % | 6,8 % |
| abundancia | anochecer | 23684 | 12,4 % | 99,9 % | -87,5 | 81 | 55,8 | 44 | 276 | 14,1 % | 0,5 % | 0,0 % | 85,0 % | 0,4 % |
| abundancia | noche | 70602 | 6,5 % | 99,7 % | -93,2 | 25 | 56,9 | 33 | 233 | 0,0 % | 0,0 % | 0,0 % | 100,0 % | 0,0 % |
| normal | mañana | 53015 | 14,6 % | 98,3 % | -83,7 | 362 | 22,8 | 9 | 147 | 90,6 % | 3,7 % | 3,5 % | 0,0 % | 2,1 % |
| normal | tarde | 55286 | 2,3 % | 98,8 % | -96,6 | 72 | 14,3 | 4 | 163 | 85,6 % | 3,9 % | 6,8 % | 0,0 % | 3,6 % |
| normal | anochecer | 22104 | 1,0 % | 99,1 % | -98,1 | 6 | 62,0 | 46 | 160 | 0,0 % | 0,9 % | 0,0 % | 99,1 % | 0,0 % |
| normal | noche | 68993 | 0,8 % | 98,0 % | -97,1 | 2 | 89,5 | 90 | 94 | 0,0 % | 0,0 % | 0,0 % | 100,0 % | 0,0 % |
| sequía | mañana | 51792 | 16,5 % | 98,4 % | -81,9 | 343 | 26,7 | 10 | 172 | 89,1 % | 3,7 % | 4,2 % | 0,0 % | 3,0 % |
| sequía | tarde | 49879 | 5,2 % | 97,7 % | -92,5 | 215 | 12,2 | 3 | 230 | 69,6 % | 7,2 % | 4,3 % | 0,0 % | 18,9 % |
| sequía | anochecer | 20632 | 4,1 % | 99,2 % | -95,1 | 31 | 53,6 | 38 | 174 | 4,1 % | 0,8 % | 0,0 % | 94,8 % | 0,2 % |
| sequía | noche | 67299 | 6,0 % | 98,4 % | -92,4 | 49 | 52,1 | 41 | 120 | 0,0 % | 0,0 % | 0,0 % | 99,9 % | 0,1 % |
| sequía dura | mañana | 35269 | 7,1 % | 69,0 % | -61,9 | 148 | 18,1 | 7 | 144 | 85,7 % | 4,7 % | 7,5 % | 0,0 % | 2,1 % |
| sequía dura | tarde | 36823 | 1,4 % | 66,0 % | -64,7 | 35 | 9,9 | 6 | 77 | 60,0 % | 16,8 % | 8,5 % | 0,0 % | 14,7 % |
| sequía dura | anochecer | 13028 | 0,3 % | 77,3 % | -77,0 | 2 | 12,0 | 12 | 20 | 0,0 % | 2,9 % | 0,0 % | 97,1 % | 0,0 % |
| sequía dura | noche | 44184 | 0,5 % | 70,7 % | -70,2 | 26 | 8,0 | 1 | 59 | 0,5 % | 0,0 % | 0,0 % | 99,0 % | 0,5 % |
| bestias que crían | mañana | 45199 | 11,7 % | 86,5 % | -74,8 | 360 | 15,3 | 4 | 157 | 86,9 % | 5,8 % | 2,9 % | 0,0 % | 4,4 % |
| bestias que crían | tarde | 49343 | 2,9 % | 87,4 % | -84,5 | 82 | 12,3 | 3 | 75 | 81,9 % | 3,9 % | 2,3 % | 0,0 % | 11,9 % |
| bestias que crían | anochecer | 18346 | 1,7 % | 88,0 % | -86,3 | 18 | 28,7 | 15 | 90 | 0,0 % | 0,6 % | 0,0 % | 99,4 % | 0,0 % |
| bestias que crían | noche | 60064 | 1,4 % | 84,1 % | -82,6 | 8 | 111,0 | 74 | 254 | 0,0 % | 0,0 % | 0,0 % | 100,0 % | 0,0 % |

#### Qué fila es la más alta cuando no hay calma (umbral 0,1, sin la bestia a la vista), las diez partidas

| parte del día | decisiones sin calma | fila más alta (las cinco más frecuentes, con su parte) |
|---|---|---|
| mañana | 246039 | R-CARENCIA 67,6 %; S-DANO-PAREJA 10,3 %; R-ACOPIO 9,5 %; F-CANSANCIO 8,8 %; S-DUELO-CUERPO 2,4 % |
| tarde | 251816 | R-CARENCIA 75,2 %; F-CANSANCIO 15,5 %; R-ACOPIO 4,4 %; S-DANO-PAREJA 2,0 %; S-DUELO-CUERPO 1,9 % |
| anochecer | 97766 | R-CARENCIA 76,4 %; F-CANSANCIO 15,4 %; R-ACOPIO 3,8 %; S-DANO-PAREJA 1,9 %; S-DUELO-CUERPO 1,2 % |
| noche | 311088 | R-CARENCIA 85,9 %; F-HAMBRE 5,3 %; S-DUELO-CUERPO 2,0 %; R-ACOPIO 2,0 %; F-CANSANCIO 1,8 % |

#### Cada fila de pérdida: en qué parte de las decisiones pasa del umbral (las diez partidas, todas las partes del día)

| fila | > 0,05 | > 0,1 | > 0,2 |
|---|---|---|---|
| S-DANO-PAREJA | 97,2 % | 96,2 % | 3,3 % |
| R-CARENCIA | 92,4 % | 90,2 % | 85,1 % |
| R-ACOPIO | 73,4 % | 32,6 % | 18,0 % |
| F-CANSANCIO | 57,4 % | 47,3 % | 27,9 % |
| F-HAMBRE | 52,6 % | 39,2 % | 18,1 % |
| S-DUELO-CUERPO | 16,0 % | 11,5 % | 6,4 % |
| S-DUELO-VINCULO | 7,6 % | 5,4 % | 4,9 % |
| S-SOLEDAD | 7,6 % | 6,7 % | 5,2 % |
| R-HERMANO-FALTA | 3,2 % | 2,9 % | 1,9 % |
| P-RADAR-CUERPO | 2,3 % | 2,3 % | 2,3 % |
| R-CURIOSIDAD-FRONTERA | 2,2 % | 0,1 % | 0,0 % |
| F-FRIO | 2,0 % | 2,0 % | 1,5 % |
| S-COMPANIA | 1,9 % | 1,1 % | 0,4 % |
| F-DANO | 1,9 % | 1,7 % | 1,4 % |
| S-DUELO-RECURSOS | 1,2 % | 0,1 % | 0,0 % |
| F-4-ALCANCE | 0,9 % | 0,7 % | 0,4 % |
| P-RADAR-RECURSOS | 0,5 % | 0,2 % | 0,0 % |
| S-PROVISION | 0,0 % | 0,0 % | 0,0 % |
| F-REENCUENTRO | 0,0 % | 0,0 % | 0,0 % |
| F-HERMANO-AMENAZA | 0,0 % | 0,0 % | 0,0 % |
| S-7-AGRESOR | 0,0 % | 0,0 % | 0,0 % |

La bestia a la vista: 0,2 % de las decisiones. Decisiones: 908274.

### B. De día: la curiosidad de la frontera, el hambre y la comida que le falta (foto de ahora)

| mundo | decisiones de día | curiosidad viva | hambre alta | viva con hambre alta | hambre alta con la curiosidad ya apagada | viva sin hambre alta | frontera media (viva) | F-HAMBRE media (viva) | R-CARENCIA media (viva) | F-HAMBRE media (hambre alta, apagada) | R-CARENCIA media (hambre alta, apagada) | elegidas con frontera en su foto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 122732 | 15,6 % | 0,0 % | 0 (0,0 %) | 25 (0,0 %) | 19148 | 0,0282 | 0,039 | 0,315 | 0,691 | 0,806 | 15,6 % |
| normal | 108301 | 11,1 % | 0,1 % | 0 (0,0 %) | 99 (0,1 %) | 12054 | 0,0309 | 0,039 | 0,343 | 0,790 | 0,912 | 11,1 % |
| sequía | 101671 | 12,1 % | 0,4 % | 7 (0,0 %) | 431 (0,4 %) | 12265 | 0,0289 | 0,042 | 0,338 | 1,028 | 0,961 | 12,0 % |
| sequía dura | 72092 | 16,1 % | 1,6 % | 27 (0,0 %) | 1144 (1,6 %) | 11563 | 0,0295 | 0,056 | 0,421 | 1,241 | 0,993 | 16,0 % |
| bestias que crían | 94542 | 11,0 % | 0,5 % | 0 (0,0 %) | 469 (0,5 %) | 10408 | 0,0304 | 0,040 | 0,425 | 1,142 | 0,971 | 10,9 % |
| **las diez** | 499338 | 13,1 % | 0,4 % | 34 (0,0 %) | 2168 (0,4 %) | 65438 | 0,0294 | 0,043 | 0,361 | 1,150 | 0,976 | 13,0 % |

Con hambre alta y la curiosidad viva a la vez (las diez): frontera media 0,0027, F-HAMBRE media 1,187, R-CARENCIA media 0,997.

### C. Lo que conoce, contado, frente a lo reconstruido en el C1 (las diez partidas, media por criatura viva al acabar el día)

| día | bosque contado | reconstruido | diferencia mayor | salvajes contados | reconstruidos | diferencia mayor | visto contado | reconstruido | diferencia mayor (puntos) | self.mat entero contado | reconstruido |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4,72 | 4,72 | 0 | 0,15 | 0,15 | 0 | 24,54 % | 24,54 % | 0,00 | 13,66 | 13,66 |
| 2 | 7,09 | 7,09 | 0 | 0,15 | 0,15 | 0 | 29,53 % | 29,53 % | 0,00 | 17,44 | 17,44 |
| 3 | 8,79 | 8,79 | 0 | 0,15 | 0,15 | 0 | 33,85 % | 33,85 % | 0,00 | 20,34 | 20,34 |
| 4 | 10,13 | 10,13 | 0 | 0,15 | 0,15 | 0 | 37,19 % | 37,19 % | 0,00 | 22,28 | 22,28 |
| 5 | 11,04 | 11,04 | 0 | 0,29 | 0,29 | 0 | 40,38 % | 40,38 % | 0,00 | 23,80 | 23,80 |
| 6 | 11,71 | 11,71 | 0 | 0,29 | 0,29 | 0 | 42,22 % | 42,22 % | 0,00 | 24,68 | 24,68 |
| 7 | 12,62 | 12,62 | 0 | 0,33 | 0,33 | 0 | 44,98 % | 44,98 % | 0,00 | 26,30 | 26,30 |
| 8 | 12,76 | 12,76 | 0 | 0,38 | 0,38 | 0 | 46,12 % | 46,12 % | 0,00 | 26,61 | 26,61 |
| 9 | 13,23 | 13,23 | 0 | 0,41 | 0,41 | 0 | 47,77 % | 47,77 % | 0,00 | 27,48 | 27,48 |
| 10 | 13,47 | 13,47 | 0 | 0,43 | 0,43 | 0 | 48,64 % | 48,64 % | 0,00 | 27,87 | 27,87 |
| 11 | 13,65 | 13,65 | 0 | 0,46 | 0,46 | 0 | 49,72 % | 49,72 % | 0,00 | 28,21 | 28,21 |
| 12 | 14,19 | 14,19 | 0 | 0,51 | 0,51 | 0 | 51,26 % | 51,26 % | 0,00 | 29,04 | 29,04 |
| 13 | 15,09 | 15,09 | 0 | 0,70 | 0,70 | 0 | 54,37 % | 54,37 % | 0,00 | 30,48 | 30,48 |
| 14 | 15,36 | 15,36 | 0 | 0,79 | 0,79 | 0 | 56,23 % | 56,23 % | 0,00 | 30,83 | 30,83 |
| 15 | 15,82 | 15,82 | 0 | 0,86 | 0,86 | 0 | 57,51 % | 57,51 % | 0,00 | 31,67 | 31,67 |
| 16 | 16,18 | 16,18 | 0 | 0,92 | 0,92 | 0 | 58,50 % | 58,50 % | 0,00 | 32,11 | 32,11 |
| 17 | 16,54 | 16,54 | 0 | 1,04 | 1,04 | 0 | 60,20 % | 60,20 % | 0,00 | 32,72 | 32,72 |
| 18 | 16,61 | 16,61 | 0 | 1,08 | 1,08 | 0 | 60,85 % | 60,85 % | 0,00 | 32,85 | 32,85 |
| 19 | 16,76 | 16,76 | 0 | 1,10 | 1,10 | 0 | 61,51 % | 61,51 % | 0,00 | 33,01 | 33,01 |
| 20 | 16,97 | 16,97 | 0 | 1,11 | 1,11 | 0 | 62,26 % | 62,26 % | 0,00 | 33,35 | 33,35 |
| 21 | 17,07 | 17,07 | 0 | 1,13 | 1,13 | 0 | 62,74 % | 62,74 % | 0,00 | 33,52 | 33,52 |
| 22 | 17,20 | 17,20 | 0 | 1,13 | 1,13 | 0 | 63,09 % | 63,09 % | 0,00 | 33,70 | 33,70 |
| 23 | 17,38 | 17,38 | 0 | 1,20 | 1,20 | 0 | 63,86 % | 63,86 % | 0,00 | 33,96 | 33,96 |
| 24 | 17,44 | 17,44 | 0 | 1,24 | 1,24 | 0 | 64,45 % | 64,45 % | 0,00 | 34,06 | 34,06 |
| 25 | 17,49 | 17,49 | 0 | 1,22 | 1,22 | 0 | 64,82 % | 64,82 % | 0,00 | 34,10 | 34,10 |
| 26 | 17,51 | 17,51 | 0 | 1,23 | 1,23 | 0 | 65,30 % | 65,30 % | 0,00 | 34,13 | 34,13 |
| 27 | 17,54 | 17,54 | 0 | 1,28 | 1,28 | 0 | 65,57 % | 65,57 % | 0,00 | 34,20 | 34,20 |
| 28 | 17,57 | 17,57 | 0 | 1,29 | 1,29 | 0 | 65,87 % | 65,87 % | 0,00 | 34,25 | 34,25 |
| 29 | 17,59 | 17,59 | 0 | 1,29 | 1,29 | 0 | 66,18 % | 66,18 % | 0,00 | 34,28 | 34,28 |
| 30 | 17,59 | 17,59 | 0 | 1,33 | 1,33 | 0 | 66,64 % | 66,64 % | 0,00 | 34,32 | 34,32 |
| 31 | 17,72 | 17,72 | 0 | 1,33 | 1,33 | 0 | 67,02 % | 67,02 % | 0,00 | 34,46 | 34,46 |
| 32 | 17,88 | 17,88 | 0 | 1,36 | 1,36 | 0 | 67,60 % | 67,60 % | 0,00 | 34,68 | 34,68 |
| 33 | 18,12 | 18,12 | 0 | 1,42 | 1,42 | 0 | 68,60 % | 68,60 % | 0,00 | 34,97 | 34,97 |
| 34 | 18,19 | 18,19 | 0 | 1,45 | 1,45 | 0 | 69,10 % | 69,10 % | 0,00 | 35,07 | 35,07 |
| 35 | 18,36 | 18,36 | 0 | 1,46 | 1,46 | 0 | 69,76 % | 69,76 % | 0,00 | 35,26 | 35,26 |
| 36 | 18,39 | 18,39 | 0 | 1,55 | 1,55 | 0 | 70,15 % | 70,15 % | 0,00 | 35,38 | 35,38 |
| 37 | 18,48 | 18,48 | 0 | 1,61 | 1,61 | 0 | 71,07 % | 71,07 % | 0,00 | 35,52 | 35,52 |
| 38 | 18,49 | 18,49 | 0 | 1,65 | 1,65 | 0 | 71,25 % | 71,25 % | 0,00 | 35,58 | 35,58 |
| 39 | 18,51 | 18,51 | 0 | 1,67 | 1,67 | 0 | 71,41 % | 71,41 % | 0,00 | 35,61 | 35,61 |
| 40 | 18,51 | 18,51 | 0 | 1,68 | 1,68 | 0 | 71,52 % | 71,52 % | 0,00 | 35,62 | 35,62 |

Criatura-días con todo igual (matorrales del bosque, salvajes, self.mat entero y casillas vistas): 2917 de 2917.

Qué turno se apaga R-CURIOSIDAD-FRONTERA (el primero con la fila a 0 para siempre en la foto de ahora) frente al reconstruido en el C1:

| partida | criaturas | iguales | diferencia media (turnos) | la mayor |
|---|---|---|---|---|
| abundancia 30161 | 7 | 7 | 0,0 | 0 |
| abundancia 30162 | 8 | 8 | 0,0 | 0 |
| normal 30161 | 8 | 8 | 0,0 | 0 |
| normal 30162 | 8 | 8 | 0,0 | 0 |
| sequía 30161 | 8 | 8 | 0,0 | 0 |
| sequía 30162 | 8 | 8 | 0,0 | 0 |
| sequía dura 30161 | 8 | 8 | 0,0 | 0 |
| sequía dura 30162 | 8 | 8 | 0,0 | 0 |
| bestias que crían 30161 | 7 | 6 | -0,7 | -5 |
| bestias que crían 30162 | 8 | 8 | 0,0 | 0 |

### D. La ignorancia del cuaderno al acabar cada día (media por criatura viva, las diez partidas)

| día | comida | medicina | matorral | bestia | dormir | hermana | vecina | matorral|bosque | bestia|noche | dormir|fuera |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0,191 | 0,243 | 0,046 | 0,500 | 0,500 | 0,043 | 0,070 | 0,119 | 0,500 | 0,500 |
| 2 | 0,113 | 0,242 | 0,029 | 0,477 | 0,340 | 0,023 | 0,042 | 0,077 | 0,477 | 0,477 |
| 3 | 0,080 | 0,240 | 0,021 | 0,474 | 0,256 | 0,016 | 0,030 | 0,054 | 0,476 | 0,476 |
| 4 | 0,063 | 0,237 | 0,016 | 0,450 | 0,210 | 0,012 | 0,024 | 0,040 | 0,454 | 0,458 |
| 5 | 0,053 | 0,236 | 0,013 | 0,446 | 0,178 | 0,010 | 0,020 | 0,032 | 0,450 | 0,454 |
| 6 | 0,046 | 0,234 | 0,011 | 0,440 | 0,155 | 0,009 | 0,017 | 0,027 | 0,444 | 0,448 |
| 7 | 0,040 | 0,230 | 0,010 | 0,428 | 0,138 | 0,008 | 0,015 | 0,024 | 0,432 | 0,436 |
| 8 | 0,036 | 0,230 | 0,009 | 0,420 | 0,126 | 0,007 | 0,014 | 0,021 | 0,424 | 0,430 |
| 9 | 0,033 | 0,227 | 0,008 | 0,412 | 0,116 | 0,006 | 0,013 | 0,019 | 0,417 | 0,422 |
| 10 | 0,031 | 0,222 | 0,007 | 0,409 | 0,108 | 0,006 | 0,012 | 0,018 | 0,412 | 0,418 |
| 11 | 0,029 | 0,221 | 0,007 | 0,405 | 0,101 | 0,006 | 0,011 | 0,017 | 0,409 | 0,414 |
| 12 | 0,028 | 0,219 | 0,006 | 0,403 | 0,095 | 0,005 | 0,010 | 0,015 | 0,406 | 0,413 |
| 13 | 0,026 | 0,217 | 0,006 | 0,400 | 0,090 | 0,005 | 0,010 | 0,014 | 0,406 | 0,413 |
| 14 | 0,025 | 0,214 | 0,006 | 0,389 | 0,086 | 0,005 | 0,009 | 0,013 | 0,394 | 0,405 |
| 15 | 0,024 | 0,210 | 0,005 | 0,390 | 0,082 | 0,005 | 0,009 | 0,013 | 0,395 | 0,406 |
| 16 | 0,023 | 0,212 | 0,005 | 0,380 | 0,079 | 0,004 | 0,009 | 0,012 | 0,384 | 0,396 |
| 17 | 0,022 | 0,211 | 0,005 | 0,377 | 0,077 | 0,004 | 0,008 | 0,012 | 0,381 | 0,392 |
| 18 | 0,021 | 0,208 | 0,005 | 0,371 | 0,074 | 0,004 | 0,008 | 0,011 | 0,374 | 0,387 |
| 19 | 0,020 | 0,207 | 0,005 | 0,371 | 0,072 | 0,004 | 0,008 | 0,011 | 0,375 | 0,387 |
| 20 | 0,020 | 0,207 | 0,005 | 0,371 | 0,070 | 0,004 | 0,008 | 0,011 | 0,374 | 0,386 |
| 21 | 0,019 | 0,207 | 0,004 | 0,368 | 0,068 | 0,004 | 0,007 | 0,011 | 0,372 | 0,383 |
| 22 | 0,019 | 0,207 | 0,004 | 0,365 | 0,067 | 0,004 | 0,007 | 0,010 | 0,373 | 0,383 |
| 23 | 0,019 | 0,206 | 0,004 | 0,366 | 0,065 | 0,004 | 0,007 | 0,010 | 0,373 | 0,383 |
| 24 | 0,018 | 0,206 | 0,004 | 0,367 | 0,064 | 0,004 | 0,007 | 0,010 | 0,373 | 0,384 |
| 25 | 0,018 | 0,207 | 0,004 | 0,372 | 0,063 | 0,004 | 0,007 | 0,010 | 0,378 | 0,388 |
| 26 | 0,018 | 0,208 | 0,004 | 0,371 | 0,062 | 0,004 | 0,007 | 0,010 | 0,377 | 0,387 |
| 27 | 0,017 | 0,206 | 0,004 | 0,371 | 0,061 | 0,004 | 0,007 | 0,009 | 0,378 | 0,387 |
| 28 | 0,017 | 0,206 | 0,004 | 0,367 | 0,060 | 0,004 | 0,007 | 0,009 | 0,376 | 0,386 |
| 29 | 0,017 | 0,205 | 0,004 | 0,369 | 0,059 | 0,004 | 0,007 | 0,009 | 0,378 | 0,388 |
| 30 | 0,017 | 0,207 | 0,004 | 0,364 | 0,058 | 0,004 | 0,007 | 0,009 | 0,372 | 0,382 |
| 31 | 0,016 | 0,204 | 0,004 | 0,365 | 0,057 | 0,004 | 0,007 | 0,009 | 0,374 | 0,383 |
| 32 | 0,016 | 0,201 | 0,004 | 0,360 | 0,057 | 0,004 | 0,007 | 0,009 | 0,368 | 0,377 |
| 33 | 0,016 | 0,202 | 0,004 | 0,356 | 0,056 | 0,004 | 0,007 | 0,009 | 0,364 | 0,374 |
| 34 | 0,016 | 0,201 | 0,004 | 0,356 | 0,056 | 0,004 | 0,007 | 0,009 | 0,363 | 0,373 |
| 35 | 0,016 | 0,199 | 0,004 | 0,355 | 0,055 | 0,004 | 0,007 | 0,009 | 0,361 | 0,371 |
| 36 | 0,016 | 0,196 | 0,004 | 0,351 | 0,054 | 0,004 | 0,007 | 0,008 | 0,356 | 0,369 |
| 37 | 0,015 | 0,196 | 0,003 | 0,351 | 0,054 | 0,005 | 0,007 | 0,008 | 0,357 | 0,369 |
| 38 | 0,015 | 0,198 | 0,003 | 0,351 | 0,054 | 0,005 | 0,007 | 0,008 | 0,357 | 0,369 |
| 39 | 0,015 | 0,199 | 0,003 | 0,354 | 0,053 | 0,005 | 0,007 | 0,008 | 0,361 | 0,372 |
| 40 | 0,015 | 0,197 | 0,003 | 0,355 | 0,053 | 0,005 | 0,007 | 0,008 | 0,362 | 0,373 |

(«—» = ninguna criatura tiene aún esa cosa en el cuaderno. La hermana y la vecina salen solo mientras viven las dos y están en su cuaderno.)

### E. El libro diario de la comida, por tramos de cinco días (media de las dos partidas de cada mundo)

| mundo | días | aparece (todo) | huerto | árbol | matorrales del bosque dan | salvajes dan | bayas sueltas | se pudre en matorrales del bosque | en salvajes | en la despensa | en la planta | en la bolsa | en el suelo | otros sitios | se pudre (todo) | se come | se come la bestia | ¿cuadra cada día? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 1-5 | 376,5 | 216,0 | 10,0 | 59,5 | 32,0 | 11,0 | 34,5 | 22,5 | 3,5 | 13,0 | 66,0 | 14,0 | 0,0 | 153,5 | 114,0 | 12,0 | sí |
| abundancia | 6-10 | 239,0 | 138,5 | 0,0 | 62,0 | 25,5 | 13,0 | 35,0 | 32,5 | 5,0 | 6,0 | 40,5 | 11,5 | 10,0 | 140,5 | 122,0 | 12,0 | sí |
| abundancia | 11-15 | 328,0 | 205,5 | 20,0 | 61,5 | 36,0 | 5,0 | 40,0 | 29,0 | 4,0 | 4,5 | 64,5 | 5,5 | 0,0 | 147,5 | 118,5 | 14,0 | sí |
| abundancia | 16-20 | 257,0 | 139,0 | 20,0 | 62,0 | 23,0 | 13,0 | 43,5 | 29,5 | 2,0 | 3,0 | 44,0 | 11,0 | 20,0 | 153,0 | 120,0 | 10,0 | sí |
| abundancia | 21-25 | 316,0 | 207,0 | 10,0 | 56,5 | 32,0 | 10,5 | 36,5 | 26,5 | 4,0 | 4,0 | 71,0 | 7,0 | 30,0 | 179,0 | 119,5 | 14,0 | sí |
| abundancia | 26-30 | 276,5 | 136,5 | 40,0 | 67,5 | 23,5 | 9,0 | 43,0 | 30,0 | 5,0 | 5,5 | 42,0 | 10,0 | 0,0 | 135,5 | 119,0 | 6,0 | sí |
| abundancia | 31-35 | 314,5 | 203,5 | 10,0 | 58,0 | 32,5 | 10,5 | 39,0 | 25,0 | 3,5 | 8,0 | 69,0 | 8,0 | 50,0 | 202,5 | 119,5 | 11,0 | sí |
| abundancia | 36-40 | 234,5 | 137,5 | 0,0 | 59,5 | 27,0 | 10,5 | 35,0 | 34,0 | 5,5 | 0,5 | 42,0 | 18,0 | 0,0 | 135,0 | 116,5 | 7,0 | sí |
| normal | 1-5 | 301,0 | 164,5 | 10,0 | 47,5 | 26,5 | 4,5 | 23,0 | 19,0 | 2,5 | 1,5 | 52,0 | 7,5 | 0,0 | 105,5 | 112,5 | 8,0 | sí |
| normal | 6-10 | 182,5 | 106,0 | 0,0 | 46,5 | 20,0 | 10,0 | 20,0 | 24,0 | 2,0 | 0,0 | 24,5 | 6,5 | 10,0 | 87,0 | 122,5 | 5,0 | sí |
| normal | 11-15 | 259,5 | 161,0 | 20,0 | 44,0 | 26,5 | 8,0 | 21,0 | 21,5 | 1,0 | 0,0 | 41,0 | 6,0 | 0,0 | 90,5 | 121,0 | 8,0 | sí |
| normal | 16-20 | 201,0 | 104,5 | 20,0 | 49,5 | 20,0 | 7,0 | 14,5 | 23,0 | 1,5 | 0,5 | 30,5 | 6,5 | 20,0 | 96,5 | 121,0 | 4,0 | sí |
| normal | 21-25 | 243,5 | 155,0 | 10,0 | 44,0 | 23,0 | 11,5 | 20,0 | 18,5 | 2,0 | 0,0 | 35,0 | 8,0 | 30,0 | 113,5 | 118,0 | 5,5 | sí |
| normal | 26-30 | 224,0 | 107,5 | 40,0 | 46,5 | 19,0 | 11,0 | 18,0 | 22,5 | 0,5 | 0,0 | 28,0 | 8,0 | 0,0 | 77,0 | 121,5 | 8,0 | sí |
| normal | 31-35 | 247,0 | 158,5 | 10,0 | 46,0 | 24,0 | 8,5 | 18,5 | 17,0 | 1,5 | 0,0 | 42,5 | 6,0 | 50,0 | 135,5 | 122,5 | 12,5 | sí |
| normal | 36-40 | 180,0 | 103,5 | 0,0 | 49,0 | 21,0 | 6,5 | 15,5 | 23,0 | 2,0 | 0,0 | 27,0 | 3,5 | 0,0 | 71,0 | 123,0 | 6,5 | sí |
| sequía | 1-5 | 376,5 | 216,0 | 10,0 | 59,5 | 32,0 | 11,0 | 34,5 | 22,5 | 3,5 | 13,0 | 66,0 | 14,0 | 0,0 | 153,5 | 114,0 | 12,0 | sí |
| sequía | 6-10 | 183,5 | 107,0 | 0,0 | 48,0 | 20,5 | 8,0 | 24,0 | 28,0 | 3,5 | 0,0 | 31,5 | 8,5 | 10,0 | 105,5 | 121,5 | 12,5 | sí |
| sequía | 11-15 | 186,0 | 111,5 | 20,0 | 34,5 | 17,0 | 3,0 | 8,5 | 12,0 | 1,0 | 0,0 | 19,0 | 2,5 | 0,0 | 43,0 | 124,5 | 8,5 | sí |
| sequía | 16-20 | 199,0 | 102,5 | 20,0 | 47,5 | 20,0 | 9,0 | 9,5 | 18,5 | 1,0 | 1,0 | 8,0 | 3,0 | 20,0 | 61,0 | 125,5 | 4,0 | sí |
| sequía | 21-25 | 316,5 | 204,5 | 10,0 | 56,0 | 34,0 | 12,0 | 30,5 | 26,5 | 4,5 | 2,5 | 49,0 | 11,5 | 30,0 | 154,5 | 122,0 | 8,0 | sí |
| sequía | 26-30 | 224,0 | 107,5 | 40,0 | 51,0 | 19,5 | 6,0 | 25,0 | 27,0 | 3,5 | 2,5 | 41,5 | 6,5 | 0,0 | 106,0 | 121,0 | 8,0 | sí |
| sequía | 31-35 | 178,0 | 112,0 | 10,0 | 32,5 | 18,5 | 5,0 | 9,0 | 14,5 | 0,0 | 0,0 | 18,0 | 2,0 | 50,0 | 93,5 | 121,0 | 6,5 | sí |
| sequía | 36-40 | 182,5 | 106,0 | 0,0 | 50,0 | 20,0 | 6,5 | 15,0 | 21,0 | 0,5 | 0,0 | 10,0 | 5,5 | 0,0 | 52,0 | 123,5 | 6,0 | sí |
| sequía dura | 1-5 | 282,0 | 151,0 | 10,0 | 44,0 | 23,5 | 5,5 | 18,5 | 16,0 | 2,5 | 2,0 | 42,5 | 6,5 | 0,0 | 88,0 | 113,5 | 10,5 | sí |
| sequía dura | 6-10 | 132,5 | 72,0 | 0,0 | 42,5 | 14,5 | 3,5 | 10,0 | 19,0 | 2,5 | 0,0 | 15,0 | 0,5 | 10,0 | 57,0 | 123,0 | 4,0 | sí |
| sequía dura | 11-15 | 134,0 | 76,5 | 20,0 | 22,0 | 12,5 | 3,0 | 1,0 | 6,5 | 1,0 | 0,0 | 2,0 | 0,5 | 0,0 | 11,0 | 96,5 | 6,0 | sí |
| sequía dura | 16-20 | 149,0 | 76,5 | 20,0 | 33,0 | 13,5 | 6,0 | 11,5 | 15,5 | 1,0 | 4,5 | 8,5 | 6,0 | 20,0 | 67,0 | 65,5 | 2,5 | sí |
| sequía dura | 21-25 | 229,0 | 149,5 | 10,0 | 41,0 | 24,0 | 4,5 | 31,0 | 19,0 | 0,0 | 33,0 | 30,5 | 3,5 | 30,0 | 147,0 | 62,0 | 12,0 | sí |
| sequía dura | 26-30 | 172,5 | 73,5 | 40,0 | 35,5 | 15,5 | 8,0 | 23,5 | 20,5 | 0,0 | 10,5 | 28,0 | 6,5 | 0,0 | 89,0 | 63,0 | 14,0 | sí |
| sequía dura | 31-35 | 128,0 | 79,5 | 10,0 | 21,5 | 13,0 | 4,0 | 13,5 | 9,5 | 0,0 | 5,0 | 12,5 | 3,0 | 50,0 | 93,5 | 62,5 | 12,0 | sí |
| sequía dura | 36-40 | 118,5 | 70,5 | 0,0 | 31,0 | 13,0 | 4,0 | 17,0 | 16,5 | 1,0 | 9,5 | 3,0 | 2,5 | 0,0 | 49,5 | 61,5 | 12,0 | sí |
| bestias que crían | 1-5 | 302,0 | 165,5 | 10,0 | 45,5 | 26,5 | 6,5 | 19,5 | 18,5 | 2,0 | 4,0 | 37,0 | 9,0 | 0,0 | 90,0 | 111,5 | 25,5 | sí |
| bestias que crían | 6-10 | 181,0 | 104,5 | 0,0 | 47,0 | 20,0 | 9,5 | 16,0 | 22,0 | 1,0 | 0,0 | 21,5 | 6,0 | 10,0 | 76,5 | 117,5 | 21,5 | sí |
| bestias que crían | 11-15 | 254,5 | 156,0 | 20,0 | 45,0 | 23,5 | 10,0 | 21,5 | 17,5 | 3,5 | 1,0 | 26,5 | 9,0 | 0,0 | 79,0 | 113,0 | 18,0 | sí |
| bestias que crían | 16-20 | 202,5 | 106,0 | 20,0 | 49,5 | 19,5 | 7,5 | 16,0 | 22,0 | 2,5 | 0,0 | 25,5 | 6,0 | 20,0 | 92,0 | 114,5 | 22,5 | sí |
| bestias que crían | 21-25 | 248,5 | 160,0 | 10,0 | 44,5 | 25,5 | 8,5 | 15,0 | 20,0 | 1,5 | 0,0 | 13,5 | 6,0 | 30,0 | 86,0 | 114,5 | 51,0 | sí |
| bestias que crían | 26-30 | 224,0 | 107,5 | 40,0 | 51,5 | 19,0 | 6,0 | 20,5 | 23,5 | 2,0 | 0,0 | 13,0 | 6,5 | 0,0 | 65,5 | 99,0 | 39,5 | sí |
| bestias que crían | 31-35 | 248,0 | 159,5 | 10,0 | 44,5 | 25,5 | 8,5 | 20,5 | 17,0 | 1,5 | 0,0 | 20,5 | 6,0 | 50,0 | 115,5 | 101,0 | 44,5 | sí |
| bestias que crían | 36-40 | 182,5 | 106,0 | 0,0 | 50,0 | 21,0 | 5,5 | 20,5 | 20,0 | 0,0 | 0,0 | 13,5 | 4,5 | 0,0 | 58,5 | 99,0 | 51,5 | sí |

Días en que el cuadre del mundo no cuadra: 0. Días en que «aparece» no es huerto + árbol + matorrales + bayas sueltas (+ 48 del almacén el día 1): 0.
«Otros sitios» incluye la fruta del árbol que se pierde al irse (el mundo la cuenta como podrida sin sitio, mundo.py:414).

#### Frente a lo estimado en el C1, estas mismas diez partidas (suma de las diez, por tramo)

| días | matorrales: lo que dan menos lo que se pudre en ellos (libro) | lo mismo, estimado en el C1 (neto) | podrido en la planta (libro) | (C1) | podrido en la bolsa (libro) | (C1, reconstruido) |
|---|---|---|---|---|---|---|
| 1-5 | 336 | 336 | 67 | 67 | 527 | 522 |
| 6-10 | 232 | 232 | 12 | 12 | 266 | 272 |
| 11-15 | 288 | 288 | 11 | 11 | 306 | 310 |
| 16-20 | 268 | 268 | 18 | 18 | 233 | 233 |
| 21-25 | 274 | 274 | 79 | 79 | 398 | 396 |
| 26-30 | 190 | 190 | 37 | 37 | 305 | 306 |
| 31-35 | 265 | 265 | 26 | 26 | 325 | 329 |
| 36-40 | 248 | 248 | 20 | 20 | 191 | 192 |

Los tramos del C1 son ventanas de turnos (2000k, 2000(k+1)]; los del libro, días enteros: el borde se mueve un turno.



## Lo que se ve en las tablas (sin causas)

- **A. Con la definición entera, la calma es casi nula.**
  - Con 0,05: 0 %, en los cinco mundos y las cuatro partes del día.
  - Con 0,1: un solo rato, de 5 turnos, en las diez partidas.
  - Con 0,2: del 0,3 % (sequía dura, anochecer) al 29,9 % (abundancia, mañana).
  - **Frente a la cota del C1, se aparta casi entero**: baja de 41 a 99 puntos con 0,05, de 47 a 99 con 0,1 y de 62 a 98 con 0,2.
  - **Lo que la rompe:** con 0,1 y sin la bestia a la vista, la fila más alta es R-CARENCIA (la comida que le falta) del 68 al 86 % de las veces, y después F-CANSANCIO, S-DANO-PAREJA y R-ACOPIO.
  - **Fila a fila:** S-DANO-PAREJA pasa de 0,1 en el 96 % de las decisiones, y R-CARENCIA en el 90 %.
  - **La bestia** solo está a la vista en el 0,2 % de las decisiones.
- **B. De día, la curiosidad de la frontera está viva en el 11-16 % de las decisiones,** con una fuerza media de 0,03.
  - El hambre alta es rara: 0,4 % de las decisiones de día.
  - **Las dos juntas casi nunca coinciden:** 34 decisiones de 499.338.
  - **Hambre alta con la curiosidad ya apagada:** 2.168 decisiones. En ellas, F-HAMBRE vale de media 1,15 y R-CARENCIA 0,98.
  - En las 34 en que coinciden, la frontera vale 0,003.
  - El 13 % de las opciones elegidas de día lleva la frontera en su foto.
- **C. Lo reconstruido en el C1 era exacto.**
  - Matorrales del bosque, salvajes, `self.mat` entero y casillas vistas salen iguales en las 2.917 criatura-días.
  - **El día en que se apaga la frontera** sale igual en 77 de 78 criaturas.
  - La que no, B1 en bestias que crían 30161, la tiene a 0 desde el turno 847, cinco turnos antes que en el C1. Del 847 al 851 la bestia estaba pegada a ella, y entonces la amenaza vale 1 y la fila vale 0 (CV:787-788). En el 852 se apaga para siempre por `self.mat`, como en el C1.
- **D. La ignorancia, al acabar cada día:**
  - **comida:** de 0,19 el día 1 a 0,015 el día 40;
  - **medicina:** de 0,24 a 0,20;
  - **matorral:** de 0,05 a 0,003;
  - **bestia:** de 0,50 a 0,36 (bestia|noche, igual);
  - **dormir:** de 0,50 a 0,05, pero dormir|fuera solo de 0,50 a 0,37;
  - **la hermana y la vecina:** como mucho 0,07 desde el día 1.
- **E. Lo que dan los matorrales y lo que se pudre en ellos, ya por separado.**
  - **Lo que dan:** los del bosque dan de 22 a 68 frutos por tramo y los salvajes de 12 a 36, más de 3 a 13 bayas sueltas.
  - **Lo que se pudre en ellos:** en los del bosque, de 1 a 44 por tramo; en los salvajes, de 6 a 35.
  - **En la despensa** se pudre poco: de 0 a 5,5 por tramo.
  - **El cuadre del mundo cuadra los 400 días.** «Aparece» es siempre huerto + árbol + matorrales + bayas sueltas (+ las 48 del almacén el día 1).
  - **Frente al C1:** el neto de los matorrales y lo podrido en la planta coinciden exactamente. Lo podrido en la bolsa, que en el C1 era reconstruido, se aparta como mucho 6 comidas por tramo en las diez partidas, por el borde de un turno entre las dos ventanas.

## Lo que no he podido contar, o he contado a mi manera

1. **Lo que da el valorador para la elegida y para la segunda mejor** está escrito (`decisiones_C2.jsonl.gz`), pero el prompt no pide ninguna cuenta con ello y no he sacado ninguna.
2. **«Hambre alta»** no estaba fijada. Uso el umbral de flaca de la configuración, el que ya apunta `decisiones.jsonl.gz`.
3. **«Una vecina»** tampoco estaba fijada. Uso la de la casa siguiente con el mismo número.
4. **«Matorral del bosque»:** el cuaderno da la ignorancia por cosa, la de todos los matorrales juntos. La de la situación bosque la calculo yo con el peso del cuaderno; no es un número que lea la criatura.
5. **La calma** se mide con las filas de la foto de ahora, como la cota del C1. Las filas de la opción elegida también están escritas, pero no las uso para la calma.
6. **El árbol** pone 20 frutas cada vez. En la columna «árbol» de E salen 10, 20 o 40 porque es la media de dos partidas. Lo que queda al irse lo cuenta el mundo como podrido sin sitio (MU:414): está en «otros sitios».

## Cierre

- **Partidas:** diez rejugadas, idénticas a las selladas. No cuentan como partidas nuevas: son locales y no llaman a ningún modelo.
- **Ficheros:** no se ha editado ningún fichero existente salvo las dos líneas de `STATUS.md`. Nada en `cantera/paper8`. `motor/model.py` sin cambios.
- **Gasto:**
  - créditos de la plataforma: 0;
  - dólares de la consola de Anthropic: 0.
  - No he leído los saldos.
- **Commit local sin push.**
