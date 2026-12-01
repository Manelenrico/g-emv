"""[P9] Prompt C5, las cuentas: la pieza v1 a la sombra, de partidas_C5/*/sombra_C5.jsonl.gz (lanza_C5.py). Solo lee.
«Cambia la ganadora»: V1, V1a, V1h, V1r y V3 (y la referencia R1), la ganadora a la sombra frente a la del motor con la fila vieja (b_m); V2 (y R2), frente a
la de compone_sumas con la fila vieja (b_s). «Hacia qué»: mirar la zona salvaje, mirar el bosque (las dos opciones de ir a mirar) u otra cosa.
«Con la bestia a la vista»: la criatura la ve en ese turno (c.bestia). «Más cerca de la bestia»: la casilla donde acaba la foto de la ganadora queda más
cerca de ella que la de ahora (la mayor de las dos diferencias, la distancia de la amenaza).
La fila «vale» lo que vale en la foto de la opción de ir a mirar (con ceros), en las decisiones en que esa opción existe.
Las épocas de la sequía y la sequía dura, como en el C3b (de fin.json, C1): días 11-15 y 31-35, escasez; «antes» y «después», los tramos de al lado.
LA REGLA DE k (fijada en el prompt): el k más pequeño de 0,2 · 0,4 · 0,8 con el que V1 cambia al menos el 2 % de las decisiones de día sin la bestia a la
vista, y con la bestia a la vista no gana ningún viaje de ir a mirar que acabe más cerca de ella.
   python3 cuentas_C5.py  -> salida/cuentas_C5.md"""
import gzip, json, os, random, statistics as st, sys
from collections import Counter
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
CARP = os.path.join(AQUI, "partidas_C5"); CARP4 = os.path.join(AQUI, "partidas_C4")
MUNDOS = ["abundancia+sabores", "normal+sabores", "sequia+sabores", "sequia_dura+sabores", "bestias_crian+sabores"]
NOM = {"abundancia+sabores": "abundancia", "normal+sabores": "normal", "sequia+sabores": "sequía", "sequia_dura+sabores": "sequía dura", "bestias_crian+sabores": "bestias que crían"}
SEM = (30161, 30162); KS = ("0.2", "0.4", "0.8"); VP = ("V1", "V1a", "V1h", "V1r", "V2"); VS = VP + ("V3",); DT = 400
CLAVES = [f"{V}_{k}" for V in VS for k in KS] + ["R1", "R2"]
ZN = {"salvaje": "mirar la zona salvaje", "bosque": "mirar el bosque"}


def gz(p):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        for l in f: yield json.loads(l)


def f(x, n=3): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def pc(a, b): return f(100.0 * a / b, 1) + " %" if b else "—"
def kk(k): return k.replace(".", ",")
def base(K): return "b_s" if K.startswith(("V2", "R2")) else "b_m"
def m_(v, n=2): v = list(v); return f(st.mean(v), n) if v else "—"


def carga():
    """cada decisión, con lo justo: por clave (idx de la ganadora, qué, zona, más cerca de la bestia, distancia al destino) y si cambia"""
    X = []; sin = 0
    for mu in MUNDOS:
        for s in SEM:
            for x in gz(os.path.join(CARP, f"RG69rvoz_{mu}_s{s}_d40", "sombra_C5.jsonl.gz")):
                if "v" not in x: sin += 1; continue
                x["mundo"] = mu; x["semilla"] = s; x["tramo"] = x["t"] // DT // 5
                x["v"] = {K: tuple(v) + (v[0] != x[base(K)],) for K, v in x["v"].items()}
                x["fila"] = {K: {z: tuple(a) for z, a in d.items()} for K, d in x["fila"].items()}
                X.append(x)
    return X, sin


def cambia(x, K): return x["v"][K][5]
def hacia(x, K): z = x["v"][K][2]; return ZN[z] if z else "otra cosa"
def mira(x, K): return x["v"][K][2] is not None


def deja(q):
    if q == "quedarse": return "quedarse"
    if q.startswith("trabajar"): return "trabajar"
    if q == "ir_frontera": return "ir_frontera"
    return "lo demás"


if __name__ == "__main__":
    X, sin = carga()
    grupos = [(NOM[mu], [x for x in X if x["mundo"] == mu]) for mu in MUNDOS] + [("**las diez**", X)]
    out = []; w = out.append
    ide = json.load(open(os.path.join(AQUI, "salida", "identidad_C5.json")))
    w("## Comprobación primera\n")
    w("| partida | idéntica | segundos | radio de vista distinto del del mundo | reparto fractal |"); w("|---|---|---|---|---|")
    for r in sorted(ide, key=lambda r: (MUNDOS.index(r["id"][len("RG69rvoz_"):].rsplit("_d", 1)[0].rsplit("_s", 1)[0]), r["id"])):
        mu, s = r["id"][len("RG69rvoz_"):].rsplit("_d", 1)[0].rsplit("_s", 1)
        w(f"| {NOM.get(mu, mu)} {s} | {'sí' if r.get('identica') else 'NO'} | {f(r.get('segundos'), 0)} | {r.get('vista_mal')} | {r.get('con_rep')} |")
    w(f"\nDecisiones de día valoradas a la sombra: {len(X)}; sin filas de la foto de ahora ese turno (no valoradas): {sin}. La ganadora del motor con la fila "
      f"vieja es la que eligió la criatura en {pc(sum(x['b_m'] == x['f0'] for x in X), len(X))}; la de compone_sumas con la fila vieja coincide con ella en "
      f"{pc(sum(x['b_s'] == x['b_m'] for x in X), len(X))}. La criatura tenía su opción ir_frontera (que en la sombra no cuenta) en {pc(sum(x['ir_frontera'] for x in X), len(X))}, "
      f"y la eligió en {pc(sum(x['b_m_que'] == 'ir_frontera' for x in X), len(X))}.\n")
    # ── V3 frente al C4 ──
    eq = tot = eqc = 0
    for mu in MUNDOS:
        for s in SEM:
            p4 = os.path.join(CARP4, f"RG69rvoz_{mu}_s{s}_d40", "sombra_C4.jsonl.gz")
            if not os.path.exists(p4): continue
            C4 = {(x["t"], x["a"]): x for x in gz(p4) if "v" in x}
            for x in X:
                if x["mundo"] != mu or x["semilla"] != s: continue
                y = C4.get((x["t"], x["a"]))
                if y is None: continue
                for k in ("0.2", "0.4"):
                    tot += 1; v4 = y["v"][f"V3_{k}"]; eq += v4[0] == x["v"][f"V3_{k}"][1]; eqc += (v4[4] != y["b_m"]) == cambia(x, f"V3_{k}")
    w(f"V3 frente al V3 del C4 (k = 0,2 y 0,4, decisión a decisión): la misma clase de opción ganadora en {pc(eq, tot)} y el mismo «cambia» en {pc(eqc, tot)} de {tot}.\n")

    # ── 1 ──
    w("## Uno. En qué parte de las decisiones existe cada opción de ir a mirar, y lo que vale la fila en ella\n")
    w("| grupo | decisiones | existe mirar la zona salvaje | existe mirar el bosque | las dos | ninguna | «nuevo» medio salvaje · bosque | radio de vista |"); w("|---|---|---|---|---|---|---|---|")
    for g, Q in grupos:
        es = [x for x in Q if x["existe"]["salvaje"]]; eb = [x for x in Q if x["existe"]["bosque"]]
        nus = [x["nu"]["salvaje"] for x in es if x["nu"]["salvaje"] is not None]; nub = [x["nu"]["bosque"] for x in eb if x["nu"]["bosque"] is not None]
        w(f"| {g} | {len(Q)} | {pc(len(es), len(Q))} | {pc(len(eb), len(Q))} | {pc(sum(1 for x in Q if x['existe']['salvaje'] and x['existe']['bosque']), len(Q))} | "
          f"{pc(sum(1 for x in Q if not x['existe']['salvaje'] and not x['existe']['bosque']), len(Q))} | {m_(nus, 3)} · {m_(nub, 3)} | {', '.join(str(a) for a in sorted({x['r'] for x in Q}))} |")
    w("\nLo que vale la fila (con ceros) en las decisiones en que existe la opción; «> 0», en qué parte vale algo; «baja la d», cuánto baja de media la «d» de esa opción "
      "por la fila (motor en V1-V1r, suma en V2).\n")
    w("| variante | k | grupo | opción | vale > 0 | media | p50 | p90 | baja la d (media) |"); w("|---|---|---|---|---|---|---|---|---|")
    for V in VP:
        for k in KS:
            K = f"{V}_{k}"
            for g, Q in grupos:
                for z in ("salvaje", "bosque"):
                    v = [x["fila"][K][z] for x in Q if z in x["fila"][K]]
                    if not v: w(f"| {V} | {kk(k)} | {g} | {ZN[z]} | — | — | — | — | — |"); continue
                    a = [t[0] for t in v]
                    w(f"| {V} | {kk(k)} | {g} | {ZN[z]} | {pc(sum(1 for t in a if t > 0), len(a))} | {f(st.mean(a), 4)} | {f(np.percentile(a, 50), 4)} | {f(np.percentile(a, 90), 4)} | {f(st.mean(t[1] for t in v), 4)} |")

    # ── 2 ──
    w("\n## Dos. En qué parte de las decisiones cambia la ganadora, y hacia qué\n")
    w("R1 y R2: la sombra sin la fila nueva (solo se quitan la fila vieja y el ir_frontera, y entran las dos opciones de ir a mirar sin fila), con el motor y con la "
      "suma; es la referencia, no un k. En V3 no hay opciones de ir a mirar: su viaje es el ir_frontera de la criatura, que va en «otra cosa».\n")
    w("| variante | k | grupo | decisiones | cambia | a mirar la zona salvaje | a mirar el bosque | a otra cosa | las otras más frecuentes |"); w("|---|---|---|---|---|---|---|---|---|")
    for K in ["R1", "R2"] + [f"{V}_{k}" for V in VS for k in KS]:
        V, k = (K.split("_") + ["—"])[:2]
        for g, Q in grupos:
            C = [x for x in Q if cambia(x, K)]; h = Counter(hacia(x, K) for x in C)
            otras = Counter(x["v"][K][1] for x in C if hacia(x, K) == "otra cosa").most_common(3)
            w(f"| {V} | {kk(k)} | {g} | {len(Q)} | {pc(len(C), len(Q))} | {pc(h[ZN['salvaje']], len(C))} | {pc(h[ZN['bosque']], len(C))} | {pc(h['otra cosa'], len(C))} | "
              + "; ".join(f"{a} {b}" for a, b in otras) + " |")

    # ── 3 ──
    w("\n## Tres. Qué opción deja de ganar en los cambios (las diez)\n")
    w("La que ganaba sin cambio (la del mismo valorador con la fila vieja). «ir_frontera» va aparte: en la sombra no cuenta, así que cuando era la ganadora, siempre cambia.\n")
    w("| variante | k | cambian | quedarse | trabajar | ir_frontera | lo demás | lo demás, las más frecuentes |"); w("|---|---|---|---|---|---|---|---|")
    for K in ["R1", "R2"] + [f"{V}_{k}" for V in VS for k in KS]:
        V, k = (K.split("_") + ["—"])[:2]; C = [x for x in X if cambia(x, K)]; qb = "b_s_que" if base(K) == "b_s" else "b_m_que"
        h = Counter(deja(x[qb]) for x in C); dem = Counter(x[qb] for x in C if deja(x[qb]) == "lo demás").most_common(3)
        w(f"| {V} | {kk(k)} | {len(C)} | {pc(h['quedarse'], len(C))} | {pc(h['trabajar'], len(C))} | {pc(h['ir_frontera'], len(C))} | {pc(h['lo demás'], len(C))} | " + "; ".join(f"{a} {b}" for a, b in dem) + " |")

    # ── 4 ──
    XB = [x for x in X if x["bestia"]]
    w(f"\n## Cuatro. Con la bestia a la vista (las diez: {len(XB)} decisiones de día)\n")
    w("| variante | k | cambian | hacia ir a mirar | de esas, acaban más cerca de la bestia | (cualquier ganadora que cambia y acaba más cerca de la bestia) |"); w("|---|---|---|---|---|---|")
    casos = []
    for K in ["R1", "R2"] + [f"{V}_{k}" for V in VS for k in KS]:
        V, k = (K.split("_") + ["—"])[:2]; C = [x for x in XB if cambia(x, K)]; M = [x for x in C if mira(x, K)]; Mc = [x for x in M if x["v"][K][3]]
        casos += [(K, x) for x in Mc]
        w(f"| {V} | {kk(k)} | {len(C)} | {len(M)} | {len(Mc)} | {sum(1 for x in C if x['v'][K][3])} |")
    w("\n### Todos los casos en que, con la bestia a la vista, gana un viaje de ir a mirar que acaba más cerca de ella\n")
    if not casos: w("Ninguno.\n")
    else:
        w("| variante | partida | turno | criatura | amenaza | ganaba | gana a la sombra | la fila en esa opción | «nuevo» |"); w("|---|---|---|---|---|---|---|---|---|")
        for K, x in casos:
            z = x["v"][K][2]; fl = x["fila"].get(K, {}).get(z, (None,))[0]
            w(f"| {K.replace('_', ' k ').replace('.', ',')} | {NOM[x['mundo']]} {x['semilla']} | {x['t']} | {x['a']} | {f(x['am'])} | {x[base(K) + '_que']} | {ZN[z]} | {f(fl, 4)} | {f(x['nu'][z], 3)} |")

    # ── 5 ──
    w("\n## Cinco. Por tramos de cinco días (las diez): parte de las decisiones de día que cambian\n")
    w("| variante | k | " + " | ".join(f"días {5 * t + 1}-{5 * t + 5}" for t in range(8)) + " |"); w("|---|---|" + "---|" * 8)
    for K in ["R1", "R2"] + [f"{V}_{k}" for V in VS for k in KS]:
        V, k = (K.split("_") + ["—"])[:2]
        w(f"| {V} | {kk(k)} | " + " | ".join(pc(sum(cambia(x, K) for x in X if x["tramo"] == t), sum(1 for x in X if x["tramo"] == t)) for t in range(8)) + " |")

    # ── 6 ──
    w("\n## Seis. En los cambios: vida, hambre, comida en la bolsa, distancia al destino y «nuevo» (las diez)\n")
    w("«Nuevo» medio: el de la opción de ir a mirar ganadora, en los cambios hacia ir a mirar.\n")
    w("| variante | k | cambian | vida media | hambre media | comida en la bolsa (media) | con destino | distancia al destino (media · mediana, pasos) | hacia ir a mirar | «nuevo» medio |"); w("|---|---|---|---|---|---|---|---|---|---|")
    for K in ["R1", "R2"] + [f"{V}_{k}" for V in VS for k in KS]:
        V, k = (K.split("_") + ["—"])[:2]; C = [x for x in X if cambia(x, K)]; D_ = [x["v"][K][4] for x in C if x["v"][K][4] is not None]
        M = [x for x in C if mira(x, K)]; nu = [x["nu"][x["v"][K][2]] for x in M if x["nu"][x["v"][K][2]] is not None]
        w(f"| {V} | {kk(k)} | {len(C)} | {m_((x['vida'] for x in C), 1)} | {m_((x['hambre'] for x in C), 1)} | {m_(x['bolsa'] for x in C)} | {pc(len(D_), len(C))} | "
          f"{(f(st.mean(D_), 1) + ' · ' + f(np.median(D_), 0)) if D_ else '—'} | {len(M)} | {m_(nu, 3)} |")
    N_ = [x for x in X if not cambia(x, "V1_0.4")]
    w(f"\nDe referencia, sin cambio en V1 con k = 0,4: vida {m_((x['vida'] for x in N_), 1)}, hambre {m_((x['hambre'] for x in N_), 1)}, bolsa {m_(x['bolsa'] for x in N_)}.\n")

    # ── 7 ──
    w("## Siete. V1 frente a V1a y V1h (las diez)\n")
    w("| k | cambios de V1 | también cambia V1a | V1a, a la misma opción | también cambia V1h | V1h, a la misma opción | cambios de V1a | cambios de V1h |"); w("|---|---|---|---|---|---|---|---|")
    for k in KS:
        C = [x for x in X if cambia(x, f"V1_{k}")]
        a = sum(1 for x in C if cambia(x, f"V1a_{k}")); a2 = sum(1 for x in C if x["v"][f"V1a_{k}"][0] == x["v"][f"V1_{k}"][0])
        h = sum(1 for x in C if cambia(x, f"V1h_{k}")); h2 = sum(1 for x in C if x["v"][f"V1h_{k}"][0] == x["v"][f"V1_{k}"][0])
        w(f"| {kk(k)} | {len(C)} | {pc(a, len(C))} | {pc(a2, len(C))} | {pc(h, len(C))} | {pc(h2, len(C))} | {sum(cambia(x, f'V1a_{k}') for x in X)} | {sum(cambia(x, f'V1h_{k}') for x in X)} |")
    w("\nLado a lado, en los cambios de cada una: vida · hambre · comida en la bolsa (medias)\n")
    w("| k | V1 | V1a | V1h |"); w("|---|---|---|---|")
    for k in KS:
        cel = []
        for V in ("V1", "V1a", "V1h"):
            C = [x for x in X if cambia(x, f"{V}_{k}")]; cel.append(f"{m_((x['vida'] for x in C), 1)} · {m_((x['hambre'] for x in C), 1)} · {m_(x['bolsa'] for x in C)}")
        w(f"| {kk(k)} | " + " | ".join(cel) + " |")
    w("\nEn la sequía y la sequía dura, por tramos de cinco días: parte de las decisiones de día que cambian\n")
    EP = ("abundancia", "normal", "escasez", "normal")
    w("| mundo | días | época | junto a la escasez | decisiones | " + " | ".join(f"{V} k {kk(k)}" for k in KS for V in ("V1", "V1a", "V1h")) + " |"); w("|---|---|---|---|---|" + "---|" * 9)
    for mu in ("sequia+sabores", "sequia_dura+sabores"):
        Q0 = [x for x in X if x["mundo"] == mu]
        for t in range(8):
            Z = [x for x in Q0 if x["tramo"] == t]; lado = {1: "antes", 2: "**escasez**", 3: "después"}.get(t % 4, "")
            w(f"| {NOM[mu]} | {5 * t + 1}-{5 * t + 5} | {EP[t % 4]} | {lado} | {len(Z)} | " + " | ".join(pc(sum(cambia(x, f'{V}_{k}') for x in Z), len(Z)) for k in KS for V in ("V1", "V1a", "V1h")) + " |")

    # ── 8 ──
    w("\n## Ocho. V1 frente a V1r y frente a V2, con el mismo k (las diez)\n")
    w("| frente a | k | cambian las dos | solo V1 | solo la otra | ninguna |"); w("|---|---|---|---|---|---|")
    for O in ("V1r", "V2"):
        for k in KS:
            a = sum(1 for x in X if cambia(x, f"V1_{k}") and cambia(x, f"{O}_{k}")); b = sum(1 for x in X if cambia(x, f"V1_{k}") and not cambia(x, f"{O}_{k}"))
            c = sum(1 for x in X if not cambia(x, f"V1_{k}") and cambia(x, f"{O}_{k}")); w(f"| {O} | {kk(k)} | {a} | {b} | {c} | {len(X) - a - b - c} |")
    rnd = random.Random(20261121); k = "0.4"; MU_ = []
    for O in ("V1r", "V2"):
        s1 = [x for x in X if cambia(x, f"V1_{k}") and not cambia(x, f"{O}_{k}")]; s2 = [x for x in X if cambia(x, f"{O}_{k}") and not cambia(x, f"V1_{k}")]
        MU_.append((O, "solo V1 cambia", rnd.sample(s1, min(20, len(s1))))); MU_.append((O, f"solo {O} cambia", rnd.sample(s2, min(20, len(s2)))))
    FA = {}; need = {(x["mundo"], x["semilla"], x["t"], x["a"]) for _, _, M in MU_ for x in M}
    for mu, s in {(a, b) for a, b, _, _ in need}:
        for r in gz(os.path.join(CARP, f"RG69rvoz_{mu}_s{s}_d40", "filas_ahora_C2.jsonl.gz")):
            for a_, F in r["c"].items():
                if (mu, s, r["t"], a_) in need: FA[(mu, s, r["t"], a_)] = F
    for O, nm, M in MU_:
        w(f"\n### V1 frente a {O}, k = 0,4: veinte en que {nm} (al azar, semilla 20261121)\n")
        w(f"| # | partida | turno | criatura | ganaba | V1 gana | {O} gana | fila V1 salvaje · bosque | fila {O} salvaje · bosque | «nuevo» salvaje · bosque | apuro · holgura (motor) | apuro · holgura (suma) | amenaza | filas de la foto de ahora |")
        w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for i, x in enumerate(sorted(M, key=lambda x: (x["mundo"], x["semilla"], x["t"], x["a"]))):
            F = FA.get((x["mundo"], x["semilla"], x["t"], x["a"])) or {}; fl = "; ".join(f"{a_} {f(v)}" for a_, v in sorted(F.items(), key=lambda kv: -kv[1]) if v > 0)
            fv = lambda K: " · ".join(f(x["fila"][K][z][0], 3) if z in x["fila"][K] else "—" for z in ("salvaje", "bosque"))
            gn = lambda K: (ZN[x["v"][K][2]] if x["v"][K][2] else x["v"][K][1])
            w(f"| {i + 1} | {NOM[x['mundo']]} {x['semilla']} | {x['t']} | {x['a']} | {x[base(O + '_' + k) + '_que']} | {gn('V1_' + k)} | {gn(O + '_' + k)} | {fv('V1_' + k)} | {fv(O + '_' + k)} | "
              f"{f(x['nu']['salvaje'], 3)} · {f(x['nu']['bosque'], 3)} | {f(x['ap1'], 2)} · {f(x['ho1'], 2)} | {f(x['ap2'], 2)} · {f(x['ho2'], 2)} | {f(x['am'], 2)} | {fl} |")

    # ── 9 ──
    w("\n## Nueve. Qué parte de todas las decisiones de día sería «ir a mirar»\n")
    w("Con la fila vieja, la criatura (la ganadora del motor) elige ir_frontera; en V3, la ganadora ir_frontera; en las demás, una de las dos opciones de ir a mirar.\n")
    w("| variante | k | " + " | ".join(g for g, _ in grupos) + " |"); w("|---|---|" + "---|" * len(grupos))
    w("| la criatura (fila vieja) | — | " + " | ".join(pc(sum(1 for x in Q if x["b_m_que"] == "ir_frontera"), len(Q)) for _, Q in grupos) + " |")
    for K in ["R1", "R2"] + [f"{V}_{k}" for V in VS for k in KS]:
        V, k = (K.split("_") + ["—"])[:2]
        if V == "V3": cel = [pc(sum(1 for x in Q if x["v"][K][1] == "ir_frontera"), len(Q)) for _, Q in grupos]
        else: cel = [pc(sum(1 for x in Q if mira(x, K)), len(Q)) for _, Q in grupos]
        w(f"| {V} | {kk(k)} | " + " | ".join(cel) + " |")

    # ── la regla de k ──
    w("\n## La regla de k\n")
    elegido = None; Q = [x for x in X if not x["bestia"]]
    for k in KS:
        K = f"V1_{k}"; n = sum(cambia(x, K) for x in Q); malos = sum(1 for x in XB if mira(x, K) and x["v"][K][3])
        ok = n / len(Q) >= 0.02 and malos == 0
        w(f"- k = {kk(k)}: V1 cambia {pc(n, len(Q))} de las decisiones de día sin la bestia a la vista; con la bestia a la vista ganan {malos} viajes de ir a mirar que acaban más cerca de ella. {'Cumple.' if ok else 'No cumple.'}")
        if ok and elegido is None: elegido = k
    w(f"\n**{'El k más pequeño que cumple la regla es ' + kk(elegido) if elegido else 'Ninguno de los tres k cumple la regla.'}**\n")
    open(os.path.join(AQUI, "salida", "cuentas_C5.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[:16]))
