"""[P9] Prompt C6, las cuentas: la pieza v2 a la sombra, de partidas_C6/*/sombra_C6.jsonl.gz (lanza_C6.py), con el V1r, el V3 y la referencia R1 del C5
copiados al lado (partidas_C5/*/sombra_C5.jsonl.gz, la misma decisión en la misma línea; se comprueba turno y criatura). Solo lee.
«Cambia la ganadora»: W1, W1p, V1r, V3 y R1, la ganadora a la sombra frente a la del motor con la fila vieja (b_m); W2, frente a la de compone_sumas con la
fila vieja (b_s). «Hacia qué»: mirar la zona salvaje, mirar el bosque u otra cosa. Al lado de cada kp, el V1r del C5 con k = 2 × kp (su fila es el placer
de aquí, kg = 2 × kp) y su V3 con el mismo k (0,2 · 0,4 · 0,8).
«Con la bestia a la vista»: la criatura la ve en ese turno (c.bestia). «Más cerca de la bestia»: la casilla donde acaba la foto de la ganadora queda más
cerca de ella que la de ahora (la mayor de las dos diferencias, la distancia de la amenaza).
«Manda el apuro» / «manda la holgura»: cuál de los dos es mayor en el motivo (el del motor en W1 y W1p, el de la suma en W2); «empate», iguales.
El balance de recursos de la foto de ahora: ganancia − pérdida de recursos (compone_sumas y el estado del motor, c._compone), sin la fila vieja.
Las épocas de la sequía y la sequía dura, como en el C3b y el C5: días 11-15 y 31-35, escasez; «antes» y «después», los tramos de al lado.
LA REGLA (fijada en el prompt): el kp más pequeño de 0,1 · 0,2 · 0,4 con el que W1 cambia al menos el 2 % de las decisiones de día sin la bestia a la
vista, al menos la mitad de esos cambios son ir a mirar, y con la bestia a la vista no gana ningún viaje de ir a mirar que acabe más cerca de ella.
   python3 cuentas_C6.py  -> salida/cuentas_C6.md"""
import gzip, json, os, statistics as st, sys
from collections import Counter
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
CARP = os.path.join(AQUI, "partidas_C6"); CARP5 = os.path.join(AQUI, "partidas_C5")
MUNDOS = ["abundancia+sabores", "normal+sabores", "sequia+sabores", "sequia_dura+sabores", "bestias_crian+sabores"]
NOM = {"abundancia+sabores": "abundancia", "normal+sabores": "normal", "sequia+sabores": "sequía", "sequia_dura+sabores": "sequía dura", "bestias_crian+sabores": "bestias que crían"}
SEM = (30161, 30162); KP = ("0.1", "0.2", "0.4"); K5 = {"0.1": "0.2", "0.2": "0.4", "0.4": "0.8"}; DT = 400
VW = ("W1", "W1p", "W2")
ZN = {"salvaje": "mirar la zona salvaje", "bosque": "mirar el bosque"}
# (etiqueta, kp, clave): las del C6 y, al lado, las del C5
FILAS = [("R1 (C5)", "—", "R1")] + [(V, kp, f"{V}_{kp}") for kp in KP for V in VW] + \
        [(f"V1r (C5, k {K5[kp].replace('.', ',')})", kp, f"V1r_{K5[kp]}") for kp in KP] + [(f"V3 (C5, k {K5[kp].replace('.', ',')})", kp, f"V3_{K5[kp]}") for kp in KP]
FILAS.sort(key=lambda r: (r[1] != "—", r[1], ["R1", "W1", "W1p", "W2", "V1r", "V3"].index(r[2].split("_")[0])))


def gz(p):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        for l in f: yield json.loads(l)


def f(x, n=3): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def pc(a, b): return f(100.0 * a / b, 1) + " %" if b else "—"
def kk(k): return k.replace(".", ",")
def base(K): return "b_s" if K.startswith("W2") else "b_m"
def m_(v, n=2): v = list(v); return f(st.mean(v), n) if v else "—"
def p_(v, q, n=4): v = list(v); return f(float(np.percentile(v, q)), n) if v else "—"


def carga():
    X = []; sin = 0; mal = 0
    for mu in MUNDOS:
        for s in SEM:
            n = f"RG69rvoz_{mu}_s{s}_d40"
            for x, y in zip(gz(os.path.join(CARP, n, "sombra_C6.jsonl.gz")), gz(os.path.join(CARP5, n, "sombra_C5.jsonl.gz"))):
                if "v" not in x: sin += 1; continue
                if (x["t"], x["a"]) != (y["t"], y["a"]) or x["b_m"] != y["b_m"] or x["b_s"] != y["b_s"]: mal += 1; continue
                x["v"].update({K: v for K, v in y["v"].items() if K.startswith(("V1r_", "V3_")) or K == "R1"})
                x["mundo"] = mu; x["semilla"] = s; x["tramo"] = x["t"] // DT // 5
                x["v"] = {K: tuple(v) + (v[0] != x[base(K)],) for K, v in x["v"].items()}
                X.append(x)
    return X, sin, mal


def cambia(x, K): return x["v"][K][5]
def hacia(x, K): z = x["v"][K][2]; return ZN[z] if z else "otra cosa"
def mira(x, K): return x["v"][K][2] is not None
def manda(x, V):
    a, h = (x["ap2"], x["ho2"]) if V == "W2" else (x["ap1"], x["ho1"])
    return "apuro" if a > h else ("holgura" if h > a else "empate")


def deja(q):
    if q == "quedarse": return "quedarse"
    if q.startswith("trabajar"): return "trabajar"
    if q == "ir_frontera": return "ir_frontera"
    return "lo demás"


if __name__ == "__main__":
    X, sin, mal = carga()
    grupos = [(NOM[mu], [x for x in X if x["mundo"] == mu]) for mu in MUNDOS] + [("**las diez**", X)]
    out = []; w = out.append
    ide = json.load(open(os.path.join(AQUI, "salida", "identidad_C6.json")))
    w("## Comprobación primera\n")
    w("| partida | idéntica | segundos | radio de vista distinto del del mundo | reparto fractal |"); w("|---|---|---|---|---|")
    for r in sorted(ide, key=lambda r: (MUNDOS.index(r["id"][len("RG69rvoz_"):].rsplit("_d", 1)[0].rsplit("_s", 1)[0]), r["id"])):
        mu, s = r["id"][len("RG69rvoz_"):].rsplit("_d", 1)[0].rsplit("_s", 1)
        w(f"| {NOM.get(mu, mu)} {s} | {'sí' if r.get('identica') else 'NO'} | {f(r.get('segundos'), 0)} | {r.get('vista_mal')} | {r.get('con_rep')} |")
    w(f"\nDecisiones de día valoradas a la sombra: {len(X)}; sin filas de la foto de ahora ese turno (no valoradas): {sin}; que no casan con la misma línea del C5 "
      f"(turno, criatura o ganadora sin cambio): {mal}. La ganadora del motor con la fila vieja es la que eligió la criatura en {pc(sum(x['b_m'] == x['f0'] for x in X), len(X))}.\n")

    # ── 1 ──
    w("## Uno. En qué parte de las decisiones N es mayor que 0, y lo que valen el peso y el placer\n")
    w("| grupo | decisiones | N > 0 | N medio (cuando > 0) | existe mirar la zona salvaje | existe mirar el bosque |"); w("|---|---|---|---|---|---|")
    for g, Q in grupos:
        P = [x["N"] for x in Q if x["N"] > 0]
        w(f"| {g} | {len(Q)} | {pc(len(P), len(Q))} | {m_(P, 3)} | {pc(sum(x['existe']['salvaje'] for x in Q), len(Q))} | {pc(sum(x['existe']['bosque'] for x in Q), len(Q))} |")
    w("\nEl peso en la foto de ahora, en las decisiones con N > 0 (con ceros: vale 0 si el motivo es 0 o la amenaza es 1). W1 y W1p llevan el mismo peso.\n")
    w("| variante | kp | grupo | peso > 0 | media | p50 | p90 |"); w("|---|---|---|---|---|---|---|")
    for V in ("W1", "W2"):
        for kp in KP:
            for g, Q in grupos:
                a = [x["fila"][f"{V}_{kp}"]["pa"] for x in Q if x["N"] > 0]
                w(f"| {V} | {kk(kp)} | {g} | {pc(sum(1 for t in a if t > 0), len(a))} | {m_(a, 4)} | {p_(a, 50)} | {p_(a, 90)} |")
    w("\nEn la opción de ir a mirar, en las decisiones en que existe: el peso que le queda, el placer, y cuánto baja de media su «d» por las dos filas juntas "
      "(frente a la misma opción sin la pieza: motor en W1 y W1p, suma en W2; si sube, sale negativo).\n")
    w("| variante | kp | grupo | opción | peso que le queda (media) | placer > 0 | placer media | p50 | p90 | baja la d (media) |"); w("|---|---|---|---|---|---|---|---|---|---|")
    for V in VW:
        for kp in KP:
            K = f"{V}_{kp}"
            for g, Q in grupos:
                for z in ("salvaje", "bosque"):
                    v = [x["fila"][K][z] for x in Q if z in x["fila"][K]]
                    if not v: w(f"| {V} | {kk(kp)} | {g} | {ZN[z]} | — | — | — | — | — | — |"); continue
                    a = [t[1] for t in v]
                    w(f"| {V} | {kk(kp)} | {g} | {ZN[z]} | {m_((t[0] for t in v), 4)} | {pc(sum(1 for t in a if t > 0), len(a))} | {m_(a, 4)} | {p_(a, 50)} | {p_(a, 90)} | {m_((t[2] for t in v), 4)} |")

    # ── 2 ──
    w("\n## Dos. En qué parte de las decisiones cambia la ganadora, y hacia qué\n")
    w("R1 (del C5): la sombra sin pieza (solo se quitan la fila vieja y el ir_frontera, y entran las dos opciones de ir a mirar sin fila), con el motor; es la "
      "referencia. En V3 no hay opciones de ir a mirar: su viaje es el ir_frontera de la criatura, que va en «otra cosa».\n")
    w("| variante | kp | grupo | decisiones | cambia | a mirar la zona salvaje | a mirar el bosque | a otra cosa | las otras más frecuentes |"); w("|---|---|---|---|---|---|---|---|---|")
    for lab, kp, K in FILAS:
        for g, Q in grupos:
            C = [x for x in Q if cambia(x, K)]; h = Counter(hacia(x, K) for x in C)
            otras = Counter(x["v"][K][1] for x in C if hacia(x, K) == "otra cosa").most_common(3)
            w(f"| {lab} | {kk(kp)} | {g} | {len(Q)} | {pc(len(C), len(Q))} | {pc(h[ZN['salvaje']], len(C))} | {pc(h[ZN['bosque']], len(C))} | {pc(h['otra cosa'], len(C))} | "
              + "; ".join(f"{a} {b}" for a, b in otras) + " |")

    # ── 3 ──
    w("\n## Tres. Qué opción deja de ganar en los cambios (las diez)\n")
    w("La que ganaba sin cambio (la del mismo valorador con la fila vieja). «ir_frontera» va aparte: en la sombra no cuenta, así que cuando era la ganadora, siempre cambia.\n")
    w("| variante | kp | cambian | quedarse | trabajar | ir_frontera | lo demás | lo demás, las más frecuentes |"); w("|---|---|---|---|---|---|---|---|")
    for lab, kp, K in FILAS:
        C = [x for x in X if cambia(x, K)]; qb = base(K) + "_que"
        h = Counter(deja(x[qb]) for x in C); dem = Counter(x[qb] for x in C if deja(x[qb]) == "lo demás").most_common(3)
        w(f"| {lab} | {kk(kp)} | {len(C)} | {pc(h['quedarse'], len(C))} | {pc(h['trabajar'], len(C))} | {pc(h['ir_frontera'], len(C))} | {pc(h['lo demás'], len(C))} | " + "; ".join(f"{a} {b}" for a, b in dem) + " |")

    # ── 4 ──
    XB = [x for x in X if x["bestia"]]
    w(f"\n## Cuatro. Con la bestia a la vista (las diez: {len(XB)} decisiones de día)\n")
    w("| variante | kp | cambian | hacia ir a mirar | de esas, acaban más cerca de la bestia | (cualquier ganadora que cambia y acaba más cerca de la bestia) |"); w("|---|---|---|---|---|---|")
    casos = []
    for lab, kp, K in FILAS:
        C = [x for x in XB if cambia(x, K)]; M = [x for x in C if mira(x, K)]; Mc = [x for x in M if x["v"][K][3]]
        casos += [(lab, kp, K, x) for x in Mc]
        w(f"| {lab} | {kk(kp)} | {len(C)} | {len(M)} | {len(Mc)} | {sum(1 for x in C if x['v'][K][3])} |")
    w("\n### Todos los casos en que, con la bestia a la vista, gana un viaje de ir a mirar que acaba más cerca de ella\n")
    if not casos: w("Ninguno.\n")
    else:
        w("| variante | kp | partida | turno | criatura | amenaza | ganaba | gana a la sombra | peso · placer en esa opción | «nuevo» |"); w("|---|---|---|---|---|---|---|---|---|---|")
        for lab, kp, K, x in casos:
            z = x["v"][K][2]; fl = x["fila"].get(K, {}).get(z)
            w(f"| {lab} | {kk(kp)} | {NOM[x['mundo']]} {x['semilla']} | {x['t']} | {x['a']} | {f(x['am'])} | {x[base(K) + '_que']} | {ZN[z]} | "
              f"{(f(fl[0], 4) + ' · ' + f(fl[1], 4)) if fl else '—'} | {f(x['nu'][z], 3)} |")

    # ── 5 ──
    w("\n## Cinco. Por tramos de cinco días (las diez): parte de las decisiones de día que cambian\n")
    w("| variante | kp | " + " | ".join(f"días {5 * t + 1}-{5 * t + 5}" for t in range(8)) + " |"); w("|---|---|" + "---|" * 8)
    for lab, kp, K in FILAS:
        w(f"| {lab} | {kk(kp)} | " + " | ".join(pc(sum(cambia(x, K) for x in X if x["tramo"] == t), sum(1 for x in X if x["tramo"] == t)) for t in range(8)) + " |")
    w("\nEn la sequía y la sequía dura, antes, durante y después de cada escasez: parte de las decisiones de día que cambian\n")
    EP = ("abundancia", "normal", "escasez", "normal")
    w("| mundo | días | época | junto a la escasez | decisiones | " + " | ".join(f"{V} kp {kk(kp)}" for kp in KP for V in VW) + " |"); w("|---|---|---|---|---|" + "---|" * 9)
    for mu in ("sequia+sabores", "sequia_dura+sabores"):
        Q0 = [x for x in X if x["mundo"] == mu]
        for t in range(8):
            Z = [x for x in Q0 if x["tramo"] == t]; lado = {1: "antes", 2: "**escasez**", 3: "después"}.get(t % 4, "")
            w(f"| {NOM[mu]} | {5 * t + 1}-{5 * t + 5} | {EP[t % 4]} | {lado} | {len(Z)} | " + " | ".join(pc(sum(cambia(x, f'{V}_{kp}') for x in Z), len(Z)) for kp in KP for V in VW) + " |")

    # ── 6 ──
    w("\n## Seis. En los cambios: vida, hambre, comida en la bolsa, distancia al destino y «nuevo» (las diez)\n")
    w("«Nuevo» medio: el de la opción de ir a mirar ganadora, en los cambios hacia ir a mirar.\n")
    w("| variante | kp | cambian | vida media | hambre media | comida en la bolsa (media) | con destino | distancia al destino (media · mediana, pasos) | hacia ir a mirar | «nuevo» medio |"); w("|---|---|---|---|---|---|---|---|---|---|")
    for lab, kp, K in FILAS:
        C = [x for x in X if cambia(x, K)]; D_ = [x["v"][K][4] for x in C if x["v"][K][4] is not None]
        M = [x for x in C if mira(x, K)]; nu = [x["nu"][x["v"][K][2]] for x in M if x["nu"][x["v"][K][2]] is not None]
        w(f"| {lab} | {kk(kp)} | {len(C)} | {m_((x['vida'] for x in C), 1)} | {m_((x['hambre'] for x in C), 1)} | {m_(x['bolsa'] for x in C)} | {pc(len(D_), len(C))} | "
          f"{(f(st.mean(D_), 1) + ' · ' + f(np.median(D_), 0)) if D_ else '—'} | {len(M)} | {m_(nu, 3)} |")
    N_ = [x for x in X if not cambia(x, "W1_0.2")]
    w(f"\nDe referencia, sin cambio en W1 con kp = 0,2: vida {m_((x['vida'] for x in N_), 1)}, hambre {m_((x['hambre'] for x in N_), 1)}, bolsa {m_(x['bolsa'] for x in N_)}.\n")

    # ── 7 ──
    w("## Siete. Según mande el apuro o la holgura en el motivo (las diez)\n")
    w("El motivo es el mayor de los dos; aquí, cuál es el mayor en esa decisión (el del motor en W1 y W1p, el de la suma en W2).\n")
    w("| variante | kp | manda | decisiones | cambia | de los cambios, hacia ir a mirar | motivo medio | peso medio en la foto de ahora | vida · hambre · bolsa en los cambios |"); w("|---|---|---|---|---|---|---|---|---|")
    for kp in KP:
        for V in VW:
            K = f"{V}_{kp}"
            for mm in ("apuro", "holgura", "empate"):
                Q = [x for x in X if manda(x, V) == mm]; C = [x for x in Q if cambia(x, K)]
                mo = [max(x["ap2"], x["ho2"]) if V == "W2" else max(x["ap1"], x["ho1"]) for x in Q]
                w(f"| {V} | {kk(kp)} | {mm} | {len(Q)} | {pc(len(C), len(Q))} | {pc(sum(mira(x, K) for x in C), len(C))} | {m_(mo, 3)} | {m_((x['fila'][K]['pa'] for x in Q), 4)} | "
                  f"{m_((x['vida'] for x in C), 1)} · {m_((x['hambre'] for x in C), 1)} · {m_(x['bolsa'] for x in C)} |")

    # ── 8 ──
    w("\n## Ocho. W1 frente a W1p, frente al V1r del C5 y frente a W2, con el mismo tamaño (las diez)\n")
    w("El mismo tamaño: el mismo kp; para el V1r del C5, su k es el kg de aquí (2 × kp), así que su fila vale lo mismo que el placer de W1.\n")
    w("| frente a | kp | cambian las dos | las dos, a la misma opción | solo W1 | solo la otra | ninguna |"); w("|---|---|---|---|---|---|---|")
    for O, lab in (("W1p", "W1p"), ("V1r", "V1r (C5)"), ("W2", "W2")):
        for kp in KP:
            A = f"W1_{kp}"; B = f"V1r_{K5[kp]}" if O == "V1r" else f"{O}_{kp}"
            a = sum(1 for x in X if cambia(x, A) and cambia(x, B)); a2 = sum(1 for x in X if cambia(x, A) and cambia(x, B) and x["v"][A][0] == x["v"][B][0])
            b = sum(1 for x in X if cambia(x, A) and not cambia(x, B)); c = sum(1 for x in X if not cambia(x, A) and cambia(x, B))
            w(f"| {lab} | {kk(kp)} | {a} | {a2} | {b} | {c} | {len(X) - a - b - c} |")

    # ── 9 ──
    w("\n## Nueve. Qué parte de todas las decisiones de día sería «ir a mirar»\n")
    w("Con la fila vieja, la criatura (la ganadora del motor) elige ir_frontera; en V3, la ganadora ir_frontera; en las demás, una de las dos opciones de ir a mirar.\n")
    w("| variante | kp | " + " | ".join(g for g, _ in grupos) + " |"); w("|---|---|" + "---|" * len(grupos))
    w("| la criatura (fila vieja) | — | " + " | ".join(pc(sum(1 for x in Q if x["b_m_que"] == "ir_frontera"), len(Q)) for _, Q in grupos) + " |")
    for lab, kp, K in FILAS:
        if K.startswith("V3"): cel = [pc(sum(1 for x in Q if x["v"][K][1] == "ir_frontera"), len(Q)) for _, Q in grupos]
        else: cel = [pc(sum(1 for x in Q if mira(x, K)), len(Q)) for _, Q in grupos]
        w(f"| {lab} | {kk(kp)} | " + " | ".join(cel) + " |")

    # ── 10 ──
    w("\n## Diez. El balance de recursos de la foto de ahora, con el peso\n")
    w("Ganancia menos pérdida de recursos de la foto de ahora (sin la fila vieja), con la suma (compone_sumas) y con el estado del motor (c._compone); cuánto baja "
      "de media por el peso, y en qué parte de las decisiones pasa de estar sobre cero a estar bajo cero. W1p lleva el mismo peso que W1.\n")
    w(f"Antes del peso, el balance del motor es igual al de la suma en {pc(sum(1 for x in X if abs(x['bal']['m0'] - x['bal']['s0']) < 1e-6), len(X))} de las decisiones; "
      f"está sobre cero en {pc(sum(1 for x in X if x['bal']['s0'] > 0), len(X))} (suma).\n")
    w("| variante | kp | grupo | baja (media, suma) | baja (media, motor) | de sobre cero a bajo cero (suma) | (motor) |"); w("|---|---|---|---|---|---|---|")
    for V in ("W1", "W2"):
        for kp in KP:
            K = f"{V}_{kp}"
            for g, Q in grupos:
                w(f"| {V} | {kk(kp)} | {g} | {m_((x['bal']['s0'] - x['bal'][K][0] for x in Q), 4)} | {m_((x['bal']['m0'] - x['bal'][K][1] for x in Q), 4)} | "
                  f"{pc(sum(1 for x in Q if x['bal']['s0'] > 0 and x['bal'][K][0] < 0), len(Q))} | {pc(sum(1 for x in Q if x['bal']['m0'] > 0 and x['bal'][K][1] < 0), len(Q))} |")

    # ── la regla ──
    w("\n## La regla\n")
    elegido = None; Q = [x for x in X if not x["bestia"]]
    for kp in KP:
        K = f"W1_{kp}"; C = [x for x in Q if cambia(x, K)]; mi = sum(mira(x, K) for x in C)
        malos = sum(1 for x in XB if mira(x, K) and x["v"][K][3]); cual = sum(1 for x in XB if cambia(x, K) and x["v"][K][3])
        ok = len(C) / len(Q) >= 0.02 and 2 * mi >= len(C) and malos == 0
        w(f"- kp = {kk(kp)}: W1 cambia {pc(len(C), len(Q))} de las decisiones de día sin la bestia a la vista ({'sí' if len(C) / len(Q) >= 0.02 else 'no'} llega al 2 %); "
          f"de esos cambios, {pc(mi, len(C))} son ir a mirar ({'sí' if 2 * mi >= len(C) else 'no'} llega a la mitad); con la bestia a la vista ganan {malos} viajes de "
          f"ir a mirar que acaban más cerca de ella ({cual} ganadoras que cambian, de cualquier clase). {'Cumple.' if ok else 'No cumple.'}")
        if ok and elegido is None: elegido = kp
    w(f"\n**{'El kp más pequeño que cumple la regla es ' + kk(elegido) if elegido else 'Ninguno de los tres kp cumple la regla.'}**\n")
    open(os.path.join(AQUI, "salida", "cuentas_C6.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[:20])); print("\n".join(out[-8:]))
