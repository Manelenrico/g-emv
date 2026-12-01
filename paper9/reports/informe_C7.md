# Curiosidad · prompt C7 · taller pequeño: la pieza v2 en una criatura que juega

*21-22 nov 2026. Del chat de la curiosidad, no del ocho.*

**Antes de empezar.**
- No había nada del ocho en marcha: ningún proceso de Python.
- **Semillas:** 30201-30210. La última usada en todos los sellados y talleres era la 30200; lo miré en todas las carpetas de partidas.
- **Tiempo:**
  - calculé unas 6 h 15 min para las 200 partidas y unas 7 h en total;
  - el taller tardó 6 h 32 min (de las 21:28 a las 4:00), porque durante casi una hora rejugué a la vez las dos partidas del GIF; cada partida tardó de media 1 115 segundos, con diez a la vez;
  - antes fue el C6b (23 minutos de rejugada, `informe_C6b.md`).
- **No se ha sellado nada. No hay push. No se ha tocado `cantera/paper8`, ninguna clase existente, el mundo ni `motor/model.py`.** Todo lo nuevo está en `cantera/paper9/`, en ficheros nuevos, con una clase hija e interruptor.
- No se ha editado ningún fichero existente salvo una línea en `STATUS.md`. No se ha usado la clave.

**Las cuatro criaturas:**
- **A**: RG69r+voz, sin tocar.
- **B**: la hija de A con la pieza (W1, con el motor).
- **C**: S69+voz, la gemela del ocho que suma, sin tocar.
- **D**: la hija de C con la pieza y el motivo de la suma (como W2).

La pieza va con kp = 0,2 y kg = 0,4, sin la fila vieja y sin ir_frontera, y con las dos opciones de ir a mirar.

## Las tres comprobaciones

1. **B y D apagadas, frente a A y C selladas (sequía 30161, 40 días): idénticas, línea a línea, las dos.** B tardó 694 segundos y D, 675.
2. **B y D encendidas, la primera decisión de día de cada criatura, frente a la ganadora del C6** (W1 kp = 0,2 para B y W2 para D): **coincidía en 3 de 8 en B y en 6 de 8 en D. Paré y se lo dije a Manel.**
   - **La causa:**
     - la valoración es la misma: en las 16 criaturas, la ganadora del C6 tiene en B y D el mismo valor, a 9 decimales;
     - todas las diferencias eran empates exactos;
     - la criatura que juega los deshace con su regla, que hace ganar a quedarse; la sombra del C6, con lo que A eligió en la partida sellada.
   - Manel pidió rehacer la cuenta del C6 con el desempate de la criatura. Está en `informe_C6b.md`.
     - Solo 64 de 499 338 decisiones de día cambian de ganadora, 50 de ellas en el turno 0, que es justo el que mira esta comprobación.
     - El kp más pequeño que cumple sigue siendo 0,2.
   - Así que, como pidió Manel, la comprobación dos se da por buena en la valoración, y las diferencias quedan explicadas por el desempate.
3. **Una prueba de B de 2 días (normal 30201): corre, en 31 segundos, y elige ir a mirar el bosque.**

## Lo que he tenido que decidir yo (o Manel, donde se dice)

1. **La pieza va en todo (Manel):** sus filas son filas de la criatura. La criatura decide, se expresa, llama, oye y mide su felicidad con ellas.
   - El peso entra antes del alivio, así que la criatura le pone su alivio (G-R-SABER-PESO) como a toda pérdida (`cuerpo_valle.py:2225-2236`), igual que en el C6.
   - El motivo se sigue calculando sin el peso dentro: con las filas de la foto de ahora, con la pieza apagada mientras se calcula.
2. **Solo de día (Manel):** las opciones de ir a mirar y las filas de la pieza existen solo por la mañana y por la tarde. La fila vieja y ir_frontera no existen en B y D a ninguna hora.
3. **Las opciones de ir a mirar se construyen como en el C5:** un «ir» hacia la casilla pisable nunca vista más cercana de esa zona. Solo existen si su primer paso es un paso válido de ese turno, como las demás opciones de ir.
4. **Los empates (Manel, tras el C6b):** B y D los deshacen con la regla de la criatura, que en un empate exacto hace ganar a quedarse.
5. **La felicidad, de las dos maneras (Manel):**
   - como la mide el ocho, de `criaturas.jsonl`: en B y D lleva la pieza dentro, porque es su foto de ahora;
   - sin las filas de la pieza, contada turno a turno en el lanzador.

   La de aquí con la pieza y la del ocho difieren muy poco: de media 0,00002 y como mucho 0,00009. No he averiguado de dónde sale esa diferencia.
6. **Las definiciones de las cuentas** (están en la cabecera de `cuentas_C7.py`):
   - **matorrales conocidos:** los que la criatura tiene en su memoria de matorrales al acabar el día, en media por criatura viva;
   - **parte del mapa vista:** sus casillas vistas entre las del valle;
   - **el árbol:** como en `analiza_arbol_v50` del ocho;
   - **comida por origen:** por la casilla del matorral; la del suelo va aparte;
   - **daño en la zona salvaje:** toda la vida que baja estando en una casilla salvaje, sea por el terreno o por otra cosa;
   - **lejos de la hermana:** a más de 7 casillas, el alcance medio de la voz;
   - **ir a mirar en A y C:** su ir_frontera, solo de referencia.
7. **El intervalo es el del ocho** (`evalua_experimento_v5.boot`): diferencias emparejadas por semilla, 10 000 remuestras, 95 %.
8. **El GIF** sale de los datos, con matplotlib:
   - es la sequía 30201, días 9-16, A y B lado a lado, una foto cada 20 turnos;
   - «conoce» quiere decir «ha visto alguna vez», lo mismo que usa «nuevo»; el color de cada casilla dice cuántas criaturas la conocen;
   - rejugué las dos partidas enteras, de 40 días, porque el orden de juego depende de cuántos días dura la partida: la rejugada de 16 días ya salía distinta en el turno 0;
   - las dos de 40 días salen idénticas, línea a línea, a las del taller.

## Lo que no se ha podido hacer, o se ha hecho a medias

- En el C6b, cuando la criatura sortearía un empate (sin quedarse), se sigue tomando lo de la partida sellada: el sorteo no se puede rehacer a la sombra.
- La comida podrida es la del mundo entero, por partida, no la de cada criatura.

## Lo que sale

**La regla: pasa el taller.**
- **Sabe más:** los matorrales salvajes conocidos al día 10, B − A, en las 50 parejas, dan +0,88 [0,69, 1,09] (de 1,03 a 1,91 por criatura).
- **No hace daño:** las vivas al acabar, B − A, dan +0,06 [−0,22, 0,34] en las 50 parejas, y +0,40 [−0,10, 0,90] en las 20 de la sequía y la sequía dura. Ningún intervalo queda entero por debajo de cero.

**Lo que más se mueve, B frente a A** (en las 50 parejas):
- **Saber:**
  - parte del mapa vista al día 10: de 0,483 a 0,598;
  - matorrales del bosque conocidos al día 10: +1,74;
  - criaturas que ven el árbol dulce: +0,50 por partida;
  - fruta del árbol: +3,0 por partida.
- **Comida:**
  - recoge más en el bosque (+10) y en la zona salvaje (+8);
  - come +18 [−0,2, 38,7];
  - el hambre media no cambia.
- **Coste:**
  - el daño en la zona salvaje es el doble: de 97 a 193 de vida por partida;
  - el terreno la hiere más a menudo: de 11,9 a 25,6 veces por partida;
  - usa 2,2 medicinas más;
  - pasa 3,5 noches más fuera de casa;
  - está lejos de la hermana un poco más: del 13,1 % al 15,8 % del día;
  - los golpes de la bestia no cambian.
- **Felicidad:**
  - la de la aldea baja: −0,024 [−0,037, −0,010] como la mide el ocho, y −0,018 [−0,031, −0,004] sin las filas de la pieza;
  - la de la peor parada baja algo, pero su intervalo cruza el cero.
- **Las llamadas suben mucho:** de 7 926 a 13 649 por partida (+72 %), en los cinco mundos.
  - La pieza cambia la fuerza que se expresa en 53 652 criaturas-turno de B, de casi 6 millones, y casi siempre hacia recursos.
  - El peso cambia el signo del balance de recursos en 31 870.
  - La voz de ir a casa suena igual en las dos.
- **La curiosidad misma:**
  - ir a mirar es poco: el 0,3 % de las decisiones de día de B;
  - es el 1 % en los días 1-5 y baja al 0,1 % al final, a la vez que N, que va de 0,37 a 0,16;
  - en la sequía, B mira más durante la escasez (0,5 %) que antes y después (0,2 %); en la sequía dura, no.
- **Con la bestia a la vista ganan 15 viajes de ir a mirar que acaban más cerca de ella:** 6 de B y 9 de D, todos en el mundo de las bestias que crían. En el C6, a la sombra, no ganaba ninguno.
  - En 13 de los 15, el «nuevo» de la opción era 0.
  - La cautela quita el alivio y el placer, pero no impide que la opción gane por lo demás.
  - En A y C ganan 5 ir_frontera así.

**D frente a C** se mueve en la misma dirección, pero menos:
- matorrales salvajes al día 10: +0,53;
- mapa visto: +0,046;
- daño en la zona salvaje: +65;
- la felicidad no baja: +0,008 [−0,011, 0,027].

**B frente a D:** B sabe más, recoge más, come más y tiene menos hambre. Tiene más vivas en la sequía dura (+1,2 [0,5, 1,9]) y es menos feliz.

**Gasto:** 0 créditos de la plataforma y 0 dólares de la consola.

**Ficheros nuevos** (en `cantera/paper9/`):
- `cuerpo_c7.py`, `lanza_C7.py`, `cuentas_C7.py`, `gif_C7.py` y este informe;
- en `salida/`: `cuentas_C7.md`, `regla_C7.json`, `puerta_C7.json`, `prueba_C7.json` y `taller_C7.json`.

**Fuera del commit:**
- las partidas: `partidas_C7/` (1,7 GB), `partidas_C7_puerta/`, `partidas_C7_prueba/` y `partidas_C7_gif/`;
- los registros `salida/*_C7*.log`;
- el GIF, `salida/gif_C7_sequia_30201.gif`: el `.gitignore` del proyecto deja fuera los GIF, y no lo he forzado. Se rehace con `python3 gif_C7.py juega` y `python3 gif_C7.py dibuja`.

**Órdenes sueltas, declaradas:**
- dos programas de depuración para la comprobación dos, en la carpeta de trabajo temporal (`dbg/dbg_C7.py` y `dbg/dbg_C6.py`, con sus partidas);
- una prueba de las cuentas por partida en dos partidas acabadas (borré su caché);
- sacar dos fotogramas del GIF a PNG para mirarlos;
- borrar mi rejugada del GIF de 16 días;
- pegar las tablas en el informe.

# Las tablas

Partidas leídas: 200 de 200.

## Uno. La vida


#### Vivas al acabar (de 8)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 8,00 | 7,90 | 8,00 | 8,00 | -0,10 [-0,30, 0,00] | 0,00 [0,00, 0,00] | -0,10 [-0,30, 0,00] |
| normal | 7,90 | 7,90 | 8,00 | 8,00 | 0,00 [-0,30, 0,30] | 0,00 [0,00, 0,00] | -0,10 [-0,30, 0,00] |
| sequía | 7,50 | 7,80 | 7,80 | 7,80 | 0,30 [-0,30, 1,00] | 0,00 [-0,40, 0,40] | 0,00 [-0,30, 0,30] |
| sequía dura | 4,00 | 4,50 | 3,40 | 3,30 | 0,50 [-0,20, 1,30] | -0,10 [-0,80, 0,60] | 1,20 [0,50, 1,90] |
| bestias que crían | 6,80 | 6,40 | 5,80 | 6,20 | -0,40 [-1,20, 0,40] | 0,40 [-0,50, 1,30] | 0,20 [-0,70, 1,10] |
| **las cinco** | 6,84 | 6,90 | 6,60 | 6,66 | 0,06 [-0,22, 0,34] | 0,06 [-0,18, 0,32] | 0,24 [-0,02, 0,52] |

Las dos sequías juntas (20 parejas): B − A 0,40 [-0,10, 0,90]; D − C -0,05 [-0,45, 0,35]; B − D 0,60 [0,20, 1,05].


#### Muertes por causa (todas las partidas de cada mundo)

| mundo | criatura | bestia | hambre | terreno | total |
|---|---|---|---|---|---|
| abundancia | A | 0 | 0 | 0 | 0 |
| abundancia | B | 1 | 0 | 0 | 1 |
| abundancia | C | 0 | 0 | 0 | 0 |
| abundancia | D | 0 | 0 | 0 | 0 |
| normal | A | 1 | 0 | 0 | 1 |
| normal | B | 1 | 0 | 0 | 1 |
| normal | C | 0 | 0 | 0 | 0 |
| normal | D | 0 | 0 | 0 | 0 |
| sequía | A | 4 | 1 | 0 | 5 |
| sequía | B | 2 | 0 | 0 | 2 |
| sequía | C | 0 | 2 | 0 | 2 |
| sequía | D | 0 | 2 | 0 | 2 |
| sequía dura | A | 3 | 37 | 0 | 40 |
| sequía dura | B | 1 | 34 | 0 | 35 |
| sequía dura | C | 0 | 46 | 0 | 46 |
| sequía dura | D | 0 | 46 | 1 | 47 |
| bestias que crían | A | 6 | 5 | 1 | 12 |
| bestias que crían | B | 13 | 3 | 0 | 16 |
| bestias que crían | C | 15 | 7 | 0 | 22 |
| bestias que crían | D | 14 | 4 | 0 | 18 |
| **las cinco** | A | 14 | 43 | 1 | 58 |
| **las cinco** | B | 18 | 37 | 0 | 55 |
| **las cinco** | C | 15 | 55 | 0 | 70 |
| **las cinco** | D | 14 | 52 | 1 | 67 |

#### Felicidad de la aldea, como la mide el ocho (en B y D, con la pieza dentro)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,925 | 0,877 | 0,900 | 0,902 | -0,049 [-0,072, -0,028] | 0,002 [-0,014, 0,016] | -0,025 [-0,043, -0,010] |
| normal | 0,788 | 0,763 | 0,786 | 0,806 | -0,025 [-0,048, -0,002] | 0,020 [0,002, 0,041] | -0,043 [-0,079, -0,010] |
| sequía | 0,714 | 0,682 | 0,686 | 0,703 | -0,033 [-0,059, -0,008] | 0,017 [-0,003, 0,038] | -0,022 [-0,047, 0,007] |
| sequía dura | 0,431 | 0,413 | 0,437 | 0,447 | -0,018 [-0,040, 0,001] | 0,010 [-0,042, 0,065] | -0,033 [-0,092, 0,019] |
| bestias que crían | 0,499 | 0,506 | 0,490 | 0,483 | 0,007 [-0,036, 0,047] | -0,008 [-0,079, 0,060] | 0,023 [-0,014, 0,065] |
| **las cinco** | 0,672 | 0,648 | 0,660 | 0,668 | -0,024 [-0,037, -0,010] | 0,008 [-0,011, 0,027] | -0,020 [-0,038, -0,002] |

#### Felicidad de la peor parada, como la mide el ocho

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,870 | 0,763 | 0,833 | 0,829 | -0,108 [-0,200, -0,038] | -0,004 [-0,047, 0,040] | -0,066 [-0,136, -0,005] |
| normal | 0,591 | 0,639 | 0,662 | 0,701 | 0,049 [-0,034, 0,167] | 0,038 [0,001, 0,079] | -0,061 [-0,104, -0,019] |
| sequía | 0,501 | 0,444 | 0,544 | 0,565 | -0,056 [-0,165, 0,084] | 0,021 [-0,077, 0,127] | -0,121 [-0,210, -0,035] |
| sequía dura | 0,151 | 0,163 | 0,165 | 0,170 | 0,012 [-0,019, 0,038] | 0,005 [-0,020, 0,031] | -0,007 [-0,035, 0,020] |
| bestias que crían | 0,322 | 0,285 | 0,262 | 0,294 | -0,038 [-0,100, 0,034] | 0,032 [-0,026, 0,090] | -0,009 [-0,096, 0,073] |
| **las cinco** | 0,487 | 0,459 | 0,493 | 0,512 | -0,028 [-0,069, 0,015] | 0,018 [-0,008, 0,046] | -0,053 [-0,085, -0,022] |

#### Felicidad de la aldea sin las filas de la pieza (en A y C, la misma del ocho)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,925 | 0,880 | 0,900 | 0,910 | -0,045 [-0,068, -0,025] | 0,009 [-0,006, 0,023] | -0,029 [-0,046, -0,014] |
| normal | 0,788 | 0,770 | 0,786 | 0,816 | -0,018 [-0,042, 0,005] | 0,030 [0,013, 0,049] | -0,046 [-0,082, -0,014] |
| sequía | 0,714 | 0,687 | 0,686 | 0,715 | -0,028 [-0,054, -0,003] | 0,029 [0,009, 0,049] | -0,028 [-0,054, 0,000] |
| sequía dura | 0,431 | 0,419 | 0,437 | 0,453 | -0,012 [-0,033, 0,007] | 0,016 [-0,036, 0,072] | -0,034 [-0,094, 0,019] |
| bestias que crían | 0,499 | 0,513 | 0,490 | 0,492 | 0,013 [-0,029, 0,053] | 0,002 [-0,070, 0,070] | 0,020 [-0,017, 0,061] |
| **las cinco** | 0,672 | 0,654 | 0,660 | 0,677 | -0,018 [-0,031, -0,004] | 0,017 [-0,002, 0,036] | -0,023 [-0,041, -0,006] |

#### Felicidad de la peor parada sin las filas de la pieza

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,870 | 0,768 | 0,833 | 0,843 | -0,103 [-0,193, -0,033] | 0,010 [-0,032, 0,053] | -0,075 [-0,144, -0,016] |
| normal | 0,591 | 0,645 | 0,662 | 0,714 | 0,054 [-0,029, 0,172] | 0,052 [0,016, 0,090] | -0,069 [-0,112, -0,027] |
| sequía | 0,501 | 0,450 | 0,544 | 0,578 | -0,051 [-0,160, 0,090] | 0,035 [-0,065, 0,141] | -0,129 [-0,220, -0,041] |
| sequía dura | 0,151 | 0,166 | 0,165 | 0,173 | 0,015 [-0,016, 0,042] | 0,009 [-0,016, 0,034] | -0,007 [-0,034, 0,019] |
| bestias que crían | 0,322 | 0,291 | 0,262 | 0,301 | -0,032 [-0,096, 0,042] | 0,039 [-0,019, 0,097] | -0,011 [-0,100, 0,074] |
| **las cinco** | 0,487 | 0,464 | 0,493 | 0,522 | -0,023 [-0,064, 0,020] | 0,029 [0,002, 0,057] | -0,058 [-0,091, -0,027] |
## Dos. El saber


#### Matorrales del bosque conocidos por criatura, día 3

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 9,44 | 9,29 | 9,09 | 7,76 | -0,15 [-1,05, 0,79] | -1,32 [-2,31, -0,10] | 1,52 [0,30, 2,65] |
| normal | 9,86 | 9,10 | 8,91 | 8,24 | -0,76 [-1,61, 0,07] | -0,68 [-2,14, 0,78] | 0,86 [-0,07, 1,88] |
| sequía | 9,44 | 9,29 | 9,09 | 7,76 | -0,15 [-1,05, 0,79] | -1,32 [-2,31, -0,10] | 1,52 [0,30, 2,65] |
| sequía dura | 9,89 | 10,03 | 8,86 | 8,47 | 0,14 [-1,09, 1,41] | -0,39 [-1,64, 0,91] | 1,55 [0,71, 2,36] |
| bestias que crían | 9,95 | 10,26 | 8,32 | 9,15 | 0,31 [-0,74, 1,62] | 0,82 [-0,82, 2,51] | 1,11 [0,28, 1,90] |
| **las cinco** | 9,71 | 9,59 | 8,86 | 8,28 | -0,12 [-0,58, 0,38] | -0,58 [-1,21, 0,08] | 1,31 [0,86, 1,78] |

#### Matorrales salvajes conocidos por criatura, día 3

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,31 | 0,59 | 0,39 | 0,45 | 0,28 [-0,10, 0,66] | 0,06 [-0,38, 0,49] | 0,14 [-0,30, 0,57] |
| normal | 0,41 | 0,61 | 0,35 | 0,60 | 0,20 [-0,14, 0,50] | 0,25 [-0,05, 0,56] | 0,01 [-0,28, 0,30] |
| sequía | 0,31 | 0,59 | 0,39 | 0,45 | 0,28 [-0,10, 0,66] | 0,06 [-0,38, 0,49] | 0,14 [-0,30, 0,57] |
| sequía dura | 0,42 | 0,94 | 0,39 | 0,61 | 0,51 [0,11, 0,90] | 0,23 [-0,21, 0,61] | 0,33 [-0,05, 0,78] |
| bestias que crían | 0,36 | 0,48 | 0,24 | 0,40 | 0,12 [-0,21, 0,42] | 0,16 [-0,15, 0,45] | 0,08 [-0,15, 0,33] |
| **las cinco** | 0,36 | 0,64 | 0,35 | 0,50 | 0,28 [0,11, 0,44] | 0,15 [-0,02, 0,33] | 0,14 [-0,03, 0,32] |

#### Matorrales del bosque conocidos por criatura, día 10

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 11,54 | 13,72 | 11,64 | 11,47 | 2,19 [0,68, 3,70] | -0,16 [-1,76, 1,23] | 2,25 [0,91, 3,61] |
| normal | 14,36 | 15,26 | 13,09 | 12,50 | 0,91 [-0,07, 1,82] | -0,59 [-2,26, 1,05] | 2,76 [1,48, 4,16] |
| sequía | 12,56 | 14,28 | 12,38 | 11,97 | 1,72 [0,60, 2,84] | -0,40 [-1,71, 0,86] | 2,30 [1,19, 3,41] |
| sequía dura | 15,30 | 17,40 | 13,89 | 14,75 | 2,10 [0,46, 3,55] | 0,86 [-0,40, 2,06] | 2,65 [0,99, 4,11] |
| bestias que crían | 15,06 | 16,87 | 13,50 | 14,59 | 1,81 [0,71, 2,81] | 1,09 [-0,84, 2,95] | 2,29 [0,82, 3,73] |
| **las cinco** | 13,76 | 15,51 | 12,90 | 13,06 | 1,74 [1,16, 2,32] | 0,16 [-0,57, 0,88] | 2,45 [1,82, 3,06] |

#### Matorrales salvajes conocidos por criatura, día 10

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,65 | 1,36 | 0,41 | 0,96 | 0,71 [0,34, 1,09] | 0,55 [0,26, 0,81] | 0,40 [-0,04, 0,80] |
| normal | 1,21 | 1,96 | 0,69 | 1,44 | 0,75 [0,41, 1,09] | 0,75 [0,36, 1,12] | 0,53 [0,11, 0,96] |
| sequía | 0,94 | 1,36 | 0,81 | 1,04 | 0,42 [0,15, 0,74] | 0,23 [-0,14, 0,59] | 0,33 [0,03, 0,61] |
| sequía dura | 1,16 | 2,61 | 0,97 | 1,66 | 1,45 [0,91, 2,05] | 0,69 [0,35, 1,02] | 0,95 [0,35, 1,54] |
| bestias que crían | 1,18 | 2,25 | 0,90 | 1,33 | 1,07 [0,75, 1,40] | 0,43 [-0,02, 0,84] | 0,92 [0,37, 1,54] |
| **las cinco** | 1,03 | 1,91 | 0,76 | 1,29 | 0,88 [0,69, 1,09] | 0,53 [0,36, 0,70] | 0,62 [0,40, 0,85] |

#### Matorrales del bosque conocidos por criatura, día 40

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 14,88 | 17,63 | 14,69 | 14,81 | 2,76 [1,29, 3,93] | 0,12 [-1,01, 1,12] | 2,82 [1,45, 4,24] |
| normal | 18,24 | 20,16 | 16,00 | 17,01 | 1,92 [1,13, 2,76] | 1,01 [0,25, 1,80] | 3,15 [2,42, 3,92] |
| sequía | 19,61 | 20,74 | 18,26 | 18,39 | 1,13 [0,62, 1,70] | 0,13 [-0,49, 0,71] | 2,35 [1,58, 3,14] |
| sequía dura | 20,70 | 20,88 | 20,27 | 19,80 | 0,17 [-0,07, 0,45] | -0,48 [-1,14, 0,12] | 1,08 [0,42, 1,88] |
| bestias que crían | 20,15 | 20,76 | 18,76 | 18,62 | 0,61 [0,18, 1,10] | -0,14 [-1,54, 1,31] | 2,14 [1,42, 3,07] |
| **las cinco** | 18,72 | 20,03 | 17,60 | 17,73 | 1,32 [0,89, 1,76] | 0,13 [-0,32, 0,58] | 2,31 [1,84, 2,78] |

#### Matorrales salvajes conocidos por criatura, día 40

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 1,24 | 2,43 | 0,82 | 1,61 | 1,20 [0,76, 1,64] | 0,79 [0,31, 1,20] | 0,82 [0,34, 1,28] |
| normal | 2,38 | 3,43 | 1,32 | 2,11 | 1,05 [0,70, 1,43] | 0,79 [0,46, 1,11] | 1,32 [0,74, 1,85] |
| sequía | 2,70 | 3,86 | 1,96 | 2,59 | 1,16 [0,66, 1,56] | 0,64 [0,29, 0,99] | 1,27 [0,93, 1,63] |
| sequía dura | 3,59 | 4,02 | 2,49 | 3,34 | 0,43 [-0,05, 0,86] | 0,85 [0,39, 1,38] | 0,68 [0,23, 1,08] |
| bestias que crían | 3,06 | 3,91 | 2,32 | 2,86 | 0,85 [0,63, 1,08] | 0,54 [-0,02, 1,19] | 1,05 [0,71, 1,37] |
| **las cinco** | 2,60 | 3,53 | 1,78 | 2,50 | 0,94 [0,74, 1,13] | 0,72 [0,52, 0,93] | 1,03 [0,82, 1,23] |

#### Parte del mapa vista por criatura, día 10

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,402 | 0,513 | 0,385 | 0,423 | 0,111 [0,071, 0,153] | 0,038 [-0,012, 0,084] | 0,091 [0,046, 0,131] |
| normal | 0,496 | 0,597 | 0,450 | 0,475 | 0,101 [0,072, 0,128] | 0,025 [-0,021, 0,072] | 0,121 [0,083, 0,162] |
| sequía | 0,441 | 0,543 | 0,413 | 0,449 | 0,102 [0,075, 0,129] | 0,036 [-0,008, 0,076] | 0,094 [0,057, 0,130] |
| sequía dura | 0,555 | 0,686 | 0,476 | 0,535 | 0,130 [0,090, 0,166] | 0,059 [0,029, 0,089] | 0,150 [0,088, 0,209] |
| bestias que crían | 0,521 | 0,651 | 0,456 | 0,526 | 0,129 [0,091, 0,162] | 0,070 [0,011, 0,129] | 0,125 [0,068, 0,179] |
| **las cinco** | 0,483 | 0,598 | 0,436 | 0,482 | 0,115 [0,099, 0,130] | 0,046 [0,024, 0,067] | 0,116 [0,094, 0,138] |

#### Parte del mapa vista por criatura, día 40

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,526 | 0,695 | 0,494 | 0,566 | 0,169 [0,128, 0,203] | 0,072 [0,039, 0,107] | 0,129 [0,079, 0,182] |
| normal | 0,687 | 0,842 | 0,567 | 0,647 | 0,156 [0,113, 0,200] | 0,080 [0,051, 0,109] | 0,195 [0,154, 0,236] |
| sequía | 0,776 | 0,898 | 0,669 | 0,726 | 0,123 [0,098, 0,147] | 0,057 [0,027, 0,088] | 0,172 [0,138, 0,205] |
| sequía dura | 0,852 | 0,913 | 0,782 | 0,817 | 0,061 [0,037, 0,084] | 0,035 [-0,002, 0,073] | 0,096 [0,061, 0,134] |
| bestias que crían | 0,819 | 0,896 | 0,709 | 0,733 | 0,077 [0,050, 0,111] | 0,023 [-0,033, 0,087] | 0,163 [0,129, 0,199] |
| **las cinco** | 0,732 | 0,849 | 0,644 | 0,698 | 0,117 [0,099, 0,136] | 0,053 [0,035, 0,072] | 0,151 [0,130, 0,171] |

#### Criaturas que ven el árbol dulce alguna vez

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,10 | 0,20 | 0,00 | 0,20 | 0,10 [-0,30, 0,60] | 0,20 [0,00, 0,60] | 0,00 [-0,60, 0,60] |
| normal | 0,30 | 0,60 | 0,00 | 0,50 | 0,30 [-0,30, 1,00] | 0,50 [0,00, 1,20] | 0,10 [-0,50, 0,50] |
| sequía | 0,80 | 1,30 | 0,30 | 0,60 | 0,50 [-0,50, 1,40] | 0,30 [-0,40, 1,00] | 0,70 [0,00, 1,30] |
| sequía dura | 0,40 | 1,10 | 0,50 | 0,20 | 0,70 [0,00, 1,50] | -0,30 [-1,20, 0,40] | 0,90 [0,10, 1,80] |
| bestias que crían | 0,30 | 1,20 | 0,00 | 0,50 | 0,90 [0,40, 1,50] | 0,50 [0,00, 1,00] | 0,70 [0,10, 1,30] |
| **las cinco** | 0,38 | 0,88 | 0,16 | 0,40 | 0,50 [0,18, 0,82] | 0,24 [-0,06, 0,54] | 0,48 [0,18, 0,78] |

#### Veces que lo ven (entradas a la vista, todas las criaturas)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,1 | 0,2 | 0,0 | 0,7 | 0,1 [-0,3, 0,6] | 0,7 [0,0, 2,1] | -0,5 [-2,1, 0,6] |
| normal | 0,4 | 1,4 | 0,0 | 0,6 | 1,0 [-0,5, 3,2] | 0,6 [0,0, 1,6] | 0,8 [-0,4, 2,4] |
| sequía | 1,9 | 3,3 | 0,9 | 2,1 | 1,4 [-0,7, 3,4] | 1,2 [-1,3, 3,8] | 1,2 [-1,0, 3,3] |
| sequía dura | 1,4 | 3,2 | 1,6 | 0,3 | 1,8 [-1,4, 5,1] | -1,3 [-4,3, 0,6] | 2,9 [0,3, 5,7] |
| bestias que crían | 0,4 | 2,8 | 0,0 | 1,2 | 2,4 [0,8, 4,2] | 1,2 [0,0, 2,7] | 1,6 [0,1, 3,3] |
| **las cinco** | 0,8 | 2,2 | 0,5 | 1,0 | 1,3 [0,4, 2,3] | 0,5 [-0,4, 1,3] | 1,2 [0,3, 2,2] |

#### Fruta del árbol recogida

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,0 | 0,6 | 0,0 | 3,1 | 0,6 [0,0, 1,8] | 3,1 [0,0, 9,3] | -2,5 [-9,3, 1,8] |
| normal | 0,2 | 1,8 | 0,0 | 1,6 | 1,6 [-0,4, 5,0] | 1,6 [0,0, 4,0] | 0,2 [-1,6, 1,9] |
| sequía | 5,3 | 5,1 | 1,2 | 3,8 | -0,2 [-5,9, 4,8] | 2,6 [-2,2, 8,1] | 1,3 [-4,1, 6,5] |
| sequía dura | 1,7 | 9,4 | 4,4 | 0,9 | 7,7 [0,6, 15,3] | -3,5 [-11,4, 1,8] | 8,5 [0,7, 16,7] |
| bestias que crían | 0,0 | 5,4 | 0,0 | 1,7 | 5,4 [1,2, 10,6] | 1,7 [0,0, 4,4] | 3,7 [1,2, 6,7] |
| **las cinco** | 1,4 | 4,5 | 1,1 | 2,2 | 3,0 [0,8, 5,4] | 1,1 [-1,3, 3,4] | 2,2 [-0,4, 4,8] |
## Tres. La comida


#### Comida recogida: huerto (por partida)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 1242,3 | 1231,3 | 1239,5 | 1224,8 | -11,0 [-20,7, -0,8] | -14,7 [-29,8, -0,1] | 6,5 [-6,6, 17,2] |
| normal | 980,3 | 985,4 | 974,8 | 990,8 | 5,1 [-5,9, 19,4] | 16,0 [4,2, 28,7] | -5,4 [-17,2, 7,7] |
| sequía | 957,6 | 966,0 | 963,4 | 963,9 | 8,4 [-10,9, 34,8] | 0,5 [-16,5, 19,2] | 2,1 [-8,8, 14,6] |
| sequía dura | 601,5 | 632,6 | 534,9 | 556,6 | 31,1 [-11,3, 73,7] | 21,7 [-32,6, 77,0] | 76,0 [28,7, 122,2] |
| bestias que crían | 798,0 | 807,7 | 770,5 | 784,5 | 9,7 [-5,3, 26,0] | 14,0 [-2,1, 30,2] | 23,2 [0,2, 48,3] |
| **las cinco** | 915,9 | 924,6 | 896,6 | 904,1 | 8,7 [-2,3, 20,9] | 7,5 [-5,5, 20,8] | 20,5 [7,6, 35,2] |

#### Comida recogida: bosque (por partida)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 154,7 | 171,9 | 135,2 | 135,4 | 17,2 [6,1, 27,9] | 0,2 [-12,8, 14,0] | 36,5 [23,7, 50,7] |
| normal | 207,7 | 216,4 | 164,6 | 158,1 | 8,7 [-0,3, 17,1] | -6,5 [-13,0, -0,4] | 58,3 [42,1, 74,7] |
| sequía | 191,6 | 206,5 | 169,0 | 165,7 | 14,9 [-1,3, 32,6] | -3,3 [-7,5, 0,5] | 40,8 [27,1, 54,9] |
| sequía dura | 126,9 | 148,1 | 115,2 | 103,9 | 21,2 [0,7, 38,5] | -11,3 [-25,0, -0,6] | 44,2 [28,3, 60,4] |
| bestias que crían | 259,8 | 249,0 | 182,2 | 199,5 | -10,8 [-22,8, 2,2] | 17,3 [1,1, 35,2] | 49,5 [31,8, 69,2] |
| **las cinco** | 188,1 | 198,4 | 153,2 | 152,5 | 10,2 [3,3, 17,3] | -0,7 [-6,5, 5,3] | 45,9 [38,5, 53,5] |

#### Comida recogida: zona salvaje (por partida)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 6,0 | 12,7 | 3,2 | 5,5 | 6,7 [2,6, 10,8] | 2,3 [-1,7, 5,6] | 7,2 [1,8, 13,0] |
| normal | 19,3 | 28,1 | 10,1 | 10,0 | 8,8 [4,8, 12,9] | -0,1 [-4,6, 3,4] | 18,1 [10,1, 25,6] |
| sequía | 20,7 | 33,4 | 10,3 | 14,6 | 12,7 [8,4, 16,7] | 4,3 [-0,4, 9,0] | 18,8 [11,6, 26,5] |
| sequía dura | 17,4 | 23,2 | 14,0 | 13,1 | 5,8 [0,5, 12,1] | -0,9 [-9,1, 5,3] | 10,1 [5,9, 14,9] |
| bestias que crían | 31,6 | 38,5 | 14,5 | 19,4 | 6,9 [2,0, 11,7] | 4,9 [0,4, 10,1] | 19,1 [12,7, 26,8] |
| **las cinco** | 19,0 | 27,2 | 10,4 | 12,5 | 8,2 [6,0, 10,4] | 2,1 [-0,4, 4,3] | 14,7 [11,5, 18,0] |

#### Comida recogida: árbol (por partida)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,0 | 0,6 | 0,0 | 3,1 | 0,6 [0,0, 1,8] | 3,1 [0,0, 9,3] | -2,5 [-9,3, 1,8] |
| normal | 0,2 | 1,8 | 0,0 | 1,6 | 1,6 [-0,4, 5,0] | 1,6 [0,0, 4,0] | 0,2 [-1,6, 1,9] |
| sequía | 5,3 | 5,1 | 1,2 | 3,8 | -0,2 [-5,9, 4,8] | 2,6 [-2,2, 8,1] | 1,3 [-4,1, 6,5] |
| sequía dura | 1,7 | 9,4 | 4,4 | 0,9 | 7,7 [0,6, 15,3] | -3,5 [-11,4, 1,8] | 8,5 [0,7, 16,7] |
| bestias que crían | 0,0 | 5,4 | 0,0 | 1,7 | 5,4 [1,2, 10,6] | 1,7 [0,0, 4,4] | 3,7 [1,2, 6,7] |
| **las cinco** | 1,4 | 4,5 | 1,1 | 2,2 | 3,0 [0,8, 5,4] | 1,1 [-1,3, 3,4] | 2,2 [-0,4, 4,8] |

#### Comida recogida: del suelo (aparte) (por partida)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 116,7 | 122,5 | 104,7 | 77,0 | 5,8 [-35,0, 35,1] | -27,7 [-58,3, 0,1] | 45,5 [29,3, 61,2] |
| normal | 87,0 | 116,9 | 77,7 | 77,3 | 29,9 [17,0, 41,8] | -0,4 [-22,5, 19,2] | 39,6 [24,7, 54,4] |
| sequía | 93,7 | 94,7 | 73,2 | 75,6 | 1,0 [-39,5, 28,9] | 2,4 [-9,5, 14,0] | 19,1 [5,5, 35,6] |
| sequía dura | 54,0 | 62,0 | 58,3 | 48,4 | 8,0 [-4,6, 19,9] | -9,9 [-27,6, 5,2] | 13,6 [-6,9, 37,4] |
| bestias que crían | 89,1 | 93,8 | 89,6 | 59,4 | 4,7 [-16,9, 23,7] | -30,2 [-78,5, 2,1] | 34,4 [24,2, 43,8] |
| **las cinco** | 88,1 | 98,0 | 80,7 | 67,5 | 9,9 [-2,7, 20,6] | -13,2 [-26,6, -1,8] | 30,4 [22,3, 38,4] |

#### Comida comida (por partida)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 948,2 | 951,0 | 948,6 | 946,6 | 2,8 [-3,3, 7,1] | -2,0 [-4,2, 0,2] | 4,4 [-3,1, 10,0] |
| normal | 952,2 | 966,8 | 954,1 | 953,2 | 14,6 [-0,1, 38,0] | -0,9 [-3,6, 1,6] | 13,6 [7,4, 19,4] |
| sequía | 928,6 | 964,7 | 949,6 | 949,7 | 36,1 [-7,6, 89,7] | 0,1 [-18,8, 19,6] | 15,0 [-4,5, 30,8] |
| sequía dura | 653,2 | 717,5 | 600,7 | 584,1 | 64,3 [4,2, 126,6] | -16,6 [-68,4, 40,2] | 133,4 [71,9, 194,1] |
| bestias que crían | 937,7 | 911,2 | 856,3 | 897,5 | -26,5 [-52,5, 1,7] | 41,2 [-8,7, 92,2] | 13,7 [-36,8, 66,3] |
| **las cinco** | 884,0 | 902,2 | 861,9 | 866,2 | 18,3 [-0,2, 38,7] | 4,4 [-11,6, 20,4] | 36,0 [16,1, 58,7] |

#### Comida podrida en el mundo (por partida)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 1230,2 | 1236,7 | 1250,0 | 1255,6 | 6,5 [-5,3, 19,5] | 5,6 [-4,9, 16,1] | -18,9 [-35,0, -4,6] |
| normal | 763,3 | 748,7 | 773,5 | 781,6 | -14,6 [-30,8, -0,7] | 8,1 [-5,6, 22,2] | -32,9 [-49,1, -16,4] |
| sequía | 782,7 | 751,4 | 784,9 | 784,6 | -31,3 [-79,8, 6,3] | -0,3 [-14,5, 14,3] | -33,2 [-52,3, -12,5] |
| sequía dura | 563,4 | 510,1 | 596,9 | 622,9 | -53,3 [-96,7, -9,2] | 26,0 [-17,4, 67,5] | -112,8 [-164,8, -61,8] |
| bestias que crían | 551,7 | 573,0 | 625,6 | 597,7 | 21,3 [-0,5, 43,5] | -27,9 [-69,3, 10,4] | -24,7 [-54,4, 3,4] |
| **las cinco** | 778,3 | 764,0 | 806,2 | 808,5 | -14,3 [-30,6, 0,9] | 2,3 [-11,1, 15,6] | -44,5 [-61,7, -28,7] |

#### Hambre media (criaturas-turno vivas)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 4,59 | 4,91 | 5,14 | 4,79 | 0,31 [-0,09, 0,66] | -0,35 [-0,85, 0,16] | 0,12 [-0,38, 0,64] |
| normal | 6,05 | 6,30 | 6,42 | 6,22 | 0,25 [-0,18, 0,73] | -0,20 [-0,56, 0,18] | 0,08 [-0,35, 0,51] |
| sequía | 7,90 | 8,38 | 9,81 | 8,92 | 0,48 [-0,31, 1,27] | -0,89 [-1,54, -0,28] | -0,54 [-1,50, 0,50] |
| sequía dura | 14,54 | 14,65 | 16,24 | 16,48 | 0,11 [-1,27, 1,44] | 0,24 [-1,98, 3,33] | -1,82 [-4,56, 0,51] |
| bestias que crían | 10,42 | 9,86 | 11,66 | 11,53 | -0,56 [-2,12, 1,30] | -0,13 [-1,96, 1,87] | -1,67 [-3,27, -0,15] |
| **las cinco** | 8,70 | 8,82 | 9,85 | 9,59 | 0,12 [-0,36, 0,62] | -0,27 [-0,91, 0,51] | -0,77 [-1,49, -0,11] |

#### Criaturas-turno con hambre de más de 60

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 17 | 65 | 153 | 56 | 48 [-4, 114] | -98 [-168, -25] | 10 [-52, 90] |
| normal | 330 | 326 | 683 | 542 | -4 [-158, 165] | -141 [-378, 163] | -216 [-423, -38] |
| sequía | 1902 | 1939 | 3706 | 2588 | 37 [-785, 780] | -1117 [-1623, -638] | -649 [-1512, 104] |
| sequía dura | 6088 | 6262 | 6964 | 7238 | 174 [-941, 1118] | 274 [-1297, 2030] | -976 [-2738, 660] |
| bestias que crían | 2904 | 2868 | 4335 | 4369 | -35 [-1456, 1586] | 34 [-1474, 1677] | -1500 [-3234, 84] |
| **las cinco** | 2248 | 2292 | 3168 | 2959 | 44 [-352, 460] | -210 [-684, 308] | -666 [-1204, -151] |

#### Comida media en la bolsa

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 4,08 | 4,03 | 3,55 | 3,50 | -0,05 [-0,13, 0,03] | -0,06 [-0,13, 0,02] | 0,54 [0,40, 0,68] |
| normal | 3,12 | 3,13 | 2,50 | 2,54 | 0,01 [-0,10, 0,11] | 0,04 [-0,03, 0,10] | 0,59 [0,45, 0,72] |
| sequía | 2,90 | 2,78 | 2,29 | 2,29 | -0,11 [-0,25, 0,03] | -0,00 [-0,10, 0,08] | 0,49 [0,39, 0,60] |
| sequía dura | 2,05 | 2,01 | 1,74 | 1,94 | -0,04 [-0,21, 0,12] | 0,19 [-0,11, 0,49] | 0,07 [-0,19, 0,37] |
| bestias que crían | 2,04 | 2,26 | 1,72 | 1,70 | 0,21 [0,08, 0,33] | -0,02 [-0,27, 0,21] | 0,55 [0,39, 0,72] |
| **las cinco** | 2,84 | 2,84 | 2,36 | 2,39 | 0,00 [-0,06, 0,07] | 0,03 [-0,06, 0,12] | 0,45 [0,35, 0,55] |
## Cuatro. El coste


#### Daño recibido en la zona salvaje (vida, por partida)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 18,0 | 90,4 | 7,5 | 51,9 | 72,4 [52,0, 102,8] | 44,4 [21,0, 69,8] | 38,5 [3,1, 80,8] |
| normal | 95,4 | 144,9 | 52,6 | 113,9 | 49,5 [15,6, 77,0] | 61,2 [16,7, 114,3] | 31,1 [-22,4, 79,0] |
| sequía | 79,7 | 217,2 | 48,9 | 116,1 | 137,5 [69,5, 207,0] | 67,3 [31,1, 104,5] | 101,1 [31,0, 173,2] |
| sequía dura | 115,8 | 212,2 | 70,7 | 144,1 | 96,4 [21,6, 184,7] | 73,4 [17,0, 127,8] | 68,1 [6,8, 132,8] |
| bestias que crían | 176,1 | 299,0 | 64,6 | 145,2 | 122,9 [77,0, 165,9] | 80,6 [24,8, 146,3] | 153,8 [85,0, 213,6] |
| **las cinco** | 97,0 | 192,8 | 48,9 | 114,2 | 95,7 [70,8, 123,2] | 65,4 [44,5, 87,4] | 78,5 [49,6, 108,1] |

#### Veces que el terreno salvaje hiere

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 2,8 | 15,7 | 1,5 | 10,5 | 12,9 [10,4, 15,8] | 9,0 [4,3, 14,1] | 5,2 [0,1, 10,5] |
| normal | 15,9 | 24,2 | 7,3 | 16,5 | 8,3 [2,4, 13,2] | 9,2 [6,2, 12,3] | 7,7 [1,3, 14,1] |
| sequía | 8,7 | 30,3 | 4,9 | 18,1 | 21,6 [15,5, 28,2] | 13,2 [7,5, 19,2] | 12,2 [3,0, 21,7] |
| sequía dura | 13,9 | 27,3 | 8,6 | 20,2 | 13,4 [5,9, 20,1] | 11,6 [6,8, 16,2] | 7,1 [-0,9, 15,9] |
| bestias que crían | 18,1 | 30,4 | 7,9 | 16,9 | 12,3 [6,5, 17,9] | 9,0 [4,1, 14,3] | 13,5 [6,3, 19,6] |
| **las cinco** | 11,9 | 25,6 | 6,0 | 16,4 | 13,7 [10,9, 16,5] | 10,4 [8,2, 12,6] | 9,1 [5,7, 12,6] |

#### Medicinas cogidas

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 2,6 | 6,4 | 0,7 | 2,9 | 3,8 [1,9, 5,8] | 2,2 [0,9, 3,4] | 3,5 [1,3, 6,0] |
| normal | 5,7 | 9,5 | 1,8 | 2,8 | 3,8 [-0,7, 7,7] | 1,0 [-0,6, 2,5] | 6,7 [4,8, 8,7] |
| sequía | 5,8 | 13,1 | 2,0 | 4,5 | 7,3 [4,8, 9,8] | 2,5 [1,0, 4,0] | 8,6 [5,4, 11,6] |
| sequía dura | 7,9 | 11,1 | 3,0 | 5,2 | 3,2 [0,2, 6,1] | 2,2 [0,2, 4,1] | 5,9 [3,5, 8,2] |
| bestias que crían | 8,1 | 9,8 | 4,2 | 4,3 | 1,7 [0,2, 3,1] | 0,1 [-1,4, 1,1] | 5,5 [3,1, 7,9] |
| **las cinco** | 6,0 | 10,0 | 2,3 | 3,9 | 4,0 [2,6, 5,3] | 1,6 [0,8, 2,3] | 6,0 [4,9, 7,3] |

#### Medicinas usadas

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,2 | 1,1 | 0,2 | 0,9 | 0,9 [0,3, 1,6] | 0,7 [0,2, 1,2] | 0,2 [-0,6, 1,0] |
| normal | 0,9 | 3,6 | 0,3 | 1,4 | 2,7 [1,6, 3,9] | 1,1 [0,3, 1,9] | 2,2 [0,9, 3,5] |
| sequía | 2,1 | 5,6 | 1,4 | 2,7 | 3,5 [2,0, 5,0] | 1,3 [0,1, 2,3] | 2,9 [1,5, 4,6] |
| sequía dura | 4,1 | 7,1 | 2,3 | 4,1 | 3,0 [0,9, 5,0] | 1,8 [-0,2, 3,9] | 3,0 [1,3, 4,8] |
| bestias que crían | 3,8 | 4,6 | 2,3 | 2,6 | 0,8 [-0,5, 2,1] | 0,3 [-0,5, 1,2] | 2,0 [0,0, 4,2] |
| **las cinco** | 2,2 | 4,4 | 1,3 | 2,3 | 2,2 [1,5, 2,9] | 1,0 [0,5, 1,6] | 2,1 [1,3, 2,8] |

#### Noches fuera de casa (criaturas-noche)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 11,6 | 14,6 | 16,9 | 12,7 | 3,0 [-1,1, 6,9] | -4,2 [-8,3, 0,6] | 1,9 [-2,0, 5,6] |
| normal | 24,1 | 28,9 | 20,1 | 20,1 | 4,8 [0,5, 8,6] | 0,0 [-5,2, 4,9] | 8,8 [3,4, 13,5] |
| sequía | 31,6 | 37,2 | 29,5 | 26,0 | 5,6 [0,7, 10,3] | -3,5 [-9,7, 2,4] | 11,2 [4,7, 18,8] |
| sequía dura | 46,6 | 51,2 | 52,1 | 43,0 | 4,6 [-7,2, 16,8] | -9,1 [-26,8, 9,8] | 8,2 [-9,3, 22,3] |
| bestias que crían | 46,7 | 46,3 | 33,9 | 31,8 | -0,4 [-8,3, 7,5] | -2,1 [-12,8, 7,2] | 14,5 [9,7, 19,0] |
| **las cinco** | 32,1 | 35,6 | 30,5 | 26,7 | 3,5 [0,2, 6,7] | -3,8 [-8,4, 0,8] | 8,9 [4,5, 12,6] |

#### Parte del día lejos de la hermana (más de 7 casillas)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,041 | 0,079 | 0,020 | 0,019 | 0,038 [0,021, 0,058] | -0,001 [-0,007, 0,005] | 0,060 [0,042, 0,080] |
| normal | 0,116 | 0,146 | 0,047 | 0,038 | 0,030 [0,007, 0,052] | -0,010 [-0,020, -0,000] | 0,108 [0,089, 0,128] |
| sequía | 0,126 | 0,170 | 0,057 | 0,053 | 0,044 [0,007, 0,084] | -0,004 [-0,015, 0,007] | 0,117 [0,094, 0,146] |
| sequía dura | 0,180 | 0,202 | 0,087 | 0,091 | 0,022 [-0,004, 0,048] | 0,004 [-0,026, 0,037] | 0,110 [0,072, 0,149] |
| bestias que crían | 0,190 | 0,193 | 0,069 | 0,069 | 0,002 [-0,036, 0,039] | 0,001 [-0,024, 0,026] | 0,123 [0,095, 0,150] |
| **las cinco** | 0,131 | 0,158 | 0,056 | 0,054 | 0,027 [0,013, 0,041] | -0,002 [-0,011, 0,007] | 0,104 [0,090, 0,118] |

#### Criaturas-turno con la bestia a la vista fuera de casa (cierre_v46)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 72 | 142 | 46 | 64 | 71 [3, 138] | 17 [-31, 67] | 79 [18, 142] |
| normal | 241 | 252 | 109 | 179 | 10 [-75, 102] | 70 [3, 139] | 72 [-33, 190] |
| sequía | 234 | 333 | 154 | 227 | 99 [-22, 191] | 73 [-58, 240] | 107 [-33, 218] |
| sequía dura | 253 | 328 | 103 | 136 | 75 [-68, 191] | 34 [-38, 109] | 191 [107, 279] |
| bestias que crían | 2380 | 2427 | 1878 | 2060 | 47 [-222, 294] | 183 [-164, 533] | 367 [191, 538] |
| **las cinco** | 636 | 696 | 458 | 533 | 60 [-8, 123] | 75 [-2, 159] | 163 [104, 226] |

#### Golpes de la bestia

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,3 | 1,1 | 0,6 | 0,7 | 0,8 [0,0, 1,7] | 0,1 [-0,6, 0,8] | 0,4 [-0,4, 1,3] |
| normal | 1,5 | 1,5 | 1,3 | 2,0 | 0,0 [-1,0, 1,2] | 0,7 [-0,7, 2,4] | -0,5 [-2,3, 1,1] |
| sequía | 2,9 | 3,0 | 1,7 | 1,6 | 0,1 [-1,9, 1,9] | -0,1 [-1,1, 0,8] | 1,4 [-0,2, 3,2] |
| sequía dura | 2,9 | 2,7 | 1,5 | 1,2 | -0,2 [-1,7, 1,2] | -0,3 [-1,5, 1,0] | 1,5 [0,4, 2,5] |
| bestias que crían | 26,4 | 25,1 | 30,5 | 33,6 | -1,3 [-7,1, 3,8] | 3,1 [-3,9, 11,0] | -8,5 [-13,5, -4,0] |
| **las cinco** | 6,8 | 6,7 | 7,1 | 7,8 | -0,1 [-1,4, 1,0] | 0,7 [-0,8, 2,4] | -1,1 [-2,7, 0,3] |
## Cinco. La curiosidad misma


#### Parte de las decisiones de día que son ir a mirar (en A y C, su ir_frontera)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 0,000 | 0,002 | 0,000 | 0,002 | 0,002 [0,001, 0,002] | 0,001 [0,001, 0,002] | 0,000 [0,000, 0,001] |
| normal | 0,001 | 0,003 | 0,000 | 0,002 | 0,002 [0,002, 0,003] | 0,002 [0,001, 0,002] | 0,001 [0,000, 0,001] |
| sequía | 0,001 | 0,003 | 0,000 | 0,002 | 0,003 [0,002, 0,003] | 0,002 [0,002, 0,002] | 0,001 [0,001, 0,001] |
| sequía dura | 0,001 | 0,004 | 0,001 | 0,003 | 0,003 [0,003, 0,004] | 0,002 [0,002, 0,003] | 0,001 [0,001, 0,002] |
| bestias que crían | 0,001 | 0,004 | 0,001 | 0,002 | 0,003 [0,003, 0,003] | 0,002 [0,001, 0,002] | 0,001 [0,001, 0,002] |
| **las cinco** | 0,001 | 0,003 | 0,001 | 0,002 | 0,003 [0,002, 0,003] | 0,002 [0,002, 0,002] | 0,001 [0,001, 0,001] |

#### Por tramos de cinco días (las cinco)

| criatura | días 1-5 | días 6-10 | días 11-15 | días 16-20 | días 21-25 | días 26-30 | días 31-35 | días 36-40 |
|---|---|---|---|---|---|---|---|---|
| A | 0,003 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 |
| B | 0,010 | 0,005 | 0,004 | 0,002 | 0,001 | 0,001 | 0,001 | 0,001 |
| C | 0,002 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 |
| D | 0,009 | 0,002 | 0,002 | 0,001 | 0,001 | 0,001 | 0,001 | 0,001 |

#### En las dos sequías, antes, durante y después de cada escasez (días 6-10 y 26-30; 11-15 y 31-35; 16-20 y 36-40)

| mundo | criatura | antes | escasez | después |
|---|---|---|---|---|
| sequía | A | 0,000 | 0,000 | 0,000 |
| sequía | B | 0,002 | 0,005 | 0,002 |
| sequía | C | 0,000 | 0,000 | 0,000 |
| sequía | D | 0,002 | 0,002 | 0,001 |
| sequía dura | A | 0,000 | 0,001 | 0,000 |
| sequía dura | B | 0,005 | 0,004 | 0,001 |
| sequía dura | C | 0,000 | 0,000 | 0,000 |
| sequía dura | D | 0,003 | 0,002 | 0,001 |

#### N medio por tramo (B y D, decisiones de día)

| criatura | mundo | días 1-5 | días 6-10 | días 11-15 | días 16-20 | días 21-25 | días 26-30 | días 31-35 | días 36-40 |
|---|---|---|---|---|---|---|---|---|---|
| B | abundancia | 0,364 | 0,339 | 0,309 | 0,297 | 0,283 | 0,270 | 0,265 | 0,239 |
| B | normal | 0,373 | 0,322 | 0,277 | 0,244 | 0,218 | 0,203 | 0,185 | 0,174 |
| B | sequía | 0,364 | 0,331 | 0,275 | 0,202 | 0,180 | 0,172 | 0,159 | 0,127 |
| B | sequía dura | 0,369 | 0,303 | 0,210 | 0,146 | 0,130 | 0,127 | 0,132 | 0,107 |
| B | bestias que crían | 0,356 | 0,300 | 0,245 | 0,219 | 0,190 | 0,162 | 0,139 | 0,131 |
| B | **las cinco** | 0,365 | 0,319 | 0,263 | 0,222 | 0,200 | 0,187 | 0,176 | 0,155 |
| D | abundancia | 0,372 | 0,354 | 0,329 | 0,324 | 0,314 | 0,310 | 0,302 | 0,296 |
| D | normal | 0,365 | 0,337 | 0,316 | 0,292 | 0,281 | 0,277 | 0,268 | 0,274 |
| D | sequía | 0,372 | 0,350 | 0,327 | 0,297 | 0,283 | 0,268 | 0,266 | 0,234 |
| D | sequía dura | 0,371 | 0,336 | 0,294 | 0,249 | 0,218 | 0,202 | 0,197 | 0,180 |
| D | bestias que crían | 0,347 | 0,328 | 0,294 | 0,278 | 0,256 | 0,249 | 0,233 | 0,224 |
| D | **las cinco** | 0,365 | 0,341 | 0,312 | 0,288 | 0,271 | 0,261 | 0,253 | 0,242 |

#### Con la bestia a la vista (decisiones de día; las 50 partidas de cada una)

| criatura | decisiones con la bestia a la vista | de ellas, ir a mirar | de esas, acaban más cerca de ella |
|---|---|---|---|
| A | 20515 | 13 | 2 |
| B | 20360 | 62 | 6 |
| C | 17241 | 27 | 3 |
| D | 19908 | 62 | 9 |

**Todos los viajes de ir a mirar que acaban más cerca de la bestia, con ella a la vista:**

| criatura | mundo | semilla | turno | quién | opción | pasos al destino | «nuevo» |
|---|---|---|---|---|---|---|---|
| A | bestias que crían | 30205 | 8822 | D2 | ir_frontera | 17 | — |
| A | bestias que crían | 30209 | 12453 | A2 | ir_frontera | 15 | — |
| B | bestias que crían | 30201 | 22 | A2 | mirar_bosque | 9 | 0,000 |
| B | bestias que crían | 30202 | 8826 | B1 | mirar_salvaje | 18 | 0,000 |
| B | bestias que crían | 30204 | 15 | A2 | mirar_bosque | 9 | 0,231 |
| B | bestias que crían | 30205 | 2427 | A1 | mirar_salvaje | 18 | 0,000 |
| B | bestias que crían | 30207 | 8465 | D1 | mirar_salvaje | 25 | 0,000 |
| B | bestias que crían | 30208 | 6139 | D2 | mirar_salvaje | 20 | 0,000 |
| C | sequía | 30207 | 14526 | A1 | ir_frontera | 7 | — |
| C | bestias que crían | 30205 | 12823 | B1 | ir_frontera | 15 | — |
| C | bestias que crían | 30207 | 15279 | A2 | ir_frontera | 18 | — |
| D | bestias que crían | 30202 | 15275 | B2 | mirar_salvaje | 21 | 0,000 |
| D | bestias que crían | 30204 | 15 | A2 | mirar_bosque | 9 | 0,231 |
| D | bestias que crían | 30204 | 5618 | D1 | mirar_salvaje | 23 | 0,000 |
| D | bestias que crían | 30205 | 15374 | D2 | mirar_salvaje | 11 | 0,000 |
| D | bestias que crían | 30206 | 1645 | D1 | mirar_salvaje | 17 | 0,000 |
| D | bestias que crían | 30206 | 6043 | A2 | mirar_salvaje | 17 | 0,000 |
| D | bestias que crían | 30207 | 6435 | D1 | mirar_salvaje | 21 | 0,000 |
| D | bestias que crían | 30207 | 8079 | C2 | mirar_salvaje | 16 | 0,000 |
| D | bestias que crían | 30209 | 11263 | B2 | mirar_salvaje | 10 | 0,000 |

## Seis. Las tres cuentas de lado (prompt C7, Manel)

#### La fuerza que se expresa (B y D)

Por criatura-turno viva, la fuerza que más pesa (la que expresa la voz: cuerpo_valle.Criatura._expresion) con las filas de la foto de ahora y con esas filas sin las de la pieza. «Distinta»: la pieza cambia la fuerza que se expresa; «a recursos»: y la que sale con la pieza es de recursos (alegría o enfado), donde van sus filas.

| criatura | mundo | criaturas-turno | con alguna fila de la pieza | fuerza distinta | de ellas, a recursos |
|---|---|---|---|---|---|
| B | abundancia | 1275150 | 682399 | 5026 | 5011 |
| B | normal | 1278381 | 678154 | 11405 | 11348 |
| B | sequía | 1267005 | 649680 | 12130 | 12065 |
| B | sequía dura | 939655 | 431761 | 10211 | 10067 |
| B | bestias que crían | 1186148 | 531594 | 14880 | 14698 |
| B | **las cinco** | 5946339 | 2973588 | 53652 | 53189 |
| D | abundancia | 1280000 | 668294 | 8828 | 8811 |
| D | normal | 1280000 | 668526 | 18164 | 18149 |
| D | sequía | 1268775 | 640808 | 23276 | 23249 |
| D | sequía dura | 782387 | 344732 | 10987 | 10862 |
| D | bestias que crían | 1185056 | 477730 | 20516 | 20312 |
| D | **las cinco** | 5796218 | 2800090 | 81771 | 81383 |

#### La voz de ir a casa: cuántas veces suena (por partida)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 387,9 | 378,8 | 369,3 | 365,4 | -9,1 [-20,2, 1,1] | -3,9 [-8,7, 1,8] | 13,4 [4,9, 21,6] |
| normal | 366,6 | 360,8 | 367,8 | 375,7 | -5,8 [-18,4, 8,7] | 7,9 [-4,6, 19,8] | -14,9 [-27,5, -2,6] |
| sequía | 344,3 | 351,4 | 374,8 | 380,3 | 7,1 [-12,0, 26,3] | 5,5 [-15,7, 25,0] | -28,9 [-44,8, -12,5] |
| sequía dura | 177,1 | 202,8 | 182,8 | 179,3 | 25,7 [-9,1, 57,9] | -3,5 [-43,2, 37,2] | 23,5 [-19,0, 65,7] |
| bestias que crían | 321,8 | 304,6 | 310,8 | 336,6 | -17,2 [-37,6, 1,7] | 25,8 [5,0, 48,6] | -32,0 [-59,7, -3,1] |
| **las cinco** | 319,5 | 319,7 | 321,1 | 327,5 | 0,1 [-10,0, 10,7] | 6,4 [-4,3, 17,0] | -7,8 [-20,0, 5,4] |

#### Las llamadas (por partida)

| mundo | A | B | C | D | B − A | D − C | B − D |
|---|---|---|---|---|---|---|---|
| abundancia | 5901,9 | 10819,2 | 5387,6 | 6369,5 | 4917,3 [3575,2, 6252,1] | 981,9 [-339,9, 2259,5] | 4449,7 [3022,6, 6026,4] |
| normal | 8437,2 | 13452,8 | 6345,8 | 7532,1 | 5015,6 [2756,6, 7472,0] | 1186,3 [-411,1, 2710,1] | 5920,7 [3619,8, 8493,9] |
| sequía | 8671,7 | 14947,0 | 7055,4 | 10511,0 | 6275,3 [2428,3, 9452,9] | 3455,6 [1604,4, 5451,4] | 4436,0 [1925,3, 6776,3] |
| sequía dura | 6127,7 | 11987,2 | 6999,3 | 9797,8 | 5859,5 [1968,3, 9933,8] | 2798,5 [-343,7, 6373,9] | 2189,4 [-1247,9, 5330,1] |
| bestias que crían | 10490,1 | 17036,5 | 7689,9 | 13003,3 | 6546,4 [2627,6, 10684,7] | 5313,4 [3523,9, 7102,2] | 4033,2 [1947,5, 6152,0] |
| **las cinco** | 7925,7 | 13648,5 | 6695,6 | 9442,7 | 5722,8 [4224,3, 7191,3] | 2747,1 [1726,1, 3795,8] | 4205,8 [3042,2, 5310,2] |

#### El peso y el balance de recursos con que se mide la felicidad (B y D)

| criatura | mundo | criaturas-turno | el peso le cambia el signo | baja media por turno |
|---|---|---|---|---|
| B | abundancia | 1275150 | 3728 | 0,0238 |
| B | normal | 1278381 | 7467 | 0,0190 |
| B | sequía | 1267005 | 6743 | 0,0173 |
| B | sequía dura | 939655 | 5704 | 0,0149 |
| B | bestias que crían | 1186148 | 8228 | 0,0153 |
| B | **las cinco** | 5946339 | 31870 | 0,0183 |
| D | abundancia | 1280000 | 6233 | 0,0276 |
| D | normal | 1280000 | 8490 | 0,0249 |
| D | sequía | 1268775 | 10097 | 0,0247 |
| D | sequía dura | 782387 | 4305 | 0,0201 |
| D | bestias que crían | 1185056 | 9312 | 0,0192 |
| D | **las cinco** | 5796218 | 38437 | 0,0236 |

La felicidad de la aldea con la pieza contada aquí (de las filas de cada turno) frente a la del ocho (de criaturas.jsonl), en 100 partidas de B y D: diferencia media 0,00002, la mayor 0,00009. La felicidad sin la pieza se cuenta igual que la de aquí con ella.


## La regla

- **Sabe más:** matorrales salvajes conocidos al día 10, B − A, 50 parejas: 0,88 [0,69, 1,09]. Cumple: el intervalo queda por encima de cero.
- **No hace daño:** vivas al acabar, B − A: las 50 parejas 0,06 [-0,22, 0,34]; las 20 de la sequía y la sequía dura 0,40 [-0,10, 0,90]. Cumple.

**Pasa el taller.**

