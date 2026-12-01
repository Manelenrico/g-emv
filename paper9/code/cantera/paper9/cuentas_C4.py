"""[P9] Prompt C4, las cuentas: la pieza nueva a la sombra, de partidas_C4/*/sombra_C4.jsonl.gz (lanza_C4.py). Solo lee.
«Cambia la opción ganadora»: V1 y V3, la ganadora a la sombra frente a la del motor con la fila vieja (b_m); V2, frente a la de compone_sumas con la fila vieja
(b_s). «Hacia qué»: ir a lo no visto (el viaje de la sombra a la zona salvaje en V1 y V2; ir_frontera de la criatura en V3), ir al bosque no visto
(ir_bosque), u otra cosa. La fila «vale» lo que vale en la foto de ahora (la casilla donde está). Amenaza: la de la fila del valle en ese turno.
«Manda el apuro» si apuro ≥ holgura en el motivo (V1 con los del motor, V2 con los de la suma).
LA REGLA DE k (fijada en el prompt): el k más pequeño de 0,1 · 0,2 · 0,4 con el que V1 cambia al menos el 2 % de las decisiones de día con amenaza < 0,2 y
ninguna con la bestia a la vista.
   python3 cuentas_C4.py  -> salida/cuentas_C4.md"""
import gzip, json, os, random, statistics as st, sys
from collections import Counter, defaultdict
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
CARP = os.path.join(AQUI, "partidas_C4")
MUNDOS = ["abundancia+sabores", "normal+sabores", "sequia+sabores", "sequia_dura+sabores", "bestias_crian+sabores"]
NOM = {"abundancia+sabores": "abundancia", "normal+sabores": "normal", "sequia+sabores": "sequía", "sequia_dura+sabores": "sequía dura", "bestias_crian+sabores": "bestias que crían"}
SEM = (30161, 30162); KS = ("0.1", "0.2", "0.4"); VS = ("V1", "V2", "V3"); DT = 400


def gz(p):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        for l in f: yield json.loads(l)


def f(x, n=3): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def pc(a, b): return f(100.0 * a / b, 1) + " %" if b else "—"
def kk(k): return k.replace(".", ",")


def cambia(x, V, k):
    v = x["v"][f"{V}_{k}"]; return v[4] != (x["b_s"] if V == "V2" else x["b_m"])


def hacia(x, V, k):
    v = x["v"][f"{V}_{k}"]
    if v[1] or (V == "V3" and v[0] == "ir_frontera"): return "ir a lo no visto"
    if v[0] == "ir_bosque": return "ir al bosque no visto"
    return "otra cosa"


if __name__ == "__main__":
    X = []; sin = 0
    for mu in MUNDOS:
        for s in SEM:
            for x in gz(os.path.join(CARP, f"RG69rvoz_{mu}_s{s}_d40", "sombra_C4.jsonl.gz")):
                if "v" not in x: sin += 1; continue
                x["mundo"] = mu; x["semilla"] = s; x["tramo"] = x["t"] // DT // 5; X.append(x)
    grupos = [(NOM[mu], [x for x in X if x["mundo"] == mu]) for mu in MUNDOS] + [("**las diez**", X)]
    out = []; w = out.append
    w("## Cuántas decisiones\n")
    w(f"Decisiones de día valoradas a la sombra: {len(X)}; sin filas de la foto de ahora ese turno (no valoradas): {sin}. Con viaje de la sombra a la zona salvaje: "
      f"{pc(sum(x['viaje'] for x in X), len(X))}. La ganadora del motor con la fila vieja es la que eligió la criatura en {pc(sum(x['b_m'] == x['f0'] for x in X), len(X))}; "
      f"la de compone_sumas con la fila vieja coincide con ella en {pc(sum(x['b_s'] == x['b_m'] for x in X), len(X))}.\n")
    # ── 1 ──
    w("## Uno. Cuándo vale la fila (en la foto de ahora)\n")
    w("| variante | k | grupo | vale > 0 | media (si vale) | p50 | p90 |"); w("|---|---|---|---|---|---|---|")
    for V in VS:
        for k in KS:
            for g, Q in grupos:
                v = [x["v"][f"{V}_{k}"][2] for x in Q if x["v"][f"{V}_{k}"][2] > 0]
                w(f"| {V} | {kk(k)} | {g} | {pc(len(v), len(Q))} | {f(st.mean(v), 4) if v else '—'} | {f(np.percentile(v, 50), 4) if v else '—'} | {f(np.percentile(v, 90), 4) if v else '—'} |")
    # ── 2 ──
    w("\n## Dos. Cuántas veces cambia la opción ganadora, y hacia qué\n")
    w("| variante | k | grupo | decisiones | cambia | a ir a lo no visto | a ir al bosque no visto | a otra cosa | las otras más frecuentes |"); w("|---|---|---|---|---|---|---|---|---|")
    for V in VS:
        for k in KS:
            for g, Q in grupos:
                C = [x for x in Q if cambia(x, V, k)]; h = Counter(hacia(x, V, k) for x in C)
                otras = Counter(x["v"][f"{V}_{k}"][0] for x in C if hacia(x, V, k) == "otra cosa").most_common(3)
                w(f"| {V} | {kk(k)} | {g} | {len(Q)} | {pc(len(C), len(Q))} | {pc(h['ir a lo no visto'], len(C))} | {pc(h['ir al bosque no visto'], len(C))} | {pc(h['otra cosa'], len(C))} | "
                  + "; ".join(f"{a} {b}" for a, b in otras) + " |")
    # ── 3 ──
    w("\n## Tres. Según la amenaza, y con la bestia a la vista (las diez)\n")
    w("| variante | k | amenaza < 0,2 | 0,2-0,6 | > 0,6 | con la bestia a la vista |"); w("|---|---|---|---|---|---|")
    B = lambda x: (0 if x["am"] < 0.2 else 1 if x["am"] <= 0.6 else 2)
    casos = {}
    for V in VS:
        for k in KS:
            cel = []
            for b in range(3):
                Q = [x for x in X if B(x) == b and not x["bestia"]]; cel.append(f"{sum(cambia(x, V, k) for x in Q)} de {len(Q)} ({pc(sum(cambia(x, V, k) for x in Q), len(Q))})")
            Qb = [x for x in X if x["bestia"]]; cb = [x for x in Qb if cambia(x, V, k)]; casos[(V, k)] = cb
            w(f"| {V} | {kk(k)} | " + " | ".join(cel) + f" | {len(cb)} de {len(Qb)} ({pc(len(cb), len(Qb))}) |")
    w("\n(Las tres primeras columnas, sin la bestia a la vista.)\n")
    w("### Los casos con la bestia a la vista que cambian (V1, los tres k)\n")
    w("| k | partida | turno | criatura | amenaza | elegida | gana a la sombra | hacia qué | la fila (ahora) |"); w("|---|---|---|---|---|---|---|---|---|")
    for k in KS:
        for x in casos[("V1", k)]:
            v = x["v"][f"V1_{k}"]; w(f"| {kk(k)} | {NOM[x['mundo']]} {x['semilla']} | {x['t']} | {x['a']} | {f(x['am'])} | {x['b_m_que']} | {v[0]} | {hacia(x, 'V1', k)} | {f(v[2], 4)} |")
    for V in ("V2", "V3"):
        w(f"\n{V}: casos con la bestia a la vista que cambian: " + "; ".join(f"k {kk(k)}: {len(casos[(V, k)])}" for k in KS) + ".")
    # ── 4 ──
    w("\n## Cuatro. Por tramos de cinco días (las diez): parte de las decisiones de día que cambian\n")
    w("| variante | k | " + " | ".join(f"días {5 * t + 1}-{5 * t + 5}" for t in range(8)) + " |"); w("|---|---|" + "---|" * 8)
    for V in VS:
        for k in KS:
            w(f"| {V} | {kk(k)} | " + " | ".join(pc(sum(cambia(x, V, k) for x in X if x["tramo"] == t), sum(1 for x in X if x["tramo"] == t)) for t in range(8)) + " |")
    # ── 5 ──
    w("\n## Cinco. Según mande el apuro o la holgura en el motivo (las diez)\n")
    w("| variante | qué manda | decisiones | apuro medio | holgura media | hueco medio | cambia con k 0,1 | 0,2 | 0,4 |"); w("|---|---|---|---|---|---|---|---|---|")
    for V, ka, kh in (("V1", "ap1", "ho1"), ("V2", "ap2", "ho2")):
        for manda in ("apuro", "holgura"):
            Q = [x for x in X if (x[ka] >= x[kh]) == (manda == "apuro")]
            w(f"| {V} | {manda} | {len(Q)} | {f(st.mean(x[ka] for x in Q)) if Q else '—'} | {f(st.mean(x[kh] for x in Q)) if Q else '—'} | {f(st.mean(x['hu'] for x in Q)) if Q else '—'} | "
              + " | ".join(pc(sum(cambia(x, V, k) for x in Q), len(Q)) for k in KS) + " |")
    w("\nPor mundo, el motivo medio (V1: apuro · holgura; V2: apuro · holgura) y el hueco medio:\n")
    w("| grupo | V1 apuro | V1 holgura | V2 apuro | V2 holgura | hueco |"); w("|---|---|---|---|---|---|")
    for g, Q in grupos:
        w(f"| {g} | " + " | ".join(f(st.mean(x[c] for x in Q)) for c in ("ap1", "ho1", "ap2", "ho2", "hu")) + " |")
    # ── 6 ──
    w("\n## Seis. En las decisiones que cambian: vida, hambre, comida en la bolsa y distancia al destino (las diez)\n")
    w("| variante | k | cambian | vida media | hambre media | comida en la bolsa (media) | con destino | distancia al destino (media · mediana, pasos) | sin cambio: vida · hambre · bolsa |")
    w("|---|---|---|---|---|---|---|---|---|")
    for V in VS:
        for k in KS:
            C = [x for x in X if cambia(x, V, k)]; N_ = [x for x in X if not cambia(x, V, k)]; D_ = [x["v"][f"{V}_{k}"][3] for x in C if x["v"][f"{V}_{k}"][3] is not None]
            w(f"| {V} | {kk(k)} | {len(C)} | {f(st.mean(x['vida'] for x in C), 1) if C else '—'} | {f(st.mean(x['hambre'] for x in C), 1) if C else '—'} | {f(st.mean(x['bolsa'] for x in C), 2) if C else '—'} | "
              f"{pc(len(D_), len(C))} | {(f(st.mean(D_), 1) + ' · ' + f(np.median(D_), 0)) if D_ else '—'} | {f(st.mean(x['vida'] for x in N_), 1)} · {f(st.mean(x['hambre'] for x in N_), 1)} · {f(st.mean(x['bolsa'] for x in N_), 2)} |")
    # ── 7 ──
    w("\n## Siete. V1 frente a V2, con el mismo k (las diez)\n")
    w("| k | cambian las dos | solo V1 | solo V2 | ninguna |"); w("|---|---|---|---|---|")
    for k in KS:
        a = sum(1 for x in X if cambia(x, "V1", k) and cambia(x, "V2", k)); b = sum(1 for x in X if cambia(x, "V1", k) and not cambia(x, "V2", k))
        c = sum(1 for x in X if not cambia(x, "V1", k) and cambia(x, "V2", k)); w(f"| {kk(k)} | {a} | {b} | {c} | {len(X) - a - b - c} |")
    FA = {}
    rnd = random.Random(20261121); k = "0.2"
    s1 = [x for x in X if cambia(x, "V1", k) and not cambia(x, "V2", k)]; s2 = [x for x in X if cambia(x, "V2", k) and not cambia(x, "V1", k)]
    m1 = rnd.sample(s1, min(20, len(s1))); m2 = rnd.sample(s2, min(20, len(s2)))
    need = {(x["mundo"], x["semilla"], x["t"], x["a"]) for x in m1 + m2}
    for mu, s in {(x["mundo"], x["semilla"]) for x in m1 + m2}:
        for r in gz(os.path.join(CARP, f"RG69rvoz_{mu}_s{s}_d40", "filas_ahora_C2.jsonl.gz")):
            for a_, F in r["c"].items():
                if (mu, s, r["t"], a_) in need: FA[(mu, s, r["t"], a_)] = F
    for nm, M, V in (("solo V1 cambia", m1, "V1"), ("solo V2 cambia", m2, "V2")):
        w(f"\n### Veinte con k = 0,2 en que {nm} (al azar, semilla 20261121)\n")
        w("| # | partida | turno | criatura | elegida | V1 gana | V2 gana | fila V1 · V2 (ahora) | V1 apuro · holgura | V2 apuro · holgura | hueco | amenaza | filas de la foto de ahora |"); w("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for i, x in enumerate(sorted(M, key=lambda x: (x["mundo"], x["semilla"], x["t"], x["a"]))):
            F = FA.get((x["mundo"], x["semilla"], x["t"], x["a"])) or {}; fl = "; ".join(f"{a_} {f(v)}" for a_, v in sorted(F.items(), key=lambda kv: -kv[1]) if v > 0)
            w(f"| {i + 1} | {NOM[x['mundo']]} {x['semilla']} | {x['t']} | {x['a']} | {x['b_m_que']} | {x['v']['V1_' + k][0]} | {x['v']['V2_' + k][0]} | {f(x['v']['V1_' + k][2], 4)} · {f(x['v']['V2_' + k][2], 4)} | "
              f"{f(x['ap1'], 2)} · {f(x['ho1'], 2)} | {f(x['ap2'], 2)} · {f(x['ho2'], 2)} | {f(x['hu'], 2)} | {f(x['am'], 2)} | {fl} |")
    # ── la regla de k ──
    w("\n## La regla de k\n")
    elegido = None
    for k in KS:
        Q = [x for x in X if x["am"] < 0.2 and not x["bestia"]]; p = sum(cambia(x, "V1", k) for x in Q) / len(Q); cb = len(casos[("V1", k)])
        ok = p >= 0.02 and cb == 0; w(f"- k = {kk(k)}: V1 cambia {pc(sum(cambia(x, 'V1', k) for x in Q), len(Q))} de las decisiones de día con amenaza < 0,2 (sin la bestia a la vista); con la bestia a la vista cambian {cb}. {'Cumple.' if ok else 'No cumple.'}")
        if ok and elegido is None: elegido = k
    w(f"\n**{'El k más pequeño que cumple la regla es ' + kk(elegido) if elegido else 'Ninguno de los tres k cumple la regla.'}**\n")
    # ── el árbol ──
    w("## El árbol dulce: decisiones de día en que la criatura no ha visto nunca un árbol\n")
    w("| grupo | " + " | ".join(f"días {5 * t + 1}-{5 * t + 5}" for t in range(8)) + " | todas |"); w("|---|" + "---|" * 9)
    for g, Q in grupos:
        w(f"| {g} | " + " | ".join(pc(sum(1 for x in Q if x["tramo"] == t and not x["arbol"]), sum(1 for x in Q if x["tramo"] == t)) for t in range(8)) + f" | {pc(sum(1 for x in Q if not x['arbol']), len(Q))} |")
    open(os.path.join(AQUI, "salida", "cuentas_C4.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[:8]))
