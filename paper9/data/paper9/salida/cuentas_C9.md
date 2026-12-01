## Comprobación

- Los matorrales de cada zona vistos así, al acabar cada día, frente a la memoria de la criatura (dia_C7): 58298 criaturas-día, 33 distintas.

## Uno. Qué le pasa cuando encuentra algo

Hallazgos (turnos con alguna cosa nueva de esa clase) sin contar los de los turnos 0 y 1 (lo que ve al nacer); entre paréntesis, las cosas. Media, sobre los hallazgos, de la media de sus turnos despierta en cada ventana.


### matorral salvaje

| jugador | hallazgos | al nacer | en un viaje de ir a mirar | cuerpo: antes · en el turno · después | recursos: antes · en el turno · después | vínculo: antes · en el turno · después | felicidad: antes · en el turno · después |
|---|---|---|---|---|---|---|---|
| B | 1384 (1400) | 0 | 665 | 0,199 · 0,143 · 0,122 | 0,154 · 0,109 · 0,215 | 0,140 · -0,002 · 0,054 | 0,422 · 0,348 · 0,391 |
| A | 963 (979) | 0 | 64 | -0,005 · -0,076 · -0,066 | -0,069 · -0,126 · 0,015 | 0,069 · -0,075 · -0,030 | 0,351 · 0,291 · 0,341 |
| D | 922 (942) | 0 | 370 | 0,067 · 0,012 · 0,022 | 0,300 · 0,288 · 0,368 | 0,363 · 0,279 · 0,317 | 0,530 · 0,495 · 0,516 |
| C | 657 (669) | 0 | 39 | -0,098 · -0,157 · -0,121 | -0,086 · -0,116 · 0,006 | 0,249 · 0,117 · 0,192 | 0,387 · 0,370 · 0,408 |

Separados: dentro de un viaje de ir a mirar (en A y C, ir_frontera) y haciendo otra cosa:

| jugador | dónde | hallazgos | cuerpo: antes · en el turno · después | recursos: antes · en el turno · después | vínculo: antes · en el turno · después | felicidad: antes · en el turno · después |
|---|---|---|---|---|---|---|
| B | en un viaje | 665 | 0,343 · 0,291 · 0,242 | 0,417 · 0,364 · 0,421 | 0,264 · 0,120 · 0,151 | 0,536 · 0,454 · 0,473 |
| B | otra cosa | 719 | 0,065 · 0,005 · 0,011 | -0,090 · -0,128 · 0,023 | 0,025 · -0,115 · -0,037 | 0,316 · 0,250 · 0,316 |
| A | en un viaje | 64 | 0,447 · 0,393 · 0,340 | 1,190 · 1,075 · 1,110 | 0,484 · 0,425 · 0,418 | 0,858 · 0,781 · 0,831 |
| A | otra cosa | 899 | -0,037 · -0,109 · -0,095 | -0,159 · -0,211 · -0,063 | 0,039 · -0,111 · -0,062 | 0,314 · 0,256 · 0,307 |
| D | en un viaje | 370 | 0,393 · 0,338 · 0,295 | 0,935 · 0,966 · 0,960 | 0,555 · 0,497 · 0,508 | 0,772 · 0,732 · 0,731 |
| D | otra cosa | 552 | -0,152 · -0,207 · -0,161 | -0,125 · -0,167 · -0,029 | 0,235 · 0,133 · 0,190 | 0,368 · 0,335 · 0,372 |
| C | en un viaje | 39 | 0,267 · 0,158 · 0,130 | 0,669 · 0,576 · 0,612 | 0,512 · 0,402 · 0,438 | 0,695 · 0,667 · 0,717 |
| C | otra cosa | 618 | -0,121 · -0,177 · -0,137 | -0,134 · -0,160 · -0,032 | 0,233 · 0,100 · 0,176 | 0,368 · 0,351 · 0,389 |

En B y D, N y el peso de la pieza sin la amenaza (kp × motivo × N), en la última decisión antes del hallazgo y en la primera desde él:

| jugador | hallazgos con las dos decisiones | N antes · después · cambio | peso sin la amenaza antes · después · cambio |
|---|---|---|---|
| B | 1359 | 0,332 · 0,252 · -0,080 | 0,0577 · 0,0431 · -0,0147 |
| D | 914 | 0,332 · 0,260 · -0,072 | 0,0597 · 0,0452 · -0,0145 |

### matorral del bosque

| jugador | hallazgos | al nacer | en un viaje de ir a mirar | cuerpo: antes · en el turno · después | recursos: antes · en el turno · después | vínculo: antes · en el turno · después | felicidad: antes · en el turno · después |
|---|---|---|---|---|---|---|---|
| B | 7397 (7750) | 195 | 3291 | 0,396 · 0,345 · 0,312 | 0,517 · 0,470 · 0,539 | 0,294 · 0,196 · 0,227 | 0,621 · 0,562 · 0,582 |
| A | 6805 (7165) | 200 | 664 | 0,340 · 0,294 · 0,283 | 0,499 · 0,471 · 0,582 | 0,315 · 0,224 · 0,258 | 0,637 · 0,594 · 0,625 |
| D | 6370 (6738) | 195 | 2744 | 0,369 · 0,320 · 0,303 | 0,618 · 0,604 · 0,676 | 0,506 · 0,446 · 0,482 | 0,683 · 0,662 · 0,686 |
| C | 6264 (6595) | 200 | 393 | 0,336 · 0,296 · 0,291 | 0,568 · 0,562 · 0,665 | 0,514 · 0,450 · 0,489 | 0,654 · 0,633 · 0,670 |

Separados: dentro de un viaje de ir a mirar (en A y C, ir_frontera) y haciendo otra cosa:

| jugador | dónde | hallazgos | cuerpo: antes · en el turno · después | recursos: antes · en el turno · después | vínculo: antes · en el turno · después | felicidad: antes · en el turno · después |
|---|---|---|---|---|---|---|
| B | en un viaje | 3291 | 0,492 · 0,445 · 0,392 | 0,705 · 0,622 · 0,620 | 0,373 · 0,284 · 0,289 | 0,717 · 0,647 · 0,640 |
| B | otra cosa | 4106 | 0,318 · 0,265 · 0,248 | 0,366 · 0,347 · 0,475 | 0,231 · 0,126 · 0,178 | 0,544 · 0,493 · 0,534 |
| A | en un viaje | 664 | 0,558 · 0,525 · 0,489 | 1,017 · 1,030 · 1,057 | 0,512 · 0,439 · 0,453 | 0,930 · 0,899 · 0,894 |
| A | otra cosa | 6141 | 0,316 · 0,269 · 0,261 | 0,443 · 0,410 · 0,531 | 0,294 · 0,201 · 0,236 | 0,605 · 0,561 · 0,596 |
| D | en un viaje | 2744 | 0,593 · 0,551 · 0,492 | 1,127 · 1,119 · 1,075 | 0,623 · 0,591 · 0,603 | 0,877 · 0,855 · 0,839 |
| D | otra cosa | 3626 | 0,199 · 0,145 · 0,159 | 0,232 · 0,215 · 0,374 | 0,417 · 0,335 · 0,391 | 0,536 · 0,516 · 0,570 |
| C | en un viaje | 393 | 0,602 · 0,562 · 0,515 | 1,214 · 1,261 · 1,193 | 0,705 · 0,648 · 0,674 | 0,918 · 0,898 · 0,889 |
| C | otra cosa | 5871 | 0,318 · 0,278 · 0,276 | 0,525 · 0,515 · 0,629 | 0,502 · 0,437 · 0,477 | 0,637 · 0,615 · 0,655 |

En B y D, N y el peso de la pieza sin la amenaza (kp × motivo × N), en la última decisión antes del hallazgo y en la primera desde él:

| jugador | hallazgos con las dos decisiones | N antes · después · cambio | peso sin la amenaza antes · después · cambio |
|---|---|---|---|
| B | 7320 | 0,388 · 0,401 · +0,013 | 0,0645 · 0,0645 · -0,0000 |
| D | 6255 | 0,393 · 0,411 · +0,018 | 0,0716 · 0,0724 · +0,0008 |

### árbol dulce

| jugador | hallazgos | al nacer | en un viaje de ir a mirar | cuerpo: antes · en el turno · después | recursos: antes · en el turno · después | vínculo: antes · en el turno · después | felicidad: antes · en el turno · después |
|---|---|---|---|---|---|---|---|
| B | 44 (44) | 0 | 17 | -0,038 · -0,120 · -0,052 | -0,046 · -0,030 · 0,228 | -0,060 · -0,124 · -0,098 | 0,309 · 0,273 · 0,291 |
| A | 19 (19) | 0 | 0 | -0,072 · -0,190 · -0,194 | -0,394 · -0,343 · 0,032 | -0,335 · -0,441 · -0,489 | 0,058 · 0,053 · 0,082 |
| D | 20 (20) | 0 | 7 | 0,125 · 0,069 · 0,079 | -0,184 · -0,171 · 0,264 | 0,073 · -0,067 · 0,024 | 0,203 · 0,250 · 0,417 |
| C | 8 (8) | 0 | 0 | -0,213 · -0,372 · -0,293 | -0,239 · -0,163 · 0,013 | 0,075 · 0,055 · 0,077 | 0,263 · 0,375 · 0,356 |

Separados: dentro de un viaje de ir a mirar (en A y C, ir_frontera) y haciendo otra cosa:

| jugador | dónde | hallazgos | cuerpo: antes · en el turno · después | recursos: antes · en el turno · después | vínculo: antes · en el turno · después | felicidad: antes · en el turno · después |
|---|---|---|---|---|---|---|
| B | en un viaje | 17 | 0,005 · -0,083 · -0,016 | 0,126 · 0,038 · 0,239 | -0,063 · -0,117 · -0,078 | 0,356 · 0,294 · 0,297 |
| B | otra cosa | 27 | -0,065 · -0,143 · -0,074 | -0,155 · -0,073 · 0,221 | -0,059 · -0,128 · -0,110 | 0,280 · 0,259 · 0,287 |
| A | en un viaje | 0 | — · — · — | — · — · — | — · — · — | — · — · — |
| A | otra cosa | 19 | -0,072 · -0,190 · -0,194 | -0,394 · -0,343 · 0,032 | -0,335 · -0,441 · -0,489 | 0,058 · 0,053 · 0,082 |
| D | en un viaje | 7 | 0,156 · 0,050 · 0,057 | 0,315 · 0,300 · 0,502 | 0,251 · 0,003 · 0,090 | 0,400 · 0,429 · 0,493 |
| D | otra cosa | 13 | 0,108 · 0,079 · 0,091 | -0,453 · -0,424 · 0,137 | -0,023 · -0,105 · -0,012 | 0,096 · 0,154 · 0,377 |
| C | en un viaje | 0 | — · — · — | — · — · — | — · — · — | — · — · — |
| C | otra cosa | 8 | -0,213 · -0,372 · -0,293 | -0,239 · -0,163 · 0,013 | 0,075 · 0,055 · 0,077 | 0,263 · 0,375 · 0,356 |

En B y D, N y el peso de la pieza sin la amenaza (kp × motivo × N), en la última decisión antes del hallazgo y en la primera desde él:

| jugador | hallazgos con las dos decisiones | N antes · después · cambio | peso sin la amenaza antes · después · cambio |
|---|---|---|---|
| B | 42 | 0,211 · 0,153 · -0,057 | 0,0356 · 0,0261 · -0,0095 |
| D | 20 | 0,212 · 0,150 · -0,062 | 0,0388 · 0,0282 · -0,0106 |

### bestia

| jugador | hallazgos | al nacer | en un viaje de ir a mirar | cuerpo: antes · en el turno · después | recursos: antes · en el turno · después | vínculo: antes · en el turno · después | felicidad: antes · en el turno · después |
|---|---|---|---|---|---|---|---|
| B | 373 (373) | 0 | 76 | 0,330 · 0,153 · 0,088 | 0,402 · 0,379 · 0,313 | 0,217 · 0,118 · 0,139 | 0,569 · 0,515 · 0,457 |
| A | 348 (348) | 0 | 18 | 0,293 · 0,124 · 0,066 | 0,394 · 0,361 · 0,314 | 0,252 · 0,167 · 0,170 | 0,595 · 0,555 · 0,504 |
| D | 330 (330) | 0 | 61 | 0,251 · 0,109 · -0,005 | 0,560 · 0,460 · 0,377 | 0,416 · 0,380 · 0,390 | 0,663 · 0,576 · 0,530 |
| C | 302 (302) | 0 | 7 | 0,263 · 0,125 · 0,111 | 0,326 · 0,329 · 0,301 | 0,393 · 0,344 · 0,366 | 0,583 · 0,540 · 0,525 |

Separados: dentro de un viaje de ir a mirar (en A y C, ir_frontera) y haciendo otra cosa:

| jugador | dónde | hallazgos | cuerpo: antes · en el turno · después | recursos: antes · en el turno · después | vínculo: antes · en el turno · después | felicidad: antes · en el turno · después |
|---|---|---|---|---|---|---|
| B | en un viaje | 76 | 0,437 · 0,174 · 0,127 | 0,357 · 0,239 · 0,127 | 0,257 · 0,061 · 0,085 | 0,575 · 0,395 · 0,336 |
| B | otra cosa | 297 | 0,299 · 0,148 · 0,076 | 0,415 · 0,415 · 0,366 | 0,206 · 0,133 · 0,154 | 0,567 · 0,545 · 0,491 |
| A | en un viaje | 18 | 0,556 · 0,278 · 0,150 | 1,166 · 1,099 · 0,879 | 0,515 · 0,421 · 0,354 | 0,944 · 0,722 · 0,608 |
| A | otra cosa | 330 | 0,276 · 0,116 · 0,061 | 0,344 · 0,321 · 0,280 | 0,235 · 0,153 · 0,158 | 0,572 · 0,545 · 0,498 |
| D | en un viaje | 61 | 0,445 · 0,230 · 0,117 | 1,114 · 1,099 · 1,020 | 0,616 · 0,594 · 0,510 | 0,860 · 0,721 · 0,624 |
| D | otra cosa | 269 | 0,197 · 0,081 · -0,034 | 0,407 · 0,315 · 0,221 | 0,361 · 0,332 · 0,360 | 0,609 · 0,543 · 0,507 |
| C | en un viaje | 7 | 0,496 · 0,235 · 0,232 | 0,826 · 0,567 · 0,611 | 0,554 · 0,293 · 0,460 | 0,829 · 0,714 · 0,721 |
| C | otra cosa | 295 | 0,257 · 0,123 · 0,108 | 0,312 · 0,323 · 0,293 | 0,388 · 0,346 · 0,363 | 0,576 · 0,536 · 0,520 |

En B y D, N y el peso de la pieza sin la amenaza (kp × motivo × N), en la última decisión antes del hallazgo y en la primera desde él:

| jugador | hallazgos con las dos decisiones | N antes · después · cambio | peso sin la amenaza antes · después · cambio |
|---|---|---|---|
| B | 325 | 0,321 · 0,283 · -0,038 | 0,0537 · 0,0458 · -0,0078 |
| D | 260 | 0,342 · 0,309 · -0,033 | 0,0589 · 0,0516 · -0,0074 |

## Dos. Qué apunta el cuaderno (lo guardado: los recuerdos vividos de sitios, del mismo día que el hallazgo)

| jugador | clase | hallazgos | con algún recuerdo de sitio ese día | recuerdos por hallazgo | peso (intensidad) medio | los sitios que más salen |
|---|---|---|---|---|---|---|
| B | matorral salvaje | 1384 | 100,0 % | 7,06 | 2,85 | sitio:bosque (dia) 1750, sitio:aldea (dia) 1455, sitio:casa (noche) 1418 |
| B | matorral del bosque | 7397 | 100,0 % | 6,18 | 3,12 | sitio:bosque (dia) 8030, sitio:aldea (dia) 7522, sitio:casa (noche) 7292 |
| B | árbol dulce | 44 | 100,0 % | 7,14 | 2,78 | sitio:bosque (dia) 51, sitio:salvaje (dia) 46, sitio:aldea (dia) 45 |
| B | bestia | 373 | 100,0 % | 6,53 | 2,97 | sitio:bosque (dia) 458, sitio:aldea (dia) 400, sitio:casa (noche) 382 |
| A | matorral salvaje | 963 | 100,0 % | 7,71 | 2,57 | sitio:bosque (dia) 1599, sitio:aldea (dia) 1094, sitio:casa (noche) 1056 |
| A | matorral del bosque | 6805 | 100,0 % | 6,36 | 2,79 | sitio:bosque (dia) 8774, sitio:aldea (dia) 7137, sitio:casa (noche) 6858 |
| A | árbol dulce | 19 | 100,0 % | 7,84 | 2,61 | sitio:bosque (dia) 29, sitio:salvaje (dia) 25, sitio:casa (noche) 19 |
| A | bestia | 348 | 100,0 % | 6,74 | 2,65 | sitio:bosque (dia) 468, sitio:aldea (dia) 377, sitio:casa (dia) 367 |
| D | matorral salvaje | 922 | 100,0 % | 7,09 | 2,56 | sitio:bosque (dia) 1351, sitio:aldea (dia) 1020, sitio:casa (noche) 972 |
| D | matorral del bosque | 6370 | 100,0 % | 6,12 | 2,81 | sitio:bosque (dia) 7703, sitio:aldea (dia) 6725, sitio:casa (noche) 6382 |
| D | árbol dulce | 20 | 100,0 % | 7,35 | 2,26 | sitio:bosque (dia) 32, sitio:salvaje (dia) 25, sitio:casa (noche) 24 |
| D | bestia | 330 | 100,0 % | 6,23 | 2,76 | sitio:bosque (dia) 398, sitio:aldea (dia) 342, sitio:casa (noche) 340 |
| C | matorral salvaje | 657 | 100,0 % | 7,35 | 2,51 | sitio:bosque (dia) 1021, sitio:aldea (dia) 755, sitio:casa (noche) 711 |
| C | matorral del bosque | 6264 | 100,0 % | 6,07 | 2,81 | sitio:bosque (dia) 7468, sitio:aldea (dia) 6565, sitio:casa (dia) 6143 |
| C | árbol dulce | 8 | 100,0 % | 6,50 | 2,92 | sitio:salvaje (dia) 8, sitio:bosque (dia) 8, sitio:casa (noche) 8 |
| C | bestia | 302 | 100,0 % | 6,12 | 2,75 | sitio:bosque (dia) 362, sitio:aldea (dia) 313, sitio:casa (noche) 304 |

## Tres. Cuántos hallazgos hay

Por criatura viva al empezar el tramo; sin los turnos 0 y 1. «Sin ninguno»: tramos enteros (viva al empezar y al acabar) sin ningún matorral ni árbol nuevo.

| jugador | clase | días 1-5 | días 6-10 | días 11-15 | días 16-20 | días 21-25 | días 26-30 | días 31-35 | días 36-40 |
|---|---|---|---|---|---|---|---|---|---|
| B | matorral salvaje (cosas por criatura) | 1,10 | 0,80 | 0,73 | 0,26 | 0,21 | 0,20 | 0,17 | 0,10 |
| B | matorral del bosque (cosas por criatura) | 11,16 | 3,74 | 2,52 | 0,67 | 0,54 | 0,38 | 0,42 | 0,16 |
| B | árbol dulce (cosas por criatura) | 0,02 | 0,02 | 0,04 | 0,02 | 0,01 | 0,01 | 0,01 | 0,01 |
| B | **tramos enteros sin ninguno** | 0 de 399 | 51 de 399 | 86 de 375 | 208 de 364 | 228 de 360 | 264 de 357 | 245 de 347 | 291 de 345 |
| A | matorral salvaje (cosas por criatura) | 0,61 | 0,42 | 0,65 | 0,27 | 0,11 | 0,15 | 0,23 | 0,12 |
| A | matorral del bosque (cosas por criatura) | 10,47 | 2,62 | 2,46 | 0,88 | 0,50 | 0,45 | 0,54 | 0,32 |
| A | árbol dulce (cosas por criatura) | 0,00 | 0,01 | 0,02 | 0,01 | 0,00 | 0,00 | 0,01 | 0,00 |
| A | **tramos enteros sin ninguno** | 0 de 399 | 92 de 398 | 102 de 360 | 200 de 353 | 250 de 352 | 255 de 349 | 225 de 345 | 260 de 342 |
| D | matorral salvaje (cosas por criatura) | 0,71 | 0,58 | 0,38 | 0,18 | 0,17 | 0,10 | 0,16 | 0,18 |
| D | matorral del bosque (cosas por criatura) | 9,25 | 3,18 | 2,08 | 0,77 | 0,62 | 0,44 | 0,56 | 0,30 |
| D | árbol dulce (cosas por criatura) | 0,01 | 0,01 | 0,02 | 0,01 | 0,00 | 0,00 | 0,00 | 0,00 |
| D | **tramos enteros sin ninguno** | 0 de 400 | 71 de 399 | 114 de 358 | 196 de 352 | 230 de 345 | 259 de 340 | 231 de 336 | 250 de 333 |
| C | matorral salvaje (cosas por criatura) | 0,46 | 0,30 | 0,35 | 0,16 | 0,15 | 0,09 | 0,12 | 0,13 |
| C | matorral del bosque (cosas por criatura) | 9,81 | 2,40 | 2,07 | 0,84 | 0,50 | 0,35 | 0,47 | 0,42 |
| C | árbol dulce (cosas por criatura) | 0,01 | 0,01 | 0,00 | 0,00 | 0,00 | 0,00 | 0,01 | 0,00 |
| C | **tramos enteros sin ninguno** | 0 de 400 | 86 de 398 | 128 de 354 | 195 de 349 | 239 de 341 | 256 de 338 | 227 de 333 | 243 de 330 |

**Los viajes de ir a mirar (en A y C, ir_frontera) y lo que encuentran:**

| jugador | viajes | sin ningún matorral ni árbol nuevo | turnos del viaje (media) | matorrales nuevos por viaje | árboles nuevos por viaje |
|---|---|---|---|---|---|
| B | 7704 | 4802 (62,3 %) | 8,2 | 0,54 | 0,002 |
| A | 1592 | 1027 (64,5 %) | 5,8 | 0,53 | 0,000 |
| D | 5944 | 3581 (60,2 %) | 5,9 | 0,59 | 0,001 |
| C | 1338 | 956 (71,4 %) | 4,9 | 0,40 | 0,000 |

B, por zona: mirar_salvaje: 3285 viajes, sin nada 76,2 %; mirar_bosque: 4419 viajes, sin nada 52,0 %.

D, por zona: mirar_salvaje: 1669 viajes, sin nada 81,3 %; mirar_bosque: 4275 viajes, sin nada 52,0 %.

## Cuatro. La comprobación: el mapa visto al día 40 y el hambre media frente a la felicidad, criatura a criatura (Spearman)

El mapa y la felicidad, de la caché del C8 (cuentas_C8: la parte del mapa vista al acabar el día 40, si está viva; la felicidad del ocho); el hambre media, de sus turnos vivos. «Menos la media de su partida»: cada valor menos la media de las criaturas de su partida.

| jugador | pareja | todas | menos la media de su partida | por mundo (menos la media de su partida) |
|---|---|---|---|---|
| A | mapa visto el día 40 · felicidad | -0,782 | -0,350 | abundancia -0,47 · normal -0,40 · sequía -0,44 · sequía dura -0,37 · bestias que crían -0,20 |
| A | hambre media · felicidad | -0,827 | -0,269 | abundancia -0,04 · normal -0,43 · sequía -0,49 · sequía dura 0,03 · bestias que crían -0,65 |
| B | mapa visto el día 40 · felicidad | -0,730 | -0,497 | abundancia -0,71 · normal -0,64 · sequía -0,50 · sequía dura -0,51 · bestias que crían -0,25 |
| B | hambre media · felicidad | -0,804 | -0,337 | abundancia -0,35 · normal -0,46 · sequía -0,57 · sequía dura 0,06 · bestias que crían -0,57 |
