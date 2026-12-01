# Curiosidad · prompt C16 · el sellado de la pieza v2

*27 y 28 de noviembre de 2026. Es el experimento sellado del paper nueve:*
- *apuestas escritas y subidas antes de jugar;*
- *semillas que no se habían jugado nunca;*
- *un solo intento, sin retocar nada.*

*No se ha tocado `cantera/paper8`, ninguna clase congelada ni `motor/model.py`. Lo único subido es el sellado. Lo jugado y las cuentas van en un commit local, sin push.*

## En una línea

**Se cumplen 17 de las 18 apuestas. No se cumple la 18** («sale la que está bien»): −0,070 [−0,078, −0,063], entero por debajo de cero, cuando la apuesta pedía por encima.

## Cómo se ha hecho, paso a paso

1. **Identificar.**
   - A y C son `cuerpo_vr1.RG69V` (`cantera/paper8/cuerpo_vr1.py`); B y D son `cuerpo_c7.RG69VP` (`cantera/paper9/cuerpo_c7.py`).
   - Son las del commit `71bac5ae`, el del C7. Los 48 ficheros del repositorio que carga el lanzador son idénticos byte a byte a los de ese commit.
   - Los md5 están en el fichero sellado.
2. **Comprobar que son las mismas.** B y D de la semilla 30201, mundo normal, rejugadas con el lanzador del C7 (`puerta_C16.py`), salen idénticas a las guardadas: el mundo, las criaturas, las muertes y las decisiones una a una (97 303 y 111 364).
3. **Las semillas.** De la 30211 a la 30250, ninguna se había jugado nunca: ni en el repositorio ni en los dos discos externos.
4. **Las medidas.** **Paré aquí la primera vez.**
   - **La apuesta 11 no cuadraba:** su número del taller era del C8 y llevaba las filas de la pieza dentro. Sin ellas, por días, no estaba guardado.
   - **La 18 necesitaba un registro nuevo.**
   - **La 17 citaba tramos distintos** de los de su número.
   - **La 12 era ambigua** en los mundos.
   - **Entre las declaradas,** la c tenía dos distancias posibles y la g no estaba guardada.
   - **Manel decidió:**
     - la 11 se queda sin las filas de la pieza, con un registro nuevo;
     - la 18, igual, con un registro nuevo turno a turno;
     - la 17 pasa a los tramos del taller;
     - la 12, la media en cada mundo;
     - la c, con las dos distancias;
     - la g, con el contador de empates guardado.
   - Manel reescribió los párrafos 11, 12, 17, c, e y g y añadió la medida j.
5. **El lanzador nuevo.** `lanza_C16.py` importa `lanza_C7.py` tal cual y le añade envolturas que solo leen:
   - la felicidad sin las filas de la pieza de cada criatura en cada turno, con la definición de `lanza_C7.py:93-100`;
   - los tres balances con y sin las filas de la pieza, por criatura y día;
   - el contador de empates al acabar;
   - la amenaza y los empates en cada decisión;
   - la fruta de cada matorral en cada turno.

   **Comprobado** rejugando con él B y D (30201, normal):
   - las decisiones salen idénticas a las del C7, una a una;
   - la felicidad sin la pieza que sale de sumar el registro coincide con el total de `lanza_C7`, en las 16 criaturas;
   - la cuenta de la apuesta 18 corrió, sin mirar su valor.
6. **Sellar.**
   - `predicciones_selladas_C16.md` lleva el texto de la mesa, palabra por palabra, con los cambios de Manel. Debajo van las criaturas, las comprobaciones y el fichero y la línea de cada medida. Su md5 es `0e1a4ae915651a23a0d9424d1402a007`.
   - Commit `78d980f5`, con la etiqueta `nueve-sellado-C16`.
   - **La subida.** Antes de subir, `revisa_subida.py` encontró en los commits que subían el correo público de contacto (13 veces, ninguna el privado) y rutas de la carpeta personal. **Paré.**
     - Manel dijo que se subiera así, al taller privado, con el criterio del PUSH-1, sin reescribir la historia ni tapar nada.
     - Subieron la rama `paintball` (61 commits, del prompt 152 a este) y la etiqueta.
     - **GitHub marca la subida a las 21:48:28 UTC del 27 de noviembre**, las 22:48:28 aquí.
     - El fichero sellado del remoto tiene el md5 `0e1a4ae915651a23a0d9424d1402a007`.
7. **Memoria y tiempo.**
   - Hay 37 GB libres para unos 7,8 GB.
   - Las partidas cortas de cada criatura llegaron a entre 183 y 215 MB.
   - Calculé unas 25 horas con 10 a la vez.
8. **Jugar.**
   - **La primera partida empezó a las 22:49:02,** después de la subida, y la última acabó a las 22:17:35 del 28: **23 h 28**.
   - **800 partidas, sin ningún error.** De media, 1 051 s; como mucho, 1 273 s.
   - **El pico de memoria fue de 457 MB por proceso:** 4,6 GB los diez, por debajo del tercio (5,3 GB), pero más de lo que calculé.
   - **En disco,** 6,6 GB.
   - **No se miró ningún resultado** hasta que estuvieron las 800.
9. **Las cuentas:** `cuentas_C16.py`, con las del C7, C8, C9, C12, C13 y C14 importadas sin cambiar ninguna definición. El intervalo es el del ocho: 10.000 remuestreos, 95 %, emparejado por partida.
10. **El GIF** sale de los datos guardados durante las propias partidas: A y B lado a lado, semilla 30211, mundo normal, días 9-16 (`salida/gif_C16_normal_30211.gif`, fuera del commit).

## Errores y desvíos

- **La memoria:** pasó de lo calculado (457 MB frente a unos 311), sin pasar del tercio de la máquina.
- **«Semilla a semilla»:** las partidas entraron en la cola por orden de semilla. Con 10 a la vez, al final de cada semilla las de la siguiente ya empiezan mientras acaban las últimas de la anterior.
- **Las dos paradas antes de sellar** (las medidas y la subida) están contadas arriba. Nada se arregló sin que Manel lo decidiera.
- **En la tabla f,** la diferencia que se da es D − B (las dos criaturas con la pieza). En A y C, «parte de los viajes sin ningún matorral ni árbol nuevo» es la de sus `ir_frontera`.

## Lo que me llama la atención (aparte, no dentro de las apuestas)

- **La 18 sale al revés y en los cinco mundos.** La criatura que decide salir a mirar está, en ese turno, menos feliz (sin la pieza) que las demás de su aldea: de −0,037 en la abundancia a −0,089 en las bestias que crían.
- **La felicidad sin la pieza, por días** (la 11), da −0,042 en los días 1 a 10. Con la pieza dentro (la j) da −0,048. Las dos son parecidas a las del taller.
- **El balance de recursos baja con la pieza dentro** (B − A, −0,022 [−0,037, −0,008]), **pero no sin ella** (+0,007 [−0,007, +0,021]). En D − C, sin la pieza, sube: +0,041 [+0,024, +0,058].
- **En las bestias que crían, B muere menos por la bestia que A:** 27 muertes frente a 41. En el taller había sido al revés: 13 frente a 6.

## Cierre

- **Gasto:** 0 créditos de la plataforma y 0 dólares de la consola de Anthropic.
- **Procesos:** al acabar, ninguno vivo y ninguna shell en segundo plano.
- **Commit:** el de lo jugado y las cuentas, local, sin push. Lo único subido es el sellado.

---

# Las cuentas (salida/cuentas_C16.md)

Partidas leídas: 800.

## Las apuestas

| apuesta | medida | valores | diferencia [95 %] (parejas) | ¿se cumple? |
|---|---|---|---|---|
| 1 | Matorrales salvajes conocidos el día 10, B − A | A 0,888 · B 1,790 | +0,902 [+0,811, +0,992] (200) | **sí** |
| 2 | Mapa visto el día 10, B − A (y al menos 0,08) | A 0,477 · B 0,609 | +0,132 [+0,121, +0,143] (200) | **sí** |
| 3 | Mapa visto el día 40, B − A (y B de media 0,80 o más) | A 0,737 · B 0,851 | +0,114 [+0,105, +0,124] (200) | **sí** |
| 4 | Criaturas que ven el árbol de fruta dulce, por partida, B − A | A 0,530 · B 0,930 | +0,400 [+0,210, +0,590] (200) | **sí** |
| 5 | Fruta del árbol cogida, por partida, B − A | A 2,415 · B 4,905 | +2,490 [+1,230, +3,795] (200) | **sí** |
| 6 | Viajes de mirar por criatura (en A, ir_frontera), B − A | A 3,882 · B 19,474 | +15,592 [+15,169, +16,004] (200) | **sí** |
| 7 | Vivas el día 40, B − A: ni en las 200 ni en las 80 de las sequías entero por debajo de cero | A 6,985 · B 6,965 | -0,020 [-0,130, +0,095] (200) · -0,100 [-0,287, +0,100] (80) | **sí** |
| 8 | Vivas el día 40, B − A, las 200: el intervalo contiene el cero | A 6,985 · B 6,965 | -0,020 [-0,130, +0,095] (200) | **sí** |
| 9 | Daño en la zona salvaje, por partida, B − A (y B al menos 1,5 veces A) | A 92,469 · B 170,990 | +78,521 [+63,684, +93,282] (200) | **sí** |
| 10 | Felicidad de la aldea sin las filas de la pieza, B − A | A 0,674 · B 0,653 | -0,021 [-0,029, -0,013] (200) | **sí** |
| 11 | Felicidad sin las filas de la pieza, B − A, días 1-10 y 11-40 | A 1-10 0,800 · B 1-10 0,758 · A 11-40 0,597 · B 11-40 0,587 | -0,042 [-0,051, -0,033] (200) · -0,010 [-0,021, +0,001] (200) | **sí** |
| 12 | Llamadas «aquí estoy», por partida, B − A (subida de al menos el 30 %; media > 0 en cada mundo) | A 7253,315 · B 12280,465 | +5027,150 [+4256,300, +5810,485] (200) · medias por mundo: abundancia +3860, normal +4844, sequía +4581, sequía dura +5696, bestias que crían +6154 | **sí** |
| 13 | (B − A) − (D − C), mapa visto el día 10 | B − A 0,132 · D − C 0,048 | +0,084 [+0,068, +0,099] (200) | **sí** |
| 14 | Mapa visto el día 40, B − D (y al menos 0,08) | B 0,851 · D 0,712 | +0,139 [+0,129, +0,150] (200) | **sí** |
| 15 | Matorrales salvajes conocidos el día 10, D − C | C 0,541 · D 0,958 | +0,418 [+0,337, +0,500] (200) | **sí** |
| 16 | Felicidad de la aldea sin las filas de la pieza, D − C: no entero por debajo de cero | C 0,651 · D 0,659 | +0,008 [-0,000, +0,016] (200) | **sí** |
| 17 | Dentro de B: ir a mirar, días 36-40 menos días 1-5 (partidas con decisiones de día en los dos tramos) | días 1-5 0,011 · días 36-40 0,001 | -0,010 [-0,011, -0,010] (200) | **sí** |
| 18 | Dentro de B: la felicidad sin la pieza de la que sale a mirar menos la de las demás de su aldea (media por partida) |  | -0,070 [-0,078, -0,063] (200) | **no** |

**Se cumplen 17 de 18.** No se cumplen: 18.

## Las apuestas, por mundo

| apuesta | diferencia | abundancia | normal | sequía | sequía dura | bestias que crían |
|---|---|---|---|---|---|---|
| 1 | B − A | +0,597 [+0,438, +0,769] (40) | +0,901 [+0,697, +1,101] (40) | +0,756 [+0,600, +0,912] (40) | +1,197 [+0,952, +1,454] (40) | +1,059 [+0,872, +1,248] (40) |
| 2 | B − A | +0,094 [+0,073, +0,115] (40) | +0,123 [+0,100, +0,144] (40) | +0,107 [+0,087, +0,126] (40) | +0,175 [+0,152, +0,198] (40) | +0,162 [+0,133, +0,189] (40) |
| 3 | B − A | +0,158 [+0,136, +0,179] (40) | +0,139 [+0,116, +0,162] (40) | +0,106 [+0,091, +0,121] (40) | +0,075 [+0,062, +0,089] (40) | +0,093 [+0,077, +0,110] (40) |
| 4 | B − A | +0,125 [-0,100, +0,375] (40) | +0,150 [-0,175, +0,475] (40) | +0,450 [+0,025, +0,875] (40) | +0,500 [+0,000, +1,000] (40) | +0,775 [+0,275, +1,325] (40) |
| 5 | B − A | +0,100 [-0,250, +0,500] (40) | +0,650 [-1,175, +2,500] (40) | +1,925 [-0,250, +4,150] (40) | +4,375 [+0,325, +8,625] (40) | +5,400 [+1,975, +9,000] (40) |
| 6 | B − A | +12,859 [+12,037, +13,672] (40) | +15,691 [+14,972, +16,403] (40) | +18,216 [+17,375, +19,087] (40) | +15,409 [+14,747, +16,075] (40) | +15,784 [+15,012, +16,556] (40) |
| 7-8 | B − A | +0,025 [+0,000, +0,075] (40) | -0,125 [-0,225, -0,025] (40) | -0,175 [-0,350, +0,000] (40) | -0,025 [-0,375, +0,300] (40) | +0,200 [-0,175, +0,575] (40) |
| 9 | B − A | +39,844 [+25,363, +53,087] (40) | +80,544 [+55,388, +104,213] (40) | +75,331 [+48,356, +107,013] (40) | +87,725 [+47,612, +128,019] (40) | +109,162 [+63,550, +153,869] (40) |
| 10 | B − A | -0,022 [-0,032, -0,013] (40) | -0,020 [-0,037, -0,003] (40) | -0,018 [-0,035, -0,001] (40) | -0,027 [-0,050, -0,004] (40) | -0,018 [-0,036, -0,001] (40) |
| 11 (1-10) | B − A | -0,043 [-0,055, -0,031] (40) | -0,043 [-0,062, -0,024] (40) | -0,046 [-0,058, -0,034] (40) | -0,040 [-0,066, -0,015] (40) | -0,038 [-0,067, -0,008] (40) |
| 11 (11-40) | B − A | -0,016 [-0,027, -0,005] (40) | -0,014 [-0,035, +0,008] (40) | -0,011 [-0,034, +0,012] (40) | +0,003 [-0,034, +0,040] (40) | -0,010 [-0,033, +0,012] (40) |
| 12 | B − A | +3860,225 [+2915,750, +4801,775] (40) | +4843,700 [+3395,175, +6256,050] (40) | +4580,975 [+3107,600, +6101,025] (40) | +5696,375 [+3667,075, +7852,100] (40) | +6154,475 [+3879,975, +8376,100] (40) |
| 14 | B − D | +0,102 [+0,080, +0,124] (40) | +0,188 [+0,166, +0,211] (40) | +0,169 [+0,151, +0,188] (40) | +0,091 [+0,071, +0,111] (40) | +0,146 [+0,131, +0,162] (40) |
| 15 | D − C | +0,441 [+0,284, +0,603] (40) | +0,522 [+0,335, +0,700] (40) | +0,427 [+0,258, +0,606] (40) | +0,485 [+0,278, +0,714] (40) | +0,212 [+0,033, +0,388] (40) |
| 16 | D − C | +0,002 [-0,007, +0,011] (40) | +0,007 [-0,003, +0,018] (40) | +0,015 [-0,004, +0,034] (40) | +0,011 [-0,013, +0,034] (40) | +0,004 [-0,017, +0,027] (40) |
| 13 | (B − A) − (D − C), mapa día 10 | +0,039 [+0,009, +0,069] (40) | +0,088 [+0,060, +0,117] (40) | +0,043 [+0,013, +0,071] (40) | +0,140 [+0,103, +0,180] (40) | +0,110 [+0,073, +0,147] (40) |
| 17 | B, días 36-40 − 1-5 | -0,009 [-0,010, -0,008] (40) | -0,010 [-0,011, -0,009] (40) | -0,009 [-0,010, -0,008] (40) | -0,012 [-0,013, -0,011] (40) | -0,011 [-0,012, -0,010] (40) |
| 18 | B | -0,037 [-0,050, -0,025] (40) | -0,079 [-0,096, -0,062] (40) | -0,080 [-0,098, -0,061] (40) | -0,065 [-0,079, -0,051] (40) | -0,089 [-0,106, -0,072] (40) |

## Las medidas declaradas, sin apuesta


#### a. Vivas el día 40

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 7,97 | 8,00 | 8,00 | 8,00 | +0,03 [+0,00, +0,07] (40) | +0,00 [+0,00, +0,00] (40) |
| normal | 8,00 | 7,88 | 8,00 | 7,88 | -0,12 [-0,23, -0,03] (40) | -0,12 [-0,23, -0,03] (40) |
| sequía | 7,88 | 7,70 | 7,60 | 7,80 | -0,17 [-0,35, +0,00] (40) | +0,20 [-0,03, +0,45] (40) |
| sequía dura | 4,28 | 4,25 | 3,33 | 3,45 | -0,03 [-0,38, +0,30] (40) | +0,12 [-0,30, +0,55] (40) |
| bestias que crían | 6,80 | 7,00 | 6,38 | 6,35 | +0,20 [-0,17, +0,57] (40) | -0,03 [-0,42, +0,38] (40) |
| **las cinco** | 6,99 | 6,96 | 6,66 | 6,70 | -0,02 [-0,13, +0,10] (200) | +0,04 [-0,10, +0,17] (200) |

(B − A) − (D − C), vivas, las 200: -0,06 [-0,24, +0,14] (200).

b. Vivas en las 80 parejas de las dos sequías, B − A: -0,10 [-0,29, +0,10] (80).

#### c. En las bestias que crían

- A: muertes por la bestia 41; a casa en línea recta, media 7,5; en pasos, media 12,1; viajes que ganan con la bestia a la vista y acaban más cerca: 17.
- B: muertes por la bestia 27; a casa en línea recta, media 8,7; en pasos, media 14,1; viajes que ganan con la bestia a la vista y acaban más cerca: 12.
- C: muertes por la bestia 44; a casa en línea recta, media 6,6; en pasos, media 10,4; viajes que ganan con la bestia a la vista y acaban más cerca: 21.
- D: muertes por la bestia 36; a casa en línea recta, media 5,2; en pasos, media 9,9; viajes que ganan con la bestia a la vista y acaban más cerca: 32.
- Vivas, B − A, bestias que crían: +0,20 [-0,17, +0,57] (40).

#### d. En la sequía dura, B − A

- comida comida: A 675,1, B 695,6; B − A +20,5 [-12,7, +51,3] (40).
- comida podrida: A 549,1, B 531,9; B − A -17,2 [-41,8, +9,1] (40).
- fruta del árbol cogida: A 3,5, B 7,9; B − A +4,4 [+0,3, +8,6] (40).
- muertes por hambre (todas las partidas de la sequía dura): A 144, B 134.

#### e. Balance de cuerpo, con las filas de la pieza (cuentas_C8)

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,613 | 0,580 | 0,620 | 0,612 | -0,033 [-0,043, -0,022] (40) | -0,008 [-0,017, +0,000] (40) |
| normal | 0,515 | 0,476 | 0,553 | 0,541 | -0,040 [-0,058, -0,023] (40) | -0,012 [-0,027, +0,002] (40) |
| sequía | 0,449 | 0,413 | 0,436 | 0,446 | -0,036 [-0,059, -0,014] (40) | +0,010 [-0,028, +0,049] (40) |
| sequía dura | -0,027 | -0,066 | -0,077 | -0,075 | -0,039 [-0,083, +0,007] (40) | +0,003 [-0,046, +0,051] (40) |
| bestias que crían | 0,166 | 0,140 | 0,158 | 0,121 | -0,026 [-0,048, -0,003] (40) | -0,037 [-0,078, +0,005] (40) |
| **las cinco** | 0,343 | 0,309 | 0,338 | 0,329 | -0,035 [-0,046, -0,023] (200) | -0,009 [-0,025, +0,007] (200) |

#### e. Balance de cuerpo, sin las filas de la pieza (registro_C16)

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,613 | 0,585 | 0,620 | 0,618 | -0,028 [-0,038, -0,017] (40) | -0,003 [-0,011, +0,006] (40) |
| normal | 0,515 | 0,480 | 0,553 | 0,546 | -0,036 [-0,054, -0,019] (40) | -0,007 [-0,022, +0,007] (40) |
| sequía | 0,449 | 0,416 | 0,436 | 0,451 | -0,033 [-0,056, -0,011] (40) | +0,014 [-0,023, +0,053] (40) |
| sequía dura | -0,027 | -0,062 | -0,077 | -0,070 | -0,036 [-0,080, +0,011] (40) | +0,007 [-0,042, +0,056] (40) |
| bestias que crían | 0,166 | 0,143 | 0,158 | 0,125 | -0,023 [-0,045, -0,000] (40) | -0,033 [-0,074, +0,009] (40) |
| **las cinco** | 0,343 | 0,312 | 0,338 | 0,334 | -0,031 [-0,043, -0,019] (200) | -0,004 [-0,020, +0,011] (200) |

#### e. Balance de recursos, con las filas de la pieza (cuentas_C8)

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 1,086 | 1,038 | 1,015 | 0,996 | -0,048 [-0,073, -0,024] (40) | -0,019 [-0,047, +0,009] (40) |
| normal | 0,771 | 0,774 | 0,647 | 0,662 | +0,003 [-0,015, +0,022] (40) | +0,015 [-0,006, +0,038] (40) |
| sequía | 0,635 | 0,603 | 0,469 | 0,454 | -0,033 [-0,068, +0,002] (40) | -0,015 [-0,051, +0,023] (40) |
| sequía dura | 0,174 | 0,149 | 0,057 | 0,067 | -0,025 [-0,061, +0,011] (40) | +0,010 [-0,044, +0,065] (40) |
| bestias que crían | 0,313 | 0,304 | 0,153 | 0,175 | -0,009 [-0,049, +0,030] (40) | +0,021 [-0,022, +0,068] (40) |
| **las cinco** | 0,596 | 0,573 | 0,468 | 0,471 | -0,022 [-0,037, -0,008] (200) | +0,003 [-0,014, +0,020] (200) |

#### e. Balance de recursos, sin las filas de la pieza (registro_C16)

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 1,086 | 1,077 | 1,015 | 1,041 | -0,009 [-0,034, +0,015] (40) | +0,025 [-0,002, +0,053] (40) |
| normal | 0,771 | 0,805 | 0,647 | 0,703 | +0,034 [+0,015, +0,052] (40) | +0,056 [+0,034, +0,078] (40) |
| sequía | 0,635 | 0,630 | 0,469 | 0,493 | -0,005 [-0,040, +0,029] (40) | +0,024 [-0,013, +0,061] (40) |
| sequía dura | 0,174 | 0,174 | 0,057 | 0,103 | +0,001 [-0,035, +0,038] (40) | +0,046 [-0,008, +0,101] (40) |
| bestias que crían | 0,313 | 0,327 | 0,153 | 0,206 | +0,014 [-0,027, +0,053] (40) | +0,052 [+0,009, +0,099] (40) |
| **las cinco** | 0,596 | 0,603 | 0,468 | 0,509 | +0,007 [-0,007, +0,021] (200) | +0,041 [+0,024, +0,058] (200) |

#### e. Balance de vinculo, con las filas de la pieza (cuentas_C8)

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,501 | 0,477 | 0,701 | 0,695 | -0,024 [-0,032, -0,016] (40) | -0,006 [-0,012, +0,000] (40) |
| normal | 0,408 | 0,374 | 0,622 | 0,617 | -0,034 [-0,049, -0,020] (40) | -0,005 [-0,015, +0,005] (40) |
| sequía | 0,372 | 0,338 | 0,539 | 0,554 | -0,034 [-0,049, -0,019] (40) | +0,015 [-0,008, +0,039] (40) |
| sequía dura | 0,102 | 0,057 | 0,216 | 0,219 | -0,045 [-0,078, -0,012] (40) | +0,003 [-0,029, +0,037] (40) |
| bestias que crían | 0,252 | 0,208 | 0,419 | 0,408 | -0,044 [-0,057, -0,031] (40) | -0,011 [-0,034, +0,014] (40) |
| **las cinco** | 0,327 | 0,291 | 0,499 | 0,499 | -0,036 [-0,045, -0,028] (200) | -0,001 [-0,010, +0,009] (200) |

#### e. Balance de vinculo, sin las filas de la pieza (registro_C16)

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,501 | 0,482 | 0,701 | 0,701 | -0,019 [-0,027, -0,011] (40) | -0,000 [-0,007, +0,006] (40) |
| normal | 0,408 | 0,378 | 0,622 | 0,622 | -0,031 [-0,045, -0,016] (40) | +0,000 [-0,010, +0,010] (40) |
| sequía | 0,372 | 0,341 | 0,539 | 0,559 | -0,031 [-0,045, -0,016] (40) | +0,020 [-0,003, +0,043] (40) |
| sequía dura | 0,102 | 0,061 | 0,216 | 0,223 | -0,041 [-0,075, -0,009] (40) | +0,008 [-0,025, +0,041] (40) |
| bestias que crían | 0,252 | 0,211 | 0,419 | 0,412 | -0,041 [-0,054, -0,028] (40) | -0,007 [-0,030, +0,018] (40) |
| **las cinco** | 0,327 | 0,294 | 0,499 | 0,503 | -0,032 [-0,041, -0,024] (200) | +0,004 [-0,006, +0,014] (200) |

#### e. Medicinas usadas (por partida)

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,2 | 0,8 | 0,1 | 0,6 | +0,6 [+0,3, +0,9] (40) | +0,5 [+0,2, +0,8] (40) |
| normal | 1,5 | 3,1 | 0,6 | 1,6 | +1,6 [+0,8, +2,2] (40) | +1,0 [+0,5, +1,5] (40) |
| sequía | 2,7 | 5,2 | 1,3 | 2,0 | +2,5 [+1,6, +3,3] (40) | +0,7 [+0,2, +1,2] (40) |
| sequía dura | 4,3 | 7,2 | 2,2 | 3,4 | +2,9 [+1,6, +4,2] (40) | +1,2 [+0,1, +2,2] (40) |
| bestias que crían | 3,9 | 5,9 | 1,6 | 3,1 | +2,0 [+1,0, +3,0] (40) | +1,4 [+0,7, +2,1] (40) |
| **las cinco** | 2,5 | 4,4 | 1,2 | 2,1 | +1,9 [+1,5, +2,3] (200) | +1,0 [+0,7, +1,3] (200) |

#### e. Noches fuera de casa (criaturas-noche, por partida)

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 11,3 | 14,8 | 19,1 | 18,1 | +3,5 [+1,4, +5,7] (40) | -1,0 [-3,9, +2,0] (40) |
| normal | 24,7 | 29,5 | 25,7 | 23,4 | +4,8 [+1,7, +7,8] (40) | -2,4 [-5,7, +1,6] (40) |
| sequía | 32,0 | 37,0 | 28,5 | 26,8 | +5,0 [+1,5, +8,5] (40) | -1,7 [-6,9, +3,2] (40) |
| sequía dura | 42,6 | 50,3 | 53,4 | 51,8 | +7,7 [+2,9, +12,8] (40) | -1,6 [-11,3, +7,8] (40) |
| bestias que crían | 42,9 | 49,5 | 31,5 | 32,0 | +6,6 [+2,5, +10,7] (40) | +0,5 [-3,5, +4,6] (40) |
| **las cinco** | 30,7 | 36,2 | 31,6 | 30,4 | +5,5 [+3,9, +7,2] (200) | -1,2 [-3,7, +1,3] (200) |

#### e. Distancia a la hermana: parte del día a más de 7 casillas

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,048 | 0,064 | 0,024 | 0,025 | +0,016 [+0,007, +0,025] (40) | +0,001 [-0,003, +0,005] (40) |
| normal | 0,123 | 0,138 | 0,050 | 0,044 | +0,014 [-0,002, +0,031] (40) | -0,006 [-0,011, -0,001] (40) |
| sequía | 0,139 | 0,152 | 0,058 | 0,061 | +0,014 [+0,000, +0,028] (40) | +0,003 [-0,006, +0,011] (40) |
| sequía dura | 0,155 | 0,189 | 0,086 | 0,076 | +0,034 [+0,016, +0,051] (40) | -0,011 [-0,022, +0,001] (40) |
| bestias que crían | 0,179 | 0,210 | 0,077 | 0,072 | +0,032 [+0,014, +0,050] (40) | -0,006 [-0,015, +0,004] (40) |
| **las cinco** | 0,129 | 0,151 | 0,059 | 0,055 | +0,022 [+0,015, +0,029] (200) | -0,004 [-0,007, -0,000] (200) |

#### f. Mapa visto, día 10

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,404 | 0,498 | 0,386 | 0,441 | +0,094 [+0,073, +0,115] (40) | +0,055 [+0,031, +0,080] (40) |
| normal | 0,480 | 0,602 | 0,432 | 0,467 | +0,123 [+0,100, +0,144] (40) | +0,035 [+0,011, +0,058] (40) |
| sequía | 0,440 | 0,547 | 0,399 | 0,464 | +0,107 [+0,087, +0,126] (40) | +0,065 [+0,041, +0,089] (40) |
| sequía dura | 0,556 | 0,731 | 0,474 | 0,509 | +0,175 [+0,152, +0,198] (40) | +0,035 [+0,006, +0,062] (40) |
| bestias que crían | 0,507 | 0,669 | 0,459 | 0,510 | +0,162 [+0,133, +0,189] (40) | +0,052 [+0,027, +0,075] (40) |
| **las cinco** | 0,477 | 0,609 | 0,430 | 0,478 | +0,132 [+0,121, +0,143] (200) | +0,048 [+0,037, +0,060] (200) |

#### f. Matorrales salvajes conocidos, día 10

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,57 | 1,17 | 0,29 | 0,73 | +0,60 [+0,44, +0,77] (40) | +0,44 [+0,28, +0,60] (40) |
| normal | 0,84 | 1,74 | 0,53 | 1,05 | +0,90 [+0,70, +1,10] (40) | +0,52 [+0,33, +0,70] (40) |
| sequía | 0,68 | 1,44 | 0,44 | 0,87 | +0,76 [+0,60, +0,91] (40) | +0,43 [+0,26, +0,61] (40) |
| sequía dura | 1,34 | 2,54 | 0,69 | 1,18 | +1,20 [+0,95, +1,45] (40) | +0,49 [+0,28, +0,71] (40) |
| bestias que crían | 1,00 | 2,06 | 0,75 | 0,96 | +1,06 [+0,87, +1,25] (40) | +0,21 [+0,03, +0,39] (40) |
| **las cinco** | 0,89 | 1,79 | 0,54 | 0,96 | +0,90 [+0,81, +0,99] (200) | +0,42 [+0,34, +0,50] (200) |

#### f. Mapa visto, día 20

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,465 | 0,592 | 0,441 | 0,522 | +0,127 [+0,106, +0,149] (40) | +0,081 [+0,062, +0,099] (40) |
| normal | 0,584 | 0,745 | 0,511 | 0,557 | +0,162 [+0,140, +0,183] (40) | +0,046 [+0,026, +0,066] (40) |
| sequía | 0,683 | 0,831 | 0,577 | 0,636 | +0,149 [+0,129, +0,169] (40) | +0,059 [+0,032, +0,084] (40) |
| sequía dura | 0,800 | 0,895 | 0,702 | 0,748 | +0,095 [+0,080, +0,111] (40) | +0,046 [+0,024, +0,067] (40) |
| bestias que crían | 0,649 | 0,805 | 0,559 | 0,620 | +0,157 [+0,135, +0,178] (40) | +0,061 [+0,038, +0,083] (40) |
| **las cinco** | 0,636 | 0,774 | 0,558 | 0,616 | +0,138 [+0,128, +0,147] (200) | +0,058 [+0,049, +0,068] (200) |

#### f. Matorrales salvajes conocidos, día 20

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,82 | 1,71 | 0,47 | 1,14 | +0,89 [+0,70, +1,09] (40) | +0,67 [+0,53, +0,82] (40) |
| normal | 1,40 | 2,63 | 0,89 | 1,46 | +1,23 [+1,01, +1,46] (40) | +0,57 [+0,40, +0,75] (40) |
| sequía | 2,01 | 3,25 | 1,23 | 1,72 | +1,25 [+1,03, +1,47] (40) | +0,49 [+0,27, +0,71] (40) |
| sequía dura | 2,85 | 3,79 | 1,93 | 2,49 | +0,95 [+0,66, +1,23] (40) | +0,56 [+0,30, +0,83] (40) |
| bestias que crían | 1,79 | 3,07 | 1,25 | 1,63 | +1,28 [+1,05, +1,49] (40) | +0,38 [+0,22, +0,54] (40) |
| **las cinco** | 1,77 | 2,89 | 1,16 | 1,69 | +1,12 [+1,01, +1,22] (200) | +0,53 [+0,44, +0,62] (200) |

#### f. Mapa visto, día 40

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,533 | 0,691 | 0,496 | 0,589 | +0,158 [+0,136, +0,179] (40) | +0,093 [+0,075, +0,112] (40) |
| normal | 0,700 | 0,838 | 0,577 | 0,650 | +0,139 [+0,116, +0,162] (40) | +0,073 [+0,054, +0,092] (40) |
| sequía | 0,799 | 0,904 | 0,666 | 0,735 | +0,106 [+0,091, +0,121] (40) | +0,069 [+0,047, +0,090] (40) |
| sequía dura | 0,841 | 0,916 | 0,765 | 0,826 | +0,075 [+0,062, +0,089] (40) | +0,060 [+0,037, +0,084] (40) |
| bestias que crían | 0,812 | 0,905 | 0,711 | 0,759 | +0,093 [+0,077, +0,110] (40) | +0,048 [+0,026, +0,070] (40) |
| **las cinco** | 0,737 | 0,851 | 0,643 | 0,712 | +0,114 [+0,105, +0,124] (200) | +0,069 [+0,059, +0,078] (200) |

#### f. Matorrales salvajes conocidos, día 40

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 1,13 | 2,27 | 0,72 | 1,44 | +1,14 [+0,91, +1,39] (40) | +0,72 [+0,57, +0,88] (40) |
| normal | 2,02 | 3,34 | 1,24 | 1,93 | +1,32 [+1,10, +1,54] (40) | +0,69 [+0,52, +0,87] (40) |
| sequía | 2,79 | 3,84 | 1,77 | 2,28 | +1,05 [+0,86, +1,24] (40) | +0,51 [+0,27, +0,75] (40) |
| sequía dura | 3,20 | 4,04 | 2,41 | 2,96 | +0,84 [+0,58, +1,11] (40) | +0,56 [+0,20, +0,90] (40) |
| bestias que crían | 2,97 | 3,88 | 2,13 | 2,57 | +0,91 [+0,69, +1,12] (40) | +0,44 [+0,20, +0,68] (40) |
| **las cinco** | 2,42 | 3,48 | 1,65 | 2,24 | +1,05 [+0,95, +1,16] (200) | +0,58 [+0,47, +0,69] (200) |

#### f. primeras vistas de fruta por criatura, en viaje (B y D)

| mundo | A | B | C | D | D − B |
|---|---|---|---|---|---|
| abundancia | — | 3,25 | — | 3,02 | -0,22 [-0,61, +0,18] (40) |
| normal | — | 3,45 | — | 2,59 | -0,86 [-1,27, -0,47] (40) |
| sequía | — | 3,69 | — | 2,86 | -0,83 [-1,17, -0,50] (40) |
| sequía dura | — | 2,74 | — | 1,92 | -0,82 [-1,15, -0,51] (40) |
| bestias que crían | — | 3,27 | — | 2,25 | -1,02 [-1,41, -0,64] (40) |
| **las cinco** | — | 3,28 | — | 2,53 | -0,75 [-0,92, -0,58] (200) |

#### f. primeras vistas de fruta por criatura, fuera de viaje (B y D)

| mundo | A | B | C | D | D − B |
|---|---|---|---|---|---|
| abundancia | — | 12,15 | — | 9,86 | -2,28 [-2,84, -1,75] (40) |
| normal | — | 15,16 | — | 11,59 | -3,57 [-4,28, -2,83] (40) |
| sequía | — | 15,31 | — | 12,80 | -2,51 [-3,28, -1,74] (40) |
| sequía dura | — | 14,41 | — | 11,93 | -2,48 [-3,21, -1,77] (40) |
| bestias que crían | — | 17,26 | — | 14,93 | -2,33 [-2,85, -1,79] (40) |
| **las cinco** | — | 14,86 | — | 12,22 | -2,63 [-2,94, -2,34] (200) |

#### f. casillas nuevas por viaje (B y D)

| mundo | A | B | C | D | D − B |
|---|---|---|---|---|---|
| abundancia | — | 45,87 | — | 43,39 | -2,48 [-3,85, -1,11] (40) |
| normal | — | 43,80 | — | 40,78 | -3,01 [-4,30, -1,71] (40) |
| sequía | — | 42,25 | — | 40,72 | -1,53 [-2,85, -0,19] (40) |
| sequía dura | — | 44,58 | — | 40,37 | -4,22 [-5,92, -2,42] (40) |
| bestias que crían | — | 40,20 | — | 35,51 | -4,68 [-5,97, -3,41] (40) |
| **las cinco** | — | 43,34 | — | 40,15 | -3,19 [-3,84, -2,55] (200) |

#### f. viajes que no ven ninguna casilla nueva, por criatura (B y D)

| mundo | A | B | C | D | D − B |
|---|---|---|---|---|---|
| abundancia | — | 1,93 | — | 2,09 | +0,16 [-0,23, +0,54] (40) |
| normal | — | 2,73 | — | 2,51 | -0,22 [-0,64, +0,20] (40) |
| sequía | — | 3,25 | — | 2,78 | -0,47 [-0,95, -0,04] (40) |
| sequía dura | — | 2,60 | — | 2,54 | -0,05 [-0,53, +0,43] (40) |
| bestias que crían | — | 4,19 | — | 3,79 | -0,39 [-0,87, +0,09] (40) |
| **las cinco** | — | 2,94 | — | 2,74 | -0,20 [-0,40, +0,01] (200) |

#### f. parte de los viajes sin ningún matorral ni árbol nuevo (B y D)

| mundo | A | B | C | D | D − B |
|---|---|---|---|---|---|
| abundancia | 0,56 | 0,60 | 0,66 | 0,58 | -0,02 [-0,04, +0,00] (40) |
| normal | 0,60 | 0,63 | 0,67 | 0,61 | -0,03 [-0,04, -0,01] (40) |
| sequía | 0,62 | 0,64 | 0,67 | 0,61 | -0,03 [-0,05, -0,01] (40) |
| sequía dura | 0,67 | 0,62 | 0,70 | 0,62 | -0,00 [-0,02, +0,01] (40) |
| bestias que crían | 0,69 | 0,66 | 0,73 | 0,66 | +0,00 [-0,02, +0,02] (40) |
| **las cinco** | 0,63 | 0,63 | 0,69 | 0,62 | -0,01 [-0,02, -0,01] (200) |

#### g. Parte de las decisiones de día con empate exacto en la elegida

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,0519 | 0,0493 | 0,0763 | 0,0775 | -0,0026 [-0,0069, +0,0014] (40) | +0,0012 [-0,0026, +0,0050] (40) |
| normal | 0,0543 | 0,0541 | 0,0665 | 0,0691 | -0,0002 [-0,0034, +0,0030] (40) | +0,0025 [-0,0007, +0,0059] (40) |
| sequía | 0,0535 | 0,0489 | 0,0606 | 0,0609 | -0,0046 [-0,0084, -0,0010] (40) | +0,0003 [-0,0030, +0,0038] (40) |
| sequía dura | 0,0468 | 0,0440 | 0,0508 | 0,0482 | -0,0028 [-0,0054, -0,0001] (40) | -0,0027 [-0,0062, +0,0009] (40) |
| bestias que crían | 0,0587 | 0,0537 | 0,0619 | 0,0653 | -0,0050 [-0,0082, -0,0018] (40) | +0,0034 [-0,0001, +0,0071] (40) |
| **las cinco** | 0,0530 | 0,0500 | 0,0632 | 0,0642 | -0,0030 [-0,0046, -0,0015] (200) | +0,0009 [-0,0006, +0,0026] (200) |

#### g. Parte de las decisiones de día sorteadas

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,0137 | 0,0133 | 0,0130 | 0,0131 | -0,0004 [-0,0015, +0,0006] (40) | +0,0001 [-0,0009, +0,0011] (40) |
| normal | 0,0169 | 0,0170 | 0,0156 | 0,0163 | +0,0001 [-0,0011, +0,0013] (40) | +0,0006 [-0,0003, +0,0016] (40) |
| sequía | 0,0189 | 0,0172 | 0,0176 | 0,0177 | -0,0017 [-0,0028, -0,0004] (40) | +0,0001 [-0,0012, +0,0013] (40) |
| sequía dura | 0,0233 | 0,0222 | 0,0235 | 0,0226 | -0,0011 [-0,0026, +0,0005] (40) | -0,0009 [-0,0023, +0,0006] (40) |
| bestias que crían | 0,0238 | 0,0224 | 0,0227 | 0,0242 | -0,0014 [-0,0026, -0,0002] (40) | +0,0015 [-0,0001, +0,0031] (40) |
| **las cinco** | 0,0193 | 0,0184 | 0,0185 | 0,0188 | -0,0009 [-0,0015, -0,0003] (200) | +0,0003 [-0,0003, +0,0009] (200) |

#### h. En la sequía y la sequía dura, parte de las decisiones de día que son ir a mirar durante la escasez (días 11-15 y 31-35)

- sequía: B 0,0046, D 0,0014; B − D +0,0032 [+0,0028, +0,0037] (40).
- sequía dura: B 0,0033, D 0,0021; B − D +0,0012 [+0,0006, +0,0018] (40).

#### i. Hambre media

| mundo | A | B | C | D | B − A |
|---|---|---|---|---|---|
| abundancia | 4,72 | 4,90 | 4,88 | 4,97 | +0,19 [-0,01, +0,38] (40) |
| normal | 6,08 | 6,08 | 6,33 | 6,45 | +0,00 [-0,24, +0,25] (40) |
| sequía | 8,04 | 8,20 | 9,67 | 9,43 | +0,17 [-0,29, +0,60] (40) |
| sequía dura | 14,36 | 14,25 | 17,01 | 17,18 | -0,11 [-1,02, +0,76] (40) |
| bestias que crían | 10,04 | 10,04 | 11,62 | 11,47 | -0,00 [-0,50, +0,50] (40) |
| **las cinco** | 8,65 | 8,69 | 9,90 | 9,90 | +0,05 [-0,19, +0,27] (200) |

#### i. Fruta recogida en la zona salvaje (por partida)

| mundo | A | B | C | D | B − A |
|---|---|---|---|---|---|
| abundancia | 3,8 | 9,0 | 1,7 | 3,7 | +5,2 [+3,6, +7,0] (40) |
| normal | 15,9 | 23,9 | 5,3 | 8,8 | +8,1 [+5,1, +11,2] (40) |
| sequía | 20,4 | 27,7 | 9,2 | 11,6 | +7,3 [+4,4, +10,0] (40) |
| sequía dura | 16,6 | 21,4 | 8,5 | 10,9 | +4,8 [+2,0, +7,7] (40) |
| bestias que crían | 27,1 | 39,5 | 14,0 | 16,2 | +12,4 [+8,7, +16,2] (40) |
| **las cinco** | 16,8 | 24,3 | 7,7 | 10,2 | +7,6 [+6,2, +8,9] (200) |

#### i. Fruta recogida en el bosque (por partida)

| mundo | A | B | C | D | B − A |
|---|---|---|---|---|---|
| abundancia | 162,8 | 173,3 | 136,2 | 136,8 | +10,6 [+3,9, +17,2] (40) |
| normal | 208,7 | 213,9 | 162,8 | 162,3 | +5,3 [-0,1, +10,8] (40) |
| sequía | 202,6 | 207,0 | 163,8 | 169,2 | +4,3 [-1,2, +9,6] (40) |
| sequía dura | 134,3 | 143,9 | 103,1 | 109,5 | +9,6 [-1,5, +20,7] (40) |
| bestias que crían | 250,6 | 257,7 | 199,6 | 201,3 | +7,1 [+1,2, +13,1] (40) |
| **las cinco** | 191,8 | 199,2 | 153,1 | 155,8 | +7,4 [+4,2, +10,5] (200) |

#### j. Felicidad de la aldea con las filas de la pieza, días 1-10 (como cuentas_C8)

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,920 | 0,873 | 0,898 | 0,895 | -0,047 [-0,059, -0,035] (40) | -0,003 [-0,018, +0,012] (40) |
| normal | 0,826 | 0,776 | 0,802 | 0,823 | -0,049 [-0,068, -0,030] (40) | +0,020 [-0,000, +0,040] (40) |
| sequía | 0,885 | 0,834 | 0,868 | 0,872 | -0,051 [-0,063, -0,039] (40) | +0,004 [-0,015, +0,022] (40) |
| sequía dura | 0,690 | 0,643 | 0,641 | 0,674 | -0,047 [-0,073, -0,022] (40) | +0,033 [-0,005, +0,068] (40) |
| bestias que crían | 0,678 | 0,632 | 0,633 | 0,650 | -0,046 [-0,075, -0,016] (40) | +0,018 [-0,013, +0,050] (40) |
| **las cinco** | 0,800 | 0,752 | 0,768 | 0,783 | -0,048 [-0,057, -0,039] (200) | +0,014 [+0,003, +0,026] (200) |

#### j. Felicidad de la aldea con las filas de la pieza, días 11-40 (como cuentas_C8)

| mundo | A | B | C | D | B − A | D − C |
|---|---|---|---|---|---|---|
| abundancia | 0,917 | 0,898 | 0,902 | 0,895 | -0,019 [-0,031, -0,008] (40) | -0,006 [-0,016, +0,003] (40) |
| normal | 0,776 | 0,756 | 0,782 | 0,766 | -0,019 [-0,041, +0,002] (40) | -0,015 [-0,028, -0,002] (40) |
| sequía | 0,646 | 0,629 | 0,591 | 0,599 | -0,018 [-0,041, +0,005] (40) | +0,008 [-0,022, +0,039] (40) |
| sequía dura | 0,198 | 0,197 | 0,119 | 0,110 | -0,001 [-0,037, +0,036] (40) | -0,009 [-0,042, +0,024] (40) |
| bestias que crían | 0,448 | 0,432 | 0,430 | 0,413 | -0,016 [-0,038, +0,006] (40) | -0,017 [-0,045, +0,013] (40) |
| **las cinco** | 0,597 | 0,583 | 0,565 | 0,557 | -0,014 [-0,025, -0,004] (200) | -0,008 [-0,019, +0,003] (200) |
