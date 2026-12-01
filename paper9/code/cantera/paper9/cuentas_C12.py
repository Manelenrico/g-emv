"""[P9] Prompt C12: lectura antes de la pieza v4. Las cuentas de las partes A, B, C y D sobre partidas ya jugadas (talleres C7 y C11). Solo lee: no se juega
nada (la parte E está en rejuega_C12.py). Las funciones de la criatura se importan de cantera/paper8/cuerpo_valle.py, sin tocarlo; las constantes, del motor
y de las configuraciones, leídas, no copiadas.
  A. Tamaños de las tres alegrías sentidas (cuerpo_valle.py:2282-2294) con el dolor del hambre de la criatura (Criatura.dh, :2109-2116): ejemplos.
     El C11 (E2): con lo sentido de los dos premios rehecho de su registro (p3_C11.json.gz, la regla de pon: el mayor, a la mitad cada mirada), en cada
     criatura-turno despierta de día con algún premio: si el balance de recursos de las seis (criaturas.jsonl, la foto de ahora, con los premios dentro) ya
     era > 0 sin ellos, y si los recursos ya estaban saturados sin ellos (alegría − enfado > la meta de recursos del motor: lo que compone, con satura_v8,
     corta en las fotos que valora).
  B. El ejemplo del motor: un estado corriente de día de B (C7), la criatura-turno real más cercana a la mediana de las seis (muestra: un turno de cada 25,
     despierta, mañana o tarde), por el mismo compone de la criatura (con satura y sin techo, como RG69r+voz) y por compone_sumas.
  C. Sobre las partidas del C7, A y B: los viajes (los de cuentas_C9: de la decisión de ir a mirar a la siguiente decisión; en A, su ir_frontera), la ilusión de
     salir (B; sin la amenaza, que no está guardada: 2 × kp × motivo × nuevo, su techo; 0 exacto si la cautela la quita o el nuevo es 0), las rachas de viajes
     de vacío (sin matorral ni árbol nuevo), el coste (turnos, hambre y cansancio del registro del mundo: del turno antes de salir al último del viaje), los
     turnos entre un viaje y el siguiente (del último turno de uno a la salida del siguiente), y el árbol dulce (lo ve: un árbol activo a la vista de esa parte
     del día; trae fruta: coge comida de un matorral pegado a un árbol activo; las dos como cuentas_C7).
  D. Sobre B (C7): la primera vez que cada criatura ve, en cada casilla, un matorral con fruta (bosque, salvaje) o el árbol dulce con fruta. Lo que ve, como
     cuentas_C9 (desde la casilla del turno anterior, con la vista de esa parte del día). La fruta del árbol está en cada turno («arboles»); la de los
     matorrales solo cada 4 turnos («objetos»): se toma la del último registro y se marca como segura si el registro siguiente dice lo mismo. Los turnos 0 y
     1 (lo que ve al nacer) no cuentan. El estado: el del registro del mundo del turno anterior (lo que tiene al ver). La alegría de comer, con las reglas de
     hoy (lo sentido al comer una comida: dh(h) − dh(h − nutrición), si h ≥ harta); las de tener y dar dependen de lo aprendido, que no está guardado.
   python3 cuentas_C12.py [procesos]  -> salida/cuentas_C12.json y salida/cuentas_C12.md (las cachés por partida, cuentas_C12.json, fuera del commit)"""
import gzip, json, math, os, statistics as st, sys
from bisect import bisect_right
from collections import Counter, defaultdict
from multiprocessing import Pool
from types import SimpleNamespace
PROC = int(sys.argv[1]) if len(sys.argv) > 1 else 4
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import cuentas_C7 as K7
import cuerpo_c7 as C7
import cuerpo_c11 as C11
CV, P2 = C7.CV, C7.P2
from motor.model import DEFAULT_CONFIG as DC
A_, B_ = K7.A_, K7.B_; MUNDOS, SEM, DIA, VF, cheb, her, gz = K7.MUNDOS, K7.SEM, K7.DIA, K7.VF, K7.cheb, K7.her, K7.gz
KP = C7.KP; MCFG = CV.MUNDO_CFG; NUT = float(MCFG["objetos"]["comida"]["nutricion"]); HARTA = float(MCFG["criaturas"]["harta_por_debajo"])
CRI = SimpleNamespace(hambre_max=float(MCFG["criaturas"]["hambre_max"]), hambre_dolor=True)      # (RG69r+voz lleva hambre_dolor)
dh = lambda h: CV.Criatura.dh(CRI, h)
C11P = os.path.join(AQUI, "partidas_C11")


def comer(h):
    """lo sentido al comer una comida con hambre h (G-F-HAMBRE, cuerpo_valle.py:2291): con harta no puede comer"""
    return 0.0 if h < HARTA else dh(h) - dh(h - NUT)


def cuartiles(L):
    L = sorted(x for x in L if x is not None)
    if not L: return None
    q = st.quantiles(L, n=4, method="inclusive") if len(L) > 1 else [L[0]] * 3
    return {"n": len(L), "media": st.mean(L), "q1": q[0], "mediana": q[1], "q3": q[2], "min": L[0], "max": L[-1]}


# ── C y D: una partida del C7 ──
def una(x):
    v, mu, s = x; d = K7.ruta(v, mu, s); cache = os.path.join(d, "cuentas_C12.json")
    if os.path.exists(cache): return json.load(open(cache))
    c9 = json.load(open(os.path.join(d, "cuentas_C9.json")))
    DEC = {(o[0], o[1]): o for o in gz(os.path.join(d, "dec_C7.jsonl.gz"))}
    mp = json.load(open(os.path.join(d, "mapa_C7.json"))); W, H = mp["ancho"], mp["alto"]
    ST = defaultdict(dict); arb_ve = {}; arb_coge = Counter(); vistas_fruta = {}; SIG = []; prev = None; snap = None; n_snap = 0
    lineas = list(gz(os.path.join(d, "mundo.jsonl.gz")))
    snaps = [i for i, L in enumerate(lineas) if "objetos" in L]
    for i, L in enumerate(lineas):
        t = L["turno"]; fz = L["fase"]; act = {(a_[0], a_[1]): a_[2] for a_ in (L.get("arboles") or []) if a_[2] is not None}
        for a, g in L["agentes"].items():
            cu = g["cuerpo"]
            ST[a][t] = (cu["hambre"], cu["cansancio"], cu["vida"], g.get("accion"), g.get("resultado") == "ok", bool(cu.get("dormida")), cu["muerta"],
                        (g.get("bolsa") or []).count("comida"), tuple(g["pos"]))
            if cu["muerta"]: continue
            p = tuple(g["pos"])
            if a not in arb_ve and any(cheb(p, q) <= VF[fz] for q in act): arb_ve[a] = t
            if g.get("accion") == "coger" and g.get("resultado") == "ok" and g.get("tipo") == "comida" and g.get("de") == "matorral" and any(cheb(p, q) <= 1 for q in act): arb_coge[a] += 1
        # D (solo B): la primera vista de fruta en cada casilla
        if v == B_ and prev is not None:
            k = bisect_right(snaps, i - 1) - 1
            if k >= 0:
                s0 = lineas[snaps[k]]; s1 = lineas[snaps[k + 1]] if k + 1 < len(snaps) else None
                F0 = {(m[0], m[1]): (m[2], m[3]) for m in s0["objetos"]["matorrales"] if m[3] != "arbol"}
                F1 = {(m[0], m[1]): m[2] for m in s1["objetos"]["matorrales"]} if s1 is not None else {}
                exacto = snaps[k] == i - 1
                arbp = {(a_[0], a_[1]): a_[2] for a_ in (prev.get("arboles") or []) if a_[2]}
                for a, g in prev["agentes"].items():
                    if g["cuerpo"]["muerta"] or L["agentes"].get(a, {}).get("cuerpo", {}).get("muerta") or t <= C11.NACER: continue
                    x0, y0 = g["pos"]; r = VF[fz]; vis = vistas_fruta.setdefault(a, set())
                    cand = [(q, z, exacto or F1.get(q, 0) > 0) for q, (n, z) in F0.items() if n > 0 and cheb(q, (x0, y0)) <= r and q not in vis]
                    cand += [(q, "arbol", True) for q, n in arbp.items() if cheb(q, (x0, y0)) <= r and q not in vis]
                    for q, z, seguro in cand:
                        vis.add(q); SIG.append((t, a, z, seguro))
        prev = L
    # los viajes, con su coste
    viajes = []
    for vj in c9["viajes"]:
        t, a, q, nt = vj["t"], vj["a"], vj["que"], vj["turnos"]; o = DEC.get((t, a)); S = ST[a]
        a0 = S.get(t - 1) or S.get(t); a1 = S.get(t + nt - 1)
        comio = any((S.get(u) or (0,) * 9)[3] == "comer" and (S.get(u) or (0,) * 9)[4] for u in range(t, t + nt))
        durmio = any((S.get(u) or (0,) * 9)[5] for u in range(t, t + nt))
        il = None
        if v == B_ and o is not None and o[9] is not None:
            il = 0.0 if (o[6] and o[5]) or not o[10] else 2.0 * KP * o[9] * o[10]      # (cautela: con la bestia a la vista y más cerca, sin placer)
        viajes.append({"t": t, "a": a, "zona": q.replace("mirar_", "") if q.startswith("mirar_") else "frontera", "turnos": nt, "algo": vj["matorral"] + vj["arbol"] > 0,
                       "dh": (a1[0] - a0[0]) if a0 and a1 else None, "dc": (a1[1] - a0[1]) if a0 and a1 else None, "comio": comio, "durmio": durmio,
                       "ilusion": il, "bestia": bool(o and o[5])})
    # D: el estado en cada primera vista
    sig = []
    for t, a, z, seguro in SIG:
        y = ST[a].get(t - 1); hh = ST.get(her(a), {}).get(t - 1)
        sig.append({"t": t, "a": a, "zona": z, "seguro": seguro, "hambre": y[0], "bolsa": y[7], "vida": y[2],
                    "her_viva": bool(hh and not hh[6]), "her_hambre": hh[0] if hh and not hh[6] else None, "her_flaca": bool(hh and not hh[6] and hh[0] > float(CV.CFG["llamadas"]["hambre_mayor_que"])),
                    "her_bolsa": hh[7] if hh and not hh[6] else None, "her_dist": cheb(y[8], hh[8]) if hh and not hh[6] else None, "comer": comer(y[0])})
    r = {"v": v, "mu": mu, "s": s, "viajes": viajes, "arbol_ve": {a: t for a, t in arb_ve.items()}, "arbol_coge": dict(arb_coge), "vivos0": sorted(ST), "sig": sig, "snaps": len(snaps)}
    json.dump(r, open(cache, "w"), ensure_ascii=False)
    return r


# ── B: la muestra de estados de día de B ──
def muestra(x):
    v, mu, s = x; d = K7.ruta(v, mu, s); out = []; DORM = {}
    for L in gz(os.path.join(d, "mundo.jsonl.gz")):
        if L["turno"] % 25 == 0 and L["fase"] in K7.DIA_F:
            for a, g in L["agentes"].items(): DORM[(L["turno"], a)] = g["cuerpo"]["muerta"] or bool(g["cuerpo"].get("dormida"))
    for L in gz(os.path.join(d, "criaturas.jsonl.gz")):
        t = L["turno"]
        for a, c in (L.get("criaturas") or {}).items():
            if (t, a) in DORM and not DORM[(t, a)] and c.get("seis"): out.append([mu, s, t, a] + [c["seis"][k] for k in CV.SEIS])
    return out


# ── A: el C11 (E2) ──
def una_c11(x):
    mu, s = x; d = os.path.join(C11P, f"RG69rvozE2_{mu}+sabores_s{s}_d40")
    P = json.load(gzip.open(os.path.join(d, "p3_C11.json.gz"), "rt", encoding="utf-8"))
    rN, rG = CV.REPARTO[C11.PREMIO_NUEVO], CV.REPARTO[C11.PREMIO_FRUTO]
    ev = {a: sorted(z["ev"]) for a, z in P.items()}; DORM = {}
    for L in gz(os.path.join(d, "mundo.jsonl.gz")):
        if L["fase"] in K7.DIA_F:
            for a, g in L["agentes"].items(): DORM[(L["turno"], a)] = g["cuerpo"]["muerta"] or bool(g["cuerpo"].get("dormida"))
    sent = {a: {} for a in P}; idx = {a: 0 for a in P}; c = Counter(); tam = []
    for L in gz(os.path.join(d, "criaturas.jsonl.gz")):
        t = L["turno"]
        for a, cr in (L.get("criaturas") or {}).items():
            if a not in P: continue
            E_, S_ = ev[a], sent[a]
            while idx[a] < len(E_) and E_[idx[a]][0] <= t:
                u, _, _, peq, gor, _ = E_[idx[a]]; idx[a] += 1
                for fila, v_ in ((C11.PREMIO_NUEVO, peq), (C11.PREMIO_FRUTO, gor)):
                    if v_ > 0:
                        v0 = S_.get(fila); v0 = v0[0] * 0.5 ** ((u - v0[1]) / CV.T["mirada"]) if v0 else 0.0; S_[fila] = (max(v0, v_), u)
            if (t, a) not in DORM or DORM[(t, a)] or not cr.get("seis"): continue
            pn = S_[C11.PREMIO_NUEVO][0] * 0.5 ** ((t - S_[C11.PREMIO_NUEVO][1]) / CV.T["mirada"]) if C11.PREMIO_NUEVO in S_ else 0.0
            pg = S_[C11.PREMIO_FRUTO][0] * 0.5 ** ((t - S_[C11.PREMIO_FRUTO][1]) / CV.T["mirada"]) if C11.PREMIO_FRUTO in S_ else 0.0
            if pn + pg < 1e-6: continue
            s6 = cr["seis"]; quita = [pn * rN[i] + pg * rG[i] for i in range(3)]
            b_con = (s6["placer"] - s6["displacer"], s6["alegria"] - s6["enfado"], s6["amor"] - s6["tristeza"])
            b_sin = (b_con[0] - quita[0], b_con[1] - quita[1], b_con[2] - quita[2])
            c["turnos"] += 1; c["rec_pos_sin"] += b_sin[1] > 0; c["satura_sin"] += b_sin[1] > DC.r_pos_target
            c["feliz_con"] += all(z > 0 for z in b_con); c["feliz_sin"] += all(z > 0 for z in b_sin); c["feliz_cambia"] += all(z > 0 for z in b_con) != all(z > 0 for z in b_sin)
            tam.append([pn, pg, quita[1], b_sin[1]])
    al = [[z[3], z[4]] for E_ in ev.values() for z in E_]                         # (lo sentido en el turno en que llega: premio pequeño, premio gordo)
    return {"mu": mu, "s": s, "c": dict(c), "tam": tam[::10], "al_sentir": al}


if __name__ == "__main__":
    OUT = {}
    # A: los tamaños, ejemplos con las funciones de la criatura
    fam = float(CV.CFG["radar_v39"]["hermana"]); hf = float(CV.CFG["banda_de_la_hermana"]["flaca_hambre_estimada"])
    CUL = json.load(open(os.path.join(K7.P8, "cultura_matorrales_medio.json"), encoding="utf-8"))
    DURA = float(next(e for e in CUL["entradas"] if e["objeto"] == "guardar:comida")["dura"]["bolsa"])
    CREE = float(next(e for e in CUL["entradas"] if e["objeto"] == "comida")["efecto"]["cuerpo"])
    n_firme = lambda h: (h + float(MCFG["criaturas"]["hambre_por_turno"]) * DURA) / CREE      # (comidas_dos_dias con lo de la cultura ya firme: sube 0,25 y quita 35)
    OUT["A_comer"] = {h: round(comer(h), 4) for h in (10, 15, 20, 30, 45, 60, 70, 80, 90, 100)}
    OUT["A_dh"] = {h: round(dh(h), 4) for h in (0, 10, 25, 35, 45, 60, 80, 100)}
    OUT["A_tener_firme"] = {h: {b: round(min(max(0.0, (max(1.0, n_firme(h)) - b) / max(1.0, n_firme(h))), 1.0 / max(1.0, n_firme(h))), 4) for b in (0, 3, 5, 6, 7)} for h in (0, 20, 45, 60)}
    OUT["A_dar"] = {"sin_recuerdo_firme": round(fam * (dh(hf) - dh(max(0.0, hf - hf))), 4), "firme_35": round(fam * (dh(hf) - dh(hf - CREE)), 4), "familia_hermana": fam, "h_flaca": hf}
    OUT["A_reparto"] = {k: list(CV.REPARTO[k]) for k in ("F-HAMBRE", "R-CARENCIA", "S-DAR")}
    OUT["A_metas"] = [DC.f_pos_target, DC.r_pos_target, DC.s_pos_target]
    T7 = [(v, mu, s) for v in (A_, B_) for mu in MUNDOS for s in SEM]
    with Pool(PROC) as p:
        R = p.map(una, T7)
        M = sum(p.map(muestra, [(B_, mu, s) for mu in MUNDOS for s in SEM]), [])
        R11 = p.map(una_c11, [(mu, s) for mu in MUNDOS for s in SEM])
    # A: el C11
    c = Counter()
    for r in R11: c.update(r["c"])
    tam = [z for r in R11 for z in r["tam"]]
    OUT["A_C11"] = {"cuenta": dict(c), "premio_nuevo": cuartiles([z[0] for z in tam if z[0] > 0]), "premio_fruto": cuartiles([z[1] for z in tam if z[1] > 0]),
                    "en_recursos": cuartiles([z[2] for z in tam]), "balance_recursos_sin": cuartiles([z[3] for z in tam]),
                    "al_sentir_nuevo": cuartiles([z[0] for r in R11 for z in r["al_sentir"] if z[0] > 0]), "al_sentir_fruto": cuartiles([z[1] for r in R11 for z in r["al_sentir"] if z[1] > 0])}
    # B: el estado corriente y el ejemplo
    med = [st.median(m[4 + i] for m in M) for i in range(6)]; sd = [st.pstdev(m[4 + i] for m in M) or 1.0 for i in range(6)]
    mejor = min(M, key=lambda m: sum(((m[4 + i] - med[i]) / sd[i]) ** 2 for i in range(6)))
    ROWS = {"X-PF": (1.0, 0.0, 0.0), "X-NF": (1.0, 0.0, 0.0), "X-PR": (0.0, 1.0, 0.0), "X-NR": (0.0, 1.0, 0.0), "X-PS": (0.0, 0.0, 1.0), "X-NS": (0.0, 0.0, 1.0)}
    CV.APETITIVAS.update(("X-PF", "X-PR", "X-PS"))
    def dist(s6):
        F = dict(zip(ROWS, s6)); stt, d = CV.compone(F, satura=True, sin_techo=True, rep=ROWS); _, ds = CV.compone_sumas(F, rep=ROWS)
        stt0, d0 = CV.compone(F, satura=False, sin_techo=True, rep=ROWS)
        return {"d_motor": round(d, 6), "d_motor_sin_saturar": round(d0, 6), "d_suma": round(ds, 6), "pR_motor": round(stt.pR, 6), "nR_motor": round(stt.nR, 6)}
    s6 = [mejor[4 + i] for i in range(6)]       # placer, displacer, alegría, enfado, amor, tristeza
    base = dist(s6); ej = {"estado": {"mundo": mejor[0], "semilla": mejor[1], "turno": mejor[2], "criatura": mejor[3], "seis": dict(zip(CV.SEIS, s6))},
                           "mediana": dict(zip(CV.SEIS, med)), "n_muestra": len(M), "base": base, "casos": {}}
    for L_ in (0.05, 0.1, 0.2):
        con = dist([s6[0], s6[1], s6[2], s6[3] + L_, s6[4], s6[5]]); quita_y_alegria = dist([s6[0], s6[1], s6[2] + 0.1, s6[3], s6[4], s6[5]])
        ej["casos"][str(L_)] = {"con_perdida": con, "delta_con_perdida": {k: round(con[k] - base[k], 6) for k in ("d_motor", "d_motor_sin_saturar", "d_suma")},
                                "quita_y_alegria_0_1": quita_y_alegria, "delta_desde_con_perdida": {k: round(quita_y_alegria[k] - con[k], 6) for k in ("d_motor", "d_motor_sin_saturar", "d_suma")}}
    # (otro estado: el mismo con los recursos saturados, alegría − enfado = la meta del motor + 0,3, para ver lo que corta satura)
    s6b = [s6[0], s6[1], s6[3] + DC.r_pos_target + 0.3, s6[3], s6[4], s6[5]]; ej["saturado"] = {"seis": dict(zip(CV.SEIS, s6b)), "base": dist(s6b), "casos": {}}
    for L_ in (0.05, 0.1, 0.2):
        con = dist([s6b[0], s6b[1], s6b[2], s6b[3] + L_, s6b[4], s6b[5]]); qa = dist([s6b[0], s6b[1], s6b[2] + 0.1, s6b[3], s6b[4], s6b[5]])
        ej["saturado"]["casos"][str(L_)] = {"delta_con_perdida": {k: round(con[k] - ej["saturado"]["base"][k], 6) for k in ("d_motor", "d_suma")},
                                               "delta_quita_y_alegria": {k: round(qa[k] - con[k], 6) for k in ("d_motor", "d_suma")}, "pR_nR_con_perdida": [con["pR_motor"], con["nR_motor"]]}
    OUT["B_ejemplo"] = ej
    OUT["B_muestra_recursos_saturados"] = sum(1 for m in M if m[6] - m[7] > DC.r_pos_target) / len(M)
    # C
    C = {}
    for v in (A_, B_):
        Rv = [r for r in R if r["v"] == v]; Cv = {}
        for mu in MUNDOS + ("todos",):
            Rm = [r for r in Rv if mu == "todos" or r["mu"] == mu]; V = [(r["mu"], r["s"], x) for r in Rm for x in r["viajes"]]
            por = Counter((m, s, x["a"]) for m, s, x in V); cri = [(r["mu"], r["s"], a) for r in Rm for a in r["vivos0"]]
            rach, cens = [], []
            for k in cri:
                seq = sorted((x["t"], x["algo"]) for m, s, x in V if (m, s, x["a"]) == k); n = 0
                for _, al in seq:
                    if al: rach.append(n); n = 0
                    else: n += 1
                if n: cens.append(n)
            gaps = []
            for k in cri:
                seq = sorted((x["t"], x["turnos"]) for m, s, x in V if (m, s, x["a"]) == k)
                gaps += [seq[i + 1][0] - (seq[i][0] + seq[i][1]) for i in range(len(seq) - 1)]
            e = {"criaturas": len(cri), "viajes": len(V), "viajes_por_criatura": cuartiles([por.get(k, 0) for k in cri]), "criaturas_sin_viajes": sum(1 for k in cri if not por.get(k)),
                 "vacios": sum(1 for _, _, x in V if not x["algo"]), "rachas_hasta_algo": dict(sorted(Counter(rach).items())), "rachas_sin_acabar": dict(sorted(Counter(cens).items())),
                 "turnos": cuartiles([x["turnos"] for _, _, x in V]), "hambre": cuartiles([x["dh"] for _, _, x in V]), "cansancio": cuartiles([x["dc"] for _, _, x in V]),
                 "hambre_sin_comer_ni_dormir": cuartiles([x["dh"] for _, _, x in V if not x["comio"] and not x["durmio"]]),
                 "cansancio_sin_comer_ni_dormir": cuartiles([x["dc"] for _, _, x in V if not x["comio"] and not x["durmio"]]),
                 "comio": sum(1 for _, _, x in V if x["comio"]), "durmio": sum(1 for _, _, x in V if x["durmio"]), "entre_viajes": cuartiles(gaps),
                 "arbol_lo_ven": sum(len(r["arbol_ve"]) for r in Rm), "arbol_dia": cuartiles([t // DIA + 1 for r in Rm for t in r["arbol_ve"].values()]),
                 "arbol_traen": sum(len(r["arbol_coge"]) for r in Rm), "arbol_frutas": sum(sum(r["arbol_coge"].values()) for r in Rm),
                 "partidas_con_arbol_visto": sum(1 for r in Rm if r["arbol_ve"])}
            if v == B_:
                e["ilusion"] = {z: cuartiles([x["ilusion"] for _, _, x in V if x["zona"] == z]) for z in ("salvaje", "bosque")}
                e["ilusion_todos"] = cuartiles([x["ilusion"] for _, _, x in V]); e["ilusion_cero"] = sum(1 for _, _, x in V if x["ilusion"] == 0)
                e["por_zona"] = dict(Counter(x["zona"] for _, _, x in V))
            Cv[mu] = e
        C[v] = Cv
    OUT["C"] = C
    # D
    S = [dict(x, mu=r["mu"], s=r["s"]) for r in R if r["v"] == B_ for x in r["sig"]]; D = {}
    for grupo, filtro in (("todas", lambda x: True), ("seguras", lambda x: x["seguro"])):
        Sg = [x for x in S if filtro(x)]; e = {"n": len(Sg), "por_zona": dict(Counter(x["zona"] for x in Sg))}
        for z in ("bosque", "salvaje", "arbol", "todas"):
            Sz = [x for x in Sg if z == "todas" or x["zona"] == z]
            e[z] = {"n": len(Sz), "hambre": cuartiles([x["hambre"] for x in Sz]), "bolsa": cuartiles([x["bolsa"] for x in Sz]), "bolsa_cero": sum(1 for x in Sz if x["bolsa"] == 0),
                    "her_viva": sum(1 for x in Sz if x["her_viva"]), "her_flaca": sum(1 for x in Sz if x["her_flaca"]), "her_hambre": cuartiles([x["her_hambre"] for x in Sz]),
                    "her_bolsa_cero": sum(1 for x in Sz if x["her_viva"] and x["her_bolsa"] == 0), "her_dist": cuartiles([x["her_dist"] for x in Sz]),
                    "comer": cuartiles([x["comer"] for x in Sz]), "comer_cero": sum(1 for x in Sz if x["comer"] == 0),
                    "comer_en_dimensiones": [round(st.mean(x["comer"] for x in Sz) * f, 4) for f in CV.REPARTO["F-HAMBRE"]] if Sz else None}
        D[grupo] = e
    D["por_mundo"] = {mu: dict(Counter(x["zona"] for x in S if x["mu"] == mu)) for mu in MUNDOS}
    OUT["D"] = D
    json.dump(OUT, open(os.path.join(AQUI, "salida", "cuentas_C12.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print(json.dumps({k: OUT[k] for k in ("A_comer", "A_dar", "A_C11", "B_ejemplo")}, ensure_ascii=False, default=str)[:4000])
