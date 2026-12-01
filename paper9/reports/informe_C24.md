# Curiosidad · prompt C24 · seis preguntas sobre cómo están hechas las cuentas del nueve

*30 de noviembre de 2026. Es del nueve.*
- *No se ha jugado ni rejugado nada.*
- *No se ha cambiado ningún programa: se han leído el código y las cuentas guardadas.*
- *Hay dos cuentas nuevas sobre las partidas selladas, cada una con su programa nuevo: `cuentas_C24.py` → `salida/cuentas_C24.md`, y `peso_viejo_C24.py` → `salida/peso_viejo_C24.md`.*
- *No se ha tocado cantera/paper8, model.py ni ninguna clase congelada.*
- *Nada se ha subido.*

**Estado: HECHO.**
- El C23 estaba acabado (`ede25678`).
- Antes de empezar no había nada corriendo.
- Calculé unos 45 minutos y han sido algo más de una hora, por la reconstrucción de la vista de la pregunta 4 (30 segundos de máquina).

Las cuatro criaturas: A, la de antes; B, la curiosa; C, la que suma; D, la que suma curiosa.

## Pregunta 1. Las medicinas

**Las dos cifras cuentan lo mismo, cada vez que una criatura coge una medicina del suelo, pero sobre conjuntos distintos.**

**Lo que se cuenta y dónde está en el código:**

- **«Que coge, por criatura» (`salida/cuentas_C17.md:118`):**
  - cuenta cada acción de coger medicina del suelo con resultado ok (`cuentas_C17.py:97-98`, `Cmed[a]["coge"] += 1`);
  - se suma por partida, se divide entre 8 y se hace la media de las 200 partidas (`cuentas_C17.py:247`);
  - como en todas las partidas hay 8 criaturas, eso es lo mismo que el total entre 1.600;
  - no son medicinas distintas: si una criatura coge dos veces, cuentan dos.
- **«De las medicinas que coge, vistas por primera vez dentro de un viaje … fuera …» (`salida/cuentas_C17.md:122` y `:125`):**
  - solo cuenta las cogidas que el programa pudo emparejar con una medicina que seguía desde que apareció (`cuentas_C17.py:99-104`: `if med_cel[p]:`);
  - el seguimiento se hace con el evento «aparece» y el registro de objetos del turno 0;
  - **las cogidas en una casilla donde el seguimiento no tenía ninguna medicina no entran en esa línea, en ninguno de los tres apartados.**
- **Un error de rótulo en el C17:** la línea dice «sin haberla visto antes de cogerla (… o no se pudo seguir): 0». No es verdad que ese apartado recoja las que no se pudieron seguir: esas no se cuentan en ninguno.
- **El seguimiento pierde algunas medicinas:** el propio C17 comprueba que coincide con el registro de objetos en 3.157.780 de 3.200.000 registros, el 98,7 % (`salida/cuentas_C17.md:5`). No he buscado de dónde salen las que pierde.

**Las cifras, de `salida/cuentas_C24.md`** (`cuentas_C24.py`, que las suma de las cachés por partida):

| | coge, en las 200 partidas | por criatura | emparejadas, vista antes en viaje | emparejadas, vista antes fuera | sin emparejar |
|---|---|---|---|---|---|
| A, la de antes | **1.167** | 0,729 | 1 | 1.024 | 142 |
| B, la curiosa | **2.115** | 1,322 | 6 | 1.709 | 400 |
| C | 451 | 0,282 | 0 | 415 | 36 |
| D | 729 | 0,456 | 2 | 665 | 62 |

- **Las de A:** sin emparejar son 1.167 − 1.025 = 142.
- **Las cuentas de Manel:** 0,73 × 1.600 = 1.168 y 1,32 × 1.600 = 2.112 son las cifras redondeadas. Las exactas son 1.167 y 2.115.

**La frase que puede decir el texto:**

> En las 200 partidas, las curiosas cogen 2.115 medicinas y las de antes 1.167 (1,32 y 0,73 por criatura). De las que se pudieron seguir desde que aparecieron, 1.715 en las curiosas y 1.025 en las de antes, las curiosas habían visto por primera vez dentro de un viaje de mirar solo 6.

**Para que lo sepa Manel:** la sección 4 dice «De las 1.715 medicinas que cogen, solo seis…». El 1.715 son las seguidas, no todas las que cogen. El C22 y el C23 lo dieron como «coincide» porque comprobaban la suma de esa línea, no lo que cuenta.

## Pregunta 2. Decidir y turnos

**No decide en cada turno.** Las cuatro criaturas llevan el compromiso con su destino, en su versión «con interrupción emocional»:
- **Los interruptores:** `compromiso=True` y `compromiso_emocion_v18=True`. Los he leído de los interruptores con que juegan, `B7.VARS` en `lanza_C7.py:29-30`, que hereda los de `RG69rvoz` (`cantera/paper8/lanza_experimento_v6.py:33`).
- **Cuando elige un «ir»** (ir a un sitio, y también ir a mirar, que es un «ir» a la casilla no vista más cercana de una zona), se compromete con ese destino (`cantera/paper8/cuerpo_valle.py:3028-3031`).
- **Mientras dura el compromiso**, en cada turno da un paso hacia el destino sin volver a decidir (`cuerpo_valle.py:2923` y `:2927-2928`).
- **Lo suelta** (`cuerpo_valle.py:2850-2860`, `_sigue_destino`), y entonces vuelve a decidir ese mismo turno, cuando pasa una de estas tres cosas:
  1. llega al destino;
  2. lleva 3 turnos en la misma casilla (`config_cuerpo_valle.json:203`, `sin_avanzar_turnos`);
  3. cambia lo que expresa: la fuerza que más le pesa ahora, o su intensidad (`_expresion`, `cuerpo_valle.py:1293`).
- **Las llamadas que salen solas** (la cola de sentimientos) ocupan el turno sin decidir y sin soltar el destino (`cuerpo_valle.py:2925-2926`).
- **Cuando no tiene destino**, decide en cada turno: quedarse, comer, coger, dar, trabajar o dormir.

**Qué cierra un viaje de mirar:** la siguiente decisión apuntada de esa criatura (`cuentas_C9.py:26` y `:117-124`; `cuentas_C17.py:19`; `cuerpo_c13.py:100-103` en el taller).
- Es decir, una de las tres cosas de arriba: llega a la casilla no vista a la que iba, se atasca 3 turnos o cambia lo que expresa.
- Los turnos que dura se cuentan de la decisión de salir a esa decisión siguiente, que se incluye.
- En el C14 los que no se cierran no cuentan; en el C9 un viaje sin decisión siguiente dura un turno.

**Las tres cifras se cuentan sobre decisiones, no sobre turnos:**

- **«Una de cada cien decisiones de día» (apuesta 17):**
  - es la parte de las líneas de `dec_C7.jsonl.gz` de mañana y tarde que son ir a mirar (`cuentas_C7.py:102-112`, `mira_tramo`; `cuentas_C16.py:106`);
  - `dec_C7` apunta una línea por decisión, no cuando sigue un destino ni cuando llama (`lanza_C7.py:8-10` y `:56-75`).
- **«2,3 de cada cien decisiones» (el tamaño, C6):**
  - son las decisiones de día sin la bestia a la vista de las diez partidas del C2 (`cuentas_C6.py:11`);
  - el C2 apunta cada decisión de la protagonista (`lanza_C2.py:6`, `lanza_medida_v3.pregunta`).
- **«Una de cada cincuenta decisiones» (los sorteos, medida g):**
  - son las líneas de día de `dec_C16.jsonl.gz` (`cuentas_C16.py:66-71`);
  - `dec_C16` tiene las mismas líneas que `dec_C7`, en el mismo orden (`lanza_C16.py:11`).

**Cuántas decisiones de día toma en un día** (`salida/cuentas_C24.md`, las 800 partidas):
- un día tiene 240 turnos de día (mañana 120 y tarde 120; `valle/config_valle.json:536-550`);
- de media, la de antes toma **174** decisiones de día por día (mediana 187), la curiosa **167** (179), la que suma 187 y la que suma curiosa 185;
- son unas **siete de cada diez** de sus turnos de día: 0,73 · 0,70 · 0,78 · 0,77;
- los demás turnos de día va siguiendo un destino o llamando.

## Pregunta 3. La felicidad de la aldea y el mapa

**La felicidad de la aldea es la media de las criaturas, como en el ocho.** No es la parte de todos los turnos juntos.
- **Para cada criatura:** la parte de sus turnos despierta en que sus tres balances pasan de cero a la vez. La aldea es la media de esas partes.
- **Dónde está en el código:**
  - la de siempre, en `cantera/paper8/evalua_experimento_v5.py:39-60` (`v5`), que usan `cuentas_C7.py:60` y, en A y C, la «sin la pieza» (`cuentas_C16.py:105`);
  - en B y D, la sin la pieza en `lanza_C7.py:93-100`, con la cuenta en `cuentas_C7.py:118-120`;
  - por días (apuesta 11 y figura 5.1), del registro del C16: `cuentas_C16.py:53-58` y `figuras_C19.py:28-33`.
- **Una criatura que muere** cuenta con sus turnos despierta hasta que muere: es una criatura más en la media, con el mismo peso que las otras. No hay turnos de muerta que bajen la cifra.
  - en `v5`, solo entran los turnos en que está viva y despierta (`evalua_experimento_v5.py:52-56`);
  - en `lanza_C7`, se salta a las muertas (`lanza_C7.py:89`);
  - en el registro del C16, la muerta es «.», que no cuenta (`lanza_C16.py:7`).
- **En las cuentas por días** (1-10, 11-40 y día a día), cada criatura entra si tiene algún turno despierta en ese tramo.

**El mapa visto «por cada una», los días 10 y 40, es solo de las vivas.**
- Sale de `dia_C7.jsonl.gz`, que al acabar cada día apunta solo a las criaturas vivas (`lanza_C7.py:104-112`, `if muerta: continue`).
- `vista_10` y `vista_40` son la media de las vivas al acabar ese día (`cuentas_C7.py:95-99`); `cuentas_C17.py:141` hace lo mismo.
- **Las muertas no están, ni con su último mapa.**
- **En cambio, el mapa visto «por la aldea entre todas»** (`cuentas_C17.py:130`) sí guarda lo que vieron las que han muerto. Es la unión de lo visto por cada una, y lo visto por una criatura no se borra al morir (`cuentas_C17.py:56` y `:70-72`).

## Pregunta 4. La felicidad sin la pieza

**En la curiosa** (B, y D igual):
- **El código quita** las tres filas de la pieza de la foto de ahora: el peso (R-SABER-PESO), su alivio (G-R-SABER-PESO) y la ilusión (G-SABER-PLACER). Está en `lanza_C7.py:92` (`F0 = … if k not in C7.PIEZA`) y `cuerpo_c7.py:28`; en el C16, `lanza_C16.py:5-6`.
- **En la práctica solo quita el peso.**
  - La ilusión solo se pone en las fotos imaginadas de ir a mirar (`cuerpo_c7.py:93-98`: sin `_mirar`, la ilusión vale 0).
  - Un alivio es lo que baja una pérdida de la foto de ahora a la imaginada (`cantera/paper8/cuerpo_valle.py:2228-2236`), así que en la foto de ahora es 0.
- **Nada más se quita.**
- **La fila vieja de explorar de la de antes no existe en la curiosa:**
  - `cuerpo_c7.py:90` la saca de todas sus fotos (`F.pop(CV.C5.FILA_FRONT)`);
  - `cuerpo_c7.py:79-80` pone su valor a 0;
  - `cuerpo_c7.py:73` quita la opción ir_frontera.

**En la de antes** (A, y C igual) **no se le quita nada.**
- Su felicidad «sin la pieza» es la de siempre (`cuentas_C16.py:105`; `lanza_C16.py:6`: «en A y C no hay filas de pieza: es la de siempre»).
- **Lleva dentro el peso de sus ganas viejas de explorar** (R-CURIOSIDAD-FRONTERA):
  - la fórmula es K_FRONT × falta_saber × (1 − amenaza) × (1 − la caída con la distancia), en `cantera/paper8/cuerpo_valle.py:796-800` y `:2199-2200`;
  - falta_saber es lo que le falta por conocer frente a los unos 20 matorrales que dice la cultura (`:2316-2320`);
  - en lo que conoce entran también las plantas del huerto y el árbol (`:737-742`).

**Cuánto pesa ese peso viejo.** No está guardado turno a turno. Se puede acotar por arriba con lo guardado, sin rejugar: es `peso_viejo_C24.py` → `salida/peso_viejo_C24.md`.
- **Cómo se calcula el techo:**
  - toma los matorrales que conoce al acabar cada día (`dia_C7.jsonl.gz`);
  - les suma las plantas del huerto y los sitios de árbol activo que ha tenido a la vista, reconstruidos del registro del mundo como en el C17;
  - pone la amenaza y la distancia a 0.
- **El techo del peso de la curiosa** se calcula igual de tosco: kp × motivo × N, sin la amenaza (`dec_C7.jsonl.gz`).

| días | la de antes: techo del peso viejo | criaturas-día en que aún vale algo | la curiosa: techo del peso |
|---|---|---|---|
| 1 | 0,058 | 95 % | 0,055 |
| 2 | 0,026 | 68 % | 0,064 |
| 3 | 0,013 | 51 % | 0,060 |
| 4-5 | 0,007 | 38 % | 0,057 |
| 6-10 | 0,003 | 18 % | 0,050 |
| 11-40 | 0,0003 | 2 % | 0,032 |
| **1-40** | **0,0033** | 11 % | **0,037** |

**Qué se lee de la tabla:**
- El peso viejo vale lo mismo que el de la curiosa el primer día. Al tercer día, la mitad de las de antes ya lo tienen a 0, que es lo que el ocho llama «se apaga hacia el tercer día». Desde el día 11 casi no queda.
- En los 40 días es, como mucho, una undécima parte del peso de la curiosa.

**Dos notas:**
- **El techo tosco**, sin las plantas ni el árbol, da 0,038 en los 40 días y no se apaga. También está en `salida/peso_viejo_C24.md`, pero no sirve, porque deja fuera lo que de verdad lo apaga.
- **El peso exacto de la curiosa sí se podría sacar:** `dec_C16` guarda la amenaza de cada decisión (`lanza_C16.py:11`). El de la de antes no.

## Pregunta 5. Los nombres de los viajes

Los tres empiezan igual: un viaje de mirar va de una decisión de día de ir a mirar a la decisión siguiente de esa criatura (ver la pregunta 2). Lo que cambia es qué lo hace «sin hallazgo», «vacío» o «a ciegas».

**1. «Viaje sin hallazgo» (C11, la regla de que encontrar tenga premio):**
- **Dónde:** `cuentas_C11.py:6` y `:42-43`, sobre los viajes de `cuentas_C9.py:117-124`.
- **Qué es:** un viaje en el que no ve por primera vez **ningún matorral, ni del bosque ni de la zona salvaje, ni ningún sitio de árbol dulce activo**.
- **La ventana:** del turno siguiente al de salir a la decisión siguiente, que se incluye.
- **Cuenta** la primera vista del matorral, tenga fruta o no.
- **No cuentan:** el terreno nuevo, la medicina, la bestia ni coger.
- **Los hallazgos de los turnos 0 y 1** (lo que ve al nacer) no cuentan (`cuentas_C9.py:9-14`).

**2. «Viaje vacío» (C13, tras el que nace la desilusión y se mide cuánto tarda en volver):**
- **Dónde:** dentro de la criatura (`cuerpo_c13.py:16-21` y `:100-104`).
- **Qué es:** un viaje sin **ninguna primera vista de fruta**, es decir, la primera vez que ve fruta en una casilla: un matorral con fruta o el árbol dulce, que en el mundo es un matorral de zona «arbol».
- **La ventana:** la misma.
- **Un matorral sin fruta no cuenta;** si vuelve a ver uno que ya conocía, tampoco (`cuerpo_c13.py:12-14`).
- **No cuentan:** el terreno nuevo, la medicina ni coger.
- **Si la primera vista de fruta llega fuera de un viaje,** también quita la desilusión, pero ya no es de ningún viaje.
- **El viaje se cierra** en la primera decisión que toma la criatura, de día o de noche (`cuerpo_c13.py:100-103`).
- **«Tardar en volver»** son los turnos hasta la siguiente decisión de ir a mirar tras un viaje vacío (C13, tabla «insiste»).

**3. «Salir a ciegas» o «viaje con la ilusión a cero, sabido» (C14 y C15):**
- **Dónde:** `cuentas_C14.py:10-13` y `:79-81`; el C15 lo importa (`cuentas_C15.py:5-7`).
- **Qué es:** un viaje cuya opción elegida, al salir, tenía **«nuevo» = 0**, o en el que la cautela le quitaba la ilusión (la bestia a la vista y la foto más cerca de ella).
- **«Nuevo»** (`pieza_v1.py:45-54`) es la parte del cuadrado de vista, en la casilla donde acaba la foto de ese camino, que es terreno de esa zona sin ver nunca.
- **Lo que cuenta es solo el terreno:** no la fruta ni los matorrales.
- **Se mide al salir** (lo que esperaba ver), no lo que vio después.
- **Coger no interviene.**
- **«Sabido»** quiere decir sin la amenaza, que en B y D no está guardada en `dec_C7`. Si la ilusión es 0 solo porque la amenaza vale 1, no cuenta como a cero.
- **En el C14 hay otra columna**, «nuevas casillas en el viaje» (las vistas por primera vez de verdad). La regla del C15 usa la de «sabido».

## Pregunta 6. La lectura de la que suma

**Sí: las dos lecturas de la que suma se pusieron entre 0 y 1 con sus percentiles 10 y 90.**
- **Las decisiones:** las de día de las diez partidas del C2 (499.338 decisiones), calculados en el C4 (`percentiles_C4.py` → `salida/percentiles_C4.json`).
- **Cómo se leen** en `curiosidad_cruce.py:12-13`, `:27-28` y `:76-79` (`motivo_suma`), con todos sus decimales:

| | percentil 10 | percentil 90 | qué mide |
|---|---|---|---|
| apuro (la que suma) | **−1,6345** (−1,63450691) | **0,0185** (0,01854928) | la pérdida neta de recursos de `compone_sumas` (pérdida − ganancia) |
| holgura (la que suma) | **−2,9346** (−2,9345681) | **−0,2004** (−0,2003886) | la d de la suma; la holgura es (p90 − d) / (p90 − p10) |

- **Las de la criatura del motor**, para comparar (`curiosidad_cruce.py:26`, fijadas en el prompt C4 a partir del C3):
  - apuro (1,35, 4,75);
  - holgura (1,42, 3,21).
- **Los mismos percentiles del motor recalculados en el C4** salen 1,3378 y 4,7442, y 1,4124 y 3,2129 (`salida/percentiles_C4.json`). El código usa los redondeados del prompt.

## Lo que he tenido que decidir yo

1. **El peso viejo de la de antes no está guardado.** He dado un techo, con lo que hay guardado al acabar cada día. El de la curiosa lo he hecho igual de tosco, sin la amenaza, para que los dos se puedan comparar.
2. **Las plantas y el árbol vistos** se reconstruyen con la misma regla de vista que el C17. Si la criatura los vio de otra manera, el techo podría ser algo distinto, pero sigue siendo un techo, porque la amenaza y la distancia solo pueden bajarlo.
3. **Las decisiones por día** se cuentan sobre las criaturas-día en que está viva en algún turno de día; un día en que no decide nada cuenta como 0.

## Lo que no se puede saber con lo guardado

- **El peso viejo exacto de la de antes turno a turno:** no se guardó. Solo el techo.
- **Por qué el seguimiento de la medicina pierde un 1,3 % de los registros:** no lo he buscado.

## Memoria, procesos y gasto

- **Memoria:** el proceso principal de `peso_viejo_C24.py` llegó a 581 MB, y el de `cuentas_C24.py` a 59 MB, los dos con 8 procesos que leen las partidas una a una. Queda dentro del tercio de la máquina.
- **Procesos:** al acabar, ninguno vivo y ninguna shell en segundo plano.
- **Créditos de la plataforma:** 0.
- **Dólares de la consola de Anthropic:** 0.
