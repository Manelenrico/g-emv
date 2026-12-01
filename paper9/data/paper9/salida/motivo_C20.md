# C20, parte dos: el motivo en B y en D

De las 800 partidas selladas del C16, sin rejugar: el motivo y N de `dec_C7`, la amenaza de `dec_C16`, en cada decisión de día de cada criatura viva. Las dos mitades del motivo no están guardadas: no se puede decir cuál manda.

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

## B − D del motivo medio, emparejada por partida (misma semilla y mundo)

| decisiones | B − D [95 %] (parejas) |
|---|---|
| todas las de día | -0,048 [-0,053, -0,042] (200) |
| las que eligen ir a mirar | -0,055 [-0,060, -0,050] (200) |
