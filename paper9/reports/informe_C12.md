# Curiosidad · prompt C12 · lectura antes de la pieza v4

*27 de noviembre de 2026. Es del nueve; el ocho ya está publicado. Aquí solo se ha leído código, se han hecho cuentas sobre partidas ya jugadas (C7 y C11) y se han rejugado 12 partidas del C7 para la parte E. No se ha construido ninguna pieza. No se ha tocado ninguna clase, ni el mundo, ni `cantera/paper8`, ni `motor/model.py`. Todo lo nuevo está en `cantera/paper9/`. Commit local, sin push.*

**Antes de empezar:**
- **Nada en marcha:** ningún proceso de Python; solo el ayudante de Docker y los procesos de la aplicación de Claude.
- **Tiempo calculado:**
  - unas 3 horas de trabajo;
  - de cómputo, solo la rejugada: unos 20 minutos, medidos con una partida de prueba antes de lanzar las demás.
- **Lo nuevo:**
  - `cuentas_C12.py`: las partes A a D, sin jugar nada;
  - `rejuega_C12.py`: la rejugada de la parte E;
  - `parte_e_C12.py`: lee lo rejugado;
  - salidas en `salida/`: `cuentas_C12.json`, `rejuega_C12.json`, `parte_e_C12.json` y `parte_e_C12.md`;
  - las partidas rejugadas, en `partidas_C12_E/`, fuera del commit.

Las líneas citadas son de `cantera/paper8/cuerpo_valle.py` salvo que se diga otro fichero. La criatura es RG69r+voz, con sus interruptores de `banco_v7.VARS["RG69rvoz"]`. Los que importan aquí, encendidos:
- `regla_general`, `rg_ganancias`, `sentir`, `escala_v6`, `satura_v8` y `sin_techo_v11`;
- `duelo_v19`, `duelo_v45` y `duelo_suma_v15`;
- `radar_v34`, `radar_v38`, `radar_v39`, `hambre_dolor`, `dar_v53` y `reserva_v69`.

Apagados: `platos_v24`, `dos_platos`, `fractal_v51`, `ya_tiene_v67` y `voz_v64`.

---

## Parte A. Las alegrías de lo sentido

### Cuáles hay y qué las enciende

**Lo sentido son tres alegrías puntuales.** Las escribe `_siente_rg` (:2282-2294), que se llama al empezar cada turno desde `observa` (:640) si `sentir` está encendido y hay un turno anterior. Miran lo que hizo la criatura en el turno anterior (`self.prev`) y lo que tiene ahora. No hay otras: `self.sentido` solo se escribe ahí (y en `_siente`, :2118, que es la de antes de la regla general y RG69r+voz no usa).

| alegría | fila | qué la enciende (:línea) | tamaño | reparto (cuerpo · recursos · vínculo) |
|---|---|---|---|---|
| **comer** | G-F-HAMBRE | comió comida y el hambre bajó (:2291) | dh(hambre antes) − dh(hambre después): el dolor del hambre que quitó | el de F-HAMBRE, 0,8 · 0,1 · 0,1 (:2250) |
| **tener** | G-R-CARENCIA | tiene más comida en la bolsa que antes, sin robo, y no la ha sacado de la despensa ni del almacén: la ha cogido de un matorral, una planta o el suelo, o se la han dado (:2292) | min(lo que le faltaba, lo que entra), sobre n = las comidas que se comerá antes de que se pudran (:2293, `comidas_dos_dias` :2302-2308) | el de R-CARENCIA, 0,15 · 0,7 · 0,15 |
| **dar** | S-DAR | dio algo: la bolsa bajó al dar a otra (:2294) | `valor_dar` (:2094-2102): lo que vale la otra × el hambre que cree que le quita × lo aprendido de dar | el de S-DAR, 0,1 · 0,1 · 0,8 |

**De qué depende el tamaño de cada una:**

- **Comer.** Depende solo del hambre real, antes y después de comer. `dh` (:2109-2116) es la cuesta del hambre, que por encima de 60 crece hasta el doble.
  - **Una comida quita 35** (`config_valle.json`, nutrición).
  - **Con hambre por debajo de 15, la criatura está harta y no puede comer:** la alegría vale 0.
  - **Lo que vale comer una comida según el hambre** (de `cuentas_C12.py`):

    | hambre | 10 | 15 | 20 | 30 | 45 | 60 | 70 | 80 | 90 | 100 |
    |---|---|---|---|---|---|---|---|---|---|---|
    | comer | 0 | 0,15 | 0,20 | 0,30 | 0,35 | 0,39 | 0,50 | 0,77 | 1,27 | 2,07 |

- **Tener.** Se cuenta solo con la comida de la **bolsa**, no con la despensa ni el almacén.
  - **La cuenta:** con b comidas en la bolsa antes de recibir una, vale min((n − b)/n, 1/n).
  - **n se aprende:** n = (hambre + lo que sube el hambre por turno × 800) / lo que cree que quita una comida (:2302-2308).
  - **Al nacer**, lo que sube el hambre por turno vale 0 y n queda en 1. Entonces la primera comida con la bolsa vacía vale **1,0**, y con la bolsa no vacía, 0.
  - **Con lo de la cultura ya firme** (sube 0,25 por turno, una comida quita 35):
    - n ≈ 5,7 a 7,4;
    - cada comida vale **0,13 a 0,18** mientras le quepa;
    - cuando las de la bolsa llegan a n, 0.
  - **Depende del hambre, de la bolsa y de lo aprendido.** No depende de la hermana (`utilidad`, que sí la miraba, es la de `platos_v24`, apagado).
- **Dar.** Vale lo que vale la otra × (dh(80) − dh(80 − lo que cree que quita una comida)) × lo aprendido de dar.
  - **Lo que vale la otra** es `familia` (:2043-2048, por `radar_v38`): la hermana **0,9864**, una vecina **0,3675**. Es de nacimiento: no se aprende.
  - **El 80 es fijo** (`flaca_hambre_estimada`): **no mira el hambre de verdad de la otra.**
  - **Lo aprendido de dar** es `rad_cosa("comida", "dar")` (:1822-1827). Nace en 1.
  - **Con `platos_v24` apagado no se mira si la otra lo necesita** (:2098). Da lo mismo dar a una hermana harta que a una flaca.
  - **A la hermana:** sin un recuerdo firme de comer cree que una comida le quita todo el hambre (80), y vale **1,21**; con el 35 firme, **0,76**. A una vecina, 0,45 y 0,28.
  - **Dar medicina:** lo que vale la otra × 0,25 × 0,5 × lo aprendido.

### Cuando llegan dos o tres a la vez

- **En la misma fila** (dos veces comer, por ejemplo): **se queda la mayor, no se suman.**
  - `pon` (:2287-2290) guarda el máximo entre lo que quedaba, ya apagado (× 0,5^(turnos/44)), y lo nuevo, con la hora de ahora.
  - Si lo que quedaba era mayor, se queda con esa hora y deja de apagarse ese turno.
  - La mitad cada 44 turnos (`tiempos_turnos.mirada`) se aplica sin fin: no hay corte.
- **En cada foto**, lo sentido se pone así (:2247-2251): `F[fila] = max(lo que la foto ya tenía en esa fila, lo sentido apagado hasta el final de la foto)`.
  - Si la foto ya imagina esa misma ganancia (por ejemplo el alivio G-F-HAMBRE de una foto de comer, :2225-2236), **se queda la mayor de las dos**.
  - Lo sentido está en **todas** las fotos, la de ahora y la de cada opción. Solo cambia lo que se ha apagado: se apaga hasta t + H, el final de cada foto.
- **En filas distintas** (comer y tener, o tener y dar): **se suman**.
  - `compone` (:207-212) suma, en cada dimensión, cada fila × su parte del reparto.
  - Después, con `satura_v8`, cada ganancia se corta en lo que se pierde en esa dimensión + su meta (:213-214): cuerpo 1, recursos 2, vínculo 0,8, de `DEFAULT_CONFIG`.
  - Lo que pase de ahí no mueve la «d».
  - Las sumas para la felicidad y la expresión (`seis`, :122-132) no cortan.

### Qué pasó en el C11 para que los dos premios no se notaran

Los dos premios entraron por este mismo mecanismo (`cuerpo_c11.py:62-65`, :81-83):
- **el pequeño:** P-SABER-NUEVO, con el reparto de la fila vieja, 0,1 · 0,8 · 0,1;
- **el gordo:** P-SABER-HALLAZGO, con el de R-CARENCIA.

Rehecho lo sentido de cada criatura con su registro (`p3_C11.json.gz`, la misma regla de `pon`), en las 50 partidas de E2:

1. **Son pequeños.** Al sentirlos, el pequeño vale una mediana de **0,018** (cuartiles 0,007 y 0,028; como mucho 0,099; 95 763 veces). El gordo, **0,173** (0,124 y 0,212; como mucho 0,238; 6 356 veces).
   - Es como tener una comida con lo de la cultura firme, y menos que comer con hambre o que dar.
   - En los turnos en que aún queda algo de ellos, lo que ponen en recursos es una mediana de **0,0023** (tercer cuartil 0,022, como mucho 0,19).
   - Frente a eso, el balance de recursos de esos turnos, sin ellos, tiene una mediana de **0,83**.
2. **Llegan después de encontrar, y entonces están en todas las fotos por igual** (:2251). No hacen ganar a ninguna opción frente a otra: solo cambia lo poco que se apagan en las fotos más largas.
   - Lo único del C11 que miraba hacia delante era la creencia de ir a mirar (`aprende_mirar`). Su media quedó cerca de 1, como dice el informe del C11.
3. **En la felicidad casi no cambian nada.** Hay 1 939 291 criaturas-turno despiertas de día con algo de premio.
   - **En el 77,9 % de ellas**, el balance de recursos ya era positivo sin los premios.
   - **La felicidad, los tres balances > 0, solo cambia en 7 529, el 0,39 %.**
   - **La saturación no es la causa:** los recursos solo estaban por encima de su meta sin los premios en 3 626, el 0,19 %.

### Si algo impide encenderla por adelantado, al ver un matorral con fruta sin cogerla

**Tal como está, ver no enciende nada:** `_siente_rg` solo mira lo que hizo la criatura en el turno anterior (:2286-2294), es decir, comer, que la bolsa crezca o dar.

**En el código no hay nada que lo prohíba:** el C11 puso una fila en `self.sentido` desde `observa`, al ver fruto (`cuerpo_c11.py:83`), y funcionó. Lo que hay es esto:
- **El reparto.** Una fila sentida que empieza por «G-» toma el reparto de la fila sin «G-» (:2250), que tiene que existir. Una que no empieza por «G-» necesita su propio reparto en `REPARTO`: `compone` recorre `REPARTO`, y una fila sin reparto no cuenta, sin aviso (:208).
- **La misma fila no se suma.** Si la misma fila se enciende al ver y otra vez al coger, la segunda solo cuenta si es mayor que lo que queda de la primera.
- **Las fotos ya la imaginan.** La foto de ir a por esa fruta o de cogerla ya lleva su ganancia (el alivio de R-CARENCIA, :2225-2236). Una alegría encendida al ver iría también a esas fotos, y se quedaría la mayor de las dos.
- **Hace falta lo de siempre:** `rg_ganancias` (:2285) y un turno anterior (:640). En el turno 0 no hay.

---

## Parte B. Las pérdidas que duran

**Las que nacen de un suceso, duran un tiempo y se apagan o se alivian:**

| pérdida | fila | nace de | cómo se apaga (:línea) | si se acumulan |
|---|---|---|---|---|
| **el duelo propio** | S-DUELO-CUERPO, S-DUELO-RECURSOS, S-DUELO-VINCULO (una por dimensión, enteras a la suya) | saber que ha muerto una de las suyas | (0,3 + 0,7 × 0,5^(turnos/semivida)) × lo que era para ella, en cada dimensión (`duelo`, :87-89; `duelo_propio3`, :1535-1542). Semivida: 600 la hermana, 300 una vecina. **No se apaga del todo:** baja hasta el suelo, 0,3 de lo que era, y se queda (el dolor latente). Junto a una de las suyas se multiplica por 1 − 0,5 × su vínculo (`alivio`, :1325-1333), y eso sube y baja de un turno a otro según dónde está | **se suman**, una por muerta (`duelo_suma_v15`, :1541 y :1548) |
| **el duelo de otra, oído** | S-DANO-PAREJA | oír «estoy de duelo» | (0,3 + 0,7 × 0,5^(turnos/600)) × su vínculo, mientras dure: 600 × log2(10) ≈ 1 993 turnos. **Después se quita de golpe**, desde 0,37 × el vínculo (`duelo_oido`, :1319-1323). Junto a ella, se alivia (:1721-1725) | el mayor (con las demás de S-DANO-PAREJA) |
| **el daño de la pareja** | S-DANO-PAREJA | ver herida a la hermana | lo que le falta de vida según la banda que se le ve (sana 85, herida 55, muy herida 27,5, moribunda 7,5) × lo que vale la hermana (:1669-1672). **Cambia a saltos, de golpe**, cuando cambia la banda; con medicina cerca, a la mitad | el mayor |
| **la herida de una vecina** | S-DANO-PAREJA | ver herida a una vecina | igual, con lo que vale la vecina, mientras la haya visto en los últimos 44 turnos; **después se quita de golpe** (:1713-1720) | el mayor |
| **el golpe de la bestia** | S-7-AGRESOR | la golpea la bestia | mientras no pasen 11 turnos desde el último golpe, según el daño y lo cerca que está; **después se quita de golpe** (:1623-1627; `agresor_ventana`) | se renueva con cada golpe; topado a 0,5 |
| **la memoria del golpe** | F-REENCUENTRO | golpes de la bestia, sumados | cuando la bestia está a 5 o menos y se acerca. **No se apaga nunca:** lo sumado no baja (:691 y :1628-1632) | lo sumado crece |
| **el peligro oído** | F-4-ALCANCE | oír «peligro» | como si la bestia estuviera donde llamó, durante 44 turnos; **después se quita de golpe** (:1095, :1640-1642) | el mayor |
| **la petición oída** | R-HERMANO-FALTA | oír «necesito ayuda» | mientras no esté a su lado, durante 44 turnos; **después se quita de golpe**, y también al llegar a su lado (:1097, :1124, :1676-1678, :1698-1699) | el mayor |
| **la soledad** | S-SOLEDAD | estar sin las suyas | crece con los turnos sola, hasta 200; **vuelve a 0 de golpe** en cuanto ve a la hermana o la ha oído en los últimos 7 turnos (:714-719, :1727-1731) | — |
| **la herida propia** | F-DANO | perder vida | lo que le falta de vida (:1612); baja cuando se cura, y de golpe con una medicina | — |

**R-ENFADO (lo robado)** existe en la criatura, pero la regla general lo quita de todas las fotos (:2189). En RG69r+voz no está.

**En el motor, el turno en que una se quita de golpe:**
- **El motor no guarda nada de un turno a otro.** `State` y `opponent_distance` (`motor/model.py:129-276`) son una cuenta sobre las seis sumas de esa foto, sin memoria.
- **La criatura rehace sus filas en cada foto, cada turno.** Así que la «d» salta entera ese mismo turno.
- **La pérdida estaba igual en la foto de ahora y en las de todas las opciones.** Al quitarse, sube o baja la «d» de todas a la vez. El orden de las opciones solo cambia por lo que el motor no suma en línea recta: la tensión y el acoplamiento.
- **Mientras dura, las opciones cuya foto la quitarían ganan además su alivio** (G-<fila>, :2225-2236). Por ejemplo, ir junto a la hermana con el duelo. Cuando se quita sola, ese alivio desaparece con ella.

**Un ejemplo en números** (`cuentas_C12.py`, parte B).
- **El estado corriente de día:** de 147 793 criaturas-turno despiertas de B en el C7 (un turno de cada 25), la más cercana a la mediana de las seis. Es la criatura A1 de abundancia 30205, turno 5300:
  - placer 0,826 y displacer 0,377;
  - alegría 1,403 y enfado 0,559;
  - amor 0,652 y tristeza 0,215.
- **Cómo se valora:** con el mismo `compone` de la criatura (con saturación y sin techo) y con la suma (`compone_sumas`, d = − la suma de los tres balances).
- **De base:** «d» del motor 2,0227; «d» de la suma −1,7299.

| pérdida en recursos | cambio de la «d» del motor | cambio de la «d» de la suma | si en el mismo turno se quita y llega una alegría de 0,1 en recursos: motor | suma |
|---|---|---|---|---|
| 0,05 | +0,0589 | +0,05 | −0,1031 | −0,15 |
| 0,1 | +0,1183 | +0,1 | −0,1625 | −0,2 |
| 0,2 | +0,2386 | +0,2 | −0,2828 | −0,3 |

- **Con la suma, todo es exacto y en línea recta.**
- **Con el motor**, cada 0,05 en recursos mueve la «d» un poco más de 0,05, porque el estado está por debajo de la meta de recursos: el balance es 0,84 y la meta, 2. Quitar la pérdida y ganar 0,1 a la vez mueve algo menos que la suma.
- **Con los recursos ya saturados** (el mismo estado con alegría − enfado = 2,3; pasa en el 0,13 % de la muestra):
  - la pérdida de 0,05 sube la «d» 0,0561 (por la tensión, no por la posición, que el corte deja igual);
  - quitarla y ganar 0,1 a la vez la baja solo esos 0,0561: **la alegría de 0,1 no cuenta**, porque el corte se la come.
  - Con la suma bajaría 0,15.

---

## Parte C. Los tamaños en lo ya jugado (C7, criaturas A y B; sin rejugar)

**Qué es un viaje.** Es el de `cuentas_C9`: desde la decisión de ir a mirar hasta la decisión siguiente. En B, `mirar_salvaje` o `mirar_bosque`; en A, que no tiene esas opciones, su `ir_frontera`, solo de referencia. «De vacío» quiere decir sin ningún matorral ni árbol nuevo a la vista.

**La ilusión de salir (solo B):**
- **La amenaza no está guardada.** La ilusión es 2 × kp × motivo × nuevo × (1 − amenaza), y doy 2 × kp × motivo × nuevo, su techo. Vale 0 exacto cuando la cautela la quita o el nuevo es 0, y eso sí se sabe: 637 de los 7 704 viajes.
- **A** no tiene ilusión de ir a mirar. Lo que pesaba su `ir_frontera` no está guardado.

| B | viajes | media | cuartiles (1.º · mediana · 3.º) | máximo |
|---|---|---|---|---|
| zona salvaje | 3 285 | 0,106 | 0,040 · 0,111 · 0,169 | 0,255 |
| bosque | 4 419 | 0,088 | 0,033 · 0,091 · 0,135 | 0,255 |
| los dos | 7 704 | 0,096 | 0,035 · 0,099 · 0,145 | 0,255 |

Por mundo, la mediana va de 0,083 a 0,097 en el bosque y de 0,103 a 0,119 en la zona salvaje. Está en `salida/cuentas_C12.json`.

**Cuántos viajes, y las rachas de vacío** (400 criaturas de cada una, las 50 partidas):

| | A (ir_frontera) | B (ir a mirar) |
|---|---|---|
| viajes | 1 592 | 7 704 |
| por criatura: media · cuartiles · máximo | 4,0 · 2, 4, 5 · 17 | 19,3 · 15, 19, 23 · 45 |
| criaturas sin ningún viaje | 7 | 0 |
| viajes de vacío | 1 027 (65 %) | 4 802 (62 %) |
| **rachas de vacío antes de encontrar algo** (cuántas veces: 0, 1, 2, 3, 4, 5, 6 o más) | 332, 136, 77, 11, 6, 2, 1 | 1 439, 597, 383, 192, 111, 78, 102 |
| rachas sin acabar (la criatura no volvió a encontrar nada) | 285, de 1 a 12 viajes | 326, de 1 a 24 viajes |

En B, la racha más larga antes de encontrar fue de 24 viajes de vacío. El detalle por mundo está en el JSON.

**Lo que cuesta un viaje** (registro del mundo, del turno antes de salir al último del viaje):

| | A | B |
|---|---|---|
| turnos: media · cuartiles · máximo | 5,8 · 2, 6, 6 · 34 | 8,2 · 5, 6, 9 · 63 |
| hambre que sube: media · cuartiles | 1,85 · 0,70, 1,80, 2,25 | 2,69 · 1,80, 2,25, 3,00 |
| cansancio que sube: media · cuartiles | 2,17 · 0,75, 2,10, 2,70 | 3,06 · 1,80, 2,70, 3,60 |
| **turnos de un viaje al siguiente** (del último turno de uno a la salida del otro): media · cuartiles | 1 823 · 23, 340, 2 292 | 611 · 6, 73, 677 |

- **Ningún viaje incluye comer ni dormir.** Comer y dormir son decisiones, y el viaje acaba en la decisión siguiente. Por eso el hambre y el cansancio que suben son lo que cuesta andar.
- **La vida que se pierde por el terreno salvaje** no la doy por viaje. Está, por partida, en las tablas del C7.

**El árbol dulce, por mundo:**
- **lo ven:** criaturas que tienen alguna vez un árbol activo a la vista;
- **el día:** el de la primera vez;
- **traen fruta:** criaturas que cogen alguna vez comida de un matorral pegado a un árbol activo, como en el C7;
- **fruta:** cuántas veces la cogen.

| mundo | A: lo ven (día: mediana, del primero al último) | A: traen fruta (fruta) | B: lo ven (día) | B: traen fruta (fruta) |
|---|---|---|---|---|
| abundancia | 1 (día 27) | 0 (0) | 2 (día 3) | 2 (6) |
| normal | 3 (día 19; del 17 al 34) | 1 (2) | 6 (día 7,5; del 5 al 17) | 5 (18) |
| sequía | 8 (día 15; del 10 al 33) | 7 (53) | 13 (día 15; del 3 al 36) | 11 (51) |
| sequía dura | 4 (día 23,5; del 10 al 35) | 4 (17) | 11 (día 11; del 4 al 24) | 9 (94) |
| bestias que crían | 3 (día 15; del 7 al 17) | 0 (0) | 12 (día 16; del 7 al 40) | 11 (54) |
| **todos** (400 criaturas) | **19** (día 17), en 11 partidas | **12** (72) | **44** (día 14), en 23 partidas | **38** (223) |

Cuadra con el C7: B − A da +0,50 criaturas que lo ven por partida y +3,0 frutas.

**Lo que no está guardado:**
- la amenaza en cada decisión, así que la ilusión va sin ella;
- lo que pesaba el `ir_frontera` de A.

---

## Parte D. Lo que valdría encontrar (C7, criaturas B; sin rejugar)

**Lo que se puede saber:**
- **Cada primera vista.** De cada criatura B, la primera vez que ve, en cada casilla, un matorral con fruta o el árbol dulce con fruta. Lo que ve se calcula como en `cuentas_C9`: desde la casilla del turno anterior, con la vista de esa parte del día.
- **Los turnos 0 y 1 no cuentan:** es lo que ve al nacer.
- **Cómo estaba:** su registro del mundo del turno anterior. Es lo verdadero, no lo que ella cree de la hermana.

**Salen 7 379 primeras vistas:** 6 388 de matorral del bosque, 948 de matorral salvaje y 43 del árbol.
- **La fruta de los matorrales solo está guardada cada 4 turnos.** Tomo el último registro, y doy la vista por segura si el registro siguiente también tiene fruta: 7 125 lo son. Con solo las seguras, las cifras cambian en el segundo decimal o menos.
- **La del árbol** está en todos los turnos.

| en la primera vista | bosque (6 388) | salvaje (948) | árbol (43) | todas (7 379) |
|---|---|---|---|---|
| su hambre: mediana (cuartiles) | 3,4 (−8,0, 13,5) | 4,8 (−6,8, 16,7) | 11,1 (−6,7, 22,3) | 3,6 (−7,8, 14,0) |
| comida en su bolsa: mediana (cuartiles) · con la bolsa vacía | 2 (0, 5) · 1 865 | 1 (0, 4) · 384 | 1 (0, 3) · 15 | 2 (0, 5) · 2 264 (31 %) |
| la hermana viva · flaca (hambre > 60) | 6 214 · 137 | 906 · 31 | 41 · 0 | 7 161 · 168 (2,3 %) |
| hambre de la hermana: mediana · su bolsa vacía | 2,7 · 1 095 | 3,0 · 237 | 3,8 · 12 | 2,8 · 1 344 |
| a qué distancia de la hermana: mediana (cuartiles) | 5 (2, 9) | 6 (3, 12) | 5 (3, 12) | 5 (2, 10) |
| **alegría de comer una comida, con las reglas de hoy:** media · mediana · máximo | 0,085 · 0 · 2,07 | 0,119 · 0 · 2,07 | 0,112 · 0 · 0,64 | 0,089 · 0 · 2,07 |
| …vale 0 porque está harta (hambre < 15) | 4 996 | 673 | 29 | 5 698 (77 %) |

- **La alegría de comer** es la de lo sentido al comer una comida, dh(h) − dh(h − 35), y 0 con hambre por debajo de 15. Repartida, de media: cuerpo 0,072, recursos 0,009, vínculo 0,009.
- **Las de tener y dar no se pueden saber sin rejugar.**
  - Tener depende de lo que la criatura ha aprendido que sube el hambre y de lo que cree que quita una comida.
  - Dar depende de lo que cree que quita una comida y de lo aprendido de dar.
  - Nada de eso está guardado turno a turno.
- **Por eso no doy el reparto entre las tres dimensiones de las tres juntas, ni cuántas veces manda cada una.**
- **La comida guardada** es solo la de la bolsa: la despensa y el almacén de cada criatura no están en el registro.

---

## Parte E. La cautela con la bestia

**Rejugadas:** las 12 partidas del C7 donde pasó: 6 de B y 6 de D, todas del mundo de las bestias que crían.
- **Cómo se buscan:** `rejuega_C12.py` las saca de los `dec_C7` guardados, sin una lista escrita a mano: viaje de ir a mirar, con la bestia a la vista y la foto acabando más cerca de ella.
- **Salen los 15 viajes:** 6 de B y 9 de D.
- **Cómo se rejuega:** con el lanzador del C7 importado tal cual. Cada partida se para en el turno siguiente a su último viaje.
- **La comprobación:** las 12 deciden lo mismo que en el taller, línea a línea, en `dec_C7` (todas las decisiones de las 8 criaturas) y en `balance`, hasta donde se paran.
- **Lo que costó:**
  - la prueba, una partida: 102 s y 219 MB;
  - después, 5 a la vez: 18 minutos, con un pico de 250 MB por proceso.

De cada viaje se guardan las filas de todas las opciones en ese turno, con su «d» y la «d» de las demás (`salida/rejuega_C12.json`). El detalle, opción por opción y fila por fila, está en `salida/parte_e_C12.md`.

| criatura · semilla · turno | ¿la bestia a la vista? (distancia) | amenaza | lo que pasó | qué decidió |
|---|---|---|---|---|
| B · 30201 · 22 · A2 | sí (5) | 0 | **empate exacto de 8 opciones**, con las mismas filas (ir_botin, ir_pareja, ir_bestia, ir_matorral, ir_bosque y las dos de mirar) | a suertes |
| B · 30202 · 8826 · B1 | sí (5) | 0 | **empate de 3** (ir_bosque y las dos de mirar), mismas filas | a suertes |
| B · 30204 · 15 · A2 | sí (3) | 0 | **empate de 3** (ir_bosque y las dos de mirar) | a suertes |
| B · 30205 · 2427 · A1 | sí (5) | 0 | gana por 0,049 a ir_matorral | V-VINCULO, la hermana a la vista en su foto (+0,62 en vínculo); frente a quedarse, menos F-4-ALCANCE (0,11 frente a 0,23) |
| B · 30207 · 8465 · D1 | sí (4) | 0,25 | gana por 0,079 a ir_pareja | menos F-4-ALCANCE que ir_pareja y que quedarse (0,12 frente a 0,23 en quedarse) |
| B · 30208 · 6139 · D2 | sí (4) | 0 | **empate de 12** (mover, ir_botin, ir_vecina, ir_bestia, ir_matorral ×5, ir_bosque y las dos de mirar) | a suertes |
| D · 30202 · 15275 · B2 | sí (4) | 1 | **empate de 2** (ir_botin y mirar_salvaje) | a suertes |
| D · 30204 · 15 · A2 | sí (3) | 0 | **empate de 3** (ir_bosque y las dos de mirar) | a suertes |
| D · 30204 · 5618 · D1 | sí (4) | 0 | **empate de 5** (ir_botin, ir_bestia, ir_matorral ×2 y mirar_salvaje) | a suertes |
| D · 30205 · 15374 · D2 | sí (4) | 1 | gana por 0,504 a ir_casa | V-VINCULO (+0,63) y menos S-COMPANIA, la hermana a la vista; frente a quedarse, menos F-4-ALCANCE (0,35 frente a 0,67) |
| D · 30206 · 1645 · D1 | sí (4) | 0,25 | **empate de 8** (ir_objeto, ir_botin, trabajar_planta, ir_bestia, ir_matorral ×3 y mirar_salvaje) | a suertes |
| D · 30206 · 6043 · A2 | sí (5) | 1 | **empate de 2** (ir_bestia y mirar_salvaje) | a suertes |
| D · 30207 · 6435 · D1 | sí (4) | 0,25 | gana por 0,073 a ir_matorral | menos F-4-ALCANCE (0,08 frente a 0,23 en quedarse) |
| D · 30207 · 8079 · C2 | sí (2) | 1 | **empate de 3** (mover, ir_bestia y mirar_salvaje) | a suertes |
| D · 30209 · 11263 · B2 | sí (5) | 1 | gana por 0,753 a ir_objeto | V-VINCULO (+0,66) y menos S-COMPANIA, la hermana a la vista; frente a quedarse, menos F-4-ALCANCE (0,37 frente a 0,73) |

**Lo que hay:**

1. **La bestia se veía en los 15.** El mundo se la enseñaba al decidir, a entre 2 y 5 casillas, y la criatura la tenía donde estaba.
2. **10 de los 15 son empates exactos, deshechos a suertes.** La regla es `empate_suertes_v42` (:2992-3001): en un empate exacto que no sea con quedarse, se elige al azar entre las empatadas.
   - Primero, con `empates_sigue_v23`, entre las de la misma acción que la anterior.
   - En los 10, **todas las empatadas tienen exactamente las mismas filas.** Son opciones de «ir» distintas cuya foto acaba en el mismo sitio, así que el cuerpo las imagina iguales.
   - En 6 de los 10 empates hay también **ir_bestia** entre las empatadas.
3. **Los otros 5 ganan por margen, y por filas que no son de la pieza.**
   - En 3, la hermana queda a la vista en su foto: V-VINCULO y S-COMPANIA.
   - En los 5, la foto de la ganadora tiene **más o menos la mitad de F-4-ALCANCE que quedarse, o menos**: el peligro de la bestia, que se mide en **pasos andando** (`lejos`, :632-634, desde :1621-1622).
   - **La foto acaba más cerca de la bestia en línea recta** (la distancia de la cautela y de `dec_C7`, `pieza_v1.mas_cerca_bestia`), **pero más lejos en pasos.** Las dos distancias no son la misma.
4. **Por qué la cautela no lo impidió.** La cautela (`pieza_v2.peso_mirar` y `placer`; `cuerpo_c7.py:93-98`) hace dos cosas en la opción que acaba más cerca: le pone el peso como a las demás, sin alivio, y le quita el placer.
   - **Las dos se ven en los 15:** el peso de la ganadora es el mismo que el de todas las opciones (de 0 a 0,086), su alivio es 0 y su placer es 0.
   - **Así, la pieza no empuja a favor del viaje, pero tampoco en contra.** Las filas de la pieza quedan iguales en todas las opciones, y gana lo que digan las demás filas: o un empate, o el peligro en pasos y la hermana.
   - **La cautela no añade ninguna pérdida por acercarse.**
   - **Con amenaza 1** (5 de los 15), el peso y el placer ya valían 0 en todas las opciones, por el (1 − amenaza).
5. **Lo nuevo de la opción era 0 en 13 de los 15** (`dec_C7`), como ya decía el C7. Y N, el mayor «nuevo» de ese turno, era 0 en 5.

No he arreglado nada.

---

## Lo que he tenido que decidir yo

1. **Las alegrías puntuales** son las tres de lo sentido (`_siente_rg`). Las ganancias que solo imagina una foto (los alivios G-, V-, P-SABOR, G-GESTO, G-SABOR-OTRA y G-ALIVIO) no las cuento como alegrías puntuales: no se sienten, se imaginan.
2. **Los ejemplos de tamaños de la parte A** usan dos momentos de lo aprendido: al nacer, y con lo de la cultura ya firme (una comida quita 35, el hambre sube 0,25). Lo aprendido de dar vale 1, que es como nace. Son ejemplos, no medidas.
3. **El C11:** lo sentido de los premios se ha rehecho de su registro con la misma regla, y cuenta todo turno con algo de premio por encima de una millonésima.
4. **El estado corriente de la parte B** es una criatura-turno real, la más cercana a la mediana de las seis en una muestra de B. La pérdida y la alegría de 0,1 van enteras a recursos.
5. **Los viajes de la parte C** son los de `cuentas_C9`: de una decisión a la siguiente. Su coste se mide del turno antes de salir al último del viaje.
6. **«Traer fruta»** es coger del árbol, como en el C7. No he mirado si la lleva a casa.
7. **En la parte D**, la fruta de los matorrales se toma del registro más cercano de antes, con la marca de «segura».
8. **La rejugada (parte E)** se para justo después del último viaje de cada partida. Antes de leer nada, comprueba que decide igual que en el taller. Es suficiente para la pregunta y cuesta menos de la mitad que rejugarlas enteras.

## Lo que no se ha podido saber

- **La amenaza en cada decisión del C7.** Por eso la ilusión de la parte C va sin ella.
- **Lo que pesaba el `ir_frontera` de A.**
- **Las alegrías de tener y dar en cada primera vista (parte D).** Dependen de lo aprendido, que no está guardado. Por eso tampoco el reparto de las tres ni cuántas veces manda cada dimensión.
- **La despensa y el almacén de cada criatura.**
- **El momento exacto de la fruta de un matorral entre dos registros.**

## Cierre

- **Gasto:** 0 créditos de la plataforma y 0 dólares de la consola de Anthropic.
- **Procesos:** al acabar no queda ninguno mío vivo, ni ninguna shell en segundo plano.
- **Commit:** local, sin push.
