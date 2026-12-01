# C24, pregunta 4: el techo de la fila vieja de explorar de la de antes, frente al techo del peso de la pieza de la curiosa

K_FRONT = 0.2 (cantera/paper8/config_cuerpo_valle.json, curiosidad_frontera.k); kp = 0.2; matorrales esperados = 2.0192 / 100 × casillas de bosque = 20.03 (media de los mapas).

La de antes: por criatura viva al acabar cada día, K_FRONT × max(0, 1 − matorrales conocidos de bosque y zona salvaje / esperados) (sin las plantas del huerto, la amenaza ni la distancia: es un techo). La curiosa: por decisión de día, kp × motivo × N (sin la amenaza: es un techo). Media de las partidas.

Dos techos para la de antes: el tosco (sin las plantas ni el árbol) y el ajustado (con las plantas y los sitios de árbol activo que ha tenido a la vista).

| días | la de antes: techo tosco | criaturas-día con techo tosco > 0 | la de antes: techo ajustado | criaturas-día con techo ajustado > 0 | la curiosa: techo del peso |
|---|---|---|---|---|---|
| 1 | 0.1347 | 1.000 | 0.0583 | 0.946 | 0.0554 |
| 2 | 0.1110 | 1.000 | 0.0261 | 0.683 | 0.0642 |
| 3 | 0.0978 | 1.000 | 0.0133 | 0.514 | 0.0603 |
| 4-5 | 0.0860 | 0.999 | 0.0074 | 0.379 | 0.0568 |
| 6-10 | 0.0650 | 0.974 | 0.0025 | 0.182 | 0.0500 |
| 11-40 | 0.0221 | 0.546 | 0.0003 | 0.022 | 0.0317 |
| 1-40 | 0.0376 | 0.656 | 0.0033 | 0.112 | 0.0374 |
