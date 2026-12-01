# Curiosidad · prompt C20 · la figura 5.1 con la diferencia, y el motivo en B y en D

*29 de noviembre de 2026. Es del nueve.*
- *No se ha tocado nada congelado, ni el fichero sellado, ni las partidas selladas ni sus cuentas.*
- *No se ha jugado ni rejugado nada.*
- *Todo lo nuevo está en `cantera/paper9/`, con rutas relativas al repositorio.*

**Antes de empezar:** no había nada en marcha.
- **Parte uno:** calculé unos 5 minutos; tardó 14 s.
- **Parte dos:** calculé unos 10 minutos; tardó 18 s.

## Parte uno. La figura 5.1

- **El panel de la izquierda,** el único que cambia, es ahora la diferencia B − A (la curiosa − la de antes) de la felicidad de la aldea sin las filas de la pieza.
  - Va día a día, del 1 al 40, emparejada por partida (misma semilla y mundo), sobre las 200 parejas.
  - Lleva su margen (el intervalo del ocho, `evalua_experimento_v5.boot`) y la línea del cero.
- **El panel de la derecha, el color y el estilo** son los de `figuras_C19.py`, importados sin tocar.
- **El programa** es `figura5_1_C20.py`.
- **Los ficheros:**
  - la figura nueva, `figuras/fig5_1_coste_es.png`, `.pdf` y `.csv`;
  - la anterior, sin borrarla, `figuras/fig5_1_coste_es_dos_lineas.png`, `.pdf` y `.csv`, renombrada con `git mv`.
- **Abierta en pantalla.**

## Parte dos. El motivo en B y en D

**Sale de lo ya guardado, sin rejugar.** El programa es `motivo_C20.py` y las tablas están en `salida/motivo_C20.md`.
- **El motivo y N** de cada decisión están en `dec_C7` de las partidas selladas: `lanza_C7` apunta el motivo y N de la pieza de ese turno, de `cuerpo_c7.py:62-68`.
- **La amenaza** de cada decisión está en `dec_C16`, en las mismas líneas: el programa comprueba que el turno y la criatura coinciden línea a línea.
- **Así que,** como pide el prompt, se ha hecho con las 200 partidas de B y las 200 de D, y no se ha rejugado nada.

**Lo que no está guardado son las dos mitades del motivo** (en B, apuro y holgura; en D, las dos de `motivo_suma`): solo su mayor, que es el motivo. Por eso **la cuenta dos no se ha podido hacer**, ni en todas las decisiones ni en las de ir a mirar.

| decisiones | criatura | cuántas | motivo: media | 1.er cuartil | mediana | 3.er cuartil | motivo × N × (1 − amenaza): media |
|---|---|---|---|---|---|---|---|
| todas las decisiones de día | B | 9951937 | 0,815 | 0,697 | 0,846 | 0,978 | 0,1869 |
| todas las decisiones de día | D | 10757252 | 0,861 | 0,754 | 0,905 | 1,000 | 0,2393 |
| todas, abundancia | B | 2408815 | 0,852 | 0,768 | 0,880 | 0,971 | 0,2485 |
| todas, abundancia | D | 2537757 | 0,879 | 0,786 | 0,912 | 1,000 | 0,2768 |
| todas, normal | B | 2147842 | 0,808 | 0,696 | 0,827 | 0,940 | 0,1927 |
| todas, normal | D | 2422842 | 0,852 | 0,743 | 0,873 | 1,000 | 0,2515 |
| todas, sequía | B | 2103590 | 0,818 | 0,699 | 0,842 | 0,972 | 0,1746 |
| todas, sequía | D | 2326792 | 0,870 | 0,761 | 0,912 | 1,000 | 0,2417 |
| todas, sequía dura | B | 1423232 | 0,781 | 0,625 | 0,827 | 1,000 | 0,1427 |
| todas, sequía dura | D | 1430375 | 0,835 | 0,714 | 0,948 | 1,000 | 0,2068 |
| todas, bestias que crían | B | 1868458 | 0,799 | 0,652 | 0,822 | 1,000 | 0,1480 |
| todas, bestias que crían | D | 2039486 | 0,857 | 0,736 | 0,915 | 1,000 | 0,1982 |
| días 1-10 | B | 2624599 | 0,811 | 0,696 | 0,830 | 0,952 | 0,2660 |
| días 1-10 | D | 2949952 | 0,874 | 0,770 | 0,922 | 1,000 | 0,3011 |
| días 11-40 | B | 7327338 | 0,817 | 0,697 | 0,853 | 0,989 | 0,1585 |
| días 11-40 | D | 7807300 | 0,856 | 0,748 | 0,899 | 1,000 | 0,2159 |
| las que eligen ir a mirar | B | 31158 | 0,837 | 0,715 | 0,873 | 1,000 | 0,2852 |
| las que eligen ir a mirar | D | 23943 | 0,892 | 0,807 | 0,977 | 1,000 | 0,3049 |
| las que eligen mirar_bosque | B | 18328 | 0,820 | 0,699 | 0,837 | 0,978 | 0,2940 |
| las que eligen mirar_bosque | D | 17365 | 0,895 | 0,811 | 0,978 | 1,000 | 0,3243 |
| las que eligen mirar_salvaje | B | 12830 | 0,862 | 0,750 | 0,944 | 1,000 | 0,2727 |
| las que eligen mirar_salvaje | D | 6578 | 0,884 | 0,795 | 0,976 | 1,000 | 0,2537 |

**B − D del motivo medio,** emparejada por partida (misma semilla y mundo), con el intervalo del ocho:

| decisiones | B − D [95 %] (parejas) |
|---|---|
| todas las de día | −0,048 [−0,053, −0,042] (200) |
| las que eligen ir a mirar | −0,055 [−0,060, −0,050] (200) |

## Lo que he tenido que decidir yo

1. **Las decisiones de día** son las líneas de `dec_C7` de mañana y tarde que tienen motivo: cada vez que una criatura viva decide, no los turnos en que sigue un destino. Es la misma definición de decisión que en todo el nueve.
2. **Los días 1 a 10** son los turnos 0 a 3 999.
3. **Los cuartiles** salen de un histograma con cajas de 0,0001.
4. **Motivo × N × (1 − amenaza)** es el peso de la pieza sin el kp. En B y en D, kp es el mismo (0,2).

## Lo que no he podido hacer

- **Cuál de las dos mitades del motivo manda** (la cuenta dos y su parte de la cuatro): las mitades no están guardadas.
- **Para tenerlas habría que rejugar,** como decía el prompt, las semillas 30211 a 30214 de B y de D en los cinco mundos (40 partidas), con un registro de solo lectura de las dos mitades.
  - Con 10 a la vez serían unas 4 tandas de unos 18 minutos: **más o menos una hora y cuarto**, por debajo de las dos horas.
  - No lo he lanzado, porque el prompt decía que, si se podía sacar de lo guardado, me saltara ese paso.

## Cierre

- **Gasto:** 0 créditos de la plataforma y 0 dólares de la consola de Anthropic.
- **Procesos:** al acabar, ninguno vivo y ninguna shell en segundo plano.
- **Commit:** local, sin push.
