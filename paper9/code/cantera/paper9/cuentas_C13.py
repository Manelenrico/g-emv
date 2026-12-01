"""[P9] Prompt C13, las cuentas del taller de la pieza v4 (partidas_C13/: H1, H2, K; A, B y D, las del C7 en partidas_C7/, sin rejugar). Solo lee.
Con las cuentas del C7 (cuentas_C7.una: vivas, matorrales conocidos, mapa visto, felicidad con y sin la pieza, daño en la zona salvaje, llamadas), del C9
(cuentas_C9.una, que deja su caché) y del C12 (cuentas_C12.una: el árbol dulce: lo ven, el día, cogen fruta y cuánta), importadas sin tocar, con la carpeta de
cada jugador cambiada (como cuentas_C11). Lo nuevo:
  - LAS PRIMERAS VISTAS DE FRUTA, iguales para todas, del registro del mundo (como cuentas_C12, parte D): cada casilla con un matorral con fruta o el árbol
    dulce con fruta, la primera vez que la criatura la tiene a la vista (desde la casilla del turno anterior, con la vista de esa parte del día), después del
    turno 1. La fruta de los matorrales, del último registro de objetos (cada 4 turnos); la del árbol, de cada turno.
  - LOS VIAJES DE MIRAR (de dec_C7, iguales para todas, como cuentas_C9): de una decisión de día de ir a mirar a la decisión siguiente de esa criatura; vacío si
    en ese tiempo (del turno siguiente al de salir al de la decisión siguiente, incluido) no hubo ninguna primera vista de fruta. LA RACHA, como la pieza:
    los viajes vacíos seguidos; vuelve a 0 con un viaje que no es vacío y con una primera vista de fruta de día (también en B y D, que no la sienten).
  - INSISTE: tras cada viaje vacío con racha r, los turnos hasta la siguiente decisión de ir a mirar (desde la decisión que cerró el vacío; 0 si es esa misma);
    sin siguiente, no cuenta. Por partida, la mediana, en tres grupos: r de 1 a 3, de 4 a 5, de 6 o más.
  - Los tres balances (cuerpo, recursos, vínculo) de las seis de criaturas.jsonl, en los turnos despierta: con las filas de la pieza (la foto de ahora).
    Sin ellas, solo el de recursos (lanza_C7 guarda cuánto baja: rec_baja, en pieza_C7.json); los otros dos sin la pieza no están guardados.
  - Muertes por la bestia y su distancia a casa en pasos: los caminos del mapa público (jugadores.Mapa, como la criatura) desde las casillas de su casa a la
    del último turno viva.
  - En H1, H2 y K: en cuántas decisiones de mirar manda comer, tener o dar (v4_C13.json.gz: la mayor de c, t y g), y cuánto coinciden los viajes vacíos
    de aquí con los que apuntó la propia criatura.
LA REGLA (prompt C13), a H2 − B, emparejada por partida con el intervalo del ocho (evalua_experimento_v5.boot):
  - insiste: la mediana de la racha de 1 a 3, H2 − B, con el intervalo entero por debajo de cero, en las 50 parejas;
  - no sabe menos: matorrales salvajes conocidos el día 10, H2 − B; no cumple si el intervalo queda entero por debajo de cero en las 50 parejas (el umbral de
    cuentas_C11);
  - no hace daño: vivas al acabar (día 40), H2 − B; no cumple si el intervalo queda entero por debajo de cero en las 50 parejas o en las 20 de las dos sequías
    (el umbral de cuentas_C11). Pasa si cumple las tres.
   python3 cuentas_C13.py parcial  -> salida/parcial_C13.md (la regla y el árbol, con lo que haya)
   python3 cuentas_C13.py          -> salida/cuentas_C13.md y salida/regla_C13.json"""
import gzip, json, os, statistics as st, sys
from bisect import bisect_right
from collections import Counter, defaultdict
from multiprocessing import Pool
MODO = sys.argv[1] if len(sys.argv) > 1 else "todo"
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import cuentas_C7 as K7
import cuentas_C8 as K8
import cuentas_C9 as K9
import cuentas_C12 as K12
from jugadores import Mapa
EV, C46 = K7.EV, K7.C46
A_, B_, D_ = K7.A_, K7.B_, K7.D_; H1, H2, K_ = "RG69rvozH1", "RG69rvozH2", "S69vozK"
JUG = (A_, B_, D_, H1, H2, K_); NJ = {A_: "A", B_: "B", D_: "D", H1: "H1", H2: "H2", K_: "K"}; K7.NJ.update(NJ)
MUNDOS, NOM, SEM, DIA, SEQ, VF = K7.MUNDOS, K7.NOM, K7.SEM, K7.DIA, K7.SEQ, K7.VF
C7_, C13_ = os.path.join(AQUI, "partidas_C7"), os.path.join(AQUI, "partidas_C13")
def ruta(v, mu, s): return os.path.join(C7_ if v in (A_, B_, "S69voz", D_) else C13_, f"{v}_{mu}+sabores_s{s}_d40")
def mira(v, q): return q in K7.MIRA if v != A_ else q == "ir_frontera"
for M_ in (K7, K9, K8): M_.ruta = ruta; M_.mira = mira
K12.K7.ruta = ruta; EV.ruta = ruta; C46.ruta = ruta
PARES = ((H2, B_), (K_, D_), (H1, B_), (H2, H1)); GR = (("1-3", 1, 3), ("4-5", 4, 5), ("6+", 6, 10 ** 9))
NACER = 1


def insiste(v, mu, s):
    """las primeras vistas de fruta, los viajes, las rachas y los turnos hasta el siguiente viaje, del registro del mundo y de dec_C7"""
    d = ruta(v, mu, s); lineas = list(K7.gz(os.path.join(d, "mundo.jsonl.gz"))); snaps = [i for i, L in enumerate(lineas) if "objetos" in L]
    vis = defaultdict(set); SIG = defaultdict(list); prev = None
    for i, L in enumerate(lineas):
        t = L["turno"]
        if prev is not None and t > NACER:
            k = bisect_right(snaps, i - 1) - 1
            F0 = {(m[0], m[1]) for m in lineas[snaps[k]]["objetos"]["matorrales"] if m[3] != "arbol" and m[2] > 0} if k >= 0 else set()
            F0 |= {(a_[0], a_[1]) for a_ in (prev.get("arboles") or []) if a_[2]}
            for a, g in prev["agentes"].items():
                if g["cuerpo"]["muerta"] or L["agentes"].get(a, {}).get("cuerpo", {}).get("muerta"): continue
                x0, y0 = g["pos"]; r = VF[L["fase"]]
                nuevas = [q for q in F0 if q not in vis[a] and max(abs(q[0] - x0), abs(q[1] - y0)) <= r]
                if nuevas: vis[a].update(nuevas); SIG[a].append((t, L["fase"] in K7.DIA_F))
        elif prev is not None:                                                  # (los turnos 0 y 1: lo que ve al nacer se apunta como visto)
            k = bisect_right(snaps, i - 1) - 1
            F0 = {(m[0], m[1]) for m in lineas[snaps[k]]["objetos"]["matorrales"] if m[2] > 0} if k >= 0 else set()
            for a, g in prev["agentes"].items():
                x0, y0 = g["pos"]; r = VF[L["fase"]]; vis[a].update(q for q in F0 if max(abs(q[0] - x0), abs(q[1] - y0)) <= r)
        prev = L
    DEC = defaultdict(list)
    for o in K7.gz(os.path.join(d, "dec_C7.jsonl.gz")): DEC[o[1]].append((o[0], o[3], o[2]))
    gaps = {g[0]: [] for g in GR}; viajes = Counter(); vacios = Counter(); lista = {}
    for a, DL in DEC.items():
        DL.sort(); S = SIG.get(a, []); sig_t = [u for u, _ in S]
        mir = [j for j, (t, q, fz) in enumerate(DL) if fz in K7.DIA_F and q in K7.MIRA]
        mir_t = [DL[j][0] for j in mir]; racha = 0; ult = -1; L_ = []
        for j in mir:
            if j + 1 >= len(DL): continue
            t0, t1 = DL[j][0], DL[j + 1][0]
            if any(day for u, day in S if ult < u < t0 or (u == t0 and ult < u)): racha = 0      # (una primera vista de día fuera del viaje)
            hubo = any(t0 < u <= t1 for u in sig_t); vacio = not hubo
            racha = racha + 1 if vacio else 0; ult = t1; viajes[a] += 1; vacios[a] += vacio; L_.append((t0, t1, vacio, racha))
            if vacio:
                k = bisect_right(mir_t, t1 - 1)
                if k < len(mir_t):
                    for nm, lo, hi in GR:
                        if lo <= racha <= hi: gaps[nm].append(mir_t[k] - t1)
        lista[a] = L_
    med = {nm: (st.median(x) if x else None) for nm, x in gaps.items()}
    return {"med": med, "n": {nm: len(x) for nm, x in gaps.items()}, "viajes": dict(viajes), "vacios": dict(vacios), "lista": lista,
            "vivas0": sorted(lineas[0]["agentes"]), "sig": {a: len(x) for a, x in SIG.items()}}


def una(x):
    v, mu, s = x; d = ruta(v, mu, s); cache = os.path.join(d, "cuentas_C13.json")
    if os.path.exists(cache): return json.load(open(cache))
    c7 = K7.una(x); K9.una(x); c12 = K12.una(x); ins = insiste(v, mu, s)
    out = {"v": v, "mu": mu, "s": s, "c7": c7, "arbol_ve": c12["arbol_ve"], "arbol_coge": c12["arbol_coge"], "ins": {k: ins[k] for k in ("med", "n", "viajes", "vacios", "sig")}}
    out["viajes_cri"] = st.mean(ins["viajes"].get(a, 0) for a in ins["vivas0"]); out["vacios_cri"] = st.mean(ins["vacios"].get(a, 0) for a in ins["vivas0"])
    out["parte_vacios"] = sum(ins["vacios"].values()) / sum(ins["viajes"].values()) if sum(ins["viajes"].values()) else None
    for nm, _, _ in GR: out["ins_" + nm] = ins["med"][nm]
    # los tres balances con la pieza, en los turnos despierta
    DORM = {}
    for L in K7.gz(os.path.join(d, "mundo.jsonl.gz")):
        for a, g in L["agentes"].items(): DORM[(L["turno"], a)] = g["cuerpo"]["muerta"] or bool(g["cuerpo"].get("dormida"))
    b = [[], [], []]
    for L in K7.gz(os.path.join(d, "criaturas.jsonl.gz")):
        for a, c in (L.get("criaturas") or {}).items():
            s6 = c.get("seis")
            if s6 and DORM.get((L["turno"], a)) is False:
                b[0].append(s6["placer"] - s6["displacer"]); b[1].append(s6["alegria"] - s6["enfado"]); b[2].append(s6["amor"] - s6["tristeza"])
    out["bal_cuerpo"], out["bal_recursos"], out["bal_vinculo"] = (st.mean(z) if z else None for z in b)
    out["bal_recursos_sin"] = out["bal_recursos"] + c7["rec_baja"] if c7.get("rec_baja") is not None and out["bal_recursos"] is not None else None
    # muertes por la bestia, a casa en pasos
    mp = json.load(open(os.path.join(d, "mapa_C7.json"))); M = Mapa(mp); last = {}
    for L in K7.gz(os.path.join(d, "mundo.jsonl.gz")):
        for a, g in L["agentes"].items():
            if not g["cuerpo"]["muerta"]: last[a] = tuple(g["pos"])
    fin = json.load(open(os.path.join(d, "fin.json"))); mb = []
    for m in fin["muertes"]:
        if m["causa"] == "bestia" and m["criatura"] in last:
            Dc = M.distancias([tuple(q) for q in mp["casas"][m["criatura"][0]]["celdas"]]); mb.append(Dc.get(last[m["criatura"]]))
    out["muertes_bestia"] = mb
    # la v4: quién manda, y los vacíos de aquí frente a los de la criatura
    p4 = os.path.join(d, "v4_C13.json.gz")
    if os.path.exists(p4):
        P = json.load(gzip.open(p4, "rt", encoding="utf-8")); out["manda"] = dict(Counter(x["manda"] for z in P.values() for x in z["dec"]))
        ig = tot = 0
        for a, z in P.items():
            mio = {(y[0], y[1]): y[2] for y in ins["lista"].get(a, [])}
            for y in z["viajes"]:
                k = (y["t0"], y["t1"])
                if k in mio: tot += 1; ig += mio[k] == y["vacio"]
        out["vacio_coincide"] = [ig, tot]
    json.dump(out, open(cache, "w"), ensure_ascii=False)
    return out


def f(x, n=2): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def fb(b, n=2): return "—" if not b["n"] else f"{K7.f(b['media'], n)} [{K7.f(b['lo'], n)}, {K7.f(b['hi'], n)}] ({b['n']})"
def m_(L, n=2): L = [x for x in L if x is not None]; return f(st.mean(L), n) if L else "—"


if __name__ == "__main__":
    T = [(v, mu, s) for v in JUG for mu in MUNDOS for s in SEM if os.path.exists(os.path.join(ruta(v, mu, s), "fin.json"))]
    with Pool(8) as p: R = p.map(una, T)
    G = {(r["v"], r["mu"], r["s"]): r for r in R}; HAY = [v for v in JUG if any(r["v"] == v for r in R)]; out = []; w = out.append
    def val(v, mu, s, k):
        r = G.get((v, mu, s))
        if r is None: return None
        if callable(k): return k(r)
        return r[k] if k in r else r["c7"].get(k)
    def pares(a, b, mus, k):
        return [val(a, mu, s, k) - val(b, mu, s, k) for mu in mus for s in SEM if val(a, mu, s, k) is not None and val(b, mu, s, k) is not None]
    PA = [(a, b) for a, b in PARES if a in HAY and b in HAY]
    def tabla(k, titulo, n=2, nota=None, J=None):
        J = J or HAY; w(f"\n#### {titulo}\n")
        if nota: w(nota + "\n")
        w("| mundo | " + " | ".join(NJ[v] for v in J) + " | " + " | ".join(f"{NJ[a]} − {NJ[b]}" for a, b in PA) + " |"); w("|---|" + "---|" * (len(J) + len(PA)))
        for g, mus in [(NOM[mu], (mu,)) for mu in MUNDOS] + [("**las cinco**", MUNDOS)]:
            med = [m_([val(v, mu, s, k) for mu in mus for s in SEM], n) for v in J]
            w(f"| {g} | " + " | ".join(med) + " | " + " | ".join(fb(EV.boot(pares(a, b, mus, k)), n) for a, b in PA) + " |")
    # ── la regla ──
    w(f"Partidas leídas: {len(R)} ({', '.join(f'{NJ[v]} {sum(1 for r in R if r['v'] == v)}' for v in HAY)}).\n")
    w("## La regla (H2 − B), fijada antes\n")
    b1 = EV.boot(pares(H2, B_, MUNDOS, "ins_1-3")); b2 = EV.boot(pares(H2, B_, MUNDOS, "mat_salvaje_10")); b3 = EV.boot(pares(H2, B_, MUNDOS, "vivas")); b4 = EV.boot(pares(H2, B_, SEQ, "vivas"))
    ins_ok = b1["n"] == 50 and b1["hi"] < 0; sabe = not (b2["n"] == 50 and b2["hi"] < 0); dano = (b3["n"] == 50 and b3["hi"] < 0) or (b4["n"] == 20 and b4["hi"] < 0)
    w(f"- **Insiste:** tras un viaje vacío con racha de 1 a 3, los turnos hasta el siguiente viaje de mirar (mediana por partida), H2 − B: {fb(b1, 1)}. Umbral: el intervalo entero por debajo de cero, en las 50 parejas. **{'Cumple' if ins_ok else 'No cumple'}.**")
    w(f"- **No sabe menos:** matorrales salvajes conocidos el día 10, H2 − B: {fb(b2)}. Umbral (el de cuentas_C11): no cumple solo si el intervalo queda entero por debajo de cero en las 50 parejas. **{'Cumple' if sabe else 'No cumple'}.**")
    w(f"- **No hace daño:** vivas el día 40, H2 − B: las 50 parejas {fb(b3)}; las 20 de las dos sequías {fb(b4)}. Umbral (el de cuentas_C11): no cumple si alguno de los dos intervalos queda entero por debajo de cero. **{'No cumple' if dano else 'Cumple'}.**")
    pasa = ins_ok and sabe and not dano
    w(f"\n**{'La regla pasa.' if pasa else 'La regla no pasa.'}**\n")
    json.dump({"insiste": b1, "sabe": b2, "vivas": b3, "vivas_sequias": b4, "pasa": pasa}, open(os.path.join(AQUI, "salida", "regla_C13.json"), "w"), indent=1)
    # ── el árbol dulce ──
    w("## El árbol dulce (como el C12)\n")
    w("| criatura | mundo | lo ven | el día (mediana; del primero al último) | cogen fruta | fruta |"); w("|---|---|---|---|---|---|")
    for v in HAY:
        for mu in MUNDOS + ("todos",):
            Q = [r for r in R if r["v"] == v and (mu == "todos" or r["mu"] == mu)]; dd = sorted(t // DIA + 1 for r in Q for t in r["arbol_ve"].values())
            w(f"| {NJ[v]} | {NOM.get(mu, '**las cinco**')} | {sum(len(r['arbol_ve']) for r in Q)} | {f(st.median(dd), 1) if dd else '—'}{f'; {dd[0]}-{dd[-1]}' if dd else ''} | {sum(len(r['arbol_coge']) for r in Q)} | {sum(sum(r['arbol_coge'].values()) for r in Q)} |")
    if MODO == "parcial":
        open(os.path.join(AQUI, "salida", "parcial_C13.md"), "w", encoding="utf-8").write("# C13, parcial: las 50 partidas de H2\n\n" + "\n".join(out) + "\n"); print("\n".join(out)); sys.exit()
    # ── lo demás ──
    w("## Insiste, por rachas (sin que sea condición)\n")
    for nm, _, _ in GR: tabla("ins_" + nm, f"Turnos hasta el siguiente viaje de mirar tras un viaje vacío con racha {nm} (mediana por partida)", 1, J=[v for v in HAY if v != A_])
    w("\nVeces que cuentan (viajes vacíos con siguiente viaje), por criatura y grupo: " + "; ".join(f"{NJ[v]}: " + ", ".join(f"{nm} {sum(r['ins']['n'][nm] for r in R if r['v'] == v)}" for nm, _, _ in GR) for v in HAY if v != A_) + ".\n")
    w("## Los viajes\n")
    tabla("viajes_cri", "Viajes de mirar por criatura (de día; en A, ir_frontera)", 1); tabla("vacios_cri", "Viajes vacíos por criatura (sin ninguna primera vista de fruta)", 1)
    tabla("parte_vacios", "Parte de los viajes que son vacíos", 3)
    co = {v: [sum(r["vacio_coincide"][0] for r in R if r["v"] == v and r.get("vacio_coincide")), sum(r["vacio_coincide"][1] for r in R if r["v"] == v and r.get("vacio_coincide"))] for v in (H1, H2, K_) if v in HAY}
    w("\nViajes vacíos contados aquí frente a los que apuntó la propia criatura (H1, H2, K): " + "; ".join(f"{NJ[v]} {c[0]} de {c[1]} iguales" for v, c in co.items()) + ".\n")
    w("## La vida, el saber y el coste\n")
    tabla("vivas", "Vivas al acabar (de 8)"); w("\nLas dos sequías (20 parejas): " + "; ".join(f"{NJ[a]} − {NJ[b]} {fb(EV.boot(pares(a, b, SEQ, 'vivas')))}" for a, b in PA) + ".\n")
    tabla("mat_salvaje_10", "Matorrales salvajes conocidos por criatura, día 10"); tabla("vista_10", "Parte del mapa vista por criatura, día 10", 3)
    tabla("feliz_aldea", "Felicidad de la aldea, como la mide el ocho (con las filas de la pieza)", 3)
    tabla(lambda r: r["c7"].get("feliz_aldea_sin", r["c7"]["feliz_aldea"]), "Felicidad de la aldea sin las filas de la pieza (sin el peso, el placer, el premio pequeño ni las filas de la v4)", 3)
    for k, nm in (("bal_cuerpo", "cuerpo"), ("bal_recursos", "recursos"), ("bal_vinculo", "vínculo")): tabla(k, f"Balance de {nm} (placer − displacer, alegría − enfado, amor − tristeza), turnos despierta, con la pieza", 3)
    tabla("bal_recursos_sin", "Balance de recursos sin las filas de la pieza (con lo que guarda lanza_C7)", 3, J=[v for v in HAY if v != A_])
    tabla("dano_salvaje", "Daño recibido en la zona salvaje (vida, por partida)", 1); tabla("llamadas", "Llamadas (por partida)", 1)
    w("\n#### Muertes por la bestia y su distancia a casa en pasos (todas las partidas)\n")
    w("| criatura | muertes | a casa en pasos: media · mediana | a más de 10 pasos |"); w("|---|---|---|---|")
    for v in HAY:
        M_ = sorted(x for r in R if r["v"] == v for x in r["muertes_bestia"] if x is not None)
        w(f"| {NJ[v]} | {len(M_)} | {m_(M_, 1)} · {M_[len(M_) // 2] if M_ else '—'} | {sum(1 for x in M_ if x > 10)} |")
    w("\n#### En cuántas decisiones de mirar manda cada parte (la mayor de c, t y g)\n")
    w("| criatura | comer | tener | dar | ninguna (las tres a 0) |"); w("|---|---|---|---|---|")
    for v in (H1, H2, K_):
        if v not in HAY: continue
        C = Counter()
        for r in R:
            if r["v"] == v: C.update(r.get("manda") or {})
        w(f"| {NJ[v]} | {C.get('comer', 0)} | {C.get('tener', 0)} | {C.get('dar', 0)} | {C.get('null', 0) + C.get(None, 0)} |")
    open(os.path.join(AQUI, "salida", "cuentas_C13.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[:14]))
