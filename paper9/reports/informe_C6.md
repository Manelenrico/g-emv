# Curiosidad · prompt C6 · la pieza v2 a la sombra: el saber como recurso, con peso y placer

*21-nov-2026. Del chat de la curiosidad, no del ocho.*

**Antes de empezar.**
- No había nada del ocho en marcha: ningún proceso de Python.
- **Lo que calculé:** 1 h 20 min, por debajo de tres horas, así que seguí. Ha sido alrededor de una hora; las diez partidas, a la vez, tardaron 23 minutos.
- No se ha tocado ninguna clase de criatura, ni el mundo, ni `motor/model.py`. No se ha editado ningún fichero existente salvo una línea en `STATUS.md`. No se ha usado la clave.

**Ficheros nuevos** (en `cantera/paper9/`):
- `pieza_v2.py`: las dos filas de la pieza (el peso y el placer), N, la cautela y el reparto, como funciones;
- `lanza_C6.py`: reutiliza `lanza_C5.py` tal cual (y con él `lanza_C4.py` y `lanza_C2.py`); solo cambia la valoración a la sombra por la de aquí;
- `cuentas_C6.py` → `salida/cuentas_C6.md`. Pone al lado el V1r, el V3 y la referencia R1 del C5, leídos de las partidas del C5, sin rehacerlos;
- `salida/identidad_C6.json`;
- este informe.

**Fuera del commit:** las partidas (`partidas_C6/`, con `sombra_C6.jsonl.gz` y los registros del C2), `salida/juega_C6.log` y `salida/cuentas_C6.log`.

**Órdenes sueltas, declaradas:**
- una prueba de 2 días, para ver que corría, y una mirada rápida a lo que guardaba; luego borré su carpeta;
- comparar, decisión a decisión, W2 (kp = 0,1 y 0,2) con el V2 del C5 (k = 0,4 y 0,8);
- mirar la hora de los ficheros, para el tiempo;
- pegar las tablas en el informe.

## Lo que he tenido que decidir yo

1. **El alivio del peso.** La criatura, a toda pérdida que tiene en la foto de ahora, le añade en cada foto su alivio: la ganancia G-<fila>, igual a lo que vale ahora menos lo que vale en esa foto, si es más de 1e-9 (`cuerpo_valle.py:2225-2236`). Así lo hacía también la fila vieja. Al peso le he puesto ese mismo alivio (G-R-SABER-PESO).
   - En las opciones que no son ir a mirar, el peso vale lo mismo que ahora, así que no hay alivio.
   - En una opción de ir a mirar, el alivio vale kp × motivo × nuevo × (1 − amenaza).
   - Con la cautela, el peso vale como en las demás y no hay alivio.

   Por eso, en una opción de ir a mirar con la pieza entera, lo que empuja es el peso menor, su alivio y el placer. Si el alivio no debía estar, la pieza pesa menos de lo que se ve aquí.
2. **Los nombres y el reparto:**
   - la pérdida se llama R-SABER-PESO, su alivio G-R-SABER-PESO y el placer G-SABER-PLACER;
   - las tres llevan el reparto de la fila vieja (`CV.C5.REPARTO_CUR`: 0,1 · 0,8 · 0,1), leído, no copiado;
   - se dan de alta solo mientras se valora a la sombra, y la criatura no las ve nunca: las diez idénticas lo confirman.
3. **N** es el mayor «nuevo» de las opciones de ir a mirar que existen ese turno, también las que la cautela deja sin placer. Si no existe ninguna, N = 0 y no hay peso.
4. **El motivo** es el del C5, con las filas de la foto de ahora sin la fila vieja y **sin el peso**: el peso no entra en su propio motivo.
   - W1 y W1p: el mayor de apuro y holgura, con el motor;
   - W2: el mayor de los dos, con la suma.
5. **El V1r y el V3 del C5 al lado.** El «mismo tamaño» lo leo así: el V1r del C5 con k = 2 × kp, porque su fila es la misma que el placer de aquí (kg = 2 × kp, el mismo reparto y la misma cautela).
   - Así, kp = 0,1 · 0,2 · 0,4 va con el V1r de k = 0,2 · 0,4 · 0,8.
   - El V3 va con el mismo k que el V1r.
   - Se leen de las partidas del C5, línea a línea, comprobando que la decisión, la criatura y la ganadora sin cambio son las mismas.
   - También pongo la referencia R1 del C5: la sombra sin pieza, con el motor.
6. **«Manda el apuro o la holgura»** (tabla siete): cuál de los dos es mayor en esa decisión; si son iguales, «empate».
7. **El balance de recursos de la foto de ahora** (tabla diez): ganancia menos pérdida de recursos, sin la fila vieja. Lo doy con la suma (`compone_sumas`, que es el balance guardado, como en el C3b) y con el estado del motor (`c._compone`).
8. **La regla:**
   - «sin la bestia a la vista» son todas las decisiones de día en que no la ve;
   - «la mitad de esos cambios», de los cambios sin la bestia a la vista;
   - «ningún viaje que acabe más cerca», como en el C5, los dos viajes de ir a mirar. Al lado doy también cuántas ganadoras que cambian, de cualquier clase, acaban más cerca.
9. Lo demás, como en el C5: las dos opciones de ir a mirar, «nuevo», la cautela, la ganadora sin cambio, «trabajar», las épocas de la sequía y la distancia a la bestia.

## Comprobación primera: las diez son idénticas a las selladas

La misma comprobación que el C2, el C4 y el C5: muertes, criaturas al acabar, `mundo.jsonl.gz` y `criaturas.jsonl.gz` línea a línea, y además `decisiones`, `balance` y `filas`.

| partida | idéntica | segundos | radio de vista distinto del del mundo | reparto fractal |
|---|---|---|---|---|
| abundancia 30161 | sí | 1384 | 0 | 0 |
| abundancia 30162 | sí | 1362 | 0 | 0 |
| normal 30161 | sí | 1339 | 0 | 0 |
| normal 30162 | sí | 1363 | 0 | 0 |
| sequía 30161 | sí | 1360 | 0 | 0 |
| sequía 30162 | sí | 1330 | 0 | 0 |
| sequía dura 30161 | sí | 955 | 0 | 0 |
| sequía dura 30162 | sí | 962 | 0 | 0 |
| bestias que crían 30161 | sí | 1184 | 0 | 0 |
| bestias que crían 30162 | sí | 1275 | 0 | 0 |

Decisiones de día valoradas a la sombra: 499338; sin filas de la foto de ahora ese turno (no valoradas): 0; que no casan con la misma línea del C5 (turno, criatura o ganadora sin cambio): 0. La ganadora del motor con la fila vieja es la que eligió la criatura en 100,0 %.

## Las tablas

### Uno. En qué parte de las decisiones N es mayor que 0, y lo que valen el peso y el placer

| grupo | decisiones | N > 0 | N medio (cuando > 0) | existe mirar la zona salvaje | existe mirar el bosque |
|---|---|---|---|---|---|
| abundancia | 122732 | 87,7 % | 0,396 | 87,6 % | 88,9 % |
| normal | 108301 | 88,4 % | 0,354 | 86,8 % | 85,5 % |
| sequía | 101671 | 87,9 % | 0,306 | 88,2 % | 69,9 % |
| sequía dura | 72092 | 90,4 % | 0,283 | 87,6 % | 72,3 % |
| bestias que crían | 94542 | 85,2 % | 0,323 | 81,9 % | 76,2 % |
| **las diez** | 499338 | 87,8 % | 0,338 | 86,5 % | 79,5 % |

El peso en la foto de ahora, en las decisiones con N > 0 (con ceros: vale 0 si el motivo es 0 o la amenaza es 1). W1 y W1p llevan el mismo peso.

| variante | kp | grupo | peso > 0 | media | p50 | p90 |
|---|---|---|---|---|---|---|
| W1 | 0,1 | abundancia | 99,5 % | 0,0345 | 0,0356 | 0,0518 |
| W1 | 0,1 | normal | 99,1 % | 0,0289 | 0,0281 | 0,0475 |
| W1 | 0,1 | sequía | 97,6 % | 0,0253 | 0,0238 | 0,0451 |
| W1 | 0,1 | sequía dura | 85,0 % | 0,0205 | 0,0180 | 0,0455 |
| W1 | 0,1 | bestias que crían | 89,1 % | 0,0239 | 0,0250 | 0,0438 |
| W1 | 0,1 | **las diez** | 95,0 % | 0,0274 | 0,0275 | 0,0480 |
| W1 | 0,2 | abundancia | 99,5 % | 0,0690 | 0,0713 | 0,1036 |
| W1 | 0,2 | normal | 99,1 % | 0,0577 | 0,0561 | 0,0949 |
| W1 | 0,2 | sequía | 97,6 % | 0,0505 | 0,0476 | 0,0902 |
| W1 | 0,2 | sequía dura | 85,0 % | 0,0410 | 0,0359 | 0,0909 |
| W1 | 0,2 | bestias que crían | 89,1 % | 0,0478 | 0,0499 | 0,0876 |
| W1 | 0,2 | **las diez** | 95,0 % | 0,0547 | 0,0551 | 0,0959 |
| W1 | 0,4 | abundancia | 99,5 % | 0,1381 | 0,1425 | 0,2072 |
| W1 | 0,4 | normal | 99,1 % | 0,1154 | 0,1122 | 0,1898 |
| W1 | 0,4 | sequía | 97,6 % | 0,1010 | 0,0951 | 0,1803 |
| W1 | 0,4 | sequía dura | 85,0 % | 0,0819 | 0,0718 | 0,1818 |
| W1 | 0,4 | bestias que crían | 89,1 % | 0,0956 | 0,0998 | 0,1752 |
| W1 | 0,4 | **las diez** | 95,0 % | 0,1094 | 0,1101 | 0,1918 |
| W2 | 0,1 | abundancia | 99,5 % | 0,0331 | 0,0343 | 0,0492 |
| W2 | 0,1 | normal | 99,1 % | 0,0278 | 0,0276 | 0,0455 |
| W2 | 0,1 | sequía | 97,6 % | 0,0250 | 0,0230 | 0,0446 |
| W2 | 0,1 | sequía dura | 85,1 % | 0,0205 | 0,0176 | 0,0446 |
| W2 | 0,1 | bestias que crían | 89,1 % | 0,0239 | 0,0248 | 0,0438 |
| W2 | 0,1 | **las diez** | 95,0 % | 0,0267 | 0,0272 | 0,0460 |
| W2 | 0,2 | abundancia | 99,5 % | 0,0663 | 0,0686 | 0,0984 |
| W2 | 0,2 | normal | 99,1 % | 0,0555 | 0,0552 | 0,0909 |
| W2 | 0,2 | sequía | 97,6 % | 0,0500 | 0,0460 | 0,0893 |
| W2 | 0,2 | sequía dura | 85,1 % | 0,0410 | 0,0351 | 0,0893 |
| W2 | 0,2 | bestias que crían | 89,1 % | 0,0478 | 0,0496 | 0,0876 |
| W2 | 0,2 | **las diez** | 95,0 % | 0,0535 | 0,0544 | 0,0919 |
| W2 | 0,4 | abundancia | 99,5 % | 0,1326 | 0,1371 | 0,1968 |
| W2 | 0,4 | normal | 99,1 % | 0,1110 | 0,1103 | 0,1818 |
| W2 | 0,4 | sequía | 97,6 % | 0,0999 | 0,0921 | 0,1785 |
| W2 | 0,4 | sequía dura | 85,1 % | 0,0821 | 0,0702 | 0,1785 |
| W2 | 0,4 | bestias que crían | 89,1 % | 0,0955 | 0,0993 | 0,1752 |
| W2 | 0,4 | **las diez** | 95,0 % | 0,1069 | 0,1088 | 0,1839 |

En la opción de ir a mirar, en las decisiones en que existe: el peso que le queda, el placer, y cuánto baja de media su «d» por las dos filas juntas (frente a la misma opción sin la pieza: motor en W1 y W1p, suma en W2; si sube, sale negativo).

| variante | kp | grupo | opción | peso que le queda (media) | placer > 0 | placer media | p50 | p90 | baja la d (media) |
|---|---|---|---|---|---|---|---|---|---|
| W1 | 0,1 | abundancia | mirar la zona salvaje | 0,0020 | 93,0 % | 0,0639 | 0,0690 | 0,1034 | 0,0192 |
| W1 | 0,1 | abundancia | mirar el bosque | 0,0180 | 95,5 % | 0,0308 | 0,0255 | 0,0605 | -0,0047 |
| W1 | 0,1 | normal | mirar la zona salvaje | 0,0018 | 93,1 % | 0,0540 | 0,0533 | 0,0945 | 0,0239 |
| W1 | 0,1 | normal | mirar el bosque | 0,0139 | 94,9 % | 0,0294 | 0,0257 | 0,0599 | 0,0017 |
| W1 | 0,1 | sequía | mirar la zona salvaje | 0,0016 | 91,0 % | 0,0462 | 0,0427 | 0,0893 | 0,0217 |
| W1 | 0,1 | sequía | mirar el bosque | 0,0129 | 93,4 % | 0,0283 | 0,0248 | 0,0584 | 0,0022 |
| W1 | 0,1 | sequía dura | mirar la zona salvaje | 0,0013 | 80,6 % | 0,0382 | 0,0317 | 0,0905 | 0,0225 |
| W1 | 0,1 | sequía dura | mirar el bosque | 0,0099 | 88,9 % | 0,0284 | 0,0228 | 0,0645 | 0,0087 |
| W1 | 0,1 | bestias que crían | mirar la zona salvaje | 0,0013 | 83,4 % | 0,0450 | 0,0480 | 0,0876 | 0,0238 |
| W1 | 0,1 | bestias que crían | mirar el bosque | 0,0111 | 85,3 % | 0,0275 | 0,0236 | 0,0595 | 0,0048 |
| W1 | 0,1 | **las diez** | mirar la zona salvaje | 0,0016 | 89,1 % | 0,0509 | 0,0508 | 0,0957 | 0,0221 |
| W1 | 0,1 | **las diez** | mirar el bosque | 0,0138 | 92,3 % | 0,0291 | 0,0248 | 0,0607 | 0,0015 |
| W1 | 0,2 | abundancia | mirar la zona salvaje | 0,0040 | 93,0 % | 0,1279 | 0,1381 | 0,2069 | 0,0327 |
| W1 | 0,2 | abundancia | mirar el bosque | 0,0359 | 95,5 % | 0,0616 | 0,0510 | 0,1211 | -0,0107 |
| W1 | 0,2 | normal | mirar la zona salvaje | 0,0035 | 93,1 % | 0,1080 | 0,1067 | 0,1890 | 0,0440 |
| W1 | 0,2 | normal | mirar el bosque | 0,0279 | 94,9 % | 0,0589 | 0,0514 | 0,1199 | 0,0023 |
| W1 | 0,2 | sequía | mirar la zona salvaje | 0,0032 | 91,0 % | 0,0924 | 0,0854 | 0,1785 | 0,0406 |
| W1 | 0,2 | sequía | mirar el bosque | 0,0258 | 93,4 % | 0,0565 | 0,0497 | 0,1167 | 0,0036 |
| W1 | 0,2 | sequía dura | mirar la zona salvaje | 0,0026 | 80,6 % | 0,0764 | 0,0635 | 0,1810 | 0,0430 |
| W1 | 0,2 | sequía dura | mirar el bosque | 0,0198 | 88,9 % | 0,0568 | 0,0455 | 0,1289 | 0,0164 |
| W1 | 0,2 | bestias que crían | mirar la zona salvaje | 0,0025 | 83,4 % | 0,0900 | 0,0961 | 0,1752 | 0,0449 |
| W1 | 0,2 | bestias que crían | mirar el bosque | 0,0221 | 85,3 % | 0,0549 | 0,0473 | 0,1190 | 0,0086 |
| W1 | 0,2 | **las diez** | mirar la zona salvaje | 0,0033 | 89,1 % | 0,1019 | 0,1016 | 0,1915 | 0,0405 |
| W1 | 0,2 | **las diez** | mirar el bosque | 0,0276 | 92,3 % | 0,0582 | 0,0495 | 0,1215 | 0,0019 |
| W1 | 0,4 | abundancia | mirar la zona salvaje | 0,0080 | 93,0 % | 0,2558 | 0,2761 | 0,4137 | 0,0427 |
| W1 | 0,4 | abundancia | mirar el bosque | 0,0718 | 95,5 % | 0,1233 | 0,1019 | 0,2422 | -0,0264 |
| W1 | 0,4 | normal | mirar la zona salvaje | 0,0071 | 93,1 % | 0,2160 | 0,2134 | 0,3780 | 0,0726 |
| W1 | 0,4 | normal | mirar el bosque | 0,0557 | 94,9 % | 0,1177 | 0,1028 | 0,2398 | -0,0000 |
| W1 | 0,4 | sequía | mirar la zona salvaje | 0,0064 | 91,0 % | 0,1849 | 0,1709 | 0,3570 | 0,0702 |
| W1 | 0,4 | sequía | mirar el bosque | 0,0515 | 93,4 % | 0,1131 | 0,0994 | 0,2334 | 0,0033 |
| W1 | 0,4 | sequía dura | mirar la zona salvaje | 0,0051 | 80,6 % | 0,1529 | 0,1270 | 0,3620 | 0,0779 |
| W1 | 0,4 | sequía dura | mirar el bosque | 0,0395 | 88,9 % | 0,1137 | 0,0910 | 0,2579 | 0,0294 |
| W1 | 0,4 | bestias que crían | mirar la zona salvaje | 0,0050 | 83,4 % | 0,1801 | 0,1922 | 0,3504 | 0,0791 |
| W1 | 0,4 | bestias que crían | mirar el bosque | 0,0443 | 85,3 % | 0,1099 | 0,0946 | 0,2380 | 0,0133 |
| W1 | 0,4 | **las diez** | mirar la zona salvaje | 0,0065 | 89,1 % | 0,2038 | 0,2031 | 0,3829 | 0,0666 |
| W1 | 0,4 | **las diez** | mirar el bosque | 0,0552 | 92,3 % | 0,1165 | 0,0990 | 0,2430 | -0,0004 |
| W1p | 0,1 | abundancia | mirar la zona salvaje | 0,0020 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0058 |
| W1p | 0,1 | abundancia | mirar el bosque | 0,0180 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0120 |
| W1p | 0,1 | normal | mirar la zona salvaje | 0,0018 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0072 |
| W1p | 0,1 | normal | mirar el bosque | 0,0139 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0079 |
| W1p | 0,1 | sequía | mirar la zona salvaje | 0,0016 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0065 |
| W1p | 0,1 | sequía | mirar el bosque | 0,0129 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0071 |
| W1p | 0,1 | sequía dura | mirar la zona salvaje | 0,0013 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0069 |
| W1p | 0,1 | sequía dura | mirar el bosque | 0,0099 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0034 |
| W1p | 0,1 | bestias que crían | mirar la zona salvaje | 0,0013 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0074 |
| W1p | 0,1 | bestias que crían | mirar el bosque | 0,0111 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0053 |
| W1p | 0,1 | **las diez** | mirar la zona salvaje | 0,0016 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0067 |
| W1p | 0,1 | **las diez** | mirar el bosque | 0,0138 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0078 |
| W1p | 0,2 | abundancia | mirar la zona salvaje | 0,0040 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0110 |
| W1p | 0,2 | abundancia | mirar el bosque | 0,0359 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0242 |
| W1p | 0,2 | normal | mirar la zona salvaje | 0,0035 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0141 |
| W1p | 0,2 | normal | mirar el bosque | 0,0279 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0160 |
| W1p | 0,2 | sequía | mirar la zona salvaje | 0,0032 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0127 |
| W1p | 0,2 | sequía | mirar el bosque | 0,0258 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0144 |
| W1p | 0,2 | sequía dura | mirar la zona salvaje | 0,0026 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0135 |
| W1p | 0,2 | sequía dura | mirar el bosque | 0,0198 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0069 |
| W1p | 0,2 | bestias que crían | mirar la zona salvaje | 0,0025 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0145 |
| W1p | 0,2 | bestias que crían | mirar el bosque | 0,0221 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0107 |
| W1p | 0,2 | **las diez** | mirar la zona salvaje | 0,0033 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0130 |
| W1p | 0,2 | **las diez** | mirar el bosque | 0,0276 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0158 |
| W1p | 0,4 | abundancia | mirar la zona salvaje | 0,0080 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0194 |
| W1p | 0,4 | abundancia | mirar el bosque | 0,0718 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0493 |
| W1p | 0,4 | normal | mirar la zona salvaje | 0,0071 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0265 |
| W1p | 0,4 | normal | mirar el bosque | 0,0557 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0326 |
| W1p | 0,4 | sequía | mirar la zona salvaje | 0,0064 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0242 |
| W1p | 0,4 | sequía | mirar el bosque | 0,0515 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0294 |
| W1p | 0,4 | sequía dura | mirar la zona salvaje | 0,0051 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0261 |
| W1p | 0,4 | sequía dura | mirar el bosque | 0,0395 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0143 |
| W1p | 0,4 | bestias que crían | mirar la zona salvaje | 0,0050 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0279 |
| W1p | 0,4 | bestias que crían | mirar el bosque | 0,0443 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0219 |
| W1p | 0,4 | **las diez** | mirar la zona salvaje | 0,0065 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | 0,0244 |
| W1p | 0,4 | **las diez** | mirar el bosque | 0,0552 | 0,0 % | 0,0000 | 0,0000 | 0,0000 | -0,0323 |
| W2 | 0,1 | abundancia | mirar la zona salvaje | 0,0020 | 93,0 % | 0,0613 | 0,0658 | 0,0983 | 0,0900 |
| W2 | 0,1 | abundancia | mirar el bosque | 0,0171 | 95,5 % | 0,0298 | 0,0246 | 0,0591 | 0,0275 |
| W2 | 0,1 | normal | mirar la zona salvaje | 0,0018 | 93,1 % | 0,0518 | 0,0521 | 0,0908 | 0,0760 |
| W2 | 0,1 | normal | mirar el bosque | 0,0133 | 94,9 % | 0,0286 | 0,0243 | 0,0589 | 0,0296 |
| W2 | 0,1 | sequía | mirar la zona salvaje | 0,0016 | 91,0 % | 0,0457 | 0,0413 | 0,0893 | 0,0669 |
| W2 | 0,1 | sequía | mirar el bosque | 0,0128 | 93,4 % | 0,0282 | 0,0243 | 0,0577 | 0,0295 |
| W2 | 0,1 | sequía dura | mirar la zona salvaje | 0,0013 | 80,8 % | 0,0382 | 0,0312 | 0,0893 | 0,0561 |
| W2 | 0,1 | sequía dura | mirar el bosque | 0,0098 | 88,9 % | 0,0285 | 0,0223 | 0,0645 | 0,0330 |
| W2 | 0,1 | bestias que crían | mirar la zona salvaje | 0,0013 | 83,4 % | 0,0450 | 0,0477 | 0,0876 | 0,0662 |
| W2 | 0,1 | bestias que crían | mirar el bosque | 0,0111 | 85,3 % | 0,0273 | 0,0231 | 0,0596 | 0,0299 |
| W2 | 0,1 | **las diez** | mirar la zona salvaje | 0,0016 | 89,1 % | 0,0497 | 0,0496 | 0,0915 | 0,0729 |
| W2 | 0,1 | **las diez** | mirar el bosque | 0,0134 | 92,3 % | 0,0286 | 0,0238 | 0,0595 | 0,0295 |
| W2 | 0,2 | abundancia | mirar la zona salvaje | 0,0039 | 93,0 % | 0,1226 | 0,1316 | 0,1967 | 0,1800 |
| W2 | 0,2 | abundancia | mirar el bosque | 0,0343 | 95,5 % | 0,0595 | 0,0491 | 0,1181 | 0,0550 |
| W2 | 0,2 | normal | mirar la zona salvaje | 0,0035 | 93,1 % | 0,1037 | 0,1042 | 0,1817 | 0,1520 |
| W2 | 0,2 | normal | mirar el bosque | 0,0266 | 94,9 % | 0,0572 | 0,0486 | 0,1178 | 0,0592 |
| W2 | 0,2 | sequía | mirar la zona salvaje | 0,0032 | 91,0 % | 0,0914 | 0,0826 | 0,1785 | 0,1338 |
| W2 | 0,2 | sequía | mirar el bosque | 0,0255 | 93,4 % | 0,0563 | 0,0487 | 0,1154 | 0,0589 |
| W2 | 0,2 | sequía dura | mirar la zona salvaje | 0,0026 | 80,8 % | 0,0765 | 0,0624 | 0,1785 | 0,1121 |
| W2 | 0,2 | sequía dura | mirar el bosque | 0,0196 | 88,9 % | 0,0571 | 0,0447 | 0,1289 | 0,0660 |
| W2 | 0,2 | bestias que crían | mirar la zona salvaje | 0,0025 | 83,4 % | 0,0900 | 0,0954 | 0,1751 | 0,1325 |
| W2 | 0,2 | bestias que crían | mirar el bosque | 0,0221 | 85,3 % | 0,0547 | 0,0463 | 0,1192 | 0,0599 |
| W2 | 0,2 | **las diez** | mirar la zona salvaje | 0,0033 | 89,1 % | 0,0994 | 0,0993 | 0,1829 | 0,1459 |
| W2 | 0,2 | **las diez** | mirar el bosque | 0,0268 | 92,3 % | 0,0572 | 0,0476 | 0,1190 | 0,0590 |
| W2 | 0,4 | abundancia | mirar la zona salvaje | 0,0079 | 93,0 % | 0,2452 | 0,2632 | 0,3934 | 0,3600 |
| W2 | 0,4 | abundancia | mirar el bosque | 0,0686 | 95,5 % | 0,1190 | 0,0983 | 0,2362 | 0,1100 |
| W2 | 0,4 | normal | mirar la zona salvaje | 0,0070 | 93,1 % | 0,2073 | 0,2083 | 0,3633 | 0,3040 |
| W2 | 0,4 | normal | mirar el bosque | 0,0531 | 94,9 % | 0,1144 | 0,0971 | 0,2357 | 0,1184 |
| W2 | 0,4 | sequía | mirar la zona salvaje | 0,0064 | 91,0 % | 0,1827 | 0,1653 | 0,3570 | 0,2677 |
| W2 | 0,4 | sequía | mirar el bosque | 0,0510 | 93,4 % | 0,1126 | 0,0973 | 0,2308 | 0,1179 |
| W2 | 0,4 | sequía dura | mirar la zona salvaje | 0,0053 | 80,8 % | 0,1530 | 0,1247 | 0,3570 | 0,2242 |
| W2 | 0,4 | sequía dura | mirar el bosque | 0,0391 | 88,9 % | 0,1141 | 0,0894 | 0,2579 | 0,1320 |
| W2 | 0,4 | bestias que crían | mirar la zona salvaje | 0,0051 | 83,4 % | 0,1800 | 0,1909 | 0,3502 | 0,2650 |
| W2 | 0,4 | bestias que crían | mirar el bosque | 0,0443 | 85,3 % | 0,1094 | 0,0926 | 0,2383 | 0,1198 |
| W2 | 0,4 | **las diez** | mirar la zona salvaje | 0,0065 | 89,1 % | 0,1988 | 0,1986 | 0,3659 | 0,2917 |
| W2 | 0,4 | **las diez** | mirar el bosque | 0,0536 | 92,3 % | 0,1144 | 0,0952 | 0,2380 | 0,1180 |

### Dos. En qué parte de las decisiones cambia la ganadora, y hacia qué

R1 (del C5): la sombra sin pieza (solo se quitan la fila vieja y el ir_frontera, y entran las dos opciones de ir a mirar sin fila), con el motor; es la referencia. En V3 no hay opciones de ir a mirar: su viaje es el ir_frontera de la criatura, que va en «otra cosa».

| variante | kp | grupo | decisiones | cambia | a mirar la zona salvaje | a mirar el bosque | a otra cosa | las otras más frecuentes |
|---|---|---|---|---|---|---|---|---|
| R1 (C5) | — | abundancia | 122732 | 0,4 % | 0,8 % | 0,0 % | 99,2 % | quedarse 251; mover 83; ir_casa 38 |
| R1 (C5) | — | normal | 108301 | 0,4 % | 1,4 % | 0,0 % | 98,6 % | quedarse 272; mover 70; coger 20 |
| R1 (C5) | — | sequía | 101671 | 0,4 % | 3,2 % | 0,0 % | 96,8 % | quedarse 237; ir_casa 38; mover 37 |
| R1 (C5) | — | sequía dura | 72092 | 0,6 % | 1,1 % | 0,0 % | 98,9 % | quedarse 248; mover 103; coger 21 |
| R1 (C5) | — | bestias que crían | 94542 | 0,4 % | 7,3 % | 0,0 % | 92,7 % | quedarse 173; mover 73; ir_casa 22 |
| R1 (C5) | — | **las diez** | 499338 | 0,4 % | 2,5 % | 0,0 % | 97,5 % | quedarse 1181; mover 366; ir_casa 121 |
| W1 | 0,1 | abundancia | 122732 | 1,1 % | 13,0 % | 25,0 % | 62,0 % | coger 212; quedarse 203; mover 154 |
| W1 | 0,1 | normal | 108301 | 1,4 % | 12,0 % | 49,9 % | 38,2 % | quedarse 220; mover 136; trabajar_planta 66 |
| W1 | 0,1 | sequía | 101671 | 1,2 % | 23,9 % | 32,2 % | 43,8 % | quedarse 189; mover 87; ir_objeto 40 |
| W1 | 0,1 | sequía dura | 72092 | 1,8 % | 14,4 % | 54,1 % | 31,5 % | quedarse 187; mover 107; ir_pareja 29 |
| W1 | 0,1 | bestias que crían | 94542 | 1,0 % | 29,8 % | 25,5 % | 44,7 % | quedarse 145; coger 86; mover 69 |
| W1 | 0,1 | **las diez** | 499338 | 1,3 % | 17,8 % | 38,3 % | 43,9 % | quedarse 944; mover 553; coger 386 |
| W1p | 0,1 | abundancia | 122732 | 1,1 % | 7,4 % | 30,3 % | 62,3 % | coger 212; quedarse 206; mover 154 |
| W1p | 0,1 | normal | 108301 | 1,1 % | 11,0 % | 41,7 % | 47,3 % | quedarse 223; mover 137; trabajar_planta 66 |
| W1p | 0,1 | sequía | 101671 | 1,2 % | 14,9 % | 39,9 % | 45,2 % | quedarse 192; mover 87; ir_casa 40 |
| W1p | 0,1 | sequía dura | 72092 | 1,5 % | 14,8 % | 47,8 % | 37,4 % | quedarse 185; mover 107; ir_pareja 29 |
| W1p | 0,1 | bestias que crían | 94542 | 0,9 % | 28,9 % | 20,4 % | 50,7 % | quedarse 145; coger 86; mover 72 |
| W1p | 0,1 | **las diez** | 499338 | 1,1 % | 14,5 % | 36,6 % | 49,0 % | quedarse 951; mover 557; coger 386 |
| W2 | 0,1 | abundancia | 122732 | 0,8 % | 19,4 % | 55,0 % | 25,6 % | quedarse 84; ir_matorral 41; coger 26 |
| W2 | 0,1 | normal | 108301 | 0,8 % | 15,6 % | 60,4 % | 24,0 % | quedarse 103; ir_botin 24; coger 22 |
| W2 | 0,1 | sequía | 101671 | 0,9 % | 24,3 % | 51,3 % | 24,5 % | quedarse 97; ir_matorral 42; coger 24 |
| W2 | 0,1 | sequía dura | 72092 | 1,4 % | 15,7 % | 61,6 % | 22,7 % | quedarse 92; coger 41; mover 26 |
| W2 | 0,1 | bestias que crían | 94542 | 0,6 % | 30,3 % | 41,4 % | 28,4 % | quedarse 66; mover 30; ir_pareja 16 |
| W2 | 0,1 | **las diez** | 499338 | 0,9 % | 20,2 % | 55,1 % | 24,7 % | quedarse 442; coger 116; ir_matorral 94 |
| V1r (C5, k 0,2) | 0,1 | abundancia | 122732 | 0,5 % | 1,6 % | 13,1 % | 85,3 % | quedarse 229; mover 79; ir_casa 38 |
| V1r (C5, k 0,2) | 0,1 | normal | 108301 | 0,5 % | 7,9 % | 21,2 % | 70,9 % | quedarse 249; mover 67; coger 20 |
| V1r (C5, k 0,2) | 0,1 | sequía | 101671 | 0,5 % | 7,5 % | 20,3 % | 72,2 % | quedarse 213; ir_casa 38; mover 32 |
| V1r (C5, k 0,2) | 0,1 | sequía dura | 72092 | 0,8 % | 3,7 % | 20,7 % | 75,6 % | quedarse 225; mover 101; coger 21 |
| V1r (C5, k 0,2) | 0,1 | bestias que crían | 94542 | 0,4 % | 9,5 % | 12,0 % | 78,5 % | quedarse 163; mover 66; ir_casa 22 |
| V1r (C5, k 0,2) | 0,1 | **las diez** | 499338 | 0,5 % | 5,8 % | 17,8 % | 76,5 % | quedarse 1079; mover 345; ir_casa 120 |
| V3 (C5, k 0,2) | 0,1 | abundancia | 122732 | 9,7 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 3832; mover 2499; ir_pareja 2021 |
| V3 (C5, k 0,2) | 0,1 | normal | 108301 | 9,2 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 2693; ir_pareja 1772; mover 1732 |
| V3 (C5, k 0,2) | 0,1 | sequía | 101671 | 7,0 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 2376; ir_pareja 1267; mover 1169 |
| V3 (C5, k 0,2) | 0,1 | sequía dura | 72092 | 9,4 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 1690; ir_pareja 1398; ir_bosque 1217 |
| V3 (C5, k 0,2) | 0,1 | bestias que crían | 94542 | 4,1 % | 0,0 % | 0,0 % | 100,0 % | ir_pareja 745; ir_botin 744; mover 689 |
| V3 (C5, k 0,2) | 0,1 | **las diez** | 499338 | 7,9 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 11335; mover 7210; ir_pareja 7203 |
| W1 | 0,2 | abundancia | 122732 | 1,9 % | 12,7 % | 36,4 % | 50,9 % | coger 352; mover 244; quedarse 192 |
| W1 | 0,2 | normal | 108301 | 2,5 % | 25,3 % | 45,6 % | 29,1 % | mover 210; quedarse 190; trabajar_planta 127 |
| W1 | 0,2 | sequía | 101671 | 2,5 % | 43,7 % | 30,7 % | 25,6 % | quedarse 170; mover 131; ir_objeto 69 |
| W1 | 0,2 | sequía dura | 72092 | 3,2 % | 34,4 % | 46,2 % | 19,4 % | quedarse 154; mover 119; trabajar_planta 44 |
| W1 | 0,2 | bestias que crían | 94542 | 1,8 % | 34,5 % | 33,7 % | 31,9 % | quedarse 126; coger 103; mover 80 |
| W1 | 0,2 | **las diez** | 499338 | 2,3 % | 30,0 % | 38,9 % | 31,1 % | quedarse 832; mover 784; coger 592 |
| W1p | 0,2 | abundancia | 122732 | 1,9 % | 12,7 % | 36,1 % | 51,2 % | coger 352; mover 244; quedarse 195 |
| W1p | 0,2 | normal | 108301 | 2,0 % | 13,4 % | 49,1 % | 37,5 % | mover 214; quedarse 191; trabajar_planta 127 |
| W1p | 0,2 | sequía | 101671 | 1,8 % | 19,5 % | 44,3 % | 36,2 % | quedarse 173; mover 131; ir_objeto 70 |
| W1p | 0,2 | sequía dura | 72092 | 2,1 % | 14,6 % | 56,2 % | 29,2 % | quedarse 155; mover 119; trabajar_planta 44 |
| W1p | 0,2 | bestias que crían | 94542 | 1,3 % | 25,6 % | 27,5 % | 46,9 % | quedarse 138; coger 103; mover 82 |
| W1p | 0,2 | **las diez** | 499338 | 1,8 % | 16,4 % | 43,1 % | 40,5 % | quedarse 852; mover 790; coger 592 |
| W2 | 0,2 | abundancia | 122732 | 1,2 % | 20,1 % | 63,6 % | 16,3 % | quedarse 74; ir_matorral 41; coger 26 |
| W2 | 0,2 | normal | 108301 | 1,2 % | 13,1 % | 72,3 % | 14,6 % | quedarse 94; ir_botin 24; coger 22 |
| W2 | 0,2 | sequía | 101671 | 1,4 % | 27,2 % | 57,8 % | 15,0 % | quedarse 87; ir_matorral 42; coger 24 |
| W2 | 0,2 | sequía dura | 72092 | 1,8 % | 16,5 % | 67,4 % | 16,2 % | quedarse 84; coger 41; mover 26 |
| W2 | 0,2 | bestias que crían | 94542 | 1,0 % | 46,8 % | 37,5 % | 15,6 % | quedarse 58; mover 30; ir_pareja 16 |
| W2 | 0,2 | **las diez** | 499338 | 1,3 % | 23,3 % | 61,2 % | 15,5 % | quedarse 397; coger 116; ir_matorral 93 |
| V1r (C5, k 0,4) | 0,2 | abundancia | 122732 | 0,5 % | 2,9 % | 20,5 % | 76,6 % | quedarse 214; mover 79; ir_casa 38 |
| V1r (C5, k 0,4) | 0,2 | normal | 108301 | 0,8 % | 9,1 % | 45,5 % | 45,5 % | quedarse 231; mover 67; coger 20 |
| V1r (C5, k 0,4) | 0,2 | sequía | 101671 | 0,7 % | 12,1 % | 34,1 % | 53,8 % | quedarse 198; ir_casa 38; mover 32 |
| V1r (C5, k 0,4) | 0,2 | sequía dura | 72092 | 1,2 % | 14,9 % | 39,4 % | 45,7 % | quedarse 209; mover 100; coger 21 |
| V1r (C5, k 0,4) | 0,2 | bestias que crían | 94542 | 0,7 % | 30,4 % | 21,4 % | 48,2 % | quedarse 154; mover 65; ir_casa 22 |
| V1r (C5, k 0,4) | 0,2 | **las diez** | 499338 | 0,7 % | 13,6 % | 33,5 % | 52,9 % | quedarse 1006; mover 343; ir_casa 120 |
| V3 (C5, k 0,4) | 0,2 | abundancia | 122732 | 19,4 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 7611; mover 4453; ir_pareja 4026 |
| V3 (C5, k 0,4) | 0,2 | normal | 108301 | 16,9 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 4778; ir_pareja 3396; ir_bosque 2260 |
| V3 (C5, k 0,4) | 0,2 | sequía | 101671 | 12,7 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 3971; ir_bosque 2189; ir_pareja 1934 |
| V3 (C5, k 0,4) | 0,2 | sequía dura | 72092 | 14,4 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 2543; ir_botin 2071; ir_pareja 1655 |
| V3 (C5, k 0,4) | 0,2 | bestias que crían | 94542 | 8,2 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 1684; mover 1165; ir_pareja 1107 |
| V3 (C5, k 0,4) | 0,2 | **las diez** | 499338 | 14,6 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 20115; ir_pareja 12118; mover 10693 |
| W1 | 0,4 | abundancia | 122732 | 3,6 % | 20,5 % | 36,6 % | 42,9 % | coger 560; mover 384; trabajar_planta 234 |
| W1 | 0,4 | normal | 108301 | 6,7 % | 46,4 % | 39,3 % | 14,4 % | mover 225; ir_objeto 214; trabajar_planta 188 |
| W1 | 0,4 | sequía | 101671 | 7,0 % | 52,1 % | 33,3 % | 14,7 % | mover 191; ir_objeto 175; quedarse 158 |
| W1 | 0,4 | sequía dura | 72092 | 9,4 % | 52,4 % | 40,5 % | 7,1 % | quedarse 133; mover 126; trabajar_planta 95 |
| W1 | 0,4 | bestias que crían | 94542 | 4,9 % | 54,9 % | 30,6 % | 14,5 % | coger 143; quedarse 114; mover 98 |
| W1 | 0,4 | **las diez** | 499338 | 6,0 % | 46,6 % | 36,4 % | 17,0 % | mover 1024; coger 902; quedarse 766 |
| W1p | 0,4 | abundancia | 122732 | 3,1 % | 12,4 % | 37,2 % | 50,3 % | coger 559; mover 388; trabajar_planta 232 |
| W1p | 0,4 | normal | 108301 | 3,5 % | 23,6 % | 44,9 % | 31,6 % | ir_objeto 297; mover 268; trabajar_planta 192 |
| W1p | 0,4 | sequía | 101671 | 4,1 % | 40,2 % | 34,4 % | 25,4 % | mover 194; quedarse 180; ir_objeto 175 |
| W1p | 0,4 | sequía dura | 72092 | 4,4 % | 38,7 % | 45,7 % | 15,7 % | quedarse 139; mover 130; trabajar_planta 95 |
| W1p | 0,4 | bestias que crían | 94542 | 2,6 % | 34,3 % | 36,8 % | 28,9 % | coger 142; ir_objeto 128; quedarse 115 |
| W1p | 0,4 | **las diez** | 499338 | 3,5 % | 29,5 % | 39,7 % | 30,9 % | mover 1079; coger 897; quedarse 832 |
| W2 | 0,4 | abundancia | 122732 | 3,9 % | 67,0 % | 28,7 % | 4,3 % | quedarse 65; ir_matorral 41; coger 25 |
| W2 | 0,4 | normal | 108301 | 3,0 % | 38,3 % | 56,6 % | 5,1 % | quedarse 85; coger 22; mover 15 |
| W2 | 0,4 | sequía | 101671 | 2,7 % | 48,4 % | 44,5 % | 7,1 % | quedarse 79; ir_matorral 42; coger 23 |
| W2 | 0,4 | sequía dura | 72092 | 3,8 % | 38,8 % | 54,0 % | 7,1 % | quedarse 71; coger 41; mover 26 |
| W2 | 0,4 | bestias que crían | 94542 | 2,2 % | 63,4 % | 30,1 % | 6,5 % | quedarse 52; mover 29; ir_pareja 16 |
| W2 | 0,4 | **las diez** | 499338 | 3,1 % | 52,3 % | 41,9 % | 5,8 % | quedarse 352; coger 114; ir_matorral 93 |
| V1r (C5, k 0,8) | 0,4 | abundancia | 122732 | 0,7 % | 13,4 % | 34,0 % | 52,6 % | quedarse 199; mover 79; ir_casa 37 |
| V1r (C5, k 0,8) | 0,4 | normal | 108301 | 1,4 % | 31,1 % | 46,2 % | 22,7 % | quedarse 212; mover 62; coger 20 |
| V1r (C5, k 0,8) | 0,4 | sequía | 101671 | 1,5 % | 46,9 % | 29,9 % | 23,2 % | quedarse 183; ir_casa 37; mover 32 |
| V1r (C5, k 0,8) | 0,4 | sequía dura | 72092 | 2,1 % | 35,7 % | 40,1 % | 24,1 % | quedarse 190; mover 100; coger 21 |
| V1r (C5, k 0,8) | 0,4 | bestias que crían | 94542 | 1,0 % | 38,9 % | 32,8 % | 28,3 % | quedarse 139; mover 62; coger 18 |
| V1r (C5, k 0,8) | 0,4 | **las diez** | 499338 | 1,3 % | 34,7 % | 37,3 % | 28,0 % | quedarse 923; mover 335; ir_casa 109 |
| V3 (C5, k 0,8) | 0,4 | abundancia | 122732 | 34,4 % | 0,0 % | 0,0 % | 100,0 % | ir_botin 9663; ir_bosque 7460; ir_matorral 6063 |
| V3 (C5, k 0,8) | 0,4 | normal | 108301 | 31,4 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 9149; ir_frontera 5212; ir_botin 5063 |
| V3 (C5, k 0,8) | 0,4 | sequía | 101671 | 20,3 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 6135; ir_botin 3673; ir_pareja 2313 |
| V3 (C5, k 0,8) | 0,4 | sequía dura | 72092 | 24,5 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 7013; ir_frontera 2880; ir_botin 1781 |
| V3 (C5, k 0,8) | 0,4 | bestias que crían | 94542 | 16,7 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 3740; ir_frontera 2995; ir_botin 2355 |
| V3 (C5, k 0,8) | 0,4 | **las diez** | 499338 | 26,1 % | 0,0 % | 0,0 % | 100,0 % | ir_bosque 33497; ir_botin 22535; ir_frontera 16087 |

### Tres. Qué opción deja de ganar en los cambios (las diez)

La que ganaba sin cambio (la del mismo valorador con la fila vieja). «ir_frontera» va aparte: en la sombra no cuenta, así que cuando era la ganadora, siempre cambia.

| variante | kp | cambian | quedarse | trabajar | ir_frontera | lo demás | lo demás, las más frecuentes |
|---|---|---|---|---|---|---|---|
| R1 (C5) | — | 2195 | 16,1 % | 3,3 % | 15,7 % | 65,0 % | mover 423; ir_pareja 409; ir_bosque 147 |
| W1 | 0,1 | 6264 | 62,8 % | 1,5 % | 5,5 % | 30,2 % | mover 567; ir_pareja 505; ir_bosque 247 |
| W1p | 0,1 | 5646 | 60,8 % | 1,6 % | 6,1 % | 31,5 % | mover 528; ir_pareja 476; ir_bosque 224 |
| W2 | 0,1 | 4292 | 52,9 % | 2,0 % | 5,7 % | 39,4 % | mover 393; ir_pareja 366; ir_bosque 240 |
| V1r (C5, k 0,2) | 0,1 | 2602 | 23,8 % | 2,8 % | 13,2 % | 60,1 % | mover 476; ir_pareja 422; ir_bosque 207 |
| V3 (C5, k 0,2) | 0,1 | 39611 | 89,4 % | 1,1 % | 0,0 % | 9,5 % | mover 1213; coger 729; ir_pareja 477 |
| W1 | 0,2 | 11548 | 71,8 % | 1,7 % | 3,0 % | 23,6 % | mover 711; ir_pareja 646; ir_bosque 328 |
| W1p | 0,2 | 9032 | 70,1 % | 1,9 % | 3,8 % | 24,2 % | mover 617; ir_pareja 560; ir_bosque 265 |
| W2 | 0,2 | 6444 | 57,1 % | 3,8 % | 3,8 % | 35,3 % | dar 428; mover 422; ir_pareja 404 |
| V1r (C5, k 0,4) | 0,2 | 3623 | 42,1 % | 2,1 % | 9,5 % | 46,3 % | mover 522; ir_pareja 450; ir_bosque 231 |
| V3 (C5, k 0,4) | 0,2 | 73142 | 89,1 % | 1,8 % | 0,0 % | 9,1 % | mover 1861; coger 1372; ir_pareja 931 |
| W1 | 0,4 | 30077 | 77,4 % | 3,8 % | 1,1 % | 17,6 % | mover 1156; ir_pareja 1120; ir_matorral 568 |
| W1p | 0,4 | 17474 | 74,4 % | 3,0 % | 2,0 % | 20,6 % | mover 859; ir_pareja 816; ir_bosque 351 |
| W2 | 0,4 | 15522 | 64,8 % | 5,2 % | 1,6 % | 28,4 % | dar 984; ir_pareja 754; mover 512 |
| V1r (C5, k 0,8) | 0,4 | 6438 | 60,8 % | 1,5 % | 5,3 % | 32,4 % | mover 596; ir_pareja 529; ir_bosque 309 |
| V3 (C5, k 0,8) | 0,4 | 130321 | 86,6 % | 3,4 % | 0,0 % | 10,0 % | mover 2945; coger 2716; ir_pareja 1879 |

### Cuatro. Con la bestia a la vista (las diez: 1473 decisiones de día)

| variante | kp | cambian | hacia ir a mirar | de esas, acaban más cerca de la bestia | (cualquier ganadora que cambia y acaba más cerca de la bestia) |
|---|---|---|---|---|---|
| R1 (C5) | — | 7 | 2 | 0 | 0 |
| W1 | 0,1 | 7 | 2 | 0 | 0 |
| W1p | 0,1 | 7 | 2 | 0 | 0 |
| W2 | 0,1 | 3 | 1 | 0 | 0 |
| V1r (C5, k 0,2) | 0,1 | 7 | 2 | 0 | 0 |
| V3 (C5, k 0,2) | 0,1 | 1 | 0 | 0 | 0 |
| W1 | 0,2 | 8 | 2 | 0 | 0 |
| W1p | 0,2 | 8 | 2 | 0 | 0 |
| W2 | 0,2 | 3 | 1 | 0 | 0 |
| V1r (C5, k 0,4) | 0,2 | 7 | 2 | 0 | 0 |
| V3 (C5, k 0,4) | 0,2 | 6 | 0 | 0 | 1 |
| W1 | 0,4 | 23 | 12 | 0 | 0 |
| W1p | 0,4 | 14 | 3 | 0 | 0 |
| W2 | 0,4 | 5 | 3 | 0 | 0 |
| V1r (C5, k 0,8) | 0,4 | 7 | 2 | 0 | 0 |
| V3 (C5, k 0,8) | 0,4 | 46 | 0 | 0 | 24 |

#### Todos los casos en que, con la bestia a la vista, gana un viaje de ir a mirar que acaba más cerca de ella

Ninguno.


### Cinco. Por tramos de cinco días (las diez): parte de las decisiones de día que cambian

| variante | kp | días 1-5 | días 6-10 | días 11-15 | días 16-20 | días 21-25 | días 26-30 | días 31-35 | días 36-40 |
|---|---|---|---|---|---|---|---|---|---|
| R1 (C5) | — | 2,5 % | 0,3 % | 0,1 % | 0,0 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % |
| W1 | 0,1 | 4,8 % | 1,6 % | 1,0 % | 0,5 % | 0,4 % | 0,5 % | 0,4 % | 0,3 % |
| W1p | 0,1 | 4,9 % | 1,1 % | 0,7 % | 0,3 % | 0,4 % | 0,5 % | 0,3 % | 0,3 % |
| W2 | 0,1 | 4,1 % | 0,8 % | 0,6 % | 0,1 % | 0,2 % | 0,2 % | 0,1 % | 0,1 % |
| V1r (C5, k 0,2) | 0,1 | 2,7 % | 0,4 % | 0,3 % | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| V3 (C5, k 0,2) | 0,1 | 20,3 % | 14,4 % | 9,9 % | 4,8 % | 3,5 % | 2,9 % | 2,9 % | 1,5 % |
| W1 | 0,2 | 6,3 % | 3,3 % | 3,0 % | 1,7 % | 1,0 % | 0,7 % | 1,0 % | 0,6 % |
| W1p | 0,2 | 6,5 % | 2,2 % | 1,5 % | 0,8 % | 0,7 % | 0,7 % | 0,7 % | 0,4 % |
| W2 | 0,2 | 5,7 % | 1,2 % | 1,1 % | 0,5 % | 0,3 % | 0,3 % | 0,3 % | 0,1 % |
| V1r (C5, k 0,4) | 0,2 | 3,3 % | 0,7 % | 0,6 % | 0,1 % | 0,1 % | 0,2 % | 0,2 % | 0,1 % |
| V3 (C5, k 0,4) | 0,2 | 32,9 % | 25,2 % | 19,7 % | 10,6 % | 8,2 % | 5,9 % | 6,1 % | 3,5 % |
| W1 | 0,4 | 11,5 % | 8,8 % | 10,1 % | 4,6 % | 3,7 % | 2,2 % | 3,1 % | 2,7 % |
| W1p | 0,4 | 9,8 % | 4,6 % | 4,3 % | 2,4 % | 1,6 % | 1,2 % | 1,6 % | 1,0 % |
| W2 | 0,4 | 11,0 % | 3,1 % | 2,4 % | 3,0 % | 1,2 % | 1,0 % | 1,0 % | 0,7 % |
| V1r (C5, k 0,8) | 0,4 | 3,9 % | 1,8 % | 1,7 % | 0,8 % | 0,4 % | 0,3 % | 0,5 % | 0,3 % |
| V3 (C5, k 0,8) | 0,4 | 58,1 % | 41,7 % | 33,0 % | 19,0 % | 16,0 % | 12,8 % | 11,4 % | 8,2 % |

En la sequía y la sequía dura, antes, durante y después de cada escasez: parte de las decisiones de día que cambian

| mundo | días | época | junto a la escasez | decisiones | W1 kp 0,1 | W1p kp 0,1 | W2 kp 0,1 | W1 kp 0,2 | W1p kp 0,2 | W2 kp 0,2 | W1 kp 0,4 | W1p kp 0,4 | W2 kp 0,4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sequía | 1-5 | abundancia |  | 14392 | 3,6 % | 4,5 % | 4,2 % | 5,1 % | 6,4 % | 5,6 % | 9,4 % | 9,3 % | 11,4 % |
| sequía | 6-10 | normal | antes | 14659 | 1,6 % | 1,0 % | 0,6 % | 2,1 % | 1,9 % | 1,3 % | 5,3 % | 3,3 % | 2,5 % |
| sequía | 11-15 | escasez | **escasez** | 10751 | 2,4 % | 1,8 % | 1,2 % | 7,7 % | 3,3 % | 2,7 % | 21,1 % | 11,3 % | 4,4 % |
| sequía | 16-20 | normal | después | 11267 | 0,2 % | 0,2 % | 0,1 % | 1,8 % | 0,3 % | 0,4 % | 7,4 % | 3,4 % | 1,2 % |
| sequía | 21-25 | abundancia |  | 13411 | 0,2 % | 0,2 % | 0,3 % | 1,1 % | 0,4 % | 0,3 % | 2,7 % | 2,0 % | 0,4 % |
| sequía | 26-30 | normal | antes | 13709 | 0,7 % | 0,8 % | 0,6 % | 0,9 % | 0,9 % | 0,6 % | 1,4 % | 1,3 % | 0,7 % |
| sequía | 31-35 | escasez | **escasez** | 11229 | 0,3 % | 0,2 % | 0,1 % | 1,4 % | 0,4 % | 0,1 % | 6,9 % | 1,9 % | 0,2 % |
| sequía | 36-40 | normal | después | 12253 | 0,2 % | 0,1 % | 0,0 % | 0,6 % | 0,2 % | 0,0 % | 4,2 % | 1,0 % | 0,1 % |
| sequía dura | 1-5 | abundancia |  | 14214 | 7,1 % | 6,4 % | 5,9 % | 8,5 % | 8,5 % | 8,0 % | 14,0 % | 11,9 % | 13,8 % |
| sequía dura | 6-10 | normal | antes | 12669 | 1,1 % | 1,0 % | 0,7 % | 4,9 % | 1,3 % | 0,8 % | 17,3 % | 6,7 % | 3,0 % |
| sequía dura | 11-15 | escasez | **escasez** | 8671 | 1,3 % | 0,3 % | 0,3 % | 4,6 % | 1,5 % | 0,5 % | 25,7 % | 6,7 % | 2,6 % |
| sequía dura | 16-20 | normal | después | 6325 | 0,1 % | 0,1 % | 0,0 % | 0,3 % | 0,2 % | 0,2 % | 4,3 % | 0,5 % | 0,8 % |
| sequía dura | 21-25 | abundancia |  | 7352 | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,3 % | 0,2 % | 0,9 % |
| sequía dura | 26-30 | normal | antes | 7512 | 0,1 % | 0,1 % | 0,0 % | 0,2 % | 0,2 % | 0,0 % | 0,3 % | 0,3 % | 0,0 % |
| sequía dura | 31-35 | escasez | **escasez** | 7410 | 0,1 % | 0,1 % | 0,0 % | 0,1 % | 0,1 % | 0,0 % | 0,1 % | 0,1 % | 0,0 % |
| sequía dura | 36-40 | normal | después | 7939 | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,8 % | 0,1 % | 0,1 % |

### Seis. En los cambios: vida, hambre, comida en la bolsa, distancia al destino y «nuevo» (las diez)

«Nuevo» medio: el de la opción de ir a mirar ganadora, en los cambios hacia ir a mirar.

| variante | kp | cambian | vida media | hambre media | comida en la bolsa (media) | con destino | distancia al destino (media · mediana, pasos) | hacia ir a mirar | «nuevo» medio |
|---|---|---|---|---|---|---|---|---|---|
| R1 (C5) | — | 2195 | 99,8 | -0,5 | 3,94 | 20,2 % | 8,8 · 8 | 55 | 0,112 |
| W1 | 0,1 | 6264 | 99,9 | -1,0 | 3,82 | 67,7 % | 7,6 · 6 | 3515 | 0,309 |
| W1p | 0,1 | 5646 | 99,8 | -1,4 | 4,08 | 63,9 % | 7,1 · 6 | 2880 | 0,306 |
| W2 | 0,1 | 4292 | 99,8 | -0,1 | 4,32 | 82,7 % | 7,4 · 6 | 3231 | 0,299 |
| V1r (C5, k 0,2) | 0,1 | 2602 | 99,7 | -0,7 | 3,69 | 37,6 % | 8,4 · 6 | 612 | 0,214 |
| V3 (C5, k 0,2) | 0,1 | 39611 | 99,9 | -2,0 | 3,44 | 78,9 % | 6,1 · 5 | 0 | — |
| W1 | 0,2 | 11548 | 99,8 | 0,3 | 3,10 | 79,1 % | 8,8 · 7 | 7956 | 0,343 |
| W1p | 0,2 | 9032 | 99,9 | -0,8 | 3,87 | 73,0 % | 7,8 · 6 | 5371 | 0,318 |
| W2 | 0,2 | 6444 | 99,7 | -0,6 | 4,34 | 89,4 % | 7,8 · 6 | 5443 | 0,304 |
| V1r (C5, k 0,4) | 0,2 | 3623 | 99,8 | -0,6 | 3,43 | 57,3 % | 8,1 · 6 | 1707 | 0,274 |
| V3 (C5, k 0,4) | 0,2 | 73142 | 99,8 | -1,3 | 3,61 | 82,8 % | 6,7 · 6 | 0 | — |
| W1 | 0,4 | 30077 | 99,4 | 1,6 | 2,36 | 89,7 % | 10,3 · 9 | 24978 | 0,385 |
| W1p | 0,4 | 17474 | 99,8 | -0,3 | 3,24 | 81,5 % | 8,8 · 8 | 12082 | 0,362 |
| W2 | 0,4 | 15522 | 99,7 | -2,4 | 4,50 | 95,9 % | 8,7 · 9 | 14629 | 0,409 |
| V1r (C5, k 0,8) | 0,4 | 6438 | 99,7 | 1,1 | 2,51 | 77,4 % | 9,2 · 8 | 4633 | 0,342 |
| V3 (C5, k 0,8) | 0,4 | 130321 | 99,7 | -1,0 | 3,65 | 88,0 % | 8,5 · 8 | 0 | — |

De referencia, sin cambio en W1 con kp = 0,2: vida 99,2, hambre 1,0, bolsa 3,34.

### Siete. Según mande el apuro o la holgura en el motivo (las diez)

El motivo es el mayor de los dos; aquí, cuál es el mayor en esa decisión (el del motor en W1 y W1p, el de la suma en W2).

| variante | kp | manda | decisiones | cambia | de los cambios, hacia ir a mirar | motivo medio | peso medio en la foto de ahora | vida · hambre · bolsa en los cambios |
|---|---|---|---|---|---|---|---|---|
| W1 | 0,1 | apuro | 123660 | 0,8 % | 70,0 % | 0,816 | 0,0188 | 99,2 · 4,2 · 0,73 |
| W1 | 0,1 | holgura | 375572 | 1,4 % | 53,4 % | 0,823 | 0,0257 | 100,0 · -2,0 · 4,42 |
| W1 | 0,1 | empate | 106 | 0,0 % | — | 0,075 | 0,0015 | — · — · — |
| W1p | 0,1 | apuro | 123660 | 0,5 % | 52,7 % | 0,816 | 0,0188 | 98,8 · 4,0 · 0,94 |
| W1p | 0,1 | holgura | 375572 | 1,3 % | 50,8 % | 0,823 | 0,0257 | 100,0 · -2,2 · 4,49 |
| W1p | 0,1 | empate | 106 | 0,0 % | — | 0,075 | 0,0015 | — · — · — |
| W2 | 0,1 | apuro | 158457 | 0,4 % | 75,9 % | 0,804 | 0,0189 | 98,7 · 4,7 · 1,38 |
| W2 | 0,1 | holgura | 340868 | 1,1 % | 75,2 % | 0,808 | 0,0256 | 100,0 · -1,1 · 4,89 |
| W2 | 0,1 | empate | 13 | 0,0 % | — | 0,550 | 0,0173 | — · — · — |
| W1 | 0,2 | apuro | 123660 | 3,1 % | 89,7 % | 0,816 | 0,0377 | 99,4 · 4,7 · 0,50 |
| W1 | 0,2 | holgura | 375572 | 2,0 % | 58,3 % | 0,823 | 0,0515 | 100,0 · -1,9 · 4,42 |
| W1 | 0,2 | empate | 106 | 0,0 % | — | 0,075 | 0,0031 | — · — · — |
| W1p | 0,2 | apuro | 123660 | 1,1 % | 67,3 % | 0,816 | 0,0377 | 99,3 · 5,2 · 0,74 |
| W1p | 0,2 | holgura | 375572 | 2,0 % | 58,1 % | 0,823 | 0,0515 | 100,0 · -1,8 · 4,42 |
| W1p | 0,2 | empate | 106 | 0,0 % | — | 0,075 | 0,0031 | — · — · — |
| W2 | 0,2 | apuro | 158457 | 0,7 % | 84,3 % | 0,804 | 0,0378 | 98,5 · 3,7 · 1,70 |
| W2 | 0,2 | holgura | 340868 | 1,6 % | 84,5 % | 0,808 | 0,0512 | 100,0 · -1,5 · 4,85 |
| W2 | 0,2 | empate | 13 | 0,0 % | — | 0,550 | 0,0345 | — · — · — |
| W1 | 0,4 | apuro | 123660 | 12,2 % | 96,5 % | 0,816 | 0,0754 | 98,8 · 5,3 · 0,58 |
| W1 | 0,4 | holgura | 375572 | 4,0 % | 69,6 % | 0,823 | 0,1030 | 100,0 · -2,2 · 4,14 |
| W1 | 0,4 | empate | 106 | 0,0 % | — | 0,075 | 0,0062 | — · — · — |
| W1p | 0,4 | apuro | 123660 | 4,4 % | 88,9 % | 0,816 | 0,0754 | 99,3 · 3,9 · 0,60 |
| W1p | 0,4 | holgura | 375572 | 3,2 % | 60,0 % | 0,823 | 0,1030 | 100,0 · -2,2 · 4,46 |
| W1p | 0,4 | empate | 106 | 0,0 % | — | 0,075 | 0,0062 | — · — · — |
| W2 | 0,4 | apuro | 158457 | 1,7 % | 94,0 % | 0,804 | 0,0757 | 98,5 · 3,0 · 1,33 |
| W2 | 0,4 | holgura | 340868 | 3,8 % | 94,3 % | 0,808 | 0,1024 | 100,0 · -3,5 · 5,15 |
| W2 | 0,4 | empate | 13 | 0,0 % | — | 0,550 | 0,0690 | — · — · — |

### Ocho. W1 frente a W1p, frente al V1r del C5 y frente a W2, con el mismo tamaño (las diez)

El mismo tamaño: el mismo kp; para el V1r del C5, su k es el kg de aquí (2 × kp), así que su fila vale lo mismo que el placer de W1.

| frente a | kp | cambian las dos | las dos, a la misma opción | solo W1 | solo la otra | ninguna |
|---|---|---|---|---|---|---|
| W1p | 0,1 | 5256 | 5155 | 1008 | 390 | 492684 |
| W1p | 0,2 | 8314 | 8074 | 3234 | 718 | 487072 |
| W1p | 0,4 | 16716 | 16239 | 13361 | 758 | 468503 |
| V1r (C5) | 0,1 | 2474 | 2256 | 3790 | 128 | 492946 |
| V1r (C5) | 0,2 | 3469 | 3054 | 8079 | 154 | 487636 |
| V1r (C5) | 0,4 | 6279 | 5733 | 23798 | 159 | 469102 |
| W2 | 0,1 | 2548 | 2351 | 3716 | 1744 | 491330 |
| W2 | 0,2 | 4101 | 3894 | 7447 | 2343 | 485447 |
| W2 | 0,4 | 7980 | 7328 | 22097 | 7542 | 461719 |

### Nueve. Qué parte de todas las decisiones de día sería «ir a mirar»

Con la fila vieja, la criatura (la ganadora del motor) elige ir_frontera; en V3, la ganadora ir_frontera; en las demás, una de las dos opciones de ir a mirar.

| variante | kp | abundancia | normal | sequía | sequía dura | bestias que crían | **las diez** |
|---|---|---|---|---|---|---|---|
| la criatura (fila vieja) | — | 0,0 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % | 0,1 % |
| R1 (C5) | — | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| W1 | 0,1 | 0,4 % | 0,8 % | 0,7 % | 1,2 % | 0,6 % | 0,7 % |
| W1p | 0,1 | 0,4 % | 0,6 % | 0,6 % | 0,9 % | 0,5 % | 0,6 % |
| W2 | 0,1 | 0,6 % | 0,6 % | 0,7 % | 1,0 % | 0,4 % | 0,6 % |
| V1r (C5, k 0,2) | 0,1 | 0,1 % | 0,2 % | 0,1 % | 0,2 % | 0,1 % | 0,1 % |
| V3 (C5, k 0,2) | 0,1 | 0,3 % | 0,3 % | 0,2 % | 0,4 % | 0,3 % | 0,3 % |
| W1 | 0,2 | 0,9 % | 1,8 % | 1,9 % | 2,6 % | 1,2 % | 1,6 % |
| W1p | 0,2 | 0,9 % | 1,2 % | 1,1 % | 1,5 % | 0,7 % | 1,1 % |
| W2 | 0,2 | 1,0 % | 1,1 % | 1,2 % | 1,5 % | 0,8 % | 1,1 % |
| V1r (C5, k 0,4) | 0,2 | 0,1 % | 0,4 % | 0,3 % | 0,6 % | 0,3 % | 0,3 % |
| V3 (C5, k 0,4) | 0,2 | 0,4 % | 0,9 % | 0,5 % | 0,9 % | 0,8 % | 0,7 % |
| W1 | 0,4 | 2,0 % | 5,7 % | 5,9 % | 8,8 % | 4,2 % | 5,0 % |
| W1p | 0,4 | 1,5 % | 2,4 % | 3,1 % | 3,7 % | 1,9 % | 2,4 % |
| W2 | 0,4 | 3,7 % | 2,8 % | 2,6 % | 3,5 % | 2,0 % | 2,9 % |
| V1r (C5, k 0,8) | 0,4 | 0,3 % | 1,1 % | 1,2 % | 1,6 % | 0,7 % | 0,9 % |
| V3 (C5, k 0,8) | 0,4 | 2,8 % | 4,9 % | 1,6 % | 4,1 % | 3,3 % | 3,3 % |

### Diez. El balance de recursos de la foto de ahora, con el peso

Ganancia menos pérdida de recursos de la foto de ahora (sin la fila vieja), con la suma (compone_sumas) y con el estado del motor (c._compone); cuánto baja de media por el peso, y en qué parte de las decisiones pasa de estar sobre cero a estar bajo cero. W1p lleva el mismo peso que W1.

Antes del peso, el balance del motor es igual al de la suma en 99,4 % de las decisiones; está sobre cero en 89,6 % (suma).

| variante | kp | grupo | baja (media, suma) | baja (media, motor) | de sobre cero a bajo cero (suma) | (motor) |
|---|---|---|---|---|---|---|
| W1 | 0,1 | abundancia | 0,0242 | 0,0241 | 0,1 % | 0,1 % |
| W1 | 0,1 | normal | 0,0204 | 0,0204 | 0,5 % | 0,5 % |
| W1 | 0,1 | sequía | 0,0178 | 0,0176 | 0,5 % | 0,5 % |
| W1 | 0,1 | sequía dura | 0,0148 | 0,0147 | 0,5 % | 0,5 % |
| W1 | 0,1 | bestias que crían | 0,0163 | 0,0162 | 0,6 % | 0,6 % |
| W1 | 0,1 | **las diez** | 0,0192 | 0,0191 | 0,4 % | 0,4 % |
| W1 | 0,2 | abundancia | 0,0485 | 0,0483 | 0,3 % | 0,3 % |
| W1 | 0,2 | normal | 0,0408 | 0,0408 | 0,9 % | 0,9 % |
| W1 | 0,2 | sequía | 0,0355 | 0,0352 | 0,9 % | 0,9 % |
| W1 | 0,2 | sequía dura | 0,0296 | 0,0295 | 1,1 % | 1,1 % |
| W1 | 0,2 | bestias que crían | 0,0326 | 0,0324 | 1,1 % | 1,1 % |
| W1 | 0,2 | **las diez** | 0,0384 | 0,0383 | 0,8 % | 0,8 % |
| W1 | 0,4 | abundancia | 0,0969 | 0,0967 | 0,6 % | 0,6 % |
| W1 | 0,4 | normal | 0,0816 | 0,0816 | 1,7 % | 1,7 % |
| W1 | 0,4 | sequía | 0,0711 | 0,0705 | 1,7 % | 1,7 % |
| W1 | 0,4 | sequía dura | 0,0592 | 0,0590 | 1,9 % | 1,9 % |
| W1 | 0,4 | bestias que crían | 0,0652 | 0,0649 | 1,9 % | 1,9 % |
| W1 | 0,4 | **las diez** | 0,0769 | 0,0766 | 1,5 % | 1,5 % |
| W2 | 0,1 | abundancia | 0,0233 | 0,0232 | 0,1 % | 0,1 % |
| W2 | 0,1 | normal | 0,0196 | 0,0196 | 0,5 % | 0,5 % |
| W2 | 0,1 | sequía | 0,0176 | 0,0174 | 0,5 % | 0,5 % |
| W2 | 0,1 | sequía dura | 0,0148 | 0,0148 | 0,5 % | 0,5 % |
| W2 | 0,1 | bestias que crían | 0,0163 | 0,0161 | 0,6 % | 0,6 % |
| W2 | 0,1 | **las diez** | 0,0188 | 0,0187 | 0,4 % | 0,4 % |
| W2 | 0,2 | abundancia | 0,0465 | 0,0464 | 0,3 % | 0,3 % |
| W2 | 0,2 | normal | 0,0393 | 0,0392 | 1,0 % | 1,0 % |
| W2 | 0,2 | sequía | 0,0352 | 0,0348 | 1,0 % | 1,0 % |
| W2 | 0,2 | sequía dura | 0,0297 | 0,0295 | 1,1 % | 1,1 % |
| W2 | 0,2 | bestias que crían | 0,0326 | 0,0324 | 1,1 % | 1,1 % |
| W2 | 0,2 | **las diez** | 0,0376 | 0,0374 | 0,9 % | 0,9 % |
| W2 | 0,4 | abundancia | 0,0931 | 0,0928 | 0,6 % | 0,6 % |
| W2 | 0,4 | normal | 0,0785 | 0,0785 | 1,9 % | 1,9 % |
| W2 | 0,4 | sequía | 0,0703 | 0,0697 | 1,8 % | 1,8 % |
| W2 | 0,4 | sequía dura | 0,0593 | 0,0591 | 2,0 % | 2,0 % |
| W2 | 0,4 | bestias que crían | 0,0651 | 0,0648 | 2,0 % | 2,0 % |
| W2 | 0,4 | **las diez** | 0,0751 | 0,0748 | 1,6 % | 1,6 % |

### La regla, las cuentas

- kp = 0,1: W1 cambia 1,3 % de las decisiones de día sin la bestia a la vista (no llega al 2 %); de esos cambios, 56,1 % son ir a mirar (sí llega a la mitad); con la bestia a la vista ganan 0 viajes de ir a mirar que acaban más cerca de ella (0 ganadoras que cambian, de cualquier clase). No cumple.
- kp = 0,2: W1 cambia 2,3 % de las decisiones de día sin la bestia a la vista (sí llega al 2 %); de esos cambios, 68,9 % son ir a mirar (sí llega a la mitad); con la bestia a la vista ganan 0 viajes de ir a mirar que acaban más cerca de ella (0 ganadoras que cambian, de cualquier clase). Cumple.
- kp = 0,4: W1 cambia 6,0 % de las decisiones de día sin la bestia a la vista (sí llega al 2 %); de esos cambios, 83,1 % son ir a mirar (sí llega a la mitad); con la bestia a la vista ganan 0 viajes de ir a mirar que acaban más cerca de ella (0 ganadoras que cambian, de cualquier clase). Cumple.

**El kp más pequeño que cumple la regla es 0,2**


## Lo que se ve en las tablas

- **N es mayor que 0** en el 87,8 % de las decisiones de día, con N medio 0,34 cuando lo es.
  - El peso de la foto de ahora vale algo en el 95 % de esas decisiones.
  - Con kp = 0,2 vale de media 0,055.
  - El placer, en la opción de ir a mirar, vale lo mismo que la fila del V1r del C5 con k = 2 × kp: 0,10 en la zona salvaje y 0,06 en el bosque con kp = 0,2.
- **Con el motor, el peso solo (W1p) ya cambia la ganadora más que el placer solo del C5:**
  - W1p, el 1,1 · 1,8 · 3,5 % de las decisiones de día (kp = 0,1 · 0,2 · 0,4);
  - el V1r del C5 del mismo tamaño, el 0,5 · 0,7 · 1,3 %.
  - En la opción de ir a mirar al bosque, la «d» de W1p incluso sube: suele ser la menos nueva de las dos y se queda con peso (N − nuevo). Aun así, el bosque se lleva el 37-43 % de los cambios de W1p.
- **La pieza entera con el motor (W1) es lo que más cambia:** el 1,3 · 2,3 · 6,0 %.
  - De esos cambios van hacia ir a mirar el 56 · 69 · 83 %.
  - W1 es más que W1p y el V1r juntos: casi todos los cambios de W1p y del V1r los da también W1, y W1 tiene muchos propios (tabla ocho).
- **Con la suma, la pieza es lo mismo que la fila del C5 con cuatro veces kp.**
  - En la suma, el peso, igual en todas las opciones que no son ir a mirar, no cambia cuál gana.
  - A la opción de ir a mirar le dan ventaja tres cosas: el peso menor (nuevo), el alivio (nuevo) y el placer (2 × nuevo), todo × kp × motivo × (1 − amenaza).
  - W2 con kp = 0,1 y 0,2 coincide decisión a decisión con el V2 del C5 con k = 0,4 y 0,8, en el 100 % de 499.338 (orden suelta, declarada). Con kp = 0,4 sería un k = 1,6 que el C5 no tenía.
  - Lo que separa a W1 de W2 es, pues, el motor. Una razón posible, que no he medido aparte: con el peso, la foto queda más abajo en recursos, y ahí el motor da más peso al mismo alivio.
- **Qué deja de ganar:** sobre todo «quedarse», cada vez más con kp: en W1, el 63 · 72 · 77 % de lo que deja de ganar.
- **Con la bestia a la vista** (1.473 decisiones):
  - W1 cambia 7 · 8 · 23; de ellos, 2 · 2 · 12 hacia ir a mirar;
  - ninguno acaba más cerca de la bestia, ni en ninguna variante del C6;
  - tampoco ninguna ganadora que cambia, de cualquier clase, acaba más cerca de ella.
- **El motivo manda:**
  - con el motor, la holgura manda en el 75 % de las decisiones y el apuro en el 25 %;
  - con kp = 0,2, W1 cambia el 3,1 % cuando manda el apuro (el 90 % hacia ir a mirar) y el 2,0 % cuando manda la holgura (el 58 % hacia ir a mirar);
  - cuando manda el apuro, la criatura lleva poca comida en la bolsa en esos cambios (0,5 de media) y más hambre (4,7).
- **Por tramos y en la sequía:**
  - el cambio ya no está solo en los días 1-5;
  - en la sequía y la sequía dura sube durante la escasez, sobre todo con W1: con kp = 0,2, el 7,7 % en la sequía (días 11-15) y el 4,6 % en la sequía dura;
  - con kp = 0,4, el 21 % y el 26 %;
  - W1p y W2 suben mucho menos.
- **En los cambios de W1 hay menos comida en la bolsa** cuanto mayor es kp: 3,8 · 3,1 · 2,4, frente a 3,34 en las decisiones que no cambian. Con kp = 0,4 hay también algo más de hambre (1,6 frente a 1,0). El destino queda más lejos: 7,6 · 8,8 · 10,3 pasos de media.
- **«Ir a mirar» en todas las decisiones de día:**
  - W1, el 0,7 · 1,6 · 5,0 %; W1p, el 0,6 · 1,1 · 2,4 %; W2, el 0,6 · 1,1 · 2,9 %;
  - la criatura de verdad elige su `ir_frontera` en el 0,1 %.
  - En la sequía dura, W1 llega al 2,6 % con kp = 0,2.
- **El balance de recursos de la foto de ahora:**
  - baja con el peso 0,019 · 0,038 · 0,077 de media (W1), lo mismo con la suma que con el motor;
  - pasa de estar sobre cero a estar bajo cero en el 0,4 · 0,8 · 1,5 % de las decisiones;
  - antes del peso estaba sobre cero en el 89,6 %.

## La regla

**El kp más pequeño de los tres con el que W1 cumple las tres cosas es 0,2.**
- Con kp = 0,2:
  - cambia el 2,3 % de las decisiones de día sin la bestia a la vista;
  - el 68,9 % de esos cambios son ir a mirar;
  - con la bestia a la vista no gana ningún viaje de ir a mirar que acabe más cerca de ella, ni ninguna otra ganadora que cambie.
- Con kp = 0,1 no llega al 2 % (1,3 %).
- Con kp = 0,4 también cumple (6,0 % y 83,1 %).
- No he probado otros valores.

## Lo que no he podido hacer

1. **Lo que haría la criatura con la pieza de verdad** no se puede saber a la sombra. Aquí solo cambia la valoración de una decisión cada vez: lo que viene después es la partida sellada. Con kp = 0,2, W1 cambia el 2,3 % de las decisiones una a una, pero no se sabe qué pasaría si las cambiara todas seguidas (por ejemplo, con la comida de la bolsa, que en los cambios ya es menor).
2. **Las opciones de ir a mirar no existen** cuando no queda nada sin ver de esa zona, o cuando el primer paso no es válido ese turno: un 13,5 % de las decisiones para la salvaje y un 20,5 % para el bosque. Entonces N es el «nuevo» de la otra, o 0.
3. **«Nuevo» no cuenta lo que vería por el camino**, solo lo de la casilla donde acaba la foto, como en el C5.
4. **El V1r y el V3 no se han rehecho**, como pedías: van copiados del C5. Por eso el V3 lleva sus k (0,2 · 0,4 · 0,8), puestos al lado de kp = 0,1 · 0,2 · 0,4.

## Cierre

- **Partidas:** las diez del C2, rejugadas idénticas, con la sombra. No son partidas nuevas: son locales y no llaman a ningún modelo.
- **Ficheros:** no se ha editado ningún fichero existente salvo una línea de `STATUS.md`. `motor/model.py`, el mundo y las clases de la criatura, sin tocar.
- **Gasto:**
  - créditos de la plataforma: 0;
  - dólares de la consola de Anthropic: 0.
  - No he leído los saldos.
- **Commit local sin push.**
