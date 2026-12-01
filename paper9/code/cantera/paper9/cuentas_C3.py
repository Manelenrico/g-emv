"""[P9] Prompt C3 (la curiosidad): el «me importa» antes y después del motor. Solo cuentas, sobre las diez partidas rejugadas del C2 (partidas_C2/). No juega nada.

Para cada decisión de día (mañana y tarde; una pareja turno-criatura de decisiones.jsonl.gz), con las filas de la foto de ahora que guardó el C2
(filas_ahora_C2.jsonl.gz), sin jugar:
  (a) R-CARENCIA y F-HAMBRE, tal cual;
  (b) por dominio, la suma de las filas de pérdida y la de las de ganancia. Cada fila va entera a su dominio, el mayor de su reparto (libro_C2.json → filas;
      p. ej. R-CARENCIA (0,15 · 0,7 · 0,15) va a recursos). Es la suma de lo que «le importa», antes de repartir;
  (c) lo que da el motor: Criatura._compone tal cual (cuerpo_valle.py:1286-1291), llamado con los interruptores de RG69r+voz (satura_v8 y sin_techo_v11
      encendidos, sumas_v29, posicion_v30 y fractal_v51 apagados; B7.VARS["RG69rvoz"]): devuelve el State y d = opponent_distance. Por dominio: la posición
      (ganancia − pérdida, después de saturar), la tensión (ganancia + pérdida, con el mínimo basal) y su término propio de d² (w_pos·(pos − meta)² +
      w_ten·(ten − meta)²; motor/model.py:245-275, sus constantes importadas); el acoplamiento, que cruza los tres, aparte;
  (d) compone_sumas (cuerpo_valle.py:135-147) con esas mismas filas: por dominio, ganancia − pérdida repartidas.
El reparto y el signo de las filas que la criatura crea al jugar (las G-…, REPARTO.setdefault) se ponen en memoria desde libro_C2.json, como los tenía ella.
Primero se comprueba, en una muestra de decisiones_C2.jsonl.gz, que _compone con las filas de la opción elegida da la «d» guardada.
PARTE 4 (fijada en el prompt): para cada criatura, el umbral es el percentil 25 de su pérdida total (la suma de sus filas de pérdida de la foto de ahora) en
todas sus decisiones de día de la partida; por día, cuántas decisiones de día caen en ese 25 % más bajo (≤ el umbral) y qué hace en ellas.
   python3 cuentas_C3.py  -> salida/cuentas_C3.md (las tablas), salida/cuentas_C3_criatura_dia.json (la parte 4 por criatura y día, fuera del commit)"""
import gzip, json, math, os, random, sys
from collections import Counter, defaultdict
from types import SimpleNamespace
import numpy as np
from scipy.stats import spearmanr
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code"))
sys.path.insert(0, os.path.join(RAIZ, "cantera", "paper8")); sys.argv = sys.argv[:1]
import cuerpo_valle as CV
from motor.model import DEFAULT_CONFIG as C
import lanza_experimento_v6 as LE6
VARS = LE6.B7.VARS["RG69rvoz"]
YO = SimpleNamespace(posicion_v30=bool(VARS.get("posicion_v30")), sumas_v29=bool(VARS.get("sumas_v29")), satura_v8=bool(VARS.get("satura_v8")),
                     sin_techo_v11=bool(VARS.get("sin_techo_v11")), _rep=None)
assert not VARS.get("fractal_v51")
CFGV = json.load(open(os.path.join(RAIZ, "valle", "config_valle.json"), encoding="utf-8"))
DT = CFGV["dia"]["turnos"]; FASES = [(n, int(k)) for n, k in CFGV["dia"]["fases"]]
CARP = os.path.join(AQUI, "partidas_C2")
MUNDOS = ["abundancia+sabores", "normal+sabores", "sequia+sabores", "sequia_dura+sabores", "bestias_crian+sabores"]
NOM = {"abundancia+sabores": "abundancia", "normal+sabores": "normal", "sequia+sabores": "sequía", "sequia_dura+sabores": "sequía dura", "bestias_crian+sabores": "bestias que crían"}
SEM = (30161, 30162); DOM = ("cuerpo", "recursos", "vinculo"); ACC = {"quedarse": "quedarse", "mover": "andar", "trabajar": "trabajar"}
POS_T = (C.f_pos_target, C.r_pos_target, C.s_pos_target); TEN_T = (C.f_ten_target, C.r_ten_target, C.s_ten_target)
WP = (C.w_f_pos, C.w_r_pos, C.w_s_pos); WT = (C.w_f_ten, C.w_r_ten, C.w_s_ten); SENS = (C.sens_F, C.sens_R, C.sens_S)


def fase_de(t):
    r = t % DT; a = 0
    for n, k in FASES:
        if r < a + k: return n
        a += k


def gz(p):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        for l in f: yield json.loads(l)


META = {}
for mu in MUNDOS:
    for s in SEM: META.update(json.load(open(os.path.join(CARP, f"RG69rvoz_{mu}_s{s}_d40", "libro_C2.json")))["filas"])
for k, v in META.items():                                                       # el reparto y el signo, como los tenía la criatura
    if k not in CV.REPARTO: CV.REPARTO[k] = tuple(v["reparto"])
    assert tuple(CV.REPARTO[k]) == tuple(v["reparto"]), k
    if v["ganancia"]: CV.APETITIVAS.add(k)
GAN = {k for k, v in META.items() if v["ganancia"]}
DOMF = {k: int(np.argmax(v["reparto"])) for k, v in META.items()}


def motor(F):
    st, d = CV.Criatura._compone(YO, F)
    pos = (st.pF - st.nF, st.pR - st.nR, st.pS - st.nS); ten = (st.pF + st.nF, st.pR + st.nR, st.pS + st.nS)
    term = tuple(WP[i] * (pos[i] - POS_T[i]) ** 2 + WT[i] * (ten[i] - TEN_T[i]) ** 2 for i in range(3))
    dd = [(pos[i] - POS_T[i]) ** 2 for i in range(3)]
    acop = SENS[0] * ten[0] * (dd[1] + dd[2]) + SENS[1] * ten[1] * (dd[0] + dd[2]) + SENS[2] * ten[2] * (dd[0] + dd[1])
    assert abs(math.sqrt(sum(term) + acop) - d) < 1e-9
    return pos, ten, term, acop, d


def comprueba():
    """la muestra: cada 50.ª decisión de cada partida, la «d» de _compone con las filas de la elegida frente a la guardada"""
    n = 0; mal = 0; peor = 0.0
    for mu in MUNDOS:
        for s in SEM:
            for i, r in enumerate(gz(os.path.join(CARP, f"RG69rvoz_{mu}_s{s}_d40", "decisiones_C2.jsonl.gz"))):
                if i % 50: continue
                d = CV.Criatura._compone(YO, r[7])[1]; e = abs(d - r[3]); n += 1; peor = max(peor, e); mal += e > 1e-5
    return {"muestra": n, "distintas": mal, "mayor_diferencia": peor}


def una(mu, s):
    d_ = os.path.join(CARP, f"RG69rvoz_{mu}_s{s}_d40"); dec = set()
    for r in gz(os.path.join(d_, "decisiones.jsonl.gz")):
        if fase_de(r[0]) in ("mañana", "tarde"): dec.add((r[0], r[1]))
    acc = {}; bolsa = {}
    for L in gz(os.path.join(d_, "mundo.jsonl.gz")):
        acc[L["turno"]] = {a: v.get("accion") for a, v in L["agentes"].items()}
        bolsa[L["turno"]] = {a: (v.get("bolsa") or []).count("comida") for a, v in L["agentes"].items()}
    out = []
    for r in gz(os.path.join(d_, "filas_ahora_C2.jsonl.gz")):
        t = r["t"]
        for a, F in r["c"].items():
            if (t, a) not in dec: continue
            pos, ten, term, acop, d = motor(F); su, _ = CV.compone_sumas(F)
            per = [0.0] * 3; gan = [0.0] * 3
            for k, v in F.items():
                if v <= 0 or k not in META: continue
                (gan if k in GAN else per)[DOMF[k]] += v
            out.append({"t": t, "a": a, "dia": t // DT, "carencia": F.get("R-CARENCIA", 0.0), "hambre": F.get("F-HAMBRE", 0.0), "per": per, "gan": gan,
                        "pos": pos, "ten": ten, "term": term, "acop": acop, "d": d, "sum": (su.pF - su.nF, su.pR - su.nR, su.pS - su.nS),
                        "acc": ACC.get((acc.get(t) or {}).get(a), "lo_demas"), "bolsa": (bolsa.get(t - 1) or {}).get(a), "F": F, "mundo": mu, "semilla": s,
                        "fila_dano_pareja": F.get("S-DANO-PAREJA", 0.0)})
    return out


def f(x, n=3): return "—" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{n}f}".replace(".", ",")
def pc(a, b): return f(100.0 * a / b, 1) + " %" if b else "—"


if __name__ == "__main__":
    out = []; w = out.append
    ch = comprueba()
    w("## Comprobación: _compone tal cual reproduce la «d» guardada\n")
    w(f"Muestra: cada 50.ª decisión de las diez partidas, {ch['muestra']} decisiones; con las filas de la opción elegida (decisiones_C2.jsonl.gz), _compone da la «d» guardada en "
      f"{ch['muestra'] - ch['distintas']} de {ch['muestra']} con una tolerancia de 1e-5 (diferencia mayor {ch['mayor_diferencia']:.1e}). No sale exacta porque el C2 guardó las filas redondeadas a 6 decimales (lanza_C2.py, _num) y la «d» a 9.\n")
    assert ch["distintas"] == 0
    X = [x for mu in MUNDOS for s in SEM for x in una(mu, s)]
    grupos = [(NOM[mu], [x for x in X if x["mundo"] == mu]) for mu in MUNDOS] + [("**las diez**", X)]
    # ── la parte 1, con los datos: S-DANO-PAREJA y R-CARENCIA ──
    w("## Para la parte 1: los valores de S-DANO-PAREJA y de R-CARENCIA en las decisiones de día (las diez partidas)\n")
    c_dp = Counter(round(x["fila_dano_pareja"], 4) for x in X); n = len(X)
    w("Los valores más frecuentes de S-DANO-PAREJA: " + "; ".join(f"{f(k, 4)}: {pc(v, n)}" for k, v in c_dp.most_common(6)) + f". Decisiones de día: {n}.\n")
    w("R-CARENCIA según la comida que lleva en la bolsa al decidir (la del final del turno anterior, mundo.jsonl.gz):\n")
    w("| comida en la bolsa | decisiones | R-CARENCIA mediana | p10 | p90 | > 0,1 |"); w("|---|---|---|---|---|---|")
    for b in range(7):
        V = [x["carencia"] for x in X if x["bolsa"] == b]
        if V: w(f"| {b} | {len(V)} | {f(np.median(V))} | {f(np.percentile(V, 10))} | {f(np.percentile(V, 90))} | {pc(sum(v > 0.1 for v in V), len(V))} |")
    # ── 3.1 ──
    w("\n## 3.1. La distribución de cada señal en recursos (percentiles 10, 25, 50, 75, 90)\n")
    SEN = [("(a) R-CARENCIA", lambda x: x["carencia"]), ("(b) pérdida en recursos", lambda x: x["per"][1]), ("(b) ganancia en recursos", lambda x: x["gan"][1]),
           ("(c) motor: posición en recursos", lambda x: x["pos"][1]), ("(c) motor: tensión en recursos", lambda x: x["ten"][1]),
           ("(c) motor: término de recursos en d²", lambda x: x["term"][1]), ("(c) motor: acoplamiento en d²", lambda x: x["acop"]), ("(c) motor: d", lambda x: x["d"]),
           ("(d) sumas: ganancia − pérdida en recursos", lambda x: x["sum"][1])]
    w("| grupo | señal | decisiones | p10 | p25 | p50 | p75 | p90 |"); w("|---|---|---|---|---|---|---|---|")
    for g, Q in grupos:
        for nm, fn in SEN:
            V = np.array([fn(x) for x in Q]); w(f"| {g} | {nm} | {len(V)} | " + " | ".join(f(np.percentile(V, p)) for p in (10, 25, 50, 75, 90)) + " |")
    # ── 3.2 ──
    w("\n## 3.2. Correlación de rangos (Spearman) entre las señales, por dominio\n")
    w("Señales: (a) R-CARENCIA en recursos, F-HAMBRE en cuerpo (en vínculo no hay); (b) pérdida − ganancia del dominio; (c) el término del dominio en d² del motor, "
      "y su posición; (d) ganancia − pérdida repartidas (sumas). Con el signo tal cual: más pérdida sube (a), (b) y (c-término) y baja (c-posición) y (d).\n")
    for i, dom in enumerate(DOM):
        w(f"### {dom}\n")
        cols = ([("a", lambda x: x["carencia"])] if i == 1 else [("a", lambda x: x["hambre"])] if i == 0 else []) + \
               [("b", lambda x, i=i: x["per"][i] - x["gan"][i]), ("c-término", lambda x, i=i: x["term"][i]), ("c-posición", lambda x, i=i: x["pos"][i]), ("d", lambda x, i=i: x["sum"][i])]
        pares = [(cols[p][0], cols[q][0], p, q) for p in range(len(cols)) for q in range(p + 1, len(cols))]
        w("| grupo | " + " | ".join(f"{a} · {b}" for a, b, _, _ in pares) + " |"); w("|---|" + "---|" * len(pares))
        for g, Q in grupos:
            M = [np.array([fn(x) for x in Q]) for _, fn in cols]
            w(f"| {g} | " + " | ".join(f(spearmanr(M[p], M[q]).statistic) for _, _, p, q in pares) + " |")
        w("")
    # ── 3.3 ──
    w("## 3.3. El 20 % de decisiones en que más pesa recursos según el motor\n")
    w("«Más pesa según el motor» = el término de recursos en d² más alto; «según la suma» = la pérdida neta repartida en recursos más alta (pérdida − ganancia de "
      "compone_sumas); «según R-CARENCIA» = R-CARENCIA más alta. Cada 20 % es exacto: con empates, el orden de las decisiones decide (estable).\n")
    w("| grupo | decisiones en el 20 % del motor | también en el 20 % de la suma | también en el 20 % de R-CARENCIA | R-CARENCIA empatada en el borde |"); w("|---|---|---|---|---|")
    def top(Q, fn):
        k = int(round(0.2 * len(Q))); o = sorted(range(len(Q)), key=lambda j: -fn(Q[j])); return set(o[:k]), fn(Q[o[k - 1]])
    for g, Q in grupos:
        tm, _ = top(Q, lambda x: x["term"][1]); ts, _ = top(Q, lambda x: -x["sum"][1]); tc, borde = top(Q, lambda x: x["carencia"])
        emp = sum(1 for x in Q if x["carencia"] == borde)
        w(f"| {g} | {len(tm)} | {pc(len(tm & ts), len(tm))} | {pc(len(tm & tc), len(tm))} | {emp} decisiones con R-CARENCIA = {f(borde)} |")
    # ── 3.4 ──
    w("\n## 3.4. Cien decisiones al azar donde motor y suma más se separan en recursos\n")
    N = len(X); rm = np.argsort(np.argsort([x["term"][1] for x in X], kind="stable"), kind="stable") / N
    rs = np.argsort(np.argsort([-x["sum"][1] for x in X], kind="stable"), kind="stable") / N; sep = np.abs(rm - rs)
    corte = np.percentile(sep, 95); cand = [j for j in range(N) if sep[j] >= corte]
    rnd = random.Random(20261121); M100 = sorted(rnd.sample(cand, 100), key=lambda j: (X[j]["mundo"], X[j]["semilla"], X[j]["t"], X[j]["a"]))
    w(f"Separación = la diferencia entre el puesto (de 0 a 1) de la decisión según el término de recursos del motor y según la pérdida neta en recursos de la suma. "
      f"Las del 5 % más separado: {len(cand)} (separación ≥ {f(corte)}); se sacan 100 al azar (semilla 20261121).\n")
    on100 = Counter(k for j in M100 for k, v in X[j]["F"].items() if v > 0); onT = Counter(k for x in X for k, v in x["F"].items() if v > 0)
    w("Qué filas están encendidas (> 0) en las cien, frente a todas las decisiones de día:\n")
    w("| fila | dominio | signo | en las cien | en todas |"); w("|---|---|---|---|---|")
    for k, v in sorted(on100.items(), key=lambda kv: -kv[1]):
        w(f"| {k} | {DOM[DOMF[k]]} | {'ganancia' if k in GAN else 'pérdida'} | {pc(v, 100)} | {pc(onT[k], N)} |")
    lado = Counter("motor más alto que la suma" if rm[j] > rs[j] else "suma más alta que el motor" for j in M100)
    w("\nEn las cien: " + "; ".join(f"{k}: {v}" for k, v in lado.items()) + ".\n")
    w("Las cien, con sus filas (> 0; valores redondeados a 3 decimales):\n")
    w("| # | partida | turno | criatura | puesto motor | puesto suma | término R | pos R | ten R | suma R | filas |"); w("|---|---|---|---|---|---|---|---|---|---|---|")
    for i, j in enumerate(M100):
        x = X[j]; fl = "; ".join(f"{k} {f(v)}" for k, v in sorted(x["F"].items(), key=lambda kv: -kv[1]) if v > 0)
        w(f"| {i + 1} | {NOM[x['mundo']]} {x['semilla']} | {x['t']} | {x['a']} | {f(rm[j], 2)} | {f(rs[j], 2)} | {f(x['term'][1])} | {f(x['pos'][1])} | {f(x['ten'][1])} | {f(x['sum'][1])} | {fl} |")
    # ── 3.5 ──
    w("\n## 3.5. Decisiones con una fila de pérdida y una de ganancia por encima de 0,2 en el mismo dominio\n")
    w("| grupo | decisiones | en cuerpo | en recursos | en vínculo | en alguno |"); w("|---|---|---|---|---|---|")
    for g, Q in grupos:
        cnt = Counter()
        for x in Q:
            al = False
            for i in range(3):
                p_ = any(v > 0.2 and k not in GAN and DOMF.get(k) == i for k, v in x["F"].items()); g_ = any(v > 0.2 and k in GAN and DOMF.get(k) == i for k, v in x["F"].items())
                if p_ and g_: cnt[i] += 1; al = True
            cnt["al"] += al
        w(f"| {g} | {len(Q)} | {pc(cnt[0], len(Q))} | {pc(cnt[1], len(Q))} | {pc(cnt[2], len(Q))} | {pc(cnt['al'], len(Q))} |")
    # ── 4 ──
    w("\n## 4. La holgura relativa: decisiones de día en el 25 % más bajo de pérdida total de esa criatura\n")
    w("Pérdida total = la suma de las filas de pérdida de la foto de ahora. El umbral de cada criatura es el percentil 25 de su pérdida total en todas sus decisiones "
      "de día de la partida; «en holgura» = pérdida total ≤ ese umbral.\n")
    por = defaultdict(list)
    for x in X: por[(x["mundo"], x["semilla"], x["a"])].append(x)
    cd = []
    for key, L in por.items():
        tot = [sum(x["per"]) for x in L]; u = float(np.percentile(tot, 25))
        dias = defaultdict(Counter)
        for x, tt in zip(L, tot):
            dias[x["dia"]]["dec"] += 1
            if tt <= u: dias[x["dia"]]["hol"] += 1; dias[x["dia"]][x["acc"]] += 1
        for dia, c in sorted(dias.items()): cd.append({"mundo": key[0], "semilla": key[1], "a": key[2], "dia": dia, "umbral": u, **c})
    json.dump(cd, open(os.path.join(AQUI, "salida", "cuentas_C3_criatura_dia.json"), "w"))
    w("### Qué hace en ellas, por mundo\n")
    w("| mundo | criatura-días | decisiones de día | en holgura | quedarse | andar | trabajar | lo demás |"); w("|---|---|---|---|---|---|---|---|")
    for mu in MUNDOS + [None]:
        Q = [c for c in cd if mu is None or c["mundo"] == mu]; S = Counter()
        for c in Q: S.update({k: v for k, v in c.items() if isinstance(v, int) and k not in ("semilla", "dia")})
        w(f"| {NOM[mu] if mu else '**las diez**'} | {len(Q)} | {S['dec']} | {pc(S['hol'], S['dec'])} | " + " | ".join(pc(S[k], S['hol']) for k in ("quedarse", "andar", "trabajar", "lo_demas")) + " |")
    w("\n### Por día: decisiones en holgura por criatura viva (media) y su parte de las de día, por mundo\n")
    w("| día | " + " | ".join(NOM[m] for m in MUNDOS) + " |"); w("|---|" + "---|" * 5)
    for dia in range(40):
        cel = []
        for mu in MUNDOS:
            Q = [c for c in cd if c["mundo"] == mu and c["dia"] == dia]
            cel.append(f"{f(np.mean([c.get('hol', 0) for c in Q]), 1)} ({pc(sum(c.get('hol', 0) for c in Q), sum(c['dec'] for c in Q))})" if Q else "—")
        w(f"| {dia + 1} | " + " | ".join(cel) + " |")
    w("\n### Por día: qué hace en las de holgura (las diez partidas)\n")
    w("| día | en holgura | quedarse | andar | trabajar | lo demás |"); w("|---|---|---|---|---|---|")
    for dia in range(40):
        S = Counter()
        for c in cd:
            if c["dia"] == dia: S.update({k: v for k, v in c.items() if isinstance(v, int) and k not in ("semilla", "dia")})
        w(f"| {dia + 1} | {S['hol']} | " + " | ".join(pc(S[k], S['hol']) for k in ("quedarse", "andar", "trabajar", "lo_demas")) + " |")
    open(os.path.join(AQUI, "salida", "cuentas_C3.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[:20]))
