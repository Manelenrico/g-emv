# Curiosidad · prompt C19 · la pieza por dentro y las figuras del nueve

*29 de noviembre de 2026. Es del nueve.*
- *No se ha jugado ni rejugado nada.*
- *No se ha tocado nada congelado ni el fichero sellado.*
- *Todo lo nuevo está en `cantera/paper9/`, con rutas relativas al repositorio.*

**Antes de empezar:** no había nada en marcha. Las figuras tardaron 1 min 18 s.

**Lo nuevo:**
- `figuras_C19.py`;
- en `figuras/`, cada figura en PNG y PDF a 300 ppp, con su `.csv` de números al lado;
- este informe.

Las líneas citadas son de `cantera/paper9/` salvo las de `cuerpo_valle.py`, que es `cantera/paper8/cuerpo_valle.py`.

---

## Parte uno. La pieza por dentro

### Las filas que pone y en qué dimensión caen

La pieza de B (`cuerpo_c7.RG69VP` con `pieza_v2`) pone tres filas. Los nombres están en `pieza_v2.py:16` y la lista de las tres en `cuerpo_c7.py:28`.

| fila | qué es | reparto (cuerpo · recursos · vínculo) | dónde se pone |
|---|---|---|---|
| **R-SABER-PESO** | el peso de no saber: una pérdida | 0,1 · 0,8 · 0,1, el de la fila vieja del cinco (`C5.REPARTO_CUR`) | `cuerpo_c7.py:29` (reparto) y `:97` (fila) |
| **G-R-SABER-PESO** | el alivio de ese peso: una ganancia | el mismo, 0,1 · 0,8 · 0,1 | no lo pone la pieza: lo rehace la criatura como con toda pérdida (`cuerpo_valle.py:2229-2236`) |
| **G-SABER-PLACER** | la ilusión de ir a mirar: una ganancia | 0,1 · 0,8 · 0,1 | `cuerpo_c7.py:29-30` (reparto y ganancia) y `:98` (fila) |

**Las tres caen casi enteras (el 80 %) en recursos.** Lo saber es tratado como un recurso.

### La fórmula de cada fila (`pieza_v2.py:37-45`), con kp = 0,2 (`cuerpo_c7.py:24`) y kg = 2 × kp = 0,4

- **El peso**, en la foto de ahora y en la de todas las opciones que no son ir a mirar: `kp × motivo × N × (1 − amenaza)` (`pieza_v2.py:37`; calculado en `cuerpo_c7.py:68`).
- **El peso en la foto de una opción de ir a mirar:** `kp × motivo × (N − nuevo de esa opción) × (1 − amenaza)` (`pieza_v2.py:40-41`).
- **El alivio del peso** es lo que la foto de mirar quita del peso de ahora: `kp × motivo × nuevo × (1 − amenaza)`. Solo existe si pasa de 10⁻⁹.
- **La ilusión**, solo en la foto de una opción de ir a mirar: `kg × motivo × nuevo × (1 − amenaza)`. Vale 0 si lo nuevo es 0 o si actúa la cautela (`pieza_v2.py:44-45`).

### El «motivo» (`curiosidad_cruce.py:69-73`, llamado en `cuerpo_c7.py:63-66`)

- **De qué se lee:** de las filas de la foto de ahora, con la pieza apagada mientras se calcula (`_pz_off`, `cuerpo_c7.py:63-65`): el motivo no se lee a sí mismo.
- **Es el mayor de dos números entre 0 y 1** (`mot = max(apuro, holgura)`, `cuerpo_c7.py:66`):
  - **apuro:** lo lejos que está de su meta en recursos. Es el término de recursos de la distancia del motor, `(posición − meta)² + (tensión − meta)²`, pasado a 0-1 entre 1,35 y 4,75.
  - **holgura:** lo bien que está en conjunto. Es la distancia del motor, pasada a 0-1 al revés, entre 3,21 (0) y 1,42 (1).
  - Los cuatro números (`curiosidad_cruce.py:26`) son los percentiles 10 y 90 del C3.
- **Así que la criatura tiene ganas de mirar si le faltan recursos o si está holgada.**
- **En D,** que suma, es `motivo_suma` (`:76-79`): la pérdida neta de recursos y la «d» de la suma, pasadas a 0-1 con sus percentiles del C4.

### El terreno sin ver y lo «nuevo» de cada opción

- **«Visto»** es toda casilla que alguna vez tuvo a la vista (`cuerpo_valle.py:754-755`).
- **Lo «nuevo» de una opción** (`pieza_v1.py:45-54`, en `cuerpo_c7.py:61`): de las casillas del cuadrado que verá desde donde acaba la foto de esa opción (radio, la vista de esa parte del día), la parte que es de esa zona y nunca vista. Va de 0 a 1.
- **N** es el mayor «nuevo» de las opciones de ir a mirar que hay ese turno (`pieza_v2.py:32-34`, `cuerpo_c7.py:62`). Es lo que pesa en todas las fotos.

### Las opciones de ir a mirar y adónde van (`cuerpo_c7.py:47-61` y `:70-77`)

- **Hay dos: `mirar_salvaje` y `mirar_bosque`.**
- **El destino de cada una** es la casilla de su zona, pisable y nunca vista, más cercana andando (`pieza_v1.py:39-42`).
- **Solo existe si su primer paso es un paso válido ese turno** (`cuerpo_c7.py:57-60`), como las demás opciones de ir.
- **La criatura las valora con las demás** (comer, ir a un matorral, ir a casa…). Gana la de menor «d» del motor, como siempre.

### La cautela con la bestia

- **Cuándo actúa:** si la bestia está a la vista y la foto de la opción acaba más cerca de ella, en línea recta, que la casilla de ahora (`pieza_v1.py:60-61`, `cuerpo_c7.py:95`).
- **Qué hace en esa opción:**
  - el peso vale lo mismo que en las demás, así que no hay alivio (`pieza_v2.py:41`);
  - la ilusión vale 0 (`:45`).
- **No pone ninguna pérdida por acercarse.** Las filas de la pieza quedan iguales en esa opción que en las demás, y decide el resto de las filas (lo vio el C12).
- **Además**, todo va multiplicado por (1 − amenaza) (`cuerpo_valle.py:782-794`). La amenaza junta la bestia a menos de 5, el daño reciente y lo que la cultura dice que hiere.

### Por qué solo de día

- **Fue decisión de Manel en el prompt C7.**
- **En el código:** `_pz_contexto` no hace nada si la parte del día no es mañana ni tarde (`cuerpo_c7.py:26` y `:49`). Sin ese contexto no hay opciones de mirar (`:75`) ni filas de la pieza (`:92`).
- **De noche** la criatura duerme o vuelve a casa, y la vista es más corta.

### Qué fila del ocho sustituye

- **R-CURIOSIDAD-FRONTERA**, la curiosidad de la frontera del cinco, la que lleva A.
- **En B:**
  - vale 0 (`cuerpo_c7.py:79-80`);
  - se quita de todas las fotos (`:90`);
  - la opción `ir_frontera` no existe (`:73`).

### Qué hace A cuando explora (su `ir_frontera`) y por qué se le apaga

- **La opción** (`cuerpo_valle.py:2835-2837`): ir a la casilla pisable nunca vista más cercana, de cualquier terreno. Existe mientras quede alguna (`_front`, `:756`).
- **La fila que la empuja** es R-CURIOSIDAD-FRONTERA, una pérdida de recursos. En la regla general vale `0,2 × (1 − amenaza) × (1 − g(d)) × falta_saber` (`cuerpo_valle.py:796-800` y `:2199-2200`; k = 0,2 de `config_cuerpo_valle.json`):
  - **d** son los pasos hasta lo no visto más cercano;
  - **g** es la caída del cinco: (1 − d/24)³.
  - Una foto más cerca de lo no visto la tiene más baja, y eso da un alivio.
- **Por qué se apaga: `falta_saber`** (`cuerpo_valle.py:2316-2320`) es `1 − matorrales que conoce / los que la cultura dice que hay`.
  - Lo que dice la cultura es 2,02 por cada 100 casillas de bosque, unos 20 matorrales en este valle.
  - **En cuanto conoce unos 20 matorrales** (cuenta todos los que tiene en su memoria: bosque, salvajes y los demás), la fila vale 0 en todas las fotos y ya nada empuja a explorar, aunque quede valle sin ver.

### Las dos preguntas sueltas

- **Cuánta hambre quita cada fruta:** las tres quitan lo mismo, **35 de hambre, una comida**.
  - Una fruta de matorral del bosque, una de matorral salvaje y una fruta dulce son todas objetos «comida» (`valle/config_valle.json:648-650`, nutrición 35).
  - Al comer, el mundo quita la nutrición de su tipo, sin mirar el origen (`valle/mundo.py:806-813`).
  - El origen (bosque, dulce) solo cambia el sabor, que lo pone la criatura (`valle/mundo.py:173-174`; la nota del árbol dulce en `config_valle.json:886`: «alimenta igual»).
- **Las filas que se quitan en la felicidad «sin las filas de la pieza»** son las tres de `cuerpo_c7.PIEZA` (`cuerpo_c7.py:28`): R-SABER-PESO, G-R-SABER-PESO y G-SABER-PLACER.
  - Se quitan de las filas de la foto de ahora (`lanza_C7.py:92`; igual en `lanza_C16.py:69`).
  - De día casi siempre está el peso. La ilusión no está nunca en la foto de ahora: solo en las de mirar.

### La pieza contada en llano

1. La criatura no sabe qué hay en las partes del valle que no ha visto, y eso le pesa como una pequeña falta, sobre todo de recursos.
2. Le pesa más cuando le faltan cosas o cuando está holgada, y nada si hay peligro.
3. Cuanto más valle nuevo podría ver, más le pesa no ir.
4. Cada mañana y cada tarde se plantea dos caminos más: ir a mirar el bosque o ir a mirar la zona salvaje, hacia lo no visto más cercano de cada uno.
5. Al imaginar uno de esos caminos, siente dos cosas: que ese peso se le quitaría, y una pequeña ilusión por lo nuevo que vería.
6. Pone esas dos cosas en la balanza junto a todo lo demás que imagina (comer, guardar, la hermana, el frío, la bestia) y elige lo que la deja mejor.
7. Si con la bestia a la vista ir a mirar la acercaría a ella, ese camino no le da ni alivio ni ilusión, pero tampoco miedo de más.
8. De noche no se lo plantea.
9. A medida que ve el valle, lo nuevo se acaba y la pieza se apaga sola.
10. Sustituye a la curiosidad de antes, que se apagaba en cuanto conocía unos veinte matorrales, quedara o no valle sin ver.

---

## Parte dos. Las figuras

**El estilo y los nombres:**
- El estilo es el de las figuras del ocho, importado de `cantera/paper8/estilo_170.py` sin tocarlo (es el que usa `estilo_171.py`): letra 15, sin marco arriba ni a la derecha, rejilla gris, 300 ppp, PNG y PDF.
- **El margen** es el intervalo del 95 % del ocho: `evalua_experimento_v5.boot`, 10.000 remuestreos, sobre las 200 partidas de cada criatura (o sobre las 200 parejas, en las diferencias).
- **Los nombres de las criaturas** están en un solo sitio, `NOMBRE` en `figuras_C19.py`: «la de antes», «la curiosa», «la gemela» y «la gemela curiosa».
- **Los colores:**
  - la de antes, el azul del motor del ocho;
  - la gemela, el naranja de la suma;
  - la curiosa y la gemela curiosa, el violeta y el rosa de la misma paleta del ocho.
- **Junto a cada figura**, un `.csv` con los números que dibuja.

| figura | qué dibuja | de dónde sale cada número |
|---|---|---|
| **4.1** `fig4_1_valle_visto_es` | la parte del valle vista por cada criatura, día a día del 1 al 40, media con su margen, cuatro líneas | `dia_C7` de cada partida: al acabar cada día, las casillas vistas de cada criatura viva entre las 2 304 del valle (como `cuentas_C7`); media de la aldea por partida |
| **5.1** `fig5_1_coste_es` | izquierda: la felicidad de la aldea sin las filas de la pieza, día a día, A y B con su margen. Derecha: barras con su margen del daño en la zona salvaje por partida y de las noches fuera de casa por partida | la felicidad, del registro de `lanza_C16` (la definición de `lanza_C7.py:93-100`), por criatura y día, media de la aldea por partida; el daño y las noches, `cuentas_C7` (`dano_salvaje`, `noches_fuera`) |
| **6.1** `fig6_1_da_y_quita_es` | lo que la pieza da y quita: B − A y D − C con su margen, en seis paneles (mapa visto días 10 y 40, felicidad de la aldea sin la pieza, y los tres balances sin la pieza). Punto relleno: el margen queda a un lado del cero; hueco: lo cruza | las diferencias emparejadas por partida de `cuentas_C16` (`vista_10`, `vista_40`, `feliz_aldea_sin`, `bal_sin_*`); son los mismos números que las apuestas 2, 3, 10 y 16 y la medida e |
| **8.1** `fig8_1_sabe_y_usa_es` | en la aldea de B, tres parejas de barras con su margen: fruta salvaje recogida frente a la que se pudre en matorrales que conoce la aldea; fruta del árbol cogida frente a la perdida; el valle visto el día 10 por cada una de media frente al visto por la aldea entera | `cuentas_C7` (`rec_salvaje`, `fruta_arbol`) y `cuentas_C17` (lo podrido en matorrales conocidos, los frutos del árbol que se pierden, el mapa de cada una y el de la aldea entera el día 10) |

**Lo que no queda bien, y una propuesta:**
- **La 5.1, a la izquierda,** se lee, pero la diferencia entre A y B (−0,021 de media) es pequeña frente a cómo sube y baja la felicidad con los días, y las dos líneas casi se tapan.
- **Propongo** dibujar, en lugar de las dos líneas, la diferencia B − A día a día con su margen y la línea del cero: se vería que es negativa los primeros días y casi cero después (como la apuesta 11).
- No la he cambiado sin que lo digas.
- **Las demás** se leen bien.

## Cierre

- **Gasto:** 0 créditos de la plataforma y 0 dólares de la consola de Anthropic.
- **Procesos:** al acabar, ninguno vivo.
- **Las figuras:** abiertas en pantalla.
- **Commit:** local, sin push.
