# Curiosidad · prompt C3 · el «me importa» antes y después del motor, solo cuentas

*21-nov-2026. Del chat de la curiosidad, no del ocho.*

**Antes de empezar.** No había nada del ocho en marcha: ningún proceso de Python. No se ha jugado ninguna partida. No se ha editado ningún fichero existente salvo una línea en `STATUS.md`. No se ha usado la clave. Se usan solo las diez partidas rejugadas del C2 (`partidas_C2/`).

**Ficheros nuevos** (en `cantera/paper9/`):
- `cuentas_C3.py`;
- `salida/cuentas_C3.md` (las tablas);
- este informe.

**Fuera del commit:** la parte 4 por criatura y día (`salida/cuentas_C3_criatura_dia.json`), porque son datos por partida.

**Órdenes sueltas, declaradas:**
- una, para medir cuánto se apartaba la «d» recalculada de la guardada;
- otra, para contar en cuántas decisiones la posición del motor no es igual a la suma.

**Siglas:**
- **CV** = `cantera/paper8/cuerpo_valle.py`;
- **MM** = `motor/model.py` (solo leído);
- **CVJ** = `cantera/paper8/config_cuerpo_valle.json`;
- **A** = `paintball/alma/appraisal_zs_v42_exp.py`.

## Parte 1. Leer el código

### Uno: S-DANO-PAREJA

**Qué mide:** el daño que le supone a una de las suyas, por lo que esa otra vale para ella. Es el mayor de varios términos (CV:1669-1672, :1704-1725).

- **El de la hermana**, que es casi siempre el que manda: (100 − la vida que le supone a la hermana) / 100 × lo que vale la hermana (CV:1669, :1672). Si hay una medicina pegada a la hermana, se multiplica por MEDICINA_ATEN.
  - **La vida que le supone** sale del nivel de vida que le vio por última vez (`hp_supuesta`, CV:2089-2092). Con `gravedad_v31` encendido es el punto medio de cada banda: sana 85, herida 55, muy herida 27,5, moribunda 7,5 (CVJ → `banda_de_la_hermana.niveles_v31`).
  - Ese nivel (`pareja_vida_nivel`, CV:715) se queda con el último que vio: si no la ve, sigue suponiéndole el mismo.
  - **Lo que vale la hermana** (`peso_kin` → `familia`, CV:2084-2087, con `radar_v38` y `radar_v39` encendidos) es 0,9864 (CVJ → `radar_v39.hermana`), de nacimiento.
- **Los otros términos:**
  - la herida de una vecina, por lo que vale una vecina (0,3675), con `contagio_vecinas_v25` (CV:1713-1720);
  - el contacto oído de una de las suyas (CV:1704-1711);
  - el duelo de otra (CV:1721-1725).

**Por qué pasa de 0,1 casi siempre y casi nunca de 0,2.**
- Con la hermana sana, la fila vale (100 − 85)/100 × 0,9864 = **0,148**. El punto medio de la banda «sana» es 85, no 100: aunque la hermana esté con la vida entera, siempre le supone 15 de daño.
- En las decisiones de día de las diez partidas, **S-DANO-PAREJA vale exactamente 0,1480 en el 90,6 %**. Con la hermana herida vale 0,444 (0,6 %). Con una vecina herida, 0,165 (0,9 %).
- La fila solo baja de 0,1 cuando la hermana ha muerto y no hay otra cosa (0 en el 2,9 %).

### Dos: R-CARENCIA

**Qué mide:** la comida que le falta para lo que tardará en pudrirse en la bolsa. En la regla general es `falta_comida` (CV:2310-2314, llamada en CV:2191); RG69 la pasa por la reserva (`paper8/cuerpo_rg69.py:21-27`), pero eso solo cambia la foto de comer, no la de ahora.

**La fórmula:** R-CARENCIA = max(0, (n − W) / n).
- **n**, las comidas que se comerá antes de que se le pudran en la bolsa (`comidas_dos_dias`, CV:2302-2308): (hambre + lo que aprende que le sube el hambre por turno × 800) / lo que cree que quita una comida.
  - Los 800 son lo que dura la comida en la bolsa según la cultura.
  - En el mundo el hambre sube 0,25 por turno, y la criatura cree que una comida quita unos 32 (la creencia `comida|valle` de `fin.json`).
  - Así, n ronda 6-7 comidas con poca hambre y sube con el hambre.
- **W**, lo que tiene: comida en la bolsa + comida que vio en su despensa + lo que vio en el almacén / 8 (+ lo prometido, que en la foto de ahora no hay) (CV:2313).

**Con la bolsa y la despensa llenas:** la bolsa tiene 6 huecos y la despensa 4 (`../valle/config_valle.json` → `criaturas.bolsa_huecos`, `despensa.huecos`). W = 10, que pasa de n, y **R-CARENCIA vale 0**.

**Por qué pasa de 0,1 en el 90 %:** porque casi nunca tiene W cerca de n.
- El almacén se vacía en los días 1-5 y nadie vuelve a dejar comida en él (C1).
- La despensa cuenta solo lo que vio la última vez que estuvo dentro.
- Por eso todo depende de la bolsa. Con la bolsa llena (6), la mediana todavía es 0,186 (o sea, n ≈ 7,4), y pasa de 0,1 el 60 % de las veces.
- Con 3 en la bolsa pasa el 93 %, y con 0, el 99 %. La tabla está al principio de las tablas.

### Tres: qué devuelve `Criatura._compone`

`_compone(F)` (CV:1286-1291) devuelve una pareja: **(las seis fuerzas, d)**. La opción con **d más baja** es la que gana.

- **Con el motor** (lo de RG69r+voz: `satura_v8` y `sin_techo_v11` encendidos) es `compone(F, satura=True, sin_techo=True)` (CV:203-218):
  1. **Reparte cada fila** con M > 0 en los tres dominios con su reparto (cuerpo · recursos · vínculo), a la ganancia si es apetitiva y a la pérdida si no. Salen pF, nF, pR, nR, pS, nS.
  2. **Satura la ganancia** de cada dominio en la meta de posición: pF ≤ nF + 1,0; pR ≤ nR + 2,0; pS ≤ nS + 0,8 (las metas de MM:78-80, importadas).
  3. **Monta el `State` sin el reescalado del techo de volumen** (`estado_sin_techo`, CV:167-176). Sí aplica el mínimo basal: si un dominio tiene ganancia + pérdida < 0,10, suma la mitad de lo que falta a cada lado, y su posición no cambia (MM:160-173).
  4. **d = `opponent_distance`** (MM:245-275) = √(posición + tensión + acoplamiento), donde:
     - **posición** = Σ w_pos · (pos − meta)², con pos = ganancia − pérdida. Metas 1,0 · 2,0 · 0,8; pesos 1,0 · 1,0 · 0,7.
     - **tensión** = Σ w_ten · (ten − meta)², con ten = ganancia + pérdida. Metas 0,30 · 0,30 · 0,15; pesos 0,40 · 0,40 · 0,25.
     - **acoplamiento** = Σ sens_a · ten_a · (las desviaciones de posición al cuadrado de los otros dos), con sens 0,30 · 0,15 · 0,10.
  - **Por dominio**, el motor da la posición y la tensión, y su término propio en d² (w_pos·(pos − meta)² + w_ten·(ten − meta)²). El acoplamiento cruza los tres. El valor final de la foto es d, un solo número.
- **Con `sumas_v29`** (S69+voz) es `compone_sumas(F)` (CV:135-147):
  - las mismas seis sumas, sin saturar, sin mínimo basal y sin techo;
  - d = −[(pF − nF) + (pR − nR) + (pS − nS)]: la suma de las tres posiciones, con el mismo peso y el signo cambiado para que también gane la d más baja;
  - por dominio da ganancia − pérdida.
- **Con `posicion_v30`** (P69+voz) es `compone_posicion` (CV:150-162): la raíz de solo el término de posición del motor. No la usa la protagonista.

## Parte 2. Las cuentas

**Qué se cuenta.** En cada decisión de día (mañana y tarde; una pareja turno-criatura de `decisiones.jsonl.gz`) de las diez partidas se toman las filas de la foto de ahora que guardó el C2 (`filas_ahora_C2.jsonl.gz`, que traen también las de ganancia) y se calcula, sin jugar:
- **(a)** R-CARENCIA y F-HAMBRE;
- **(b)** por dominio, la suma de las filas de pérdida y la de las de ganancia. Cada fila va entera a su dominio, el mayor de su reparto: es «lo que le importa» antes de repartir;
- **(c)** el motor, llamando a `Criatura._compone` tal cual, con los interruptores de RG69r+voz leídos de `B7.VARS["RG69rvoz"]`;
- **(d)** `compone_sumas`.

El reparto y el signo de las filas que la criatura crea al jugar (las G-…) se ponen en memoria desde `libro_C2.json`, como los tenía ella. Son 499.338 decisiones de día.

**La comprobación** está al principio de las tablas.
- En una muestra de 18.170 decisiones (cada 50.ª), `_compone` con las filas de la opción elegida da la «d» guardada, con una diferencia de como mucho 2,5·10⁻⁶.
- No sale exacta porque el C2 guardó las filas con 6 decimales y la «d» con 9.

## Partes 3 y 4. Las tablas

### Comprobación: _compone tal cual reproduce la «d» guardada

Muestra: cada 50.ª decisión de las diez partidas, 18170 decisiones; con las filas de la opción elegida (decisiones_C2.jsonl.gz), _compone da la «d» guardada en 18170 de 18170 con una tolerancia de 1e-5 (diferencia mayor 2.5e-06). No sale exacta porque el C2 guardó las filas redondeadas a 6 decimales (lanza_C2.py, _num) y la «d» a 9.

### Para la parte 1: los valores de S-DANO-PAREJA y de R-CARENCIA en las decisiones de día (las diez partidas)

Los valores más frecuentes de S-DANO-PAREJA: 0,1480: 90,6 %; 0,0000: 2,9 %; 0,1654: 0,9 %; 0,4439: 0,6 %; 0,2664: 0,2 %; 0,7151: 0,2 %. Decisiones de día: 499338.

R-CARENCIA según la comida que lleva en la bolsa al decidir (la del final del turno anterior, mundo.jsonl.gz):

| comida en la bolsa | decisiones | R-CARENCIA mediana | p10 | p90 | > 0,1 |
|---|---|---|---|---|---|
| 0 | 46676 | 1,000 | 0,740 | 1,000 | 98,7 % |
| 1 | 70131 | 0,843 | 0,549 | 0,877 | 98,8 % |
| 2 | 70303 | 0,681 | 0,422 | 0,755 | 98,3 % |
| 3 | 68632 | 0,517 | 0,225 | 0,633 | 93,3 % |
| 4 | 64435 | 0,375 | 0,084 | 0,511 | 89,6 % |
| 5 | 81648 | 0,309 | 0,000 | 0,400 | 83,9 % |
| 6 | 97433 | 0,186 | 0,000 | 0,305 | 60,1 % |

### 3.1. La distribución de cada señal en recursos (percentiles 10, 25, 50, 75, 90)

| grupo | señal | decisiones | p10 | p25 | p50 | p75 | p90 |
|---|---|---|---|---|---|---|---|
| abundancia | (a) R-CARENCIA | 122732 | 0,000 | 0,107 | 0,276 | 0,476 | 0,682 |
| abundancia | (b) pérdida en recursos | 122732 | 0,117 | 0,270 | 0,396 | 0,602 | 0,807 |
| abundancia | (b) ganancia en recursos | 122732 | 1,267 | 1,494 | 1,643 | 1,787 | 1,964 |
| abundancia | (c) motor: posición en recursos | 122732 | 0,650 | 1,047 | 1,298 | 1,524 | 1,695 |
| abundancia | (c) motor: tensión en recursos | 122732 | 1,781 | 1,850 | 1,966 | 2,093 | 2,261 |
| abundancia | (c) motor: término de recursos en d² | 122732 | 1,224 | 1,437 | 1,694 | 2,141 | 2,876 |
| abundancia | (c) motor: acoplamiento en d² | 122732 | 0,098 | 0,164 | 0,303 | 0,516 | 0,967 |
| abundancia | (c) motor: d | 122732 | 1,331 | 1,448 | 1,606 | 1,815 | 2,146 |
| abundancia | (d) sumas: ganancia − pérdida en recursos | 122732 | 0,650 | 1,047 | 1,298 | 1,524 | 1,695 |
| normal | (a) R-CARENCIA | 108301 | 0,124 | 0,287 | 0,477 | 0,670 | 0,850 |
| normal | (b) pérdida en recursos | 108301 | 0,242 | 0,377 | 0,556 | 0,767 | 0,953 |
| normal | (b) ganancia en recursos | 108301 | 0,889 | 1,255 | 1,481 | 1,657 | 1,824 |
| normal | (c) motor: posición en recursos | 108301 | 0,150 | 0,655 | 1,036 | 1,311 | 1,544 |
| normal | (c) motor: tensión en recursos | 108301 | 1,617 | 1,791 | 1,873 | 2,006 | 2,198 |
| normal | (c) motor: término de recursos en d² | 108301 | 1,385 | 1,647 | 2,054 | 2,802 | 4,130 |
| normal | (c) motor: acoplamiento en d² | 108301 | 0,166 | 0,301 | 0,532 | 0,966 | 1,871 |
| normal | (c) motor: d | 108301 | 1,446 | 1,602 | 1,806 | 2,142 | 2,663 |
| normal | (d) sumas: ganancia − pérdida en recursos | 108301 | 0,150 | 0,655 | 1,036 | 1,311 | 1,544 |
| sequía | (a) R-CARENCIA | 101671 | 0,053 | 0,264 | 0,496 | 0,753 | 1,000 |
| sequía | (b) pérdida en recursos | 101671 | 0,180 | 0,364 | 0,599 | 0,854 | 1,037 |
| sequía | (b) ganancia en recursos | 101671 | 0,563 | 1,167 | 1,509 | 1,741 | 1,971 |
| sequía | (c) motor: posición en recursos | 101671 | -0,290 | 0,498 | 1,036 | 1,406 | 1,668 |
| sequía | (c) motor: tensión en recursos | 101671 | 1,415 | 1,768 | 1,921 | 2,102 | 2,264 |
| sequía | (c) motor: término de recursos en d² | 101671 | 1,361 | 1,641 | 2,148 | 3,228 | 5,765 |
| sequía | (c) motor: acoplamiento en d² | 101671 | 0,122 | 0,252 | 0,561 | 1,284 | 2,986 |
| sequía | (c) motor: d | 101671 | 1,408 | 1,584 | 1,855 | 2,342 | 3,194 |
| sequía | (d) sumas: ganancia − pérdida en recursos | 101671 | -0,290 | 0,498 | 1,036 | 1,406 | 1,668 |
| sequía dura | (a) R-CARENCIA | 72092 | 0,185 | 0,369 | 0,641 | 0,853 | 1,000 |
| sequía dura | (b) pérdida en recursos | 72092 | 0,316 | 0,500 | 0,744 | 0,970 | 1,138 |
| sequía dura | (b) ganancia en recursos | 72092 | 0,098 | 0,847 | 1,304 | 1,589 | 1,790 |
| sequía dura | (c) motor: posición en recursos | 72092 | -0,793 | 0,078 | 0,702 | 1,175 | 1,456 |
| sequía dura | (c) motor: tensión en recursos | 72092 | 1,108 | 1,646 | 1,853 | 1,979 | 2,201 |
| sequía dura | (c) motor: término de recursos en d² | 72092 | 1,537 | 1,941 | 2,691 | 4,354 | 7,995 |
| sequía dura | (c) motor: acoplamiento en d² | 72092 | 0,258 | 0,553 | 1,422 | 3,267 | 5,982 |
| sequía dura | (c) motor: d | 72092 | 1,596 | 1,854 | 2,406 | 3,246 | 4,107 |
| sequía dura | (d) sumas: ganancia − pérdida en recursos | 72092 | -0,793 | 0,078 | 0,702 | 1,175 | 1,456 |
| bestias que crían | (a) R-CARENCIA | 94542 | 0,119 | 0,327 | 0,527 | 0,790 | 0,887 |
| bestias que crían | (b) pérdida en recursos | 94542 | 0,266 | 0,448 | 0,687 | 0,933 | 1,090 |
| bestias que crían | (b) ganancia en recursos | 94542 | 0,723 | 1,110 | 1,506 | 1,769 | 2,002 |
| bestias que crían | (c) motor: posición en recursos | 94542 | -0,172 | 0,361 | 0,967 | 1,373 | 1,661 |
| bestias que crían | (c) motor: tensión en recursos | 94542 | 1,534 | 1,808 | 1,975 | 2,185 | 2,388 |
| bestias que crían | (c) motor: término de recursos en d² | 94542 | 1,493 | 1,809 | 2,414 | 3,722 | 5,492 |
| bestias que crían | (c) motor: acoplamiento en d² | 94542 | 0,161 | 0,329 | 0,711 | 1,915 | 4,597 |
| bestias que crían | (c) motor: d | 94542 | 1,511 | 1,696 | 2,011 | 2,692 | 3,722 |
| bestias que crían | (d) sumas: ganancia − pérdida en recursos | 94542 | -0,172 | 0,361 | 0,967 | 1,373 | 1,661 |
| **las diez** | (a) R-CARENCIA | 499338 | 0,047 | 0,245 | 0,465 | 0,705 | 0,873 |
| **las diez** | (b) pérdida en recursos | 499338 | 0,186 | 0,357 | 0,570 | 0,826 | 1,014 |
| **las diez** | (b) ganancia en recursos | 499338 | 0,779 | 1,233 | 1,527 | 1,723 | 1,946 |
| **las diez** | (c) motor: posición en recursos | 499338 | -0,019 | 0,595 | 1,082 | 1,402 | 1,628 |
| **las diez** | (c) motor: tensión en recursos | 499338 | 1,556 | 1,799 | 1,918 | 2,083 | 2,276 |
| **las diez** | (c) motor: término de recursos en d² | 499338 | 1,345 | 1,617 | 2,079 | 3,024 | 4,745 |
| **las diez** | (c) motor: acoplamiento en d² | 499338 | 0,133 | 0,256 | 0,526 | 1,235 | 3,101 |
| **las diez** | (c) motor: d | 499338 | 1,416 | 1,576 | 1,828 | 2,319 | 3,214 |
| **las diez** | (d) sumas: ganancia − pérdida en recursos | 499338 | -0,019 | 0,595 | 1,082 | 1,402 | 1,628 |

### 3.2. Correlación de rangos (Spearman) entre las señales, por dominio

Señales: (a) R-CARENCIA en recursos, F-HAMBRE en cuerpo (en vínculo no hay); (b) pérdida − ganancia del dominio; (c) el término del dominio en d² del motor, y su posición; (d) ganancia − pérdida repartidas (sumas). Con el signo tal cual: más pérdida sube (a), (b) y (c-término) y baja (c-posición) y (d).

#### cuerpo

| grupo | a · b | a · c-término | a · c-posición | a · d | b · c-término | b · c-posición | b · d | c-término · c-posición | c-término · d | c-posición · d |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,449 | 0,442 | -0,466 | -0,466 | 0,853 | -0,960 | -0,960 | -0,916 | -0,916 | 1,000 |
| normal | 0,394 | 0,402 | -0,409 | -0,409 | 0,886 | -0,967 | -0,967 | -0,939 | -0,939 | 1,000 |
| sequía | 0,407 | 0,427 | -0,428 | -0,428 | 0,882 | -0,967 | -0,967 | -0,938 | -0,938 | 1,000 |
| sequía dura | 0,344 | 0,331 | -0,348 | -0,348 | 0,949 | -0,986 | -0,986 | -0,976 | -0,976 | 1,000 |
| bestias que crían | 0,367 | 0,342 | -0,369 | -0,369 | 0,930 | -0,980 | -0,980 | -0,964 | -0,964 | 1,000 |
| **las diez** | 0,390 | 0,379 | -0,397 | -0,397 | 0,901 | -0,971 | -0,971 | -0,950 | -0,950 | 1,000 |

#### recursos

| grupo | a · b | a · c-término | a · c-posición | a · d | b · c-término | b · c-posición | b · d | c-término · c-posición | c-término · d | c-posición · d |
|---|---|---|---|---|---|---|---|---|---|---|
| abundancia | 0,867 | 0,881 | -0,827 | -0,827 | 0,836 | -0,993 | -0,993 | -0,800 | -0,800 | 1,000 |
| normal | 0,926 | 0,933 | -0,908 | -0,908 | 0,928 | -0,996 | -0,996 | -0,914 | -0,914 | 1,000 |
| sequía | 0,944 | 0,949 | -0,929 | -0,929 | 0,941 | -0,997 | -0,997 | -0,928 | -0,928 | 1,000 |
| sequía dura | 0,967 | 0,970 | -0,960 | -0,960 | 0,971 | -0,998 | -0,998 | -0,966 | -0,966 | 1,000 |
| bestias que crían | 0,927 | 0,941 | -0,907 | -0,907 | 0,932 | -0,996 | -0,996 | -0,922 | -0,922 | 1,000 |
| **las diez** | 0,930 | 0,941 | -0,910 | -0,910 | 0,923 | -0,996 | -0,996 | -0,907 | -0,907 | 1,000 |

#### vinculo

| grupo | b · c-término | b · c-posición | b · d | c-término · c-posición | c-término · d | c-posición · d |
|---|---|---|---|---|---|---|
| abundancia | -0,059 | -0,822 | -0,822 | -0,368 | -0,368 | 1,000 |
| normal | 0,131 | -0,884 | -0,884 | -0,483 | -0,483 | 1,000 |
| sequía | 0,218 | -0,881 | -0,881 | -0,560 | -0,560 | 1,000 |
| sequía dura | 0,741 | -0,940 | -0,940 | -0,876 | -0,876 | 1,000 |
| bestias que crían | 0,500 | -0,908 | -0,908 | -0,731 | -0,731 | 1,000 |
| **las diez** | 0,335 | -0,892 | -0,892 | -0,630 | -0,630 | 1,000 |

### 3.3. El 20 % de decisiones en que más pesa recursos según el motor

«Más pesa según el motor» = el término de recursos en d² más alto; «según la suma» = la pérdida neta repartida en recursos más alta (pérdida − ganancia de compone_sumas); «según R-CARENCIA» = R-CARENCIA más alta. Cada 20 % es exacto: con empates, el orden de las decisiones decide (estable).

| grupo | decisiones en el 20 % del motor | también en el 20 % de la suma | también en el 20 % de R-CARENCIA | R-CARENCIA empatada en el borde |
|---|---|---|---|---|
| abundancia | 24546 | 87,8 % | 85,0 % | 1 decisiones con R-CARENCIA = 0,521 |
| normal | 21660 | 93,9 % | 87,6 % | 2 decisiones con R-CARENCIA = 0,725 |
| sequía | 20334 | 97,2 % | 87,9 % | 1 decisiones con R-CARENCIA = 0,838 |
| sequía dura | 14418 | 97,7 % | 90,8 % | 1 decisiones con R-CARENCIA = 0,875 |
| bestias que crían | 18908 | 95,4 % | 86,0 % | 1 decisiones con R-CARENCIA = 0,845 |
| **las diez** | 99868 | 95,6 % | 89,0 % | 2 decisiones con R-CARENCIA = 0,756 |

### 3.4. Cien decisiones al azar donde motor y suma más se separan en recursos

Separación = la diferencia entre el puesto (de 0 a 1) de la decisión según el término de recursos del motor y según la pérdida neta en recursos de la suma. Las del 5 % más separado: 24967 (separación ≥ 0,275); se sacan 100 al azar (semilla 20261121).

Qué filas están encendidas (> 0) en las cien, frente a todas las decisiones de día:

| fila | dominio | signo | en las cien | en todas |
|---|---|---|---|---|
| F-CANSANCIO | cuerpo | pérdida | 100,0 % | 99,6 % |
| S-DANO-PAREJA | vinculo | pérdida | 100,0 % | 97,1 % |
| V-CUERPO | cuerpo | ganancia | 100,0 % | 100,0 % |
| V-RECURSOS | recursos | ganancia | 100,0 % | 92,4 % |
| G-F-HAMBRE | cuerpo | ganancia | 100,0 % | 99,6 % |
| V-RADAR-RECURSOS | recursos | ganancia | 98,0 % | 62,5 % |
| V-VINCULO | vinculo | ganancia | 98,0 % | 91,0 % |
| R-CARENCIA | recursos | pérdida | 96,0 % | 92,7 % |
| V-RADAR-VINCULO | vinculo | ganancia | 92,0 % | 50,8 % |
| G-R-CARENCIA | recursos | ganancia | 90,0 % | 98,5 % |
| R-ACOPIO | recursos | pérdida | 80,0 % | 80,6 % |
| R-CURIOSIDAD-FRONTERA | recursos | pérdida | 39,0 % | 13,1 % |
| F-HAMBRE | cuerpo | pérdida | 38,0 % | 50,2 % |
| S-DAR | vinculo | ganancia | 12,0 % | 9,3 % |
| V-RADAR-CUERPO | cuerpo | ganancia | 11,0 % | 30,0 % |
| S-DUELO-CUERPO | cuerpo | pérdida | 8,0 % | 16,2 % |
| S-DUELO-VINCULO | vinculo | pérdida | 8,0 % | 16,2 % |
| S-SOLEDAD | vinculo | pérdida | 6,0 % | 10,8 % |
| S-COMPANIA | vinculo | pérdida | 6,0 % | 5,7 % |
| F-DANO | cuerpo | pérdida | 3,0 % | 2,7 % |
| F-4-ALCANCE | cuerpo | pérdida | 2,0 % | 2,5 % |

En las cien: motor más alto que la suma: 100.

Las cien, con sus filas (> 0; valores redondeados a 3 decimales):

| # | partida | turno | criatura | puesto motor | puesto suma | término R | pos R | ten R | suma R | filas |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | abundancia 30161 | 67 | B1 | 0,45 | 0,12 | 1,976 | 1,599 | 2,430 | 1,599 | V-RECURSOS 1,451; V-RADAR-VINCULO 0,800; V-CUERPO 0,776; V-RADAR-RECURSOS 0,549; R-CARENCIA 0,340; F-CANSANCIO 0,161; G-F-HAMBRE 0,149; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,064; S-SOLEDAD 0,017 |
| 2 | abundancia 30161 | 78 | D1 | 0,45 | 0,12 | 1,968 | 1,596 | 2,424 | 1,596 | V-RECURSOS 1,444; V-CUERPO 0,773; V-RADAR-RECURSOS 0,556; V-VINCULO 0,552; R-CARENCIA 0,351; V-RADAR-VINCULO 0,247; F-CANSANCIO 0,173; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,103; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,052 |
| 3 | abundancia 30161 | 108 | A2 | 0,63 | 0,24 | 2,446 | 1,419 | 2,596 | 1,419 | V-RECURSOS 1,429; V-RADAR-VINCULO 0,800; V-CUERPO 0,785; V-RADAR-RECURSOS 0,571; R-CARENCIA 0,374; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; F-CANSANCIO 0,129; G-F-HAMBRE 0,075; R-CURIOSIDAD-FRONTERA 0,069; S-SOLEDAD 0,026; S-COMPANIA 0,023 |
| 4 | abundancia 30161 | 526 | A2 | 0,56 | 0,22 | 2,215 | 1,446 | 2,484 | 1,446 | V-RECURSOS 1,463; V-CUERPO 0,790; V-VINCULO 0,576; V-RADAR-RECURSOS 0,457; R-CARENCIA 0,318; R-ACOPIO 0,270; V-RADAR-VINCULO 0,224; S-DANO-PAREJA 0,148; F-CANSANCIO 0,111; G-R-CARENCIA 0,055; G-F-HAMBRE 0,050; R-CURIOSIDAD-FRONTERA 0,041; S-DAR 0,007 |
| 5 | abundancia 30161 | 957 | C2 | 0,60 | 0,00 | 2,336 | 2,000 | 2,717 | 2,173 | V-RECURSOS 1,557; V-CUERPO 0,762; G-R-CARENCIA 0,744; V-VINCULO 0,622; V-RADAR-RECURSOS 0,443; R-ACOPIO 0,270; F-CANSANCIO 0,211; V-RADAR-VINCULO 0,178; S-DANO-PAREJA 0,148; R-CARENCIA 0,120; G-F-HAMBRE 0,102 |
| 6 | abundancia 30161 | 1637 | C2 | 0,54 | 0,17 | 2,189 | 1,522 | 2,514 | 1,522 | V-RECURSOS 1,446; V-CUERPO 0,820; V-VINCULO 0,622; V-RADAR-RECURSOS 0,554; R-CARENCIA 0,347; R-ACOPIO 0,270; V-RADAR-VINCULO 0,170; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,139; S-DAR 0,033; F-CANSANCIO 0,002; G-R-CARENCIA 0,001 |
| 7 | abundancia 30161 | 6487 | D2 | 0,58 | 0,19 | 2,265 | 1,480 | 2,533 | 1,480 | V-RECURSOS 1,132; V-RADAR-RECURSOS 0,868; V-CUERPO 0,791; R-CARENCIA 0,674; V-VINCULO 0,652; V-RADAR-VINCULO 0,148; S-DANO-PAREJA 0,148; F-HAMBRE 0,078; G-F-HAMBRE 0,052; F-CANSANCIO 0,027; R-CURIOSIDAD-FRONTERA 0,009; G-R-CARENCIA 0,002; V-RADAR-CUERPO 0,002 |
| 8 | abundancia 30161 | 7013 | D1 | 0,44 | 0,10 | 1,947 | 1,632 | 2,428 | 1,632 | V-RECURSOS 1,443; V-CUERPO 0,757; V-VINCULO 0,654; V-RADAR-RECURSOS 0,557; R-CARENCIA 0,352; F-CANSANCIO 0,232; G-F-HAMBRE 0,191; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,146; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,024; G-R-CARENCIA 0,015 |
| 9 | abundancia 30161 | 7249 | D1 | 0,42 | 0,10 | 1,900 | 1,626 | 2,397 | 1,626 | V-RECURSOS 1,433; V-CUERPO 0,815; V-VINCULO 0,655; V-RADAR-RECURSOS 0,567; R-CARENCIA 0,368; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,145; G-F-HAMBRE 0,115; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,021; F-HAMBRE 0,018; F-CANSANCIO 0,002; G-R-CARENCIA 0,000 |
| 10 | abundancia 30161 | 7284 | D1 | 0,45 | 0,12 | 1,962 | 1,594 | 2,420 | 1,594 | V-RECURSOS 1,416; V-CUERPO 0,791; V-VINCULO 0,655; V-RADAR-RECURSOS 0,584; R-CARENCIA 0,394; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,145; F-HAMBRE 0,105; R-ACOPIO 0,090; G-F-HAMBRE 0,066; R-CURIOSIDAD-FRONTERA 0,021; F-CANSANCIO 0,002; G-R-CARENCIA 0,000 |
| 11 | abundancia 30161 | 7839 | D1 | 0,52 | 0,16 | 2,136 | 1,535 | 2,491 | 1,535 | V-RECURSOS 1,341; V-CUERPO 0,808; V-RADAR-RECURSOS 0,659; V-VINCULO 0,654; R-CARENCIA 0,491; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,084; V-RADAR-VINCULO 0,068; F-CANSANCIO 0,045; R-CURIOSIDAD-FRONTERA 0,025; G-R-CARENCIA 0,007 |
| 12 | abundancia 30161 | 10223 | C1 | 0,38 | 0,09 | 1,826 | 1,645 | 2,361 | 1,645 | V-RECURSOS 1,494; V-VINCULO 0,661; V-CUERPO 0,641; F-CANSANCIO 0,507; V-RADAR-RECURSOS 0,484; R-CARENCIA 0,262; F-HAMBRE 0,149; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,139; R-ACOPIO 0,090; G-F-HAMBRE 0,052; G-R-CARENCIA 0,028 |
| 13 | abundancia 30161 | 11031 | C1 | 0,41 | 0,08 | 1,882 | 1,661 | 2,402 | 1,661 | V-RECURSOS 1,473; V-CUERPO 0,683; V-VINCULO 0,661; V-RADAR-RECURSOS 0,527; F-CANSANCIO 0,501; R-CARENCIA 0,302; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,135; R-ACOPIO 0,090; G-R-CARENCIA 0,026 |
| 14 | abundancia 30162 | 95 | C1 | 0,49 | 0,14 | 2,051 | 1,561 | 2,455 | 1,561 | V-RECURSOS 1,425; V-CUERPO 0,777; V-RADAR-RECURSOS 0,575; V-RADAR-VINCULO 0,438; R-CARENCIA 0,381; V-VINCULO 0,362; F-CANSANCIO 0,157; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,079; S-SOLEDAD 0,070; R-CURIOSIDAD-FRONTERA 0,058; S-COMPANIA 0,023 |
| 15 | abundancia 30162 | 103 | D1 | 0,41 | 0,07 | 1,889 | 1,687 | 2,416 | 1,687 | V-RECURSOS 1,499; V-CUERPO 0,742; V-VINCULO 0,520; V-RADAR-RECURSOS 0,501; F-CANSANCIO 0,284; V-RADAR-VINCULO 0,280; R-CARENCIA 0,251; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,072; R-CURIOSIDAD-FRONTERA 0,064; G-R-CARENCIA 0,063 |
| 16 | abundancia 30162 | 114 | B1 | 0,36 | 0,09 | 1,801 | 1,659 | 2,353 | 1,659 | V-RECURSOS 1,488; V-CUERPO 0,784; V-RADAR-RECURSOS 0,512; V-VINCULO 0,455; V-RADAR-VINCULO 0,338; R-CARENCIA 0,274; S-DANO-PAREJA 0,148; F-CANSANCIO 0,134; R-ACOPIO 0,090; G-F-HAMBRE 0,058; R-CURIOSIDAD-FRONTERA 0,041 |
| 17 | abundancia 30162 | 528 | C1 | 0,44 | 0,06 | 1,938 | 1,729 | 2,459 | 1,729 | V-RECURSOS 1,460; V-CUERPO 0,767; V-RADAR-RECURSOS 0,540; V-VINCULO 0,512; R-CARENCIA 0,325; V-RADAR-VINCULO 0,288; F-CANSANCIO 0,185; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,126; R-ACOPIO 0,090; G-F-HAMBRE 0,060; R-CURIOSIDAD-FRONTERA 0,012; F-HAMBRE 0,009 |
| 18 | abundancia 30162 | 2956 | B1 | 0,42 | 0,06 | 1,905 | 1,714 | 2,435 | 1,714 | V-RECURSOS 1,500; F-CANSANCIO 0,696; V-CUERPO 0,613; V-VINCULO 0,607; V-RADAR-RECURSOS 0,341; G-R-CARENCIA 0,324; R-CARENCIA 0,251; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; V-RADAR-VINCULO 0,086; G-F-HAMBRE 0,077; F-HAMBRE 0,061 |
| 19 | bestias que crían 30161 | 189 | C2 | 0,60 | 0,16 | 2,349 | 1,527 | 2,605 | 1,527 | V-RECURSOS 1,440; V-CUERPO 0,721; V-RADAR-RECURSOS 0,560; V-VINCULO 0,541; F-CANSANCIO 0,360; R-CARENCIA 0,357; R-ACOPIO 0,270; V-RADAR-VINCULO 0,259; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,106; G-R-CARENCIA 0,079 |
| 20 | bestias que crían 30161 | 579 | B1 | 0,54 | 0,14 | 2,173 | 1,568 | 2,529 | 1,568 | V-RECURSOS 1,332; V-CUERPO 0,779; V-RADAR-RECURSOS 0,668; R-CARENCIA 0,501; V-VINCULO 0,418; V-RADAR-VINCULO 0,382; F-CANSANCIO 0,151; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,142; R-ACOPIO 0,090; G-R-CARENCIA 0,049; R-CURIOSIDAD-FRONTERA 0,007 |
| 21 | bestias que crían 30161 | 594 | D2 | 0,64 | 0,28 | 2,505 | 1,356 | 2,585 | 1,356 | V-RECURSOS 1,400; V-CUERPO 0,805; V-RADAR-RECURSOS 0,555; V-VINCULO 0,525; R-CARENCIA 0,417; V-RADAR-VINCULO 0,275; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; R-CURIOSIDAD-FRONTERA 0,081; G-F-HAMBRE 0,064; F-CANSANCIO 0,055; G-R-CARENCIA 0,012 |
| 22 | bestias que crían 30161 | 838 | C1 | 0,44 | 0,09 | 1,955 | 1,646 | 2,439 | 1,646 | V-RECURSOS 1,443; V-CUERPO 0,785; V-VINCULO 0,645; V-RADAR-RECURSOS 0,557; R-CARENCIA 0,352; G-F-HAMBRE 0,194; V-RADAR-VINCULO 0,155; S-DANO-PAREJA 0,148; F-HAMBRE 0,127; R-ACOPIO 0,090; R-CURIOSIDAD-FRONTERA 0,035; G-R-CARENCIA 0,033; F-CANSANCIO 0,002; S-DAR 0,000 |
| 23 | bestias que crían 30161 | 840 | C2 | 0,38 | 0,08 | 1,822 | 1,671 | 2,370 | 1,671 | V-RECURSOS 1,556; V-CUERPO 0,792; V-VINCULO 0,641; V-RADAR-RECURSOS 0,444; R-ACOPIO 0,270; G-F-HAMBRE 0,188; V-RADAR-VINCULO 0,159; S-DANO-PAREJA 0,148; R-CARENCIA 0,123; F-HAMBRE 0,099; G-R-CARENCIA 0,003; F-CANSANCIO 0,002; S-DAR 0,000 |
| 24 | bestias que crían 30161 | 5717 | A2 | 0,56 | 0,15 | 2,219 | 1,552 | 2,547 | 1,552 | V-RECURSOS 1,183; V-RADAR-RECURSOS 0,817; V-CUERPO 0,783; R-CARENCIA 0,638; V-VINCULO 0,608; S-DANO-PAREJA 0,148; F-CANSANCIO 0,136; G-F-HAMBRE 0,103; S-DUELO-CUERPO 0,085; V-RADAR-VINCULO 0,083; G-R-CARENCIA 0,056; S-DUELO-VINCULO 0,030; V-RADAR-CUERPO 0,027 |
| 25 | bestias que crían 30161 | 5824 | C1 | 0,32 | 0,00 | 1,733 | 2,000 | 2,382 | 2,012 | V-RECURSOS 1,552; V-CUERPO 0,768; V-VINCULO 0,591; V-RADAR-RECURSOS 0,448; G-R-CARENCIA 0,283; V-RADAR-VINCULO 0,209; F-CANSANCIO 0,154; S-DANO-PAREJA 0,148; R-CARENCIA 0,134; G-F-HAMBRE 0,052; R-ACOPIO 0,052; F-HAMBRE 0,035 |
| 26 | bestias que crían 30161 | 6132 | C2 | 0,42 | 0,09 | 1,897 | 1,642 | 2,403 | 1,642 | V-RECURSOS 1,374; V-CUERPO 0,744; V-VINCULO 0,598; V-RADAR-RECURSOS 0,547; R-CARENCIA 0,451; F-CANSANCIO 0,279; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,128; G-F-HAMBRE 0,112; S-DUELO-CUERPO 0,086; S-DUELO-VINCULO 0,044 |
| 27 | bestias que crían 30161 | 6489 | B1 | 0,57 | 0,26 | 2,255 | 1,391 | 2,471 | 1,391 | V-RECURSOS 1,171; V-CUERPO 0,820; V-RADAR-RECURSOS 0,752; R-CARENCIA 0,647; V-VINCULO 0,579; V-RADAR-VINCULO 0,180; S-DANO-PAREJA 0,148; S-DUELO-CUERPO 0,089; G-F-HAMBRE 0,073; R-ACOPIO 0,063; S-DUELO-VINCULO 0,047; F-CANSANCIO 0,002; G-R-CARENCIA 0,000; S-DAR 0,000 |
| 28 | bestias que crían 30161 | 6545 | C1 | 0,64 | 0,36 | 2,512 | 1,247 | 2,505 | 1,247 | V-RECURSOS 0,979; V-RADAR-RECURSOS 0,893; V-CUERPO 0,773; R-CARENCIA 0,760; V-VINCULO 0,605; V-RADAR-VINCULO 0,195; S-DANO-PAREJA 0,148; F-CANSANCIO 0,092; F-HAMBRE 0,078; R-ACOPIO 0,054; G-F-HAMBRE 0,036; G-R-CARENCIA 0,000 |
| 29 | bestias que crían 30161 | 6629 | B1 | 0,43 | 0,07 | 1,932 | 1,690 | 2,442 | 1,690 | V-RECURSOS 1,352; V-CUERPO 0,807; V-RADAR-RECURSOS 0,648; V-VINCULO 0,583; R-CARENCIA 0,478; V-RADAR-VINCULO 0,217; S-DANO-PAREJA 0,148; S-DUELO-CUERPO 0,088; G-R-CARENCIA 0,086; G-F-HAMBRE 0,059; S-DUELO-VINCULO 0,047; F-CANSANCIO 0,045; F-HAMBRE 0,000 |
| 30 | bestias que crían 30161 | 7211 | C1 | 0,61 | 0,22 | 2,375 | 1,447 | 2,575 | 1,447 | V-RECURSOS 1,114; V-RADAR-RECURSOS 0,868; V-CUERPO 0,814; R-CARENCIA 0,685; V-VINCULO 0,615; G-F-HAMBRE 0,288; V-RADAR-VINCULO 0,185; S-DANO-PAREJA 0,148; R-ACOPIO 0,056; F-HAMBRE 0,015; F-CANSANCIO 0,005; G-R-CARENCIA 0,001 |
| 31 | bestias que crían 30161 | 7721 | C2 | 0,34 | 0,03 | 1,761 | 1,854 | 2,385 | 1,854 | V-RECURSOS 1,472; V-CUERPO 0,776; V-VINCULO 0,623; V-RADAR-RECURSOS 0,528; R-CARENCIA 0,304; F-CANSANCIO 0,163; G-R-CARENCIA 0,153; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,120; S-DUELO-CUERPO 0,084; S-DUELO-VINCULO 0,043 |
| 32 | bestias que crían 30161 | 7775 | C1 | 0,35 | 0,06 | 1,778 | 1,710 | 2,358 | 1,710 | V-RECURSOS 1,476; V-CUERPO 0,726; V-VINCULO 0,622; V-RADAR-RECURSOS 0,524; R-CARENCIA 0,295; F-CANSANCIO 0,224; S-DANO-PAREJA 0,148; F-HAMBRE 0,120; R-ACOPIO 0,057; G-R-CARENCIA 0,043; G-F-HAMBRE 0,039 |
| 33 | bestias que crían 30161 | 7781 | C1 | 0,35 | 0,07 | 1,786 | 1,702 | 2,360 | 1,702 | V-RECURSOS 1,474; V-CUERPO 0,721; V-VINCULO 0,622; V-RADAR-RECURSOS 0,526; R-CARENCIA 0,300; F-CANSANCIO 0,221; S-DANO-PAREJA 0,148; F-HAMBRE 0,139; R-ACOPIO 0,057; G-R-CARENCIA 0,039; G-F-HAMBRE 0,036 |
| 34 | bestias que crían 30161 | 10412 | C2 | 0,47 | 0,15 | 2,011 | 1,540 | 2,421 | 1,540 | V-RECURSOS 1,434; V-CUERPO 0,772; V-VINCULO 0,645; V-RADAR-RECURSOS 0,408; R-CARENCIA 0,367; G-F-HAMBRE 0,293; R-ACOPIO 0,162; G-R-CARENCIA 0,156; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,124; F-HAMBRE 0,114; S-DUELO-CUERPO 0,081; F-CANSANCIO 0,061; S-DUELO-VINCULO 0,041 |
| 35 | bestias que crían 30161 | 12131 | C1 | 0,58 | 0,02 | 2,283 | 1,911 | 2,685 | 1,911 | V-RECURSOS 1,367; V-CUERPO 0,759; V-VINCULO 0,650; V-RADAR-RECURSOS 0,633; R-CARENCIA 0,460; G-R-CARENCIA 0,408; F-CANSANCIO 0,222; V-RADAR-VINCULO 0,150; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,123; F-4-ALCANCE 0,058 |
| 36 | bestias que crían 30161 | 12132 | A2 | 0,59 | 0,24 | 2,302 | 1,418 | 2,515 | 1,418 | V-RECURSOS 1,038; V-RADAR-RECURSOS 0,917; V-CUERPO 0,818; R-CARENCIA 0,730; V-VINCULO 0,622; V-RADAR-VINCULO 0,178; S-DUELO-CUERPO 0,169; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,108; S-DUELO-VINCULO 0,056; V-RADAR-CUERPO 0,045; F-CANSANCIO 0,007; G-R-CARENCIA 0,000 |
| 37 | bestias que crían 30162 | 101 | A2 | 0,55 | 0,25 | 2,200 | 1,404 | 2,448 | 1,404 | V-RECURSOS 1,494; V-CUERPO 0,700; V-VINCULO 0,508; F-CANSANCIO 0,437; V-RADAR-RECURSOS 0,371; R-ACOPIO 0,270; R-CARENCIA 0,262; V-RADAR-VINCULO 0,187; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,077; G-F-HAMBRE 0,075; R-CURIOSIDAD-FRONTERA 0,046; S-COMPANIA 0,046 |
| 38 | bestias que crían 30162 | 525 | D2 | 0,44 | 0,16 | 1,946 | 1,533 | 2,379 | 1,533 | V-RECURSOS 1,522; V-CUERPO 0,793; V-VINCULO 0,634; V-RADAR-RECURSOS 0,390; R-ACOPIO 0,270; R-CARENCIA 0,204; V-RADAR-VINCULO 0,166; S-DANO-PAREJA 0,148; F-CANSANCIO 0,099; G-R-CARENCIA 0,056; G-F-HAMBRE 0,051; R-CURIOSIDAD-FRONTERA 0,021 |
| 39 | bestias que crían 30162 | 813 | B2 | 0,50 | 0,13 | 2,070 | 1,583 | 2,477 | 1,583 | V-RECURSOS 1,493; V-CUERPO 0,796; V-VINCULO 0,605; V-RADAR-RECURSOS 0,507; G-F-HAMBRE 0,288; R-ACOPIO 0,270; R-CARENCIA 0,265; V-RADAR-VINCULO 0,195; S-DANO-PAREJA 0,148; F-HAMBRE 0,085; G-R-CARENCIA 0,002; F-CANSANCIO 0,002 |
| 40 | bestias que crían 30162 | 1394 | C1 | 0,50 | 0,16 | 2,086 | 1,525 | 2,457 | 1,525 | V-RECURSOS 1,386; V-CUERPO 0,682; V-VINCULO 0,607; V-RADAR-RECURSOS 0,579; F-CANSANCIO 0,505; R-CARENCIA 0,436; V-RADAR-VINCULO 0,181; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,094; R-ACOPIO 0,090; G-R-CARENCIA 0,023; S-COMPANIA 0,015 |
| 41 | bestias que crían 30162 | 1413 | C1 | 0,51 | 0,18 | 2,095 | 1,500 | 2,447 | 1,500 | V-RECURSOS 1,375; V-CUERPO 0,683; V-VINCULO 0,609; V-RADAR-RECURSOS 0,579; F-CANSANCIO 0,502; R-CARENCIA 0,449; V-RADAR-VINCULO 0,191; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,069; G-R-CARENCIA 0,017 |
| 42 | bestias que crían 30162 | 4827 | B2 | 0,41 | 0,10 | 1,890 | 1,630 | 2,393 | 1,630 | V-RECURSOS 1,539; V-CUERPO 0,797; V-VINCULO 0,621; G-R-CARENCIA 0,466; R-ACOPIO 0,270; V-RADAR-VINCULO 0,179; R-CARENCIA 0,166; G-F-HAMBRE 0,158; S-DANO-PAREJA 0,148; V-RADAR-RECURSOS 0,131; F-CANSANCIO 0,084; F-4-ALCANCE 0,041 |
| 43 | bestias que crían 30162 | 9267 | B2 | 0,64 | 0,26 | 2,513 | 1,383 | 2,609 | 1,383 | V-RECURSOS 1,352; V-CUERPO 0,752; V-VINCULO 0,643; V-RADAR-RECURSOS 0,556; R-CARENCIA 0,478; R-ACOPIO 0,270; F-CANSANCIO 0,251; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,112; G-F-HAMBRE 0,096; V-RADAR-VINCULO 0,088 |
| 44 | bestias que crían 30162 | 12624 | A1 | 0,47 | 0,12 | 2,007 | 1,595 | 2,447 | 1,595 | V-RECURSOS 1,418; V-CUERPO 0,703; V-VINCULO 0,625; V-RADAR-RECURSOS 0,582; R-CARENCIA 0,391; F-CANSANCIO 0,293; S-DANO-PAREJA 0,148; F-HAMBRE 0,136; V-RADAR-VINCULO 0,119; R-ACOPIO 0,090; S-DUELO-CUERPO 0,084; G-F-HAMBRE 0,031; G-R-CARENCIA 0,025; S-DUELO-VINCULO 0,020; V-RADAR-CUERPO 0,017 |
| 45 | normal 30161 | 74 | D2 | 0,60 | 0,21 | 2,356 | 1,454 | 2,568 | 1,454 | V-RECURSOS 1,445; V-CUERPO 0,769; V-RADAR-RECURSOS 0,555; V-VINCULO 0,552; R-CARENCIA 0,348; R-ACOPIO 0,270; V-RADAR-VINCULO 0,247; F-CANSANCIO 0,186; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,110; R-CURIOSIDAD-FRONTERA 0,052 |
| 46 | normal 30161 | 106 | D1 | 0,47 | 0,13 | 2,003 | 1,578 | 2,436 | 1,578 | V-RECURSOS 1,429; V-CUERPO 0,776; V-VINCULO 0,602; V-RADAR-RECURSOS 0,571; R-CARENCIA 0,375; V-RADAR-VINCULO 0,198; F-CANSANCIO 0,160; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,066; R-CURIOSIDAD-FRONTERA 0,052 |
| 47 | normal 30161 | 211 | A1 | 0,50 | 0,09 | 2,082 | 1,651 | 2,514 | 1,651 | V-RECURSOS 1,432; V-CUERPO 0,769; V-RADAR-RECURSOS 0,568; V-VINCULO 0,385; R-CARENCIA 0,370; F-CANSANCIO 0,187; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,105; G-F-HAMBRE 0,091; R-ACOPIO 0,090; F-DANO 0,050; R-CURIOSIDAD-FRONTERA 0,049; V-RADAR-CUERPO 0,001 |
| 48 | normal 30161 | 590 | D2 | 0,42 | 0,08 | 1,916 | 1,676 | 2,428 | 1,676 | V-RECURSOS 1,417; V-CUERPO 0,756; V-VINCULO 0,664; V-RADAR-RECURSOS 0,558; R-CARENCIA 0,392; F-CANSANCIO 0,233; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,136; G-F-HAMBRE 0,106; G-R-CARENCIA 0,094; R-CURIOSIDAD-FRONTERA 0,052 |
| 49 | normal 30161 | 814 | B1 | 0,58 | 0,17 | 2,267 | 1,509 | 2,551 | 1,509 | V-RECURSOS 1,191; V-RADAR-RECURSOS 0,809; V-CUERPO 0,809; R-CARENCIA 0,632; V-VINCULO 0,446; V-RADAR-VINCULO 0,354; G-F-HAMBRE 0,283; S-DANO-PAREJA 0,148; R-ACOPIO 0,045; F-HAMBRE 0,039; S-COMPANIA 0,015; G-R-CARENCIA 0,003; F-CANSANCIO 0,002 |
| 50 | normal 30161 | 2482 | C2 | 0,52 | 0,01 | 2,133 | 1,940 | 2,608 | 1,940 | V-RECURSOS 1,578; V-CUERPO 0,724; V-VINCULO 0,635; V-RADAR-RECURSOS 0,422; G-R-CARENCIA 0,385; F-CANSANCIO 0,306; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,104; R-CARENCIA 0,065; G-F-HAMBRE 0,045; F-HAMBRE 0,043 |
| 51 | normal 30161 | 2485 | C2 | 0,52 | 0,01 | 2,118 | 1,925 | 2,598 | 1,925 | V-RECURSOS 1,577; V-CUERPO 0,723; V-VINCULO 0,635; V-RADAR-RECURSOS 0,423; G-R-CARENCIA 0,367; F-CANSANCIO 0,305; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,104; R-CARENCIA 0,068; F-HAMBRE 0,051; G-F-HAMBRE 0,043 |
| 52 | normal 30161 | 4008 | C2 | 0,43 | 0,10 | 1,922 | 1,621 | 2,409 | 1,621 | V-RECURSOS 1,325; V-CUERPO 0,819; V-RADAR-RECURSOS 0,675; V-VINCULO 0,653; R-CARENCIA 0,509; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,147; G-F-HAMBRE 0,141; F-CANSANCIO 0,005; G-R-CARENCIA 0,001 |
| 53 | normal 30161 | 4977 | A1 | 0,55 | 0,12 | 2,192 | 1,593 | 2,551 | 1,593 | V-RECURSOS 1,337; V-CUERPO 0,758; V-RADAR-RECURSOS 0,616; V-VINCULO 0,610; R-CARENCIA 0,496; F-CANSANCIO 0,200; G-R-CARENCIA 0,162; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; V-RADAR-VINCULO 0,057; G-F-HAMBRE 0,055; F-HAMBRE 0,028; V-RADAR-CUERPO 0,001 |
| 54 | normal 30162 | 87 | A2 | 0,59 | 0,14 | 2,312 | 1,554 | 2,599 | 1,554 | V-RECURSOS 1,507; V-CUERPO 0,689; V-VINCULO 0,552; V-RADAR-RECURSOS 0,493; F-CANSANCIO 0,480; R-ACOPIO 0,270; R-CARENCIA 0,237; V-RADAR-VINCULO 0,184; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,096; G-F-HAMBRE 0,089; R-CURIOSIDAD-FRONTERA 0,069 |
| 55 | normal 30162 | 191 | D2 | 0,61 | 0,17 | 2,384 | 1,520 | 2,620 | 1,520 | V-RECURSOS 1,449; V-CUERPO 0,726; V-VINCULO 0,575; V-RADAR-RECURSOS 0,551; F-CANSANCIO 0,344; R-CARENCIA 0,342; R-ACOPIO 0,270; V-RADAR-VINCULO 0,225; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,110; G-R-CARENCIA 0,084; R-CURIOSIDAD-FRONTERA 0,029; S-SOLEDAD 0,002 |
| 56 | normal 30162 | 217 | A2 | 0,41 | 0,08 | 1,881 | 1,677 | 2,407 | 1,677 | V-RECURSOS 2,000; F-CANSANCIO 0,783; V-VINCULO 0,632; V-CUERPO 0,606; R-ACOPIO 0,270; V-RADAR-VINCULO 0,168; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,066; G-R-CARENCIA 0,051; R-CURIOSIDAD-FRONTERA 0,042 |
| 57 | normal 30162 | 950 | C1 | 0,52 | 0,06 | 2,117 | 1,713 | 2,555 | 1,713 | V-RECURSOS 1,400; V-CUERPO 0,764; V-VINCULO 0,601; V-RADAR-RECURSOS 0,600; R-CARENCIA 0,417; G-R-CARENCIA 0,187; V-RADAR-VINCULO 0,150; S-DANO-PAREJA 0,148; F-CANSANCIO 0,136; R-ACOPIO 0,090; F-HAMBRE 0,068; G-F-HAMBRE 0,036 |
| 58 | normal 30162 | 3306 | B2 | 0,44 | 0,11 | 1,944 | 1,614 | 2,418 | 1,614 | V-RECURSOS 1,525; V-CUERPO 0,791; V-VINCULO 0,620; V-RADAR-RECURSOS 0,363; R-ACOPIO 0,270; R-CARENCIA 0,198; V-RADAR-VINCULO 0,180; G-R-CARENCIA 0,173; S-DANO-PAREJA 0,148; F-CANSANCIO 0,106; G-F-HAMBRE 0,066 |
| 59 | normal 30162 | 3399 | C1 | 0,59 | 0,02 | 2,317 | 1,907 | 2,702 | 1,907 | V-RECURSOS 1,329; V-CUERPO 0,800; V-RADAR-RECURSOS 0,671; V-VINCULO 0,614; R-CARENCIA 0,505; G-R-CARENCIA 0,417; V-RADAR-VINCULO 0,186; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,123; F-CANSANCIO 0,072 |
| 60 | normal 30162 | 6622 | D1 | 0,41 | 0,06 | 1,883 | 1,721 | 2,424 | 1,721 | V-RECURSOS 1,420; V-CUERPO 0,703; V-VINCULO 0,644; V-RADAR-RECURSOS 0,580; R-CARENCIA 0,388; F-CANSANCIO 0,299; V-RADAR-VINCULO 0,156; S-DANO-PAREJA 0,148; F-HAMBRE 0,130; G-R-CARENCIA 0,099; G-F-HAMBRE 0,035 |
| 61 | normal 30162 | 12138 | A2 | 0,44 | 0,03 | 1,938 | 1,852 | 2,489 | 1,852 | V-RECURSOS 1,428; V-CUERPO 0,770; V-VINCULO 0,666; V-RADAR-RECURSOS 0,572; R-CARENCIA 0,376; G-R-CARENCIA 0,238; F-CANSANCIO 0,154; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,134; G-F-HAMBRE 0,042; F-HAMBRE 0,028 |
| 62 | normal 30162 | 12185 | A2 | 0,40 | 0,10 | 1,862 | 1,629 | 2,376 | 1,629 | V-RECURSOS 1,367; V-CUERPO 0,780; V-VINCULO 0,666; V-RADAR-RECURSOS 0,542; R-CARENCIA 0,460; S-DANO-PAREJA 0,148; F-CANSANCIO 0,146; V-RADAR-VINCULO 0,134; G-F-HAMBRE 0,134; G-R-CARENCIA 0,113 |
| 63 | sequía 30161 | 149 | D2 | 0,48 | 0,14 | 2,044 | 1,557 | 2,449 | 1,557 | V-RECURSOS 1,289; V-CUERPO 0,749; V-RADAR-RECURSOS 0,711; V-VINCULO 0,623; R-CARENCIA 0,547; F-CANSANCIO 0,189; V-RADAR-VINCULO 0,177; S-DANO-PAREJA 0,148; F-HAMBRE 0,072; G-F-HAMBRE 0,034 |
| 64 | sequía 30161 | 2440 | A1 | 0,34 | 0,05 | 1,764 | 1,764 | 2,367 | 1,764 | V-RECURSOS 1,499; V-CUERPO 0,775; V-VINCULO 0,605; G-R-CARENCIA 0,362; V-RADAR-RECURSOS 0,294; R-CARENCIA 0,251; V-RADAR-VINCULO 0,195; G-F-HAMBRE 0,188; S-DANO-PAREJA 0,148; F-HAMBRE 0,115; R-ACOPIO 0,090; F-CANSANCIO 0,049; V-RADAR-CUERPO 0,004; S-DAR 0,000 |
| 65 | sequía 30161 | 2451 | C2 | 0,54 | 0,17 | 2,165 | 1,521 | 2,500 | 1,521 | V-RECURSOS 1,452; V-CUERPO 0,820; V-VINCULO 0,637; V-RADAR-RECURSOS 0,548; R-CARENCIA 0,337; R-ACOPIO 0,270; V-RADAR-VINCULO 0,163; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,098; S-DAR 0,002; F-CANSANCIO 0,002; G-R-CARENCIA 0,001 |
| 66 | sequía 30161 | 2488 | A2 | 0,57 | 0,18 | 2,254 | 1,502 | 2,539 | 1,502 | V-RECURSOS 1,110; V-RADAR-RECURSOS 0,890; V-CUERPO 0,820; R-CARENCIA 0,688; V-VINCULO 0,607; V-RADAR-VINCULO 0,193; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,093; G-R-CARENCIA 0,014; S-DAR 0,011; F-CANSANCIO 0,002 |
| 67 | sequía 30161 | 2623 | C2 | 0,56 | 0,14 | 2,223 | 1,562 | 2,554 | 1,562 | V-RECURSOS 1,464; V-CUERPO 0,765; V-VINCULO 0,637; V-RADAR-RECURSOS 0,536; R-CARENCIA 0,318; R-ACOPIO 0,270; F-CANSANCIO 0,202; V-RADAR-VINCULO 0,163; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,130; G-R-CARENCIA 0,064; S-DAR 0,000 |
| 68 | sequía 30161 | 5334 | C1 | 0,54 | 0,13 | 2,185 | 1,574 | 2,538 | 1,574 | V-RECURSOS 1,357; V-CUERPO 0,704; V-VINCULO 0,638; V-RADAR-RECURSOS 0,510; R-CARENCIA 0,472; F-CANSANCIO 0,425; G-R-CARENCIA 0,253; V-RADAR-VINCULO 0,162; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,117; R-ACOPIO 0,090 |
| 69 | sequía 30161 | 7033 | C1 | 0,35 | 0,07 | 1,771 | 1,698 | 2,349 | 1,698 | V-RECURSOS 1,510; V-CUERPO 0,669; V-VINCULO 0,616; F-CANSANCIO 0,537; V-RADAR-RECURSOS 0,490; R-CARENCIA 0,230; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,115; R-ACOPIO 0,090; G-F-HAMBRE 0,057; G-R-CARENCIA 0,026; F-HAMBRE 0,016 |
| 70 | sequía 30161 | 8639 | C1 | 0,47 | 0,19 | 2,022 | 1,491 | 2,399 | 1,491 | V-RECURSOS 1,362; V-CUERPO 0,770; V-VINCULO 0,628; V-RADAR-RECURSOS 0,569; R-CARENCIA 0,467; F-CANSANCIO 0,184; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,101; R-ACOPIO 0,090; G-F-HAMBRE 0,089; G-R-CARENCIA 0,008 |
| 71 | sequía 30161 | 9619 | A1 | 0,42 | 0,05 | 1,907 | 1,753 | 2,448 | 1,753 | V-RECURSOS 1,418; V-CUERPO 0,783; V-VINCULO 0,643; V-RADAR-RECURSOS 0,550; R-CARENCIA 0,391; G-F-HAMBRE 0,262; V-RADAR-VINCULO 0,157; G-R-CARENCIA 0,152; S-DANO-PAREJA 0,148; F-HAMBRE 0,083; F-CANSANCIO 0,052; R-ACOPIO 0,029; V-RADAR-CUERPO 0,001 |
| 72 | sequía 30161 | 10578 | C1 | 0,48 | 0,15 | 2,035 | 1,545 | 2,438 | 1,545 | V-RECURSOS 1,353; V-CUERPO 0,810; V-VINCULO 0,643; V-RADAR-RECURSOS 0,632; R-CARENCIA 0,477; V-RADAR-VINCULO 0,157; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,063; F-CANSANCIO 0,037; G-R-CARENCIA 0,000; S-DAR 0,000 |
| 73 | sequía 30161 | 11210 | A2 | 0,36 | 0,05 | 1,800 | 1,755 | 2,385 | 1,755 | V-RECURSOS 1,421; V-CUERPO 0,799; V-VINCULO 0,651; V-RADAR-RECURSOS 0,579; R-CARENCIA 0,387; G-F-HAMBRE 0,302; V-RADAR-VINCULO 0,149; S-DANO-PAREJA 0,148; F-HAMBRE 0,076; G-R-CARENCIA 0,057; F-CANSANCIO 0,002; S-DAR 0,000 |
| 74 | sequía 30161 | 11237 | C1 | 0,60 | 0,30 | 2,350 | 1,327 | 2,478 | 1,327 | V-RECURSOS 1,163; V-CUERPO 0,794; R-CARENCIA 0,653; V-VINCULO 0,647; V-RADAR-RECURSOS 0,635; V-RADAR-VINCULO 0,153; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,136; G-F-HAMBRE 0,095; F-CANSANCIO 0,094; R-ACOPIO 0,090 |
| 75 | sequía 30161 | 11242 | C1 | 0,60 | 0,31 | 2,350 | 1,315 | 2,468 | 1,315 | V-RECURSOS 1,160; V-CUERPO 0,795; R-CARENCIA 0,655; V-VINCULO 0,647; V-RADAR-RECURSOS 0,635; V-RADAR-VINCULO 0,153; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,126; F-CANSANCIO 0,091; R-ACOPIO 0,090; G-F-HAMBRE 0,088 |
| 76 | sequía 30162 | 108 | D1 | 0,41 | 0,08 | 1,892 | 1,680 | 2,415 | 1,680 | V-RECURSOS 1,497; V-CUERPO 0,743; V-VINCULO 0,520; V-RADAR-RECURSOS 0,503; F-CANSANCIO 0,282; V-RADAR-VINCULO 0,280; R-CARENCIA 0,256; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; G-F-HAMBRE 0,066; R-CURIOSIDAD-FRONTERA 0,064; G-R-CARENCIA 0,059 |
| 77 | sequía 30162 | 113 | B1 | 0,36 | 0,09 | 1,800 | 1,660 | 2,352 | 1,660 | V-RECURSOS 1,488; V-CUERPO 0,783; V-RADAR-RECURSOS 0,512; V-VINCULO 0,455; V-RADAR-VINCULO 0,338; R-CARENCIA 0,273; S-DANO-PAREJA 0,148; F-CANSANCIO 0,134; R-ACOPIO 0,090; G-F-HAMBRE 0,059; R-CURIOSIDAD-FRONTERA 0,041 |
| 78 | sequía 30162 | 127 | C2 | 0,33 | 0,05 | 1,754 | 1,735 | 2,352 | 1,735 | V-RECURSOS 1,999; V-CUERPO 0,756; V-RADAR-VINCULO 0,438; V-VINCULO 0,362; R-ACOPIO 0,270; F-CANSANCIO 0,233; S-DANO-PAREJA 0,148; S-SOLEDAD 0,082; G-F-HAMBRE 0,070; G-R-CARENCIA 0,052; R-CURIOSIDAD-FRONTERA 0,029; F-HAMBRE 0,003; V-RADAR-RECURSOS 0,001 |
| 79 | sequía 30162 | 427 | D2 | 0,44 | 0,13 | 1,946 | 1,583 | 2,405 | 1,583 | V-RECURSOS 1,527; V-CUERPO 0,771; V-VINCULO 0,553; V-RADAR-RECURSOS 0,364; R-ACOPIO 0,270; V-RADAR-VINCULO 0,247; G-F-HAMBRE 0,231; R-CARENCIA 0,193; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,114; F-HAMBRE 0,102; F-CANSANCIO 0,079; R-CURIOSIDAD-FRONTERA 0,006 |
| 80 | sequía 30162 | 434 | D2 | 0,45 | 0,14 | 1,962 | 1,557 | 2,401 | 1,557 | V-RECURSOS 1,523; V-CUERPO 0,757; V-VINCULO 0,553; V-RADAR-RECURSOS 0,364; R-ACOPIO 0,270; V-RADAR-VINCULO 0,247; G-F-HAMBRE 0,207; R-CARENCIA 0,202; S-DANO-PAREJA 0,148; F-HAMBRE 0,125; F-CANSANCIO 0,106; G-R-CARENCIA 0,102; R-CURIOSIDAD-FRONTERA 0,006 |
| 81 | sequía 30162 | 484 | A2 | 0,43 | 0,06 | 1,923 | 1,720 | 2,448 | 1,720 | V-RECURSOS 1,561; V-CUERPO 0,769; V-VINCULO 0,619; V-RADAR-RECURSOS 0,439; R-ACOPIO 0,270; F-CANSANCIO 0,187; V-RADAR-VINCULO 0,181; S-DANO-PAREJA 0,148; R-CARENCIA 0,111; G-F-HAMBRE 0,105; G-R-CARENCIA 0,105; R-CURIOSIDAD-FRONTERA 0,017 |
| 82 | sequía 30162 | 490 | A2 | 0,43 | 0,06 | 1,924 | 1,709 | 2,444 | 1,709 | V-RECURSOS 1,558; V-CUERPO 0,770; V-VINCULO 0,595; V-RADAR-RECURSOS 0,442; R-ACOPIO 0,270; V-RADAR-VINCULO 0,205; F-CANSANCIO 0,184; S-DANO-PAREJA 0,148; R-CARENCIA 0,118; G-F-HAMBRE 0,096; G-R-CARENCIA 0,096; R-CURIOSIDAD-FRONTERA 0,017 |
| 83 | sequía 30162 | 1376 | B1 | 0,36 | 0,07 | 1,799 | 1,704 | 2,368 | 1,704 | V-RECURSOS 1,482; V-CUERPO 0,756; V-VINCULO 0,638; V-RADAR-RECURSOS 0,502; R-CARENCIA 0,285; F-CANSANCIO 0,151; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; F-HAMBRE 0,084; G-R-CARENCIA 0,070; G-F-HAMBRE 0,039 |
| 84 | sequía 30162 | 3244 | A2 | 0,63 | 0,28 | 2,440 | 1,364 | 2,556 | 1,364 | V-RECURSOS 1,349; V-CUERPO 0,804; V-VINCULO 0,665; V-RADAR-RECURSOS 0,602; R-CARENCIA 0,482; R-ACOPIO 0,270; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,135; G-F-HAMBRE 0,080; F-CANSANCIO 0,059; G-R-CARENCIA 0,000 |
| 85 | sequía 30162 | 4219 | A2 | 0,40 | 0,07 | 1,858 | 1,702 | 2,403 | 1,702 | V-RECURSOS 1,419; V-CUERPO 0,708; V-VINCULO 0,659; V-RADAR-RECURSOS 0,581; R-CARENCIA 0,389; F-CANSANCIO 0,263; S-DANO-PAREJA 0,148; F-HAMBRE 0,148; V-RADAR-VINCULO 0,141; G-R-CARENCIA 0,070; G-F-HAMBRE 0,035 |
| 86 | sequía 30162 | 4235 | A2 | 0,43 | 0,08 | 1,920 | 1,671 | 2,429 | 1,671 | V-RECURSOS 1,374; V-CUERPO 0,750; V-VINCULO 0,659; V-RADAR-RECURSOS 0,626; R-CARENCIA 0,451; F-CANSANCIO 0,257; S-DANO-PAREJA 0,148; V-RADAR-VINCULO 0,141; G-F-HAMBRE 0,121; G-R-CARENCIA 0,054 |
| 87 | sequía 30162 | 15415 | B1 | 0,46 | 0,08 | 1,985 | 1,666 | 2,464 | 1,666 | V-RECURSOS 1,438; F-CANSANCIO 0,735; V-CUERPO 0,619; V-VINCULO 0,582; V-RADAR-RECURSOS 0,485; R-CARENCIA 0,360; V-RADAR-VINCULO 0,218; G-R-CARENCIA 0,190; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,086; R-ACOPIO 0,046; V-RADAR-CUERPO 0,000 |
| 88 | sequía dura 30161 | 143 | A1 | 0,56 | 0,18 | 2,214 | 1,496 | 2,513 | 1,496 | V-RECURSOS 1,295; V-CUERPO 0,778; V-RADAR-RECURSOS 0,705; R-CARENCIA 0,541; V-RADAR-VINCULO 0,446; V-VINCULO 0,346; S-DANO-PAREJA 0,148; F-CANSANCIO 0,111; R-ACOPIO 0,090; F-DANO 0,050; G-F-HAMBRE 0,046; F-HAMBRE 0,042; S-COMPANIA 0,008 |
| 89 | sequía dura 30161 | 936 | C2 | 0,44 | 0,06 | 1,941 | 1,718 | 2,457 | 1,718 | V-RECURSOS 1,561; V-CUERPO 0,713; V-VINCULO 0,588; V-RADAR-RECURSOS 0,433; F-CANSANCIO 0,392; R-ACOPIO 0,270; V-RADAR-VINCULO 0,212; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,117; G-F-HAMBRE 0,116; R-CARENCIA 0,111 |
| 90 | sequía dura 30161 | 941 | A1 | 0,48 | 0,08 | 2,044 | 1,674 | 2,501 | 1,674 | V-RECURSOS 1,415; V-CUERPO 0,809; V-VINCULO 0,627; V-RADAR-RECURSOS 0,585; R-CARENCIA 0,396; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,116; R-ACOPIO 0,090; G-F-HAMBRE 0,059; F-CANSANCIO 0,041; R-CURIOSIDAD-FRONTERA 0,029; S-DAR 0,006; V-RADAR-CUERPO 0,004 |
| 91 | sequía dura 30161 | 970 | C2 | 0,52 | 0,01 | 2,119 | 2,000 | 2,602 | 2,008 | V-RECURSOS 1,627; V-CUERPO 0,689; V-VINCULO 0,591; F-CANSANCIO 0,479; G-R-CARENCIA 0,432; V-RADAR-RECURSOS 0,373; R-ACOPIO 0,270; V-RADAR-VINCULO 0,209; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,068 |
| 92 | sequía dura 30162 | 69 | A2 | 0,58 | 0,12 | 2,293 | 1,596 | 2,607 | 1,596 | V-RECURSOS 1,516; V-CUERPO 0,695; V-VINCULO 0,552; V-RADAR-RECURSOS 0,484; F-CANSANCIO 0,456; R-ACOPIO 0,270; V-RADAR-VINCULO 0,247; R-CARENCIA 0,217; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,128; G-F-HAMBRE 0,119; R-CURIOSIDAD-FRONTERA 0,069 |
| 93 | sequía dura 30162 | 87 | A2 | 0,59 | 0,14 | 2,312 | 1,554 | 2,599 | 1,554 | V-RECURSOS 1,507; V-CUERPO 0,689; V-VINCULO 0,552; V-RADAR-RECURSOS 0,493; F-CANSANCIO 0,480; R-ACOPIO 0,270; R-CARENCIA 0,237; V-RADAR-VINCULO 0,184; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,096; G-F-HAMBRE 0,089; R-CURIOSIDAD-FRONTERA 0,069 |
| 94 | sequía dura 30162 | 88 | A2 | 0,59 | 0,15 | 2,313 | 1,552 | 2,598 | 1,552 | V-RECURSOS 1,506; V-CUERPO 0,689; V-VINCULO 0,552; V-RADAR-RECURSOS 0,494; F-CANSANCIO 0,480; R-ACOPIO 0,270; V-RADAR-VINCULO 0,247; R-CARENCIA 0,238; S-DANO-PAREJA 0,148; G-R-CARENCIA 0,095; G-F-HAMBRE 0,088; R-CURIOSIDAD-FRONTERA 0,069 |
| 95 | sequía dura 30162 | 190 | C1 | 0,49 | 0,10 | 2,064 | 1,637 | 2,498 | 1,637 | V-RECURSOS 1,440; V-CUERPO 0,740; V-RADAR-RECURSOS 0,560; V-VINCULO 0,444; R-CARENCIA 0,357; V-RADAR-VINCULO 0,356; F-CANSANCIO 0,294; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,110; R-ACOPIO 0,090; G-R-CARENCIA 0,080; R-CURIOSIDAD-FRONTERA 0,053 |
| 96 | sequía dura 30162 | 220 | A2 | 0,40 | 0,08 | 1,873 | 1,678 | 2,403 | 1,678 | V-RECURSOS 2,000; F-CANSANCIO 0,758; V-VINCULO 0,632; V-CUERPO 0,613; R-ACOPIO 0,270; V-RADAR-VINCULO 0,168; S-DANO-PAREJA 0,148; G-F-HAMBRE 0,063; G-R-CARENCIA 0,048; R-CURIOSIDAD-FRONTERA 0,042 |
| 97 | sequía dura 30162 | 1220 | C1 | 0,42 | 0,09 | 1,912 | 1,642 | 2,412 | 1,642 | V-RECURSOS 1,424; V-CUERPO 0,802; V-VINCULO 0,639; V-RADAR-RECURSOS 0,576; R-CARENCIA 0,383; G-F-HAMBRE 0,258; V-RADAR-VINCULO 0,161; S-DANO-PAREJA 0,148; R-ACOPIO 0,090; F-HAMBRE 0,055; S-SOLEDAD 0,015; F-CANSANCIO 0,012; G-R-CARENCIA 0,002 |
| 98 | sequía dura 30162 | 1754 | B1 | 0,64 | 0,18 | 2,489 | 1,504 | 2,668 | 1,504 | V-RECURSOS 1,166; V-RADAR-RECURSOS 0,834; V-CUERPO 0,772; V-VINCULO 0,664; R-CARENCIA 0,650; S-DANO-PAREJA 0,148; F-CANSANCIO 0,146; V-RADAR-VINCULO 0,136; G-R-CARENCIA 0,117; R-ACOPIO 0,090; G-F-HAMBRE 0,047; F-HAMBRE 0,031 |
| 99 | sequía dura 30162 | 1822 | A2 | 0,48 | 0,11 | 2,026 | 1,605 | 2,462 | 1,605 | V-RECURSOS 1,343; V-CUERPO 0,782; V-VINCULO 0,673; V-RADAR-RECURSOS 0,657; R-CARENCIA 0,489; S-DANO-PAREJA 0,148; F-CANSANCIO 0,139; V-RADAR-VINCULO 0,127; G-F-HAMBRE 0,076; R-CURIOSIDAD-FRONTERA 0,044; G-R-CARENCIA 0,037 |
| 100 | sequía dura 30162 | 2467 | C1 | 0,44 | 0,03 | 1,958 | 1,839 | 2,498 | 1,839 | V-RECURSOS 1,434; G-F-HAMBRE 0,969; V-CUERPO 0,733; V-VINCULO 0,490; G-R-CARENCIA 0,442; R-CARENCIA 0,367; V-RADAR-RECURSOS 0,329; F-CANSANCIO 0,225; V-RADAR-VINCULO 0,197; S-DANO-PAREJA 0,148; F-HAMBRE 0,093; F-DANO 0,035; V-RADAR-CUERPO 0,000 |

### 3.5. Decisiones con una fila de pérdida y una de ganancia por encima de 0,2 en el mismo dominio

| grupo | decisiones | en cuerpo | en recursos | en vínculo | en alguno |
|---|---|---|---|---|---|
| abundancia | 122732 | 24,3 % | 74,4 % | 0,1 % | 79,3 % |
| normal | 108301 | 34,8 % | 86,4 % | 0,7 % | 90,7 % |
| sequía | 101671 | 42,8 % | 78,4 % | 2,4 % | 87,5 % |
| sequía dura | 72092 | 60,6 % | 77,3 % | 22,6 % | 93,9 % |
| bestias que crían | 94542 | 50,0 % | 83,0 % | 9,7 % | 91,5 % |
| **las diez** | 499338 | 40,4 % | 79,9 % | 5,8 % | 87,9 % |

### 4. La holgura relativa: decisiones de día en el 25 % más bajo de pérdida total de esa criatura

Pérdida total = la suma de las filas de pérdida de la foto de ahora. El umbral de cada criatura es el percentil 25 de su pérdida total en todas sus decisiones de día de la partida; «en holgura» = pérdida total ≤ ese umbral.

#### Qué hace en ellas, por mundo

| mundo | criatura-días | decisiones de día | en holgura | quedarse | andar | trabajar | lo demás |
|---|---|---|---|---|---|---|---|
| abundancia | 640 | 122732 | 25,0 % | 91,0 % | 3,8 % | 2,3 % | 3,0 % |
| normal | 640 | 108301 | 25,0 % | 88,7 % | 4,7 % | 4,3 % | 2,4 % |
| sequía | 640 | 101671 | 25,0 % | 83,2 % | 5,8 % | 4,9 % | 6,1 % |
| sequía dura | 434 | 72092 | 25,0 % | 78,9 % | 7,8 % | 9,3 % | 4,1 % |
| bestias que crían | 574 | 94542 | 25,0 % | 85,7 % | 5,2 % | 3,9 % | 5,1 % |
| **las diez** | 2928 | 499338 | 25,0 % | 86,1 % | 5,2 % | 4,6 % | 4,1 % |

#### Por día: decisiones en holgura por criatura viva (media) y su parte de las de día, por mundo

| día | abundancia | normal | sequía | sequía dura | bestias que crían |
|---|---|---|---|---|---|
| 1 | 10,2 (6,2 %) | 19,1 (11,8 %) | 29,4 (17,7 %) | 76,1 (46,8 %) | 37,3 (24,1 %) |
| 2 | 50,1 (28,7 %) | 95,8 (52,8 %) | 91,6 (52,5 %) | 160,9 (83,3 %) | 112,1 (62,2 %) |
| 3 | 52,7 (28,2 %) | 104,8 (54,1 %) | 102,9 (55,0 %) | 135,0 (74,5 %) | 78,9 (44,4 %) |
| 4 | 29,1 (15,5 %) | 63,1 (32,4 %) | 61,6 (32,7 %) | 77,9 (44,9 %) | 20,4 (15,8 %) |
| 5 | 39,4 (21,5 %) | 17,1 (9,7 %) | 75,1 (40,9 %) | 101,9 (57,3 %) | 25,7 (14,7 %) |
| 6 | 27,9 (15,3 %) | 28,6 (16,3 %) | 64,8 (35,4 %) | 67,9 (42,6 %) | 42,0 (24,5 %) |
| 7 | 42,6 (23,1 %) | 12,6 (7,9 %) | 55,1 (30,6 %) | 81,6 (47,3 %) | 49,7 (31,5 %) |
| 8 | 36,0 (19,9 %) | 53,1 (27,0 %) | 55,2 (30,2 %) | 51,6 (35,5 %) | 18,5 (12,4 %) |
| 9 | 52,8 (28,9 %) | 40,6 (19,6 %) | 50,6 (28,2 %) | 44,1 (30,4 %) | 28,5 (18,1 %) |
| 10 | 37,6 (21,4 %) | 34,2 (20,8 %) | 51,8 (27,0 %) | 53,8 (31,8 %) | 31,7 (17,7 %) |
| 11 | 47,9 (25,1 %) | 47,6 (29,6 %) | 34,1 (18,2 %) | 20,4 (15,1 %) | 34,5 (18,9 %) |
| 12 | 19,8 (11,1 %) | 26,9 (16,3 %) | 8,9 (6,7 %) | 9,8 (6,4 %) | 71,7 (37,7 %) |
| 13 | 44,4 (23,9 %) | 55,6 (30,8 %) | 4,4 (3,3 %) | 0,0 (0,0 %) | 78,4 (41,0 %) |
| 14 | 24,2 (13,9 %) | 41,9 (23,3 %) | 0,0 (0,0 %) | 3,7 (2,9 %) | 52,5 (27,3 %) |
| 15 | 36,9 (20,1 %) | 45,1 (24,7 %) | 2,9 (2,8 %) | 0,0 (0,0 %) | 47,1 (25,8 %) |
| 16 | 39,9 (20,7 %) | 29,2 (17,6 %) | 2,0 (1,4 %) | 0,0 (0,0 %) | 41,4 (23,0 %) |
| 17 | 51,4 (26,4 %) | 37,9 (25,7 %) | 0,0 (0,0 %) | 0,0 (0,0 %) | 87,0 (43,9 %) |
| 18 | 43,6 (21,7 %) | 54,4 (30,8 %) | 11,1 (7,1 %) | 7,8 (4,7 %) | 56,4 (32,4 %) |
| 19 | 57,9 (29,3 %) | 43,9 (27,4 %) | 17,1 (13,0 %) | 17,4 (11,5 %) | 60,5 (31,6 %) |
| 20 | 36,4 (18,4 %) | 42,7 (23,9 %) | 33,9 (21,9 %) | 22,1 (12,7 %) | 40,0 (23,6 %) |
| 21 | 62,3 (30,9 %) | 45,4 (26,6 %) | 51,9 (34,2 %) | 12,2 (7,0 %) | 47,1 (29,7 %) |
| 22 | 31,1 (16,2 %) | 24,1 (14,2 %) | 43,2 (23,9 %) | 46,6 (26,2 %) | 51,9 (28,1 %) |
| 23 | 48,3 (26,3 %) | 31,0 (18,3 %) | 87,6 (53,1 %) | 42,6 (23,3 %) | 21,7 (14,5 %) |
| 24 | 43,2 (22,2 %) | 51,6 (29,4 %) | 58,6 (34,8 %) | 73,0 (39,2 %) | 4,1 (2,9 %) |
| 25 | 64,8 (31,1 %) | 47,0 (27,7 %) | 91,4 (52,9 %) | 48,8 (24,7 %) | 22,7 (21,9 %) |
| 26 | 40,1 (20,2 %) | 51,1 (29,0 %) | 81,1 (49,3 %) | 39,4 (20,2 %) | 14,8 (10,7 %) |
| 27 | 60,9 (28,3 %) | 37,1 (25,2 %) | 76,4 (44,2 %) | 51,9 (26,1 %) | 7,2 (5,9 %) |
| 28 | 29,8 (15,9 %) | 44,6 (25,5 %) | 72,4 (40,2 %) | 30,0 (17,8 %) | 20,7 (13,5 %) |
| 29 | 49,9 (26,9 %) | 27,2 (16,3 %) | 82,8 (45,7 %) | 6,5 (3,4 %) | 23,1 (15,8 %) |
| 30 | 54,8 (26,5 %) | 68,0 (39,0 %) | 41,8 (26,4 %) | 6,5 (3,5 %) | 25,3 (15,4 %) |
| 31 | 73,2 (34,8 %) | 55,1 (31,5 %) | 31,8 (19,0 %) | 36,8 (17,6 %) | 15,0 (11,5 %) |
| 32 | 38,9 (20,3 %) | 38,4 (27,7 %) | 8,3 (5,6 %) | 10,5 (5,7 %) | 34,8 (19,2 %) |
| 33 | 90,2 (45,1 %) | 34,4 (22,9 %) | 11,7 (8,4 %) | 1,0 (0,5 %) | 34,4 (22,2 %) |
| 34 | 35,9 (18,1 %) | 38,4 (22,3 %) | 6,9 (5,0 %) | 0,5 (0,3 %) | 77,8 (41,9 %) |
| 35 | 92,1 (44,7 %) | 23,0 (15,6 %) | 2,5 (2,3 %) | 2,4 (1,3 %) | 72,4 (43,3 %) |
| 36 | 75,2 (39,1 %) | 21,2 (13,2 %) | 0,6 (0,4 %) | 0,0 (0,0 %) | 39,5 (21,8 %) |
| 37 | 43,6 (23,2 %) | 39,8 (29,0 %) | 2,5 (2,1 %) | 0,0 (0,0 %) | 28,2 (18,6 %) |
| 38 | 72,1 (36,4 %) | 15,4 (10,3 %) | 28,5 (17,6 %) | 6,9 (3,4 %) | 30,8 (18,3 %) |
| 39 | 79,3 (37,4 %) | 55,2 (33,3 %) | 32,8 (18,8 %) | 4,8 (2,5 %) | 2,1 (1,5 %) |
| 40 | 51,1 (25,8 %) | 50,4 (30,1 %) | 23,5 (13,9 %) | 18,6 (8,8 %) | 32,9 (19,1 %) |

#### Por día: qué hace en las de holgura (las diez partidas)

| día | en holgura | quedarse | andar | trabajar | lo demás |
|---|---|---|---|---|---|
| 1 | 2755 | 80,5 % | 12,5 % | 2,6 % | 4,4 % |
| 2 | 8168 | 77,8 % | 4,5 % | 14,5 % | 3,1 % |
| 3 | 7588 | 82,3 % | 6,3 % | 7,3 % | 4,1 % |
| 4 | 4033 | 81,1 % | 4,8 % | 11,9 % | 2,3 % |
| 5 | 4122 | 80,3 % | 10,3 % | 5,0 % | 4,4 % |
| 6 | 3656 | 83,6 % | 4,4 % | 6,5 % | 5,4 % |
| 7 | 3815 | 84,4 % | 6,8 % | 3,0 % | 5,9 % |
| 8 | 3413 | 79,8 % | 7,1 % | 8,6 % | 4,5 % |
| 9 | 3435 | 86,7 % | 6,6 % | 1,3 % | 5,4 % |
| 10 | 3315 | 82,5 % | 5,3 % | 7,3 % | 4,9 % |
| 11 | 2917 | 88,0 % | 4,5 % | 1,0 % | 6,6 % |
| 12 | 2112 | 85,2 % | 5,6 % | 4,6 % | 4,5 % |
| 13 | 2848 | 86,3 % | 3,9 % | 2,2 % | 7,5 % |
| 14 | 1898 | 92,2 % | 3,6 % | 2,3 % | 1,8 % |
| 15 | 2066 | 85,8 % | 4,9 % | 2,0 % | 7,3 % |
| 16 | 1760 | 90,3 % | 5,3 % | 1,6 % | 2,8 % |
| 17 | 2734 | 90,1 % | 3,9 % | 4,1 % | 1,9 % |
| 18 | 2654 | 88,1 % | 4,6 % | 4,7 % | 2,6 % |
| 19 | 2950 | 90,4 % | 3,8 % | 1,8 % | 4,0 % |
| 20 | 2586 | 91,0 % | 2,9 % | 2,2 % | 4,0 % |
| 21 | 3359 | 89,6 % | 4,0 % | 1,8 % | 4,6 % |
| 22 | 2726 | 90,4 % | 3,7 % | 2,1 % | 3,8 % |
| 23 | 3336 | 86,8 % | 5,0 % | 4,3 % | 3,8 % |
| 24 | 3099 | 90,0 % | 4,2 % | 1,8 % | 4,0 % |
| 25 | 3982 | 88,2 % | 4,6 % | 1,7 % | 5,5 % |
| 26 | 3264 | 87,8 % | 4,4 % | 3,1 % | 4,7 % |
| 27 | 3299 | 82,9 % | 6,6 % | 4,9 % | 5,5 % |
| 28 | 2858 | 88,9 % | 3,8 % | 4,4 % | 2,8 % |
| 29 | 2911 | 90,2 % | 5,4 % | 1,6 % | 2,8 % |
| 30 | 3015 | 93,1 % | 2,9 % | 1,6 % | 2,4 % |
| 31 | 3050 | 87,9 % | 5,8 % | 2,0 % | 4,3 % |
| 32 | 1908 | 88,1 % | 5,9 % | 1,4 % | 4,6 % |
| 33 | 2636 | 90,0 % | 4,2 % | 2,8 % | 3,0 % |
| 34 | 2315 | 91,4 % | 3,4 % | 2,1 % | 3,1 % |
| 35 | 2842 | 84,8 % | 5,6 % | 6,5 % | 3,0 % |
| 36 | 2066 | 91,6 % | 3,5 % | 1,7 % | 3,1 % |
| 37 | 1740 | 85,5 % | 7,2 % | 3,7 % | 3,7 % |
| 38 | 2313 | 90,4 % | 3,5 % | 3,7 % | 2,5 % |
| 39 | 2742 | 91,9 % | 5,0 % | 1,5 % | 1,7 % |
| 40 | 2578 | 84,9 % | 4,7 % | 5,7 % | 4,7 % |


## Lo que se ve en las tablas (sin causas)

- **En recursos, la posición del motor es la suma.** La posición de recursos del motor (ganancia − pérdida después de saturar) y la de `compone_sumas` son el mismo número en el 99,4 % de las decisiones. Solo difieren cuando la saturación corta: 0,6 % en recursos, 0,2 % en cuerpo, 0,5 % en vínculo. Por eso su correlación de rangos es 1,000 y sus percentiles son iguales.
- **Lo que separa al motor de la suma** en un dominio es el término de tensión y el acoplamiento.
  - El término de recursos en d² se ordena casi igual que la pérdida neta de la suma (correlación −0,907 con la posición).
  - Del 20 % de decisiones en que más pesa recursos según el motor, el 95,6 % está también en el 20 % más alto de la suma y el 89,0 % en el de R-CARENCIA sola.
- **R-CARENCIA sola ya ordena recursos casi como todo junto:** 0,93 con la pérdida neta sin repartir, 0,94 con el término del motor y −0,91 con la suma.
- **En vínculo** la pérdida neta sin repartir se ordena mucho peor con el término del motor (0,34) que con la posición (−0,89). En cuerpo, 0,90 y −0,97. F-HAMBRE sola ordena poco el cuerpo: 0,39 con la pérdida neta del cuerpo.
- **Las cien decisiones más separadas** son todas del mismo lado: el motor le da más peso a recursos que la suma. En ellas la tensión de recursos es alta (de 2,4 a 2,7 en las primeras), con ganancias grandes (V-RECURSOS 1,4-1,6) y pérdidas a la vez (R-CARENCIA, R-ACOPIO).
  - Las filas que están encendidas en ellas mucho más que en el resto son V-RADAR-RECURSOS (98 % frente a 63 %), V-RADAR-VINCULO (92 % frente a 51 %) y R-CURIOSIDAD-FRONTERA (39 % frente a 13 %).
- **Pérdida y ganancia por encima de 0,2 a la vez en el mismo dominio:** en el 87,9 % de las decisiones de día. En recursos, el 79,9 %; en cuerpo, el 40,4 %; en vínculo, el 5,8 %.
- **La holgura relativa (parte 4).** Por construcción, el 25 % de las decisiones de día de cada criatura cae en su holgura. En ellas se **queda** el 86 % de las veces: del 79 % en la sequía dura al 91 % en la abundancia. Anda el 5 %, trabaja el 5 % y hace lo demás el 4 %.

## Lo que no he podido contar, o he contado a mi manera

1. **«Lo que da el motor por dominio»:** el motor da un solo número, d. Por dominio doy la posición, la tensión y el término propio de cada dominio en d². El acoplamiento cruza los dominios y va aparte, sin repartir.
2. **«Donde más pesa recursos» según el motor:** el término de recursos en d² más alto. Según la suma: la pérdida neta repartida en recursos más alta. Es la lectura más simple de «pesar más», con el signo con que gana cada valorador.
3. **El dominio de una fila en (b), en la parte 3.5 y en la lista de las cien:** el mayor de su reparto. Por ejemplo, S-DANO-PAREJA (0,15 · 0,25 · 0,6) es de vínculo.
4. **La separación de la 3.4:** la diferencia de puestos (de 0 a 1) entre los dos órdenes. Del 5 % más separado se sacan 100 al azar, con la semilla 20261121.
5. **Los empates en el 20 % de R-CARENCIA:** se cortan por el orden de las decisiones. En el borde de las diez juntas solo había 2 decisiones empatadas.
6. **Lo que vale n en cada decisión**, el denominador de R-CARENCIA, no está guardado. Para explicar la fila uso la comida de la bolsa del registro del mundo. Lo que vio de la despensa tampoco está guardado.
7. **La parte 4 por criatura y día** está entera en `salida/cuentas_C3_criatura_dia.json` (fuera del commit). En el informe va por mundo y por día.

## Cierre

- **Partidas:** ninguna jugada.
- **Ficheros:** no se ha editado ningún fichero existente salvo una línea de `STATUS.md`. `motor/model.py` sin cambios: solo se ha leído.
- **Gasto:**
  - créditos de la plataforma: 0;
  - dólares de la consola de Anthropic: 0.
  - No he leído los saldos.
- **Commit local sin push.**
