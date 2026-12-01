"""[P9] Prompt C2, las cuentas, sobre las diez partidas rejugadas por lanza_C2.py (partidas_C2/, idénticas a las selladas). Solo lee. Los números de vidas no
se sacan de aquí.
  A. La calma con la definición fijada en el C1: una decisión (una pareja turno-criatura de decisiones.jsonl.gz) es «en calma» si ninguna fila de pérdida de
     la foto de ahora (filas_ahora_C2: todas las filas; pérdida = no está en APETITIVAS, libro_C2.json → filas) pasa del umbral (0,05 · 0,1 · 0,2) y la bestia
     no está a la vista (balance.jsonl.gz, columna 8). Por mundo y parte del día; los ratos y lo que hace, como en el C1; al lado, la cota del C1 de estas
     mismas diez partidas (cuentas_C1_cache). Y qué fila es la más alta en las decisiones que no son de calma sin bestia a la vista.
  B. Decisiones de día (mañana y tarde): R-CURIOSIDAD-FRONTERA, F-HAMBRE y R-CARENCIA de la foto de ahora. «Hambre alta» = la columna 10 de decisiones.jsonl.gz
     (hambre > umbral_flaca, lanza_medida_v3.py:90). «Curiosidad viva» = la fila > 0; «ya apagada» = después del último turno en que la tuvo > 0 esa criatura.
  C. Lo que conoce, contado (dia_C2: self.mat por zona, self.vistas / n_arena), frente a lo reconstruido en el C1 (cuentas_C1_cache → diario, apaga).
  D. La ignorancia del cuaderno al acabar cada día (volcado → creencias → ignorancia, cuaderno_P7.py:95-97, 158-159): comida, medicina, matorral, bestia,
     dormir, la hermana (criatura:<hermana>) y una vecina (la de la casa siguiente con el mismo número: A1→B1 … D2→A2). La ignorancia es por cosa (todas sus
     situaciones); para matorral|bosque, bestia|noche y dormir|fuera, también por situación: 1 / (1 + suma de los pesos de esa situación), con el peso del
     propio cuaderno (Cuaderno.peso, con heredado_sin_olvido como en la criatura, cuerpo_valle.py:352).
  E. Del libro diario: lo que dan los matorrales (bosque, salvajes, bayas sueltas: los frutos nuevos, lanza_C2), lo que se pudre en ellos y en la despensa
     (stats.podrido_por_sitio, día a día), por tramos de cinco días; con el cuadre del mundo y frente a lo estimado en el C1.
   python3 cuentas_C2.py   -> salida/cuentas_C2.md (las tablas) y salida/cuentas_C2.json"""
import gzip, json, os, statistics as st, sys
from collections import Counter, defaultdict
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code"))
sys.path.insert(0, os.path.join(RAIZ, "cantera", "paper7"))
import cuaderno_P7 as CU
CFGV = json.load(open(os.path.join(RAIZ, "valle", "config_valle.json"), encoding="utf-8"))
DT = CFGV["dia"]["turnos"]; FASES = [(n, int(k)) for n, k in CFGV["dia"]["fases"]]
CARP = os.path.join(AQUI, "partidas_C2"); C1 = os.path.join(AQUI, "cuentas_C1_cache")
MUNDOS = ["abundancia+sabores", "normal+sabores", "sequia+sabores", "sequia_dura+sabores", "bestias_crian+sabores"]
NOM = {"abundancia+sabores": "abundancia", "normal+sabores": "normal", "sequia+sabores": "sequía", "sequia_dura+sabores": "sequía dura", "bestias_crian+sabores": "bestias que crían"}
SEM = (30161, 30162); UMB = (0.05, 0.1, 0.2); FRONT = "R-CURIOSIDAD-FRONTERA"
ACC = {"quedarse": "quedarse", "mover": "andar", "trabajar": "trabajar", "dormir": "dormir"}
OBJ = ("comida", "medicina", "matorral", "bestia", "dormir")
SIT = (("matorral", "bosque"), ("bestia", "noche"), ("dormir", "fuera"))


def fase_de(t):
    r = t % DT; a = 0
    for n, k in FASES:
        if r < a + k: return n
        a += k
    return FASES[-1][0]


def gz(p):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        for l in f: yield json.loads(l)


def vecina(a): casas = "ABCD"; return casas[(casas.index(a[0]) + 1) % 4] + a[1]
def hermana(a): return a[0] + ("2" if a[1] == "1" else "1")


def una(mu, s):
    n = f"RG69rvoz_{mu}_s{s}_d40"; d = os.path.join(CARP, n); lib = json.load(open(os.path.join(d, "libro_C2.json")))
    GAN = {k for k, v in lib["filas"].items() if v["ganancia"] or k.startswith("G-")}
    dec = {}
    for r in gz(os.path.join(d, "decisiones.jsonl.gz")): dec.setdefault((r[0], r[1]), r[9])           # hambre > umbral_flaca
    bv = {r["t"]: {a: v[7] for a, v in r["c"].items()} for r in gz(os.path.join(d, "balance.jsonl.gz"))}
    acc = {}; muertas = set()
    for L in gz(os.path.join(d, "mundo.jsonl.gz")):
        acc[L["turno"]] = {a: v.get("accion") for a, v in L["agentes"].items() if not (v.get("cuerpo") or {}).get("muerta")}
    fa = {r["t"]: r["c"] for r in gz(os.path.join(d, "filas_ahora_C2.jsonl.gz"))}
    ult_front = {}
    for t, c in fa.items():
        for a, F in c.items():
            if F.get(FRONT, 0) > 0: ult_front[a] = max(ult_front.get(a, -1), t)
    # A
    PASA = {u: Counter() for u in UMB}; NDEC = Counter()
    A = {u: defaultdict(Counter) for u in UMB}; rato = {u: {} for u in UMB}; ratos = {u: defaultdict(list) for u in UMB}; rompe = defaultdict(Counter)
    B = defaultdict(float); Bv = defaultdict(list)
    for (t, a), flaca in sorted(dec.items()):
        F = (fa.get(t) or {}).get(a); b = (bv.get(t) or {}).get(a); fz = fase_de(t)
        if F is None or b is None: continue
        per = {k: v for k, v in F.items() if k not in GAN}; mx = max(per.values(), default=0.0); NDEC[fz] += 1
        for u in UMB:
            for k, v in per.items():
                if v > u: PASA[u][k] += 1
        PASA[0.1]["_bestia"] += bool(b)
        for u in UMB:
            C = A[u][fz]; C["dec"] += 1; en = mx <= u and not b
            if en:
                C["calma"] += 1; C["acc_" + ACC.get((acc.get(t) or {}).get(a), "lo_demas")] += 1
                r_ = rato[u].get(a)
                if r_ and r_[1] == t - 1: rato[u][a] = (r_[0], t, r_[2])
                else:
                    if r_: ratos[u][r_[2]].append(r_[1] - r_[0] + 1)
                    rato[u][a] = (t, t, fz)
            elif u == 0.1 and not b: rompe[fz][max(per, key=per.get)] += 1
        if fz in ("mañana", "tarde"):
            fr = F.get(FRONT, 0.0); viva = fr > 0; apag = t > ult_front.get(a, -1)
            B["dec"] += 1; B["viva"] += viva; B["flaca"] += flaca; B["viva_flaca"] += viva and flaca; B["apagada"] += apag; B["apagada_flaca"] += apag and flaca
            B["viva_ni"] += viva and not flaca
            if viva: Bv["front"].append(fr); Bv["hambre_v"].append(F.get("F-HAMBRE", 0.0)); Bv["carencia_v"].append(F.get("R-CARENCIA", 0.0))
            if viva and flaca: Bv["front_f"].append(fr); Bv["hambre_vf"].append(F.get("F-HAMBRE", 0.0)); Bv["carencia_vf"].append(F.get("R-CARENCIA", 0.0))
            if apag and flaca: Bv["hambre_af"].append(F.get("F-HAMBRE", 0.0)); Bv["carencia_af"].append(F.get("R-CARENCIA", 0.0))
    for u in UMB:
        for a, r_ in rato[u].items(): ratos[u][r_[2]].append(r_[1] - r_[0] + 1)
    elegida = Counter(); fr_el = []
    for r in gz(os.path.join(d, "decisiones_C2.jsonl.gz")):
        if fase_de(r[0]) in ("mañana", "tarde"): v = r[7].get(FRONT, 0.0); fr_el.append(v); elegida["con_frontera"] += v > 0; elegida["n"] += 1
    # C y D
    c1 = json.load(open(os.path.join(C1, n + ".json"))); c1d = {x["dia"]: x["c"] for x in c1["diario"]}
    Cc = []; Dd = []
    for x in gz(os.path.join(d, "dia_C2.jsonl.gz")):
        dia = x["dia"]
        for a, v in x["c"].items():
            m = Counter(z[2] for z in v["mat"]); rc = (c1d.get(dia) or {}).get(a)
            Cc.append({"dia": dia, "a": a, "bosque": m["bosque"], "salvaje": m["salvaje"], "visto": v["vistas"] / v["n_arena"], "todo": len(v["mat"]),
                       "r_bosque": rc and rc["bosque"], "r_salvaje": rc and rc["salvaje"], "r_visto": rc and rc["visto"], "r_todo": rc and rc["mat_todo"]})
            V = v["volcado"]; cr = V["creencias"]; cu = CU.Cuaderno(a); cu.heredado_sin_olvido = True; cu.dia = V["dia"]; cu.objetos = V["objetos"]; da = cu.dia_actual()
            fila = {"dia": dia, "a": a}
            for o in OBJ: fila[o] = (cr.get(o) or {}).get("ignorancia")
            for nm, x_ in (("hermana", hermana(a)), ("vecina", vecina(a))): fila[nm] = (cr.get("criatura:" + x_) or {}).get("ignorancia")
            for o, s_ in SIT:
                rec = ((V["objetos"].get(o) or {}).get("situaciones") or {}).get(s_)
                fila[o + "|" + s_] = (CU.PESO_NEUTRO / (CU.PESO_NEUTRO + sum(cu.peso(r, da) for r in rec))) if rec else None
            Dd.append(fila)
    apaga2 = {a: (t + 1) for a, t in ult_front.items()}                         # el primer turno con la frontera a 0 para siempre
    # E
    E = []; pps = {}; prev = {}
    for x in gz(os.path.join(d, "dia_C2.jsonl.gz")):
        p = x["podrido_por_sitio"]; pps[x["dia"]] = {k: p.get(k, 0) - prev.get(k, 0) for k in set(p) | set(prev)}; prev = p
    ev_h = Counter(); ev_a = Counter(); ev_b = Counter()
    for L in gz(os.path.join(d, "mundo.jsonl.gz")):
        di = L["turno"] // DT
        for e in L.get("eventos") or []:
            if "da_fruto" in e: ev_h[di] += e.get("frutos", 0)
            if "arbol_aparece" in e: ev_a[di] += e["frutos"]
    for row in lib["cuadre"]:
        di = row["dia"]; cm = row["comida"]; md = lib["matorrales_dan"].get(str(di)) or {}
        E.append({"dia": di, "aparece": cm.get("aparece", 0), "huerto": ev_h[di], "arbol": ev_a[di], "mat_bosque": md.get("bosque", 0), "mat_salvaje": md.get("salvaje", 0),
                  "sueltas": md.get("sueltas", 0), "comido": cm.get("comido", 0), "podrido": cm.get("podrido", 0), "comido_bestia": cm.get("comido_bestia", 0),
                  "cuadra": cm.get("cuadra"), "inicio": cm.get("inicio"), "fin": cm.get("fin"), "sitios": pps.get(di, {})})
    return {"pasa": {str(u): dict(PASA[u]) for u in UMB}, "ndec": sum(NDEC.values()), "id": n, "mundo": mu, "semilla": s, "A": {str(u): {f: dict(c) for f, c in A[u].items()} for u in UMB}, "ratos": {str(u): dict(ratos[u]) for u in UMB},
            "rompe": {f: dict(c) for f, c in rompe.items()}, "B": dict(B), "Bv": dict(Bv), "elegida": dict(elegida), "fr_el": fr_el, "C": Cc, "D": Dd,
            "apaga": apaga2, "apaga_c1": c1["apaga"], "c1": {"calma": c1["calma"], "ratos": c1["ratos"], "tramos": c1["tramos"]}, "E": E, "almacen_fin_dia": lib["stats"].get("almacen_fin_dia")}


def f(x, n=1): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def pc(a, b): return f(100.0 * a / b) + " %" if b else "—"
def m(L): L = [x for x in L if x is not None]; return st.mean(L) if L else None


if __name__ == "__main__":
    P = [una(mu, s) for mu in MUNDOS for s in SEM]; out = []; w = out.append
    FZ = [n for n, _ in FASES]
    # ── A ──
    w("## A. La calma con la definición del C1 (todas las filas de pérdida de la foto de ahora y la bestia)\n")
    for u in ("0.05", "0.1", "0.2"):
        w(f"### Umbral {u.replace('.', ',')}\n")
        w("| mundo | parte del día | decisiones (2 partidas) | en calma | cota del C1 (mismas partidas) | diferencia (puntos) | ratos | dura de media | mediana | el más largo | quedarse | andar | trabajar | dormir | lo demás |")
        w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for mu in MUNDOS:
            Q = [p for p in P if p["mundo"] == mu]
            for fz in FZ:
                C = Counter(); K = Counter(); R = []
                for p in Q: C.update(p["A"][u].get(fz) or {}); K.update(p["c1"]["calma"][u].get(fz) or {}); R += p["ratos"][u].get(fz) or []
                a1 = 100 * C["calma"] / C["dec"] if C["dec"] else 0; a0 = 100 * K["calma"] / K["dec"] if K["dec"] else 0
                w(f"| {NOM[mu]} | {fz} | {C['dec']} | {pc(C['calma'], C['dec'])} | {pc(K['calma'], K['dec'])} | {f(a1 - a0)} | {len(R)} | {f(m(R))} | {f(st.median(R), 0) if R else '—'} | {max(R) if R else '—'} | "
                  + " | ".join(pc(C['acc_' + k], C['calma']) for k in ("quedarse", "andar", "trabajar", "dormir", "lo_demas")) + " |")
        w("")
    w("### Qué fila es la más alta cuando no hay calma (umbral 0,1, sin la bestia a la vista), las diez partidas\n")
    w("| parte del día | decisiones sin calma | fila más alta (las cinco más frecuentes, con su parte) |"); w("|---|---|---|")
    for fz in FZ:
        R = Counter()
        for p in P: R.update(p["rompe"].get(fz) or {})
        n = sum(R.values()); w(f"| {fz} | {n} | " + "; ".join(f"{k} {pc(v, n)}" for k, v in R.most_common(5)) + " |")
    w("\n### Cada fila de pérdida: en qué parte de las decisiones pasa del umbral (las diez partidas, todas las partes del día)\n")
    N = sum(p["ndec"] for p in P); T_ = {u: Counter() for u in ("0.05", "0.1", "0.2")}
    for p in P:
        for u in T_: T_[u].update(p["pasa"][u])
    w("| fila | > 0,05 | > 0,1 | > 0,2 |"); w("|---|---|---|---|")
    for k, _ in T_["0.05"].most_common():
        if k.startswith("_"): continue
        w(f"| {k} | {pc(T_['0.05'][k], N)} | {pc(T_['0.1'][k], N)} | {pc(T_['0.2'][k], N)} |")
    w(f"\nLa bestia a la vista: {pc(T_['0.1']['_bestia'], N)} de las decisiones. Decisiones: {N}.")
    # ── B ──
    w("\n## B. De día: la curiosidad de la frontera, el hambre y la comida que le falta (foto de ahora)\n")
    w("| mundo | decisiones de día | curiosidad viva | hambre alta | viva con hambre alta | hambre alta con la curiosidad ya apagada | viva sin hambre alta | frontera media (viva) | F-HAMBRE media (viva) | R-CARENCIA media (viva) | F-HAMBRE media (hambre alta, apagada) | R-CARENCIA media (hambre alta, apagada) | elegidas con frontera en su foto |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for mu in MUNDOS + [None]:
        Q = [p for p in P if mu is None or p["mundo"] == mu]; B = Counter(); V = defaultdict(list); El = Counter()
        for p in Q:
            B.update(p["B"]); El.update(p["elegida"])
            for k, L in p["Bv"].items(): V[k] += L
        w(f"| {NOM[mu] if mu else '**las diez**'} | {int(B["dec"])} | {pc(B['viva'], B['dec'])} | {pc(B['flaca'], B['dec'])} | {int(B['viva_flaca'])} ({pc(B['viva_flaca'], B['dec'])}) | {int(B['apagada_flaca'])} ({pc(B['apagada_flaca'], B['dec'])}) | {int(B['viva_ni'])} | "
          f"{f(m(V['front']), 4)} | {f(m(V['hambre_v']), 3)} | {f(m(V['carencia_v']), 3)} | {f(m(V['hambre_af']), 3)} | {f(m(V['carencia_af']), 3)} | {pc(El['con_frontera'], El['n'])} |")
    w("\nCon hambre alta y la curiosidad viva a la vez (las diez): frontera media " + f(m([x for p in P for x in p['Bv'].get('front_f', [])]), 4)
      + ", F-HAMBRE media " + f(m([x for p in P for x in p['Bv'].get('hambre_vf', [])]), 3) + ", R-CARENCIA media " + f(m([x for p in P for x in p['Bv'].get('carencia_vf', [])]), 3) + ".\n")
    # ── C ──
    w("## C. Lo que conoce, contado, frente a lo reconstruido en el C1 (las diez partidas, media por criatura viva al acabar el día)\n")
    w("| día | bosque contado | reconstruido | diferencia mayor | salvajes contados | reconstruidos | diferencia mayor | visto contado | reconstruido | diferencia mayor (puntos) | self.mat entero contado | reconstruido |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for dia in range(40):
        X = [c for p in P for c in p["C"] if c["dia"] == dia and c["r_bosque"] is not None]
        if not X: continue
        dm = lambda k: max(abs(c[k] - c["r_" + k]) for c in X)
        w(f"| {dia + 1} | {f(m([c['bosque'] for c in X]), 2)} | {f(m([c['r_bosque'] for c in X]), 2)} | {dm('bosque')} | {f(m([c['salvaje'] for c in X]), 2)} | {f(m([c['r_salvaje'] for c in X]), 2)} | {dm('salvaje')} | "
          f"{f(100 * m([c['visto'] for c in X]), 2)} % | {f(100 * m([c['r_visto'] for c in X]), 2)} % | {f(100 * dm('visto'), 2)} | {f(m([c['todo'] for c in X]), 2)} | {f(m([c['r_todo'] for c in X]), 2)} |")
    iguales = sum(1 for c in (c for p in P for c in p["C"]) if c["r_bosque"] is not None and (c["bosque"], c["salvaje"], c["todo"]) == (c["r_bosque"], c["r_salvaje"], c["r_todo"]) and abs(c["visto"] - c["r_visto"]) < 1e-12)
    tot = sum(1 for p in P for c in p["C"] if c["r_bosque"] is not None)
    w(f"\nCriatura-días con todo igual (matorrales del bosque, salvajes, self.mat entero y casillas vistas): {iguales} de {tot}.\n")
    w("Qué turno se apaga R-CURIOSIDAD-FRONTERA (el primero con la fila a 0 para siempre en la foto de ahora) frente al reconstruido en el C1:\n")
    w("| partida | criaturas | iguales | diferencia media (turnos) | la mayor |"); w("|---|---|---|---|---|")
    for p in P:
        Dl = [p["apaga"][a] - p["apaga_c1"][a] for a in p["apaga"] if a in p["apaga_c1"]]
        w(f"| {NOM[p['mundo']]} {p['semilla']} | {len(Dl)} | {sum(1 for x in Dl if x == 0)} | {f(m(Dl))} | {max(Dl, key=abs) if Dl else '—'} |")
    # ── D ──
    w("\n## D. La ignorancia del cuaderno al acabar cada día (media por criatura viva, las diez partidas)\n")
    cols = list(OBJ) + ["hermana", "vecina"] + [o + "|" + s_ for o, s_ in SIT]
    w("| día | " + " | ".join(cols) + " |"); w("|---|" + "---|" * len(cols))
    for dia in range(40):
        X = [x for p in P for x in p["D"] if x["dia"] == dia]
        w(f"| {dia + 1} | " + " | ".join(f(m([x[k] for x in X]), 3) for k in cols) + " |")
    w("\n(«—» = ninguna criatura tiene aún esa cosa en el cuaderno. La hermana y la vecina salen solo mientras viven las dos y están en su cuaderno.)\n")
    # ── E ──
    w("## E. El libro diario de la comida, por tramos de cinco días (media de las dos partidas de cada mundo)\n")
    w("| mundo | días | aparece (todo) | huerto | árbol | matorrales del bosque dan | salvajes dan | bayas sueltas | se pudre en matorrales del bosque | en salvajes | en la despensa | en la planta | en la bolsa | en el suelo | otros sitios | se pudre (todo) | se come | se come la bestia | ¿cuadra cada día? |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    cuad_mal = 0; cuenta_mal = 0
    for mu in MUNDOS:
        Q = [p for p in P if p["mundo"] == mu]
        for k in range(8):
            S = defaultdict(float); ok = True
            for p in Q:
                for x in p["E"]:
                    if x["dia"] // 5 != k: continue
                    for c in ("aparece", "huerto", "arbol", "mat_bosque", "mat_salvaje", "sueltas", "podrido", "comido", "comido_bestia"): S[c] += x[c] / len(Q)
                    st_ = x["sitios"]
                    for kk, v in st_.items():
                        if not kk.startswith("comida:"): continue
                        sit = kk[7:]; key = {"matorral_bosque": "p_mb", "matorral_salvaje": "p_ms", "despensa": "p_desp", "planta": "p_pl", "bolsa": "p_bol"}.get(sit, "p_suelo" if sit.startswith("suelo") else "p_otro")
                        S[key] += v / len(Q)
                    ok = ok and bool(x["cuadra"]); cuad_mal += not x["cuadra"]
                    extra = x["aparece"] - x["huerto"] - x["arbol"] - x["mat_bosque"] - x["mat_salvaje"] - x["sueltas"] - (48 if x["dia"] == 0 else 0)
                    cuenta_mal += extra != 0
            S["p_sin_sitio"] = S["podrido"] - sum(S[c] for c in ("p_mb", "p_ms", "p_desp", "p_pl", "p_bol", "p_suelo", "p_otro"))
            w(f"| {NOM[mu]} | {5 * k + 1}-{5 * k + 5} | " + " | ".join(f(S[c]) for c in ("aparece", "huerto", "arbol", "mat_bosque", "mat_salvaje", "sueltas", "p_mb", "p_ms", "p_desp", "p_pl", "p_bol", "p_suelo"))
              + f" | {f(S['p_otro'] + S['p_sin_sitio'])} | {f(S['podrido'])} | {f(S['comido'])} | {f(S['comido_bestia'])} | {'sí' if ok else 'no'} |")
    w(f"\nDías en que el cuadre del mundo no cuadra: {cuad_mal}. Días en que «aparece» no es huerto + árbol + matorrales + bayas sueltas (+ 48 del almacén el día 1): {cuenta_mal}.")
    w("«Otros sitios» incluye la fruta del árbol que se pierde al irse (el mundo la cuenta como podrida sin sitio, mundo.py:414).\n")
    w("### Frente a lo estimado en el C1, estas mismas diez partidas (suma de las diez, por tramo)\n")
    w("| días | matorrales: lo que dan menos lo que se pudre en ellos (libro) | lo mismo, estimado en el C1 (neto) | podrido en la planta (libro) | (C1) | podrido en la bolsa (libro) | (C1, reconstruido) |")
    w("|---|---|---|---|---|---|---|")
    for k in range(8):
        lib_net = sum(x["mat_bosque"] + x["mat_salvaje"] - x["sitios"].get("comida:matorral_bosque", 0) - x["sitios"].get("comida:matorral_salvaje", 0) for p in P for x in p["E"] if x["dia"] // 5 == k)
        c1_net = sum(p["c1"]["tramos"][k].get("matorral_neto", 0) for p in P)
        lpl = sum(x["sitios"].get("comida:planta", 0) for p in P for x in p["E"] if x["dia"] // 5 == k); cpl = sum(p["c1"]["tramos"][k].get("podrido_planta", 0) for p in P)
        lbo = sum(x["sitios"].get("comida:bolsa", 0) for p in P for x in p["E"] if x["dia"] // 5 == k); cbo = sum(p["c1"]["tramos"][k].get("podrido_bolsa", 0) for p in P)
        w(f"| {5 * k + 1}-{5 * k + 5} | {lib_net} | {f(c1_net, 0)} | {lpl} | {f(cpl, 0)} | {lbo} | {f(cbo, 0)} |")
    w("\nLos tramos del C1 son ventanas de turnos (2000k, 2000(k+1)]; los del libro, días enteros: el borde se mueve un turno.\n")
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    open(os.path.join(AQUI, "salida", "cuentas_C2.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    json.dump([{k: v for k, v in p.items() if k not in ("C", "D", "fr_el", "Bv")} for p in P], open(os.path.join(AQUI, "salida", "cuentas_C2.json"), "w"), default=str)
    print("\n".join(out[:30]))
