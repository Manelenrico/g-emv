"""[P9] Prompt C16, las cuentas del experimento sellado (partidas_C16/: A, B, C y D, cinco mundos, semillas 30211 a 30250, 800 partidas). Solo lee.
Las medidas son las de las cuentas que ya había, importadas sin tocar y sin cambiar ninguna definición, con la carpeta cambiada:
  cuentas_C7.una (vivas, matorrales y mapa los días 10 y 40, árbol, comida, daño, felicidad de la aldea sin las filas de la pieza, llamadas, ir a mirar por
  tramos y en la escasez, viajes con la bestia a la vista), cuentas_C8.una (las llamadas por clase, la felicidad con la pieza por días, los tres balances con
  la pieza, la muerte por la bestia en línea recta), cuentas_C9.una (los viajes y lo que encuentran), cuentas_C12.una (los viajes de mirar por criatura; en A
  y C, su ir_frontera), cuentas_C13.una (que deja la caché que lee cuentas_C14) y cuentas_C14.una (las casillas nuevas por viaje, las primeras vistas de fruta).
Lo que sale de los registros nuevos de lanza_C16 (registro_C16.json.gz, dec_C16.jsonl.gz):
  - la felicidad sin las filas de la pieza por días (apuesta 11): por criatura, la parte de sus turnos despierta con «1» en los días 1-10 y 11-40; la aldea,
    la media de sus criaturas (como cuentas_C7 la de toda la partida, con pieza_C7.json). En A y C no hay filas de pieza: la cadena es la de siempre;
  - la apuesta 18: medida_18_C16.una;
  - los tres balances sin las filas de la pieza (e): media por criatura de sus turnos despierta, de las sumas por día;
  - los empates (g): de dec_C16, en las decisiones de día, la parte con más de una opción empatada exactamente con la de select_tiebreak, y la parte sorteada;
  - las muertes por la bestia (c), con la distancia a casa en línea recta (cuentas_C8.d_casa) y en pasos (jugadores.Mapa, como cuentas_C13).
Las diferencias, emparejadas por partida (misma semilla y mismo mundo), con el intervalo del ocho (evalua_experimento_v5.boot: 10.000 remuestreos, 95 %).
   python3 cuentas_C16.py -> salida/cuentas_C16.md y salida/cuentas_C16.json (las cachés por partida, fuera del commit)"""
import gzip, json, os, statistics as st, sys
from collections import Counter
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import cuentas_C14 as K14
import medida_18_C16 as M18
K13 = K14.K13; K7, K8, K9, K12, EV = K13.K7, K13.K8, K13.K9, K13.K12, K13.EV
from jugadores import Mapa
A_, B_, C_, D_ = K7.A_, K7.B_, K7.C_, K7.D_; JUG = (A_, B_, C_, D_); NJ = {A_: "A", B_: "B", C_: "C", D_: "D"}
MUNDOS, NOM, DIA, SEQ = K7.MUNDOS, K7.NOM, K7.DIA, K7.SEQ; SEM = range(30211, 30251); DIA_F = K7.DIA_F
def ruta(v, mu, s): return os.path.join(AQUI, "partidas_C16", f"{v}_{mu}+sabores_s{s}_d40")
def mira(v, q): return q in K7.MIRA if v in (B_, D_) else q == "ir_frontera"
for M_ in (K7, K8, K9, K13, K14): M_.ruta = ruta
for M_ in (K7, K8, K9, K13): M_.mira = mira
EV.ruta = ruta; K13.C46.ruta = ruta; K7.C46.ruta = ruta


def una(x):
    v, mu, s = x; d = ruta(v, mu, s); cache = os.path.join(d, "cuentas_C16.json")
    if os.path.exists(cache): return json.load(open(cache))
    c7 = K7.una(x); c8 = K8.una(x); c9 = K9.una(x); c12 = K12.una(x); K13.una(x); c14 = K14.una(x)
    R = json.load(gzip.open(os.path.join(d, "registro_C16.json.gz"), "rt", encoding="utf-8")); n0 = len(R["feliz"])
    out = {"v": v, "mu": mu, "s": s, "c7": c7, "n0": n0}
    # ── de cuentas_C8: las llamadas «aquí estoy» (por partida), la felicidad con la pieza por días y los tres balances con la pieza (media de la aldea) ──
    CR = c8["R"]
    out["aqui_estoy"] = sum((r["llamadas"] or {}).get("aqui_estoy", 0) for r in CR.values())
    for k in ("1-10", "11-40"): out["feliz_con_" + k] = K8.aldea(c8, lambda r, k=k: r["desp_p"][k][1] / r["desp_p"][k][0] if r["desp_p"][k][0] else None)
    for k in ("cuerpo", "recursos", "vinculo"): out["bal_con_" + k] = K8.aldea(c8, lambda r, k=k: r["bal"][k][2] / r["bal"][k][0] if r["bal"][k][0] else None)
    # ── los viajes (cuentas_C12, parte C: los de cuentas_C9; en A y C, ir_frontera) y lo que ven (cuentas_C14) ──
    out["viajes"] = len(c12["viajes"]) / n0
    V9 = c9["viajes"]; out["sin_nada"] = sum(1 for y in V9 if not y["matorral"] and not y["arbol"]) / len(V9) if V9 else None
    if v in (B_, D_):
        V = c14["viajes"]; out["sin_nueva"] = sum(e["nuevas"] == 0 for e in V) / n0; out["nuevas_viaje"] = st.mean(e["nuevas"] for e in V) if V else None
        out["fruta_en_viaje"], out["fruta_fuera"] = c14["fruta_en_viaje"], c14["fruta_fuera"]
    dias = {o["dia"]: o["c"] for o in K7.gz(os.path.join(d, "dia_C7.jsonl.gz"))}; c20 = dias.get(19) or {}     # (el día 20, como cuentas_C7 el 10 y el 40)
    out["mat_salvaje_20"] = st.mean(y["mat"]["salvaje"] for y in c20.values()) if c20 else None; out["vista_20"] = st.mean(y["vistas"] / y["n_arena"] for y in c20.values()) if c20 else None
    # ── la felicidad sin las filas de la pieza, por días (apuesta 11), del registro ──
    for k, (lo, hi) in (("1-10", (0, 10 * DIA)), ("11-40", (10 * DIA, 40 * DIA))):
        L_ = []
        for a, z in R["feliz"].items():
            seg = z[lo:hi]; n = seg.count("1") + seg.count("0")
            if n: L_.append(seg.count("1") / n)
        out["feliz_sin_" + k] = st.mean(L_) if L_ else None
    # ── los tres balances sin las filas de la pieza (e) ──
    for i, k in enumerate(("cuerpo", "recursos", "vinculo")):
        L_ = []
        for a, D in R["bal"].items():
            n = sum(x[0] for x in D.values())
            if n: L_.append(sum(x[4 + i] for x in D.values()) / n)
        out["bal_sin_" + k] = st.mean(L_) if L_ else None
    # ── los empates (g), en las decisiones de día ──
    nd = ne = ns = 0
    for l in gzip.open(os.path.join(d, "dec_C16.jsonl.gz"), "rt", encoding="utf-8"):
        o = json.loads(l)
        if o[2] in DIA_F: nd += 1; ne += o[4] > 1; ns += o[5] > 0
    out["empate"] = ne / nd if nd else None; out["sorteo"] = ns / nd if nd else None
    # ── la apuesta 18 ──
    if v == B_: out["a18"] = M18.una(d)["media"]
    # ── las muertes por la bestia (c): a casa en línea recta y en pasos ──
    mp = json.load(open(os.path.join(d, "mapa_C7.json"))); M = Mapa(mp); last = {}
    for L in K7.gz(os.path.join(d, "mundo.jsonl.gz")):
        for a, g in L["agentes"].items():
            if not g["cuerpo"]["muerta"]: last[a] = tuple(g["pos"])
    mb = []
    for m in json.load(open(os.path.join(d, "fin.json")))["muertes"]:
        if m["causa"] == "bestia" and m["criatura"] in last:
            p = last[m["criatura"]]; Dc = M.distancias([tuple(q) for q in mp["casas"][m["criatura"][0]]["celdas"]]); mb.append([K8.d_casa(m["criatura"], p), Dc.get(p)])
    out["muertes_bestia"] = mb
    json.dump(out, open(cache, "w"), ensure_ascii=False)
    return out


def f(x, n=3): return "—" if x is None else f"{x:+.{n}f}".replace(".", ",")
def g(x, n=3): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def fb(b, n=3): return "—" if not b["n"] else f"{f(b['media'], n)} [{f(b['lo'], n)}, {f(b['hi'], n)}] ({b['n']})"


if __name__ == "__main__":
    T = [(v, mu, s) for v in JUG for mu in MUNDOS for s in SEM]
    with Pool(8) as p: Rs = p.map(una, T)
    G = {(r["v"], r["mu"], r["s"]): r for r in Rs}; out = []; w = out.append; J = {}
    def val(v, mu, s, k):
        r = G.get((v, mu, s))
        if r is None: return None
        if callable(k): return k(r)
        return r[k] if k in r else r["c7"].get(k)
    def dif(a, b, k, mus=MUNDOS): return [val(a, mu, s, k) - val(b, mu, s, k) for mu in mus for s in SEM if val(a, mu, s, k) is not None and val(b, mu, s, k) is not None]
    def med(v, k, mus=MUNDOS): L_ = [val(v, mu, s, k) for mu in mus for s in SEM]; L_ = [x for x in L_ if x is not None]; return st.mean(L_) if L_ else None
    def dd(k, mus=MUNDOS): return [(val(B_, mu, s, k) - val(A_, mu, s, k)) - (val(D_, mu, s, k) - val(C_, mu, s, k)) for mu in mus for s in SEM if None not in (val(B_, mu, s, k), val(A_, mu, s, k), val(D_, mu, s, k), val(C_, mu, s, k))]
    feliz_sin = lambda r: r["c7"].get("feliz_aldea_sin", r["c7"]["feliz_aldea"])
    mira_baja = lambda r: (r["c7"]["mira_tramo"][7] - r["c7"]["mira_tramo"][0]) if r["c7"]["mira_tramo"][0] is not None and r["c7"]["mira_tramo"][7] is not None else None
    AP = []
    def ap(n, texto, b, cumple, valores): AP.append((n, texto, b, cumple, valores)); J[str(n)] = {"b": b, "cumple": cumple, "valores": valores}
    # ── las apuestas ──
    b = EV.boot(dif(B_, A_, "mat_salvaje_10")); ap(1, "Matorrales salvajes conocidos el día 10, B − A", b, b["lo"] > 0, {"A": med(A_, "mat_salvaje_10"), "B": med(B_, "mat_salvaje_10")})
    b = EV.boot(dif(B_, A_, "vista_10")); ap(2, "Mapa visto el día 10, B − A (y al menos 0,08)", b, b["lo"] > 0 and b["media"] >= 0.08, {"A": med(A_, "vista_10"), "B": med(B_, "vista_10")})
    b = EV.boot(dif(B_, A_, "vista_40")); ap(3, "Mapa visto el día 40, B − A (y B de media 0,80 o más)", b, b["lo"] > 0 and med(B_, "vista_40") >= 0.80, {"A": med(A_, "vista_40"), "B": med(B_, "vista_40")})
    b = EV.boot(dif(B_, A_, "arbol_ven")); ap(4, "Criaturas que ven el árbol de fruta dulce, por partida, B − A", b, b["lo"] > 0, {"A": med(A_, "arbol_ven"), "B": med(B_, "arbol_ven")})
    b = EV.boot(dif(B_, A_, "fruta_arbol")); ap(5, "Fruta del árbol cogida, por partida, B − A", b, b["lo"] > 0, {"A": med(A_, "fruta_arbol"), "B": med(B_, "fruta_arbol")})
    b = EV.boot(dif(B_, A_, "viajes")); ap(6, "Viajes de mirar por criatura (en A, ir_frontera), B − A", b, b["lo"] > 0, {"A": med(A_, "viajes"), "B": med(B_, "viajes")})
    b = EV.boot(dif(B_, A_, "vivas")); b_s = EV.boot(dif(B_, A_, "vivas", SEQ)); ap(7, "Vivas el día 40, B − A: ni en las 200 ni en las 80 de las sequías entero por debajo de cero", [b, b_s], not (b["hi"] < 0) and not (b_s["hi"] < 0), {"A": med(A_, "vivas"), "B": med(B_, "vivas")})
    ap(8, "Vivas el día 40, B − A, las 200: el intervalo contiene el cero", b, b["lo"] <= 0 <= b["hi"], {"A": med(A_, "vivas"), "B": med(B_, "vivas")})
    b = EV.boot(dif(B_, A_, "dano_salvaje")); ap(9, "Daño en la zona salvaje, por partida, B − A (y B al menos 1,5 veces A)", b, b["lo"] > 0 and med(B_, "dano_salvaje") >= 1.5 * med(A_, "dano_salvaje"), {"A": med(A_, "dano_salvaje"), "B": med(B_, "dano_salvaje")})
    b = EV.boot(dif(B_, A_, feliz_sin)); ap(10, "Felicidad de la aldea sin las filas de la pieza, B − A", b, b["hi"] < 0, {"A": med(A_, feliz_sin), "B": med(B_, feliz_sin)})
    b1 = EV.boot(dif(B_, A_, "feliz_sin_1-10")); b2 = EV.boot(dif(B_, A_, "feliz_sin_11-40")); ap(11, "Felicidad sin las filas de la pieza, B − A, días 1-10 y 11-40", [b1, b2], b1["hi"] < 0 and b1["media"] < b2["media"], {"A 1-10": med(A_, "feliz_sin_1-10"), "B 1-10": med(B_, "feliz_sin_1-10"), "A 11-40": med(A_, "feliz_sin_11-40"), "B 11-40": med(B_, "feliz_sin_11-40")})
    b = EV.boot(dif(B_, A_, "aqui_estoy")); pm = {mu: st.mean(dif(B_, A_, "aqui_estoy", (mu,))) for mu in MUNDOS}; ap(12, "Llamadas «aquí estoy», por partida, B − A (subida de al menos el 30 %; media > 0 en cada mundo)", [b, pm], b["lo"] > 0 and med(B_, "aqui_estoy") >= 1.3 * med(A_, "aqui_estoy") and all(x > 0 for x in pm.values()), {"A": med(A_, "aqui_estoy"), "B": med(B_, "aqui_estoy")})
    b = EV.boot(dd("vista_10")); ap(13, "(B − A) − (D − C), mapa visto el día 10", b, b["lo"] > 0, {"B − A": st.mean(dif(B_, A_, "vista_10")), "D − C": st.mean(dif(D_, C_, "vista_10"))})
    b = EV.boot(dif(B_, D_, "vista_40")); ap(14, "Mapa visto el día 40, B − D (y al menos 0,08)", b, b["lo"] > 0 and b["media"] >= 0.08, {"B": med(B_, "vista_40"), "D": med(D_, "vista_40")})
    b = EV.boot(dif(D_, C_, "mat_salvaje_10")); ap(15, "Matorrales salvajes conocidos el día 10, D − C", b, b["lo"] > 0, {"C": med(C_, "mat_salvaje_10"), "D": med(D_, "mat_salvaje_10")})
    b = EV.boot(dif(D_, C_, feliz_sin)); ap(16, "Felicidad de la aldea sin las filas de la pieza, D − C: no entero por debajo de cero", b, not (b["hi"] < 0), {"C": med(C_, feliz_sin), "D": med(D_, feliz_sin)})
    L17 = [val(B_, mu, s, mira_baja) for mu in MUNDOS for s in SEM]; L17 = [x for x in L17 if x is not None]; b = EV.boot(L17); ap(17, "Dentro de B: ir a mirar, días 36-40 menos días 1-5 (partidas con decisiones de día en los dos tramos)", b, b["hi"] < 0, {"días 1-5": med(B_, lambda r: r["c7"]["mira_tramo"][0]), "días 36-40": med(B_, lambda r: r["c7"]["mira_tramo"][7])})
    L18 = [val(B_, mu, s, "a18") for mu in MUNDOS for s in SEM]; L18 = [x for x in L18 if x is not None]; b = EV.boot(L18); ap(18, "Dentro de B: la felicidad sin la pieza de la que sale a mirar menos la de las demás de su aldea (media por partida)", b, b["lo"] > 0, {})
    w("# El experimento sellado C16: las cuentas\n"); w(f"Partidas leídas: {len(Rs)}.\n"); w("## Las apuestas\n")
    w("| apuesta | medida | valores | diferencia [95 %] (parejas) | ¿se cumple? |"); w("|---|---|---|---|---|")
    for n, t_, b, c, vv in AP:
        bs = " · ".join(fb(x) for x in b) if isinstance(b, list) and all(isinstance(x, dict) and "n" in x for x in b) else (fb(b[0]) + " · medias por mundo: " + ", ".join(f"{NOM[m]} {f(x, 0)}" for m, x in b[1].items()) if isinstance(b, list) else fb(b))
        w(f"| {n} | {t_} | {' · '.join(f'{k} {g(x)}' for k, x in vv.items())} | {bs} | **{'sí' if c else 'no'}** |")
    w(f"\n**Se cumplen {sum(1 for x in AP if x[3])} de {len(AP)}.** No se cumplen: {', '.join(str(x[0]) for x in AP if not x[3]) or 'ninguna'}.\n")
    # ── por mundo, las de las apuestas ──
    w("## Las apuestas, por mundo\n")
    PM = [("1", B_, A_, "mat_salvaje_10"), ("2", B_, A_, "vista_10"), ("3", B_, A_, "vista_40"), ("4", B_, A_, "arbol_ven"), ("5", B_, A_, "fruta_arbol"), ("6", B_, A_, "viajes"), ("7-8", B_, A_, "vivas"),
          ("9", B_, A_, "dano_salvaje"), ("10", B_, A_, feliz_sin), ("11 (1-10)", B_, A_, "feliz_sin_1-10"), ("11 (11-40)", B_, A_, "feliz_sin_11-40"), ("12", B_, A_, "aqui_estoy"),
          ("14", B_, D_, "vista_40"), ("15", D_, C_, "mat_salvaje_10"), ("16", D_, C_, feliz_sin)]
    w("| apuesta | diferencia | " + " | ".join(NOM[m] for m in MUNDOS) + " |"); w("|---|---|" + "---|" * len(MUNDOS))
    for n, a, b_, k in PM: w(f"| {n} | {NJ[a]} − {NJ[b_]} | " + " | ".join(fb(EV.boot(dif(a, b_, k, (m,)))) for m in MUNDOS) + " |")
    w("| 13 | (B − A) − (D − C), mapa día 10 | " + " | ".join(fb(EV.boot(dd("vista_10", (m,)))) for m in MUNDOS) + " |")
    w("| 17 | B, días 36-40 − 1-5 | " + " | ".join(fb(EV.boot([x for x in (val(B_, m, s, mira_baja) for s in SEM) if x is not None])) for m in MUNDOS) + " |")
    w("| 18 | B | " + " | ".join(fb(EV.boot([x for x in (val(B_, m, s, "a18") for s in SEM) if x is not None])) for m in MUNDOS) + " |")
    # ── las medidas declaradas ──
    w("\n## Las medidas declaradas, sin apuesta\n")
    def tabla(k, titulo, pares=((B_, A_), (D_, C_)), n=3, mus=MUNDOS):
        w(f"\n#### {titulo}\n"); w("| mundo | " + " | ".join(NJ[v] for v in JUG) + " | " + " | ".join(f"{NJ[a]} − {NJ[b_]}" for a, b_ in pares) + " |"); w("|---|" + "---|" * (len(JUG) + len(pares)))
        for nm, ms in [(NOM[m], (m,)) for m in mus] + ([("**las cinco**", MUNDOS)] if len(mus) > 1 else []):
            w(f"| {nm} | " + " | ".join(g(med(v, k, ms), n) for v in JUG) + " | " + " | ".join(fb(EV.boot(dif(a, b_, k, ms)), n) for a, b_ in pares) + " |")
    tabla("vivas", "a. Vivas el día 40", n=2); w("\n(B − A) − (D − C), vivas, las 200: " + fb(EV.boot(dd("vivas")), 2) + ".")
    w("\nb. Vivas en las 80 parejas de las dos sequías, B − A: " + fb(EV.boot(dif(B_, A_, "vivas", SEQ)), 2) + ".")
    w("\n#### c. En las bestias que crían\n")
    for v in JUG:
        M_ = [m for s in SEM for m in (G.get((v, "bestias_crian", s)) or {}).get("muertes_bestia", [])]
        w(f"- {NJ[v]}: muertes por la bestia {len(M_)}; a casa en línea recta, media {g(st.mean(x[0] for x in M_), 1) if M_ else '—'}; en pasos, media {g(st.mean(x[1] for x in M_ if x[1] is not None), 1) if M_ else '—'}; "
          f"viajes que ganan con la bestia a la vista y acaban más cerca: {sum((G.get((v, 'bestias_crian', s)) or {'c7': {}})['c7'].get('bestia_mira_cerca', 0) for s in SEM)}.")
    w("- Vivas, B − A, bestias que crían: " + fb(EV.boot(dif(B_, A_, "vivas", ("bestias_crian",))), 2) + ".")
    w("\n#### d. En la sequía dura, B − A\n")
    for k, t_ in (("comida", "comida comida"), ("podrida", "comida podrida"), ("fruta_arbol", "fruta del árbol cogida")): w(f"- {t_}: A {g(med(A_, k, ('sequia_dura',)), 1)}, B {g(med(B_, k, ('sequia_dura',)), 1)}; B − A {fb(EV.boot(dif(B_, A_, k, ('sequia_dura',))), 1)}.")
    w(f"- muertes por hambre (todas las partidas de la sequía dura): A {sum(G[(A_, 'sequia_dura', s)]['c7']['causas'].get('hambre', 0) for s in SEM)}, B {sum(G[(B_, 'sequia_dura', s)]['c7']['causas'].get('hambre', 0) for s in SEM)}.")
    for k in ("cuerpo", "recursos", "vinculo"): tabla("bal_con_" + k, f"e. Balance de {k}, con las filas de la pieza (cuentas_C8)"); tabla("bal_sin_" + k, f"e. Balance de {k}, sin las filas de la pieza (registro_C16)")
    tabla("med_usadas", "e. Medicinas usadas (por partida)", n=1); tabla("noches_fuera", "e. Noches fuera de casa (criaturas-noche, por partida)", n=1); tabla("lejos_hermana", "e. Distancia a la hermana: parte del día a más de 7 casillas")
    for k in (10, 20, 40): tabla(f"vista_{k}", f"f. Mapa visto, día {k}"); tabla(f"mat_salvaje_{k}", f"f. Matorrales salvajes conocidos, día {k}", n=2)
    for k, t_ in (("fruta_en_viaje", "primeras vistas de fruta por criatura, en viaje"), ("fruta_fuera", "primeras vistas de fruta por criatura, fuera de viaje"), ("nuevas_viaje", "casillas nuevas por viaje"),
                  ("sin_nueva", "viajes que no ven ninguna casilla nueva, por criatura"), ("sin_nada", "parte de los viajes sin ningún matorral ni árbol nuevo")): tabla(k, f"f. {t_} (B y D)", pares=((D_, B_),), n=2)
    tabla("empate", "g. Parte de las decisiones de día con empate exacto en la elegida", pares=((B_, A_), (D_, C_)), n=4); tabla("sorteo", "g. Parte de las decisiones de día sorteadas", pares=((B_, A_), (D_, C_)), n=4)
    w("\n#### h. En la sequía y la sequía dura, parte de las decisiones de día que son ir a mirar durante la escasez (días 11-15 y 31-35)\n")
    for mu in SEQ: w(f"- {NOM[mu]}: B {g(med(B_, lambda r: r['c7']['mira_epoca']['escasez'], (mu,)), 4)}, D {g(med(D_, lambda r: r['c7']['mira_epoca']['escasez'], (mu,)), 4)}; B − D {fb(EV.boot(dif(B_, D_, lambda r: r['c7']['mira_epoca']['escasez'], (mu,))), 4)}.")
    tabla("hambre", "i. Hambre media", pares=((B_, A_),), n=2); tabla("rec_salvaje", "i. Fruta recogida en la zona salvaje (por partida)", pares=((B_, A_),), n=1); tabla("rec_bosque", "i. Fruta recogida en el bosque (por partida)", pares=((B_, A_),), n=1)
    for k in ("1-10", "11-40"): tabla("feliz_con_" + k, f"j. Felicidad de la aldea con las filas de la pieza, días {k} (como cuentas_C8)")
    json.dump(J, open(os.path.join(AQUI, "salida", "cuentas_C16.json"), "w"), ensure_ascii=False, indent=1, default=str)
    open(os.path.join(AQUI, "salida", "cuentas_C16.md"), "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out[:30]))
