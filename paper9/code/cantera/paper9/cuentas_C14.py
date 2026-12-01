"""[P9] Prompt C14: a dónde van los viajes de más. Solo cuentas sobre las partidas ya jugadas: A, B y D del C7 (partidas_C7/), H1, H2 y K del C13
(partidas_C13/), 50 de cada una. No se juega nada. Diferencias emparejadas por partida con el intervalo del ocho (evalua_experimento_v5.boot): H2 − B,
H2 − H1, H1 − B y K − D.
  A. El árbol dulce, por partida: criaturas que lo ven, que cogen fruta y cuánta fruta (de las cachés de cuentas_C13, que usa cuentas_C12), y en cuántas
     partidas lo ve alguna.
  B. Los viajes de mirar (dec_C7: de una decisión de día de ir a mirar a la decisión siguiente; los que no se cierran no cuentan), de B, H1, H2, D y K: zona,
     turnos y casillas vistas por primera vez en el viaje (del turno siguiente al de salir al de la decisión siguiente, incluido). LO QUE VE, del registro del
     mundo: cada turno, el cuadrado de radio la vista de esa parte del día, dentro del valle (valle/mundo.py:166 y :1118-1124), desde la casilla del turno
     anterior (como cuentas_C9). COMPROBACIÓN: las casillas vistas así al acabar cada día frente a las de la criatura (dia_C7, len(self.vistas)).
     LA ILUSIÓN AL SALIR: la amenaza no está guardada en B y D (dec_C7 guarda N, el motivo y el nuevo, no la amenaza). Así que hay dos cuentas:
       - «a cero, sabido» (todas): el nuevo de la opción elegida es 0, o la cautela la quita (la bestia a la vista y la foto más cerca de ella): la ilusión es 0
         sea cual sea la amenaza. No cuenta las que son 0 porque la amenaza vale 1;
       - «a cero, exacto» (H1, H2, K): la ilusión guardada por la propia criatura (v4_C13.json.gz, v4_dec), con la amenaza.
     LA LECTURA FIJADA se hace con la primera, la única que existe en B y en H2.
     En H2 y K: de los viajes con la ilusión a cero (exacto), cuántos llevaban alivio de la desilusión (la desilusión al salir > 0: el alivio es ella × la
     confianza, que nunca es 0), y su racha al salir.
  C. En H2 y K, la desilusión sumada y la racha de v4_serie (cada 20 turnos): en los de mañana y tarde con la criatura viva y despierta (registro del mundo),
     la parte con la desilusión > 0, > 0,10 y en el tope (≥ 0,15 − 10⁻⁹), en los días 1 a 10 y 11 a 40. Y la racha al salir de viaje (v4_dec).
  D. Matorrales salvajes conocidos y parte del mapa vista los días 20 y 40 (dia_C7, como cuentas_C7); primeras vistas de fruta por criatura (como
     cuentas_C13), en viaje y fuera; viajes de mirar por criatura en los días 1 a 10 y 11 a 40 (por el turno de salida).
   python3 cuentas_C14.py -> salida/cuentas_C14.md y salida/cuentas_C14.json"""
import gzip, json, os, statistics as st, sys
from bisect import bisect_right
from collections import Counter, defaultdict
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import cuentas_C13 as K13
K7, EV, NJ, ruta = K13.K7, K13.EV, K13.NJ, K13.ruta
A_, B_, D_, H1, H2, K_ = K13.A_, K13.B_, K13.D_, K13.H1, K13.H2, K13.K_
MUNDOS, NOM, SEM, DIA, VF = K13.MUNDOS, K13.NOM, K13.SEM, K13.DIA, K13.VF
VIAJ = (B_, H1, H2, D_, K_); PARES = ((H2, B_), (H2, H1), (H1, B_), (K_, D_)); TOPE = 0.15; NACER = 1


def una(x):
    v, mu, s = x; d = ruta(v, mu, s); cache = os.path.join(d, "cuentas_C14.json")
    if os.path.exists(cache): return json.load(open(cache))
    c13 = json.load(open(os.path.join(d, "cuentas_C13.json"))); out = {"v": v, "mu": mu, "s": s}
    out["arbol_ven"] = len(c13["arbol_ve"]); out["arbol_cogen"] = len(c13["arbol_coge"]); out["arbol_fruta"] = sum(c13["arbol_coge"].values())
    if v == A_: return out
    mp = json.load(open(os.path.join(d, "mapa_C7.json"))); W, H = mp["ancho"], mp["alto"]
    lineas = list(K7.gz(os.path.join(d, "mundo.jsonl.gz"))); snaps = [i for i, L in enumerate(lineas) if "objetos" in L]
    vis = defaultdict(set); nuevas = defaultdict(dict); fv = defaultdict(set); SIG = defaultdict(list); EST = {}; prev = None; chk = [0, 0, 0]
    dias = {o["dia"]: o["c"] for o in K7.gz(os.path.join(d, "dia_C7.jsonl.gz"))}
    for i, L in enumerate(lineas):
        t = L["turno"]; r = VF[L["fase"]]; src = prev if prev is not None else L
        for a, g in L["agentes"].items(): EST[(t, a)] = (L["fase"], g["cuerpo"]["muerta"], bool(g["cuerpo"].get("dormida")))
        k = bisect_right(snaps, i - 1) - 1 if prev is not None else -1
        F0 = {(m[0], m[1]) for m in lineas[snaps[k]]["objetos"]["matorrales"] if m[3] != "arbol" and m[2] > 0} if k >= 0 else set()
        if prev is not None: F0 |= {(a_[0], a_[1]) for a_ in (prev.get("arboles") or []) if a_[2]}
        for a, g in src["agentes"].items():
            if g["cuerpo"]["muerta"] or L["agentes"][a]["cuerpo"]["muerta"]: continue
            x0, y0 = g["pos"]; S = vis[a]; n = 0
            for y in range(max(1, y0 - r), min(H, y0 + r) + 1):
                for x_ in range(max(1, x0 - r), min(W, x0 + r) + 1):
                    if (x_, y) not in S: S.add((x_, y)); n += 1
            if n and t > NACER: nuevas[a][t] = n
            if prev is not None:                                                  # (las primeras vistas de fruta, como cuentas_C13.insiste)
                nf = [q for q in F0 if q not in fv[a] and max(abs(q[0] - x0), abs(q[1] - y0)) <= r]
                if nf:
                    fv[a].update(nf)
                    if t > NACER: SIG[a].append((t, L["fase"] in K7.DIA_F))
        if (t + 1) % DIA == 0 and t // DIA in dias:
            for a, c in dias[t // DIA].items(): chk[0] += 1; chk[1] += c["vistas"] == len(vis.get(a, ())); chk[2] += abs(c["vistas"] - len(vis.get(a, ())))
        prev = L
    out["comprueba_vistas"] = chk
    # los viajes
    DEC = defaultdict(list)
    for o in K7.gz(os.path.join(d, "dec_C7.jsonl.gz")): DEC[o[1]].append(o)
    P4 = {}
    p4 = os.path.join(d, "v4_C13.json.gz")
    if os.path.exists(p4):
        for a, z in json.load(gzip.open(p4, "rt", encoding="utf-8")).items():
            for x in z["dec"]: P4[(a, x["t"])] = x
    V = []
    for a, DL in DEC.items():
        DL.sort(key=lambda o: o[0]); sig_t = [u for u, _ in SIG.get(a, [])]
        for j, o in enumerate(DL):
            if not (o[2] in K7.DIA_F and o[3] in K7.MIRA) or j + 1 >= len(DL): continue
            t0, t1 = o[0], DL[j + 1][0]; nv = sum(n for u, n in nuevas[a].items() if t0 < u <= t1)
            cero_sabido = (o[10] is not None and o[10] == 0) or (o[5] and o[6])
            e = {"a": a, "t0": t0, "zona": o[4], "turnos": t1 - t0, "nuevas": nv, "fruta": any(t0 < u <= t1 for u in sig_t), "cero_sabido": bool(cero_sabido)}
            x4 = P4.get((a, t0))
            if x4 is not None: e.update(il=x4["ilusion"], D=x4["D"], racha=x4["racha"], conf=x4["conf"], am=x4["am"])
            V.append(e)
    out["viajes"] = V; out["n0"] = len(lineas[0]["agentes"])
    # fruta en viaje y fuera
    tr = defaultdict(list)
    for e in V: tr[e["a"]].append((e["t0"], e["t0"] + e["turnos"]))
    enV = fuera = 0
    for a, S in SIG.items():
        for u, _ in S:
            if any(t0 < u <= t1 for t0, t1 in tr.get(a, [])): enV += 1
            else: fuera += 1
    out["fruta_en_viaje"], out["fruta_fuera"] = enV / out["n0"], fuera / out["n0"]
    # días 20 y 40
    for k in (20, 40):
        c = dias.get(k - 1) or {}
        out[f"mat_salvaje_{k}"] = st.mean(y["mat"]["salvaje"] for y in c.values()) if c else None
        out[f"vista_{k}"] = st.mean(y["vistas"] / y["n_arena"] for y in c.values()) if c else None
    # C: la serie
    if os.path.exists(p4) and v in (H2, K_):
        C = {"1-10": [0, 0, 0, 0], "11-40": [0, 0, 0, 0]}
        for a, z in json.load(gzip.open(p4, "rt", encoding="utf-8")).items():
            for t, Ds, rr in z["serie"]:
                fz, muerta, dorm = EST.get((t, a), (None, True, True))
                if muerta or dorm or fz not in K7.DIA_F: continue
                g_ = "1-10" if t // DIA + 1 <= 10 else "11-40"; C[g_][0] += 1; C[g_][1] += Ds > 0; C[g_][2] += Ds > 0.10; C[g_][3] += Ds >= TOPE - 1e-9
        out["serie"] = C
    json.dump(out, open(cache, "w"), ensure_ascii=False)
    return out


def por_cri(r, filtro): return sum(1 for e in r["viajes"] if filtro(e)) / r["n0"]


def f(x, n=2): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def fb(b, n=2): return "—" if not b["n"] else f"{K7.f(b['media'], n)} [{K7.f(b['lo'], n)}, {K7.f(b['hi'], n)}]" + ("" if b["n"] == 50 else f" ({b['n']})")
def m_(L, n=2): L = [x for x in L if x is not None]; return f(st.mean(L), n) if L else "—"
def cuart(L, n=1):
    L = sorted(L)
    if not L: return "—"
    q = st.quantiles(L, n=4, method="inclusive") if len(L) > 1 else [L[0]] * 3
    return f"{f(st.mean(L), n)} · {f(q[0], n)}, {f(q[1], n)}, {f(q[2], n)}"


if __name__ == "__main__":
    T = [(v, mu, s) for v in (A_,) + VIAJ for mu in MUNDOS for s in SEM]
    with Pool(8) as p: R = p.map(una, T)
    G = {(r["v"], r["mu"], r["s"]): r for r in R}; out = []; w = out.append; J = {}
    def val(v, mu, s, k):
        r = G.get((v, mu, s)); return None if r is None else (k(r) if callable(k) else r.get(k))
    def pares(a, b, mus, k): return [val(a, mu, s, k) - val(b, mu, s, k) for mu in mus for s in SEM if val(a, mu, s, k) is not None and val(b, mu, s, k) is not None]
    def tabla(k, titulo, n=2, jug=VIAJ, nota=None):
        w(f"\n#### {titulo}\n")
        if nota: w(nota + "\n")
        w("| mundo | " + " | ".join(NJ[v] for v in jug) + " | " + " | ".join(f"{NJ[a]} − {NJ[b]}" for a, b in PARES) + " |"); w("|---|" + "---|" * (len(jug) + len(PARES)))
        for g, mus in [(NOM[mu], (mu,)) for mu in MUNDOS] + [("**las cinco**", MUNDOS)]:
            w(f"| {g} | " + " | ".join(m_([val(v, mu, s, k) for mu in mus for s in SEM], n) for v in jug) + " | " + " | ".join(fb(EV.boot(pares(a, b, mus, k)), n) for a, b in PARES) + " |")
        J[titulo] = {f"{NJ[a]}-{NJ[b]}": EV.boot(pares(a, b, MUNDOS, k)) for a, b in PARES}
    ck = [sum(r["comprueba_vistas"][i] for r in R if "comprueba_vistas" in r) for i in range(3)]
    w(f"Partidas leídas: {len(R)} (50 de cada una: A, B, H1, H2, D, K).\n")
    w(f"Comprobación de lo que ve: las casillas vistas, rehechas del registro, frente a las de la criatura al acabar cada día: {ck[1]} de {ck[0]} criaturas-día iguales; en las demás, una diferencia media de {f(ck[2] / max(1, ck[0] - ck[1]), 1)} casillas.\n")
    # ── la lectura fijada ──
    b = EV.boot(pares(H2, B_, MUNDOS, lambda r: por_cri(r, lambda e: e["cero_sabido"]))); ok = b["n"] == 50 and b["media"] >= 1.6 and b["lo"] > 0
    w("## La lectura fijada\n")
    w(f"Viajes que salen con la ilusión a cero, por criatura (a cero sabido: el nuevo es 0 o la cautela la quita), H2 − B: **{fb(b)}**. "
      f"**{'Vale 1,6 o más con el intervalo entero por encima de cero.' if ok else 'No vale 1,6 o más con el intervalo entero por encima de cero.'}**\n")
    J["lectura"] = {"H2-B": b, "cumple": ok}
    # ── A ──
    w("## Parte A. El árbol dulce, por partida\n")
    jA = (A_,) + VIAJ
    for k, t_ in (("arbol_ven", "Criaturas que ven el árbol (por partida)"), ("arbol_cogen", "Criaturas que cogen fruta del árbol (por partida)"), ("arbol_fruta", "Fruta cogida del árbol (por partida)")): tabla(k, t_, 2, jA)
    w("\nPartidas en que alguna criatura ve el árbol (de 50): " + "; ".join(f"{NJ[v]} {sum(1 for r in R if r['v'] == v and r['arbol_ven'] > 0)}" for v in jA) + ".\n")
    # ── B ──
    w("## Parte B. A dónde van los viajes\n")
    tabla(lambda r: por_cri(r, lambda e: e["cero_sabido"]), "Viajes que salen con la ilusión a cero, sabido (nuevo 0 o cautela), por criatura")
    tabla(lambda r: por_cri(r, lambda e: e.get("il") == 0) if any("il" in e for e in r["viajes"]) else None, "Viajes que salen con la ilusión a cero, exacto (con la amenaza; solo H1, H2 y K), por criatura")
    tabla(lambda r: por_cri(r, lambda e: e["nuevas"] == 0), "Viajes que no ven ninguna casilla nueva, por criatura")
    tabla(lambda r: st.mean(e["nuevas"] for e in r["viajes"]) if r["viajes"] else None, "Casillas nuevas por viaje (media por partida)")
    w("\nCasillas nuevas por viaje, todos los viajes juntos (media · cuartiles 1.º, mediana, 3.º): " + "; ".join(f"{NJ[v]} {cuart([e['nuevas'] for r in R if r['v'] == v for e in r['viajes']])}" for v in VIAJ) + ".\n")
    tabla(lambda r: sum(e["nuevas"] for e in r["viajes"]) / r["n0"], "Casillas nuevas vistas en total en viajes de mirar, por criatura", 1)
    tabla(lambda r: st.mean(e["turnos"] for e in r["viajes"]) if r["viajes"] else None, "Turnos que dura un viaje (media por partida)", 1)
    for z in ("salvaje", "bosque"): tabla(lambda r, z=z: por_cri(r, lambda e: e["zona"] == z), f"Viajes a la zona {z} por criatura" if z == "salvaje" else "Viajes al bosque por criatura")
    w("\n#### H2 y K: los viajes que salen con la ilusión a cero (exacto)\n")
    w("| criatura | viajes con la ilusión a cero | de ellos, con alivio de la desilusión > 0 | su racha al salir (cuántos con 0, 1, 2, 3, 4, 5, 6 o más) | de ellos, a cero sabido · solo por la amenaza |"); w("|---|---|---|---|---|")
    for v in (H2, K_):
        Z = [e for r in R if r["v"] == v for e in r["viajes"] if e.get("il") == 0]; rc = Counter(min(6, e["racha"]) for e in Z)
        w(f"| {NJ[v]} | {len(Z)} | {sum(1 for e in Z if e['D'] > 0)} | {', '.join(str(rc.get(i, 0)) for i in range(7))} | {sum(1 for e in Z if e['cero_sabido'])} · {sum(1 for e in Z if not e['cero_sabido'])} |")
    # ── C ──
    w("\n## Parte C. Cuánto pesa la desilusión (H2 y K)\n")
    w("De v4_serie (cada 20 turnos), en los turnos de mañana y tarde con la criatura viva y despierta.\n")
    w("| criatura | días | turnos de la serie | desilusión > 0 | > 0,10 | en el tope |"); w("|---|---|---|---|---|---|")
    for v in (H2, K_):
        for g_ in ("1-10", "11-40"):
            c = [sum(r["serie"][g_][i] for r in R if r["v"] == v) for i in range(4)]
            w(f"| {NJ[v]} | {g_} | {c[0]} | {f(c[1] / c[0], 3)} | {f(c[2] / c[0], 3)} | {f(c[3] / c[0], 3)} |")
    w("\nLa racha al salir de viaje (todos los viajes; cuántos con racha 0, 1, 2, 3, 4, 5, 6-9, 10 o más):\n")
    w("| criatura | 0 | 1 | 2 | 3 | 4 | 5 | 6-9 | 10+ |"); w("|---|---|---|---|---|---|---|---|---|")
    for v in (H1, H2, K_):
        rc = Counter(e["racha"] for r in R if r["v"] == v for e in r["viajes"] if "racha" in e)
        w(f"| {NJ[v]} | " + " | ".join(str(rc.get(i, 0)) for i in range(6)) + f" | {sum(n for k, n in rc.items() if 6 <= k <= 9)} | {sum(n for k, n in rc.items() if k >= 10)} |")
    # ── D ──
    w("\n## Parte D. Más allá del día 10\n")
    for k in (20, 40): tabla(f"mat_salvaje_{k}", f"Matorrales salvajes conocidos por criatura, día {k}"); tabla(f"vista_{k}", f"Parte del mapa vista por criatura, día {k}", 3)
    tabla("fruta_en_viaje", "Primeras vistas de fruta por criatura, en viaje"); tabla("fruta_fuera", "Primeras vistas de fruta por criatura, fuera de viaje")
    tabla(lambda r: por_cri(r, lambda e: e["t0"] // DIA + 1 <= 10), "Viajes de mirar por criatura, días 1 a 10"); tabla(lambda r: por_cri(r, lambda e: e["t0"] // DIA + 1 > 10), "Viajes de mirar por criatura, días 11 a 40")
    json.dump(J, open(os.path.join(AQUI, "salida", "cuentas_C14.json"), "w"), ensure_ascii=False, indent=1, default=str)
    open(os.path.join(AQUI, "salida", "cuentas_C14.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[:8]))
