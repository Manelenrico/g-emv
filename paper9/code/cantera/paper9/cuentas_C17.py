"""[P9] Prompt C17: los límites, con las 800 partidas selladas del C16 (partidas_C16/). Solo cuentas: no se juega ni se rejuega nada; nada de esto es apuesta.
Una pasada por el registro de cada partida (mundo.jsonl.gz, dec_C7, registro_C16, criaturas.jsonl, fin.json, arbol.json, libro_C7, dia_C7). Lo que ve cada
criatura cada turno: el cuadrado de radio la vista de esa parte del día, dentro del valle, desde la casilla del turno anterior (la regla del C14, comprobada
contra la memoria de la criatura). El estado al decidir: el registro del mundo del turno anterior (lo que tiene al decidir).
  1. QUIÉN SALE (B y D): en cada decisión de día de ir a mirar, la que sale frente a la media de las demás vivas y despiertas de su aldea en ese turno («1» o «0»
     en el registro de felicidad de lanza_C16): hambre, comida en la bolsa, vida, cansancio, distancia a su casa (en línea recta, cuentas_C8.d_casa, y en pasos,
     jugadores.Mapa), distancia a su hermana (en línea recta), los tres balances CON las filas de la pieza (las seis de criaturas.jsonl de ese turno: el registro
     solo guarda sin ellas por día, no por turno) y la felicidad sin la pieza (0/1 en ese turno). Por partida, la media de las diferencias; intervalo del
     ocho sobre las partidas. «Por encima de la mediana de su aldea»: su felicidad de ese turno (0 o 1) por encima de la mediana de la de las demás.
  2. CÓMO MUEREN: fin.json (causa: hambre, bestia, terreno); las de B y D en el mundo normal, una por una.
  3. LA MEDICINA: cada medicina del suelo, seguida desde que aparece (evento «aparece» o el registro de objetos del turno 0) hasta que la cogen (coger del suelo,
     en la casilla de quien la coge; si hay varias, la más vieja) o la dejan (dejar en el suelo: una nueva). Comprobado contra los registros de objetos de cada
     4 turnos. Ve = medicinas distintas que ha tenido a la vista; coge = coger medicina del suelo; usa = comer medicina, con su vida del turno anterior.
     HERIDA Y SABE DÓNDE: turnos con vida < 70 (la banda «herida» que el mundo deja ver) y alguna medicina que ella ha visto y sigue en el suelo; un episodio es
     una racha de esos turnos; «va a por ella»: coge una medicina en esa racha o en el turno siguiente.
  4. EL ÁRBOL (como cuentas_C7): lo ve con un árbol activo a la vista; coge fruta de un matorral pegado a un árbol activo; la lleva a casa: fruta dulce que sale
     de su bolsa (comer, dejar o dar) estando en su casa; la da: dar con origen «dulce». Dentro de un viaje: la primera vez que lo ve cae dentro de un viaje de
     mirar (en A y C, de ir_frontera). Sin coger: arbol.json (frutos puestos y frutos que se pierden).
  5. HASTA DÓNDE (B): viajes (de la decisión de ir a mirar a la siguiente decisión): turnos y la mayor distancia a casa en el viaje (en línea recta y en pasos).
     El mapa (las 2 304 casillas, como n_arena) sin ver por ninguna criatura de la aldea el día 40, por terreno y en las esquinas (las casillas a 12 o menos de
     dos bordes); lo visto por la aldea entre todas los días 10 y 40, frente a lo de cada una de media.
  6. LA FRUTA QUE SE PUDRE EN LA MATA: libro_C7 (podrido_por_sitio: matorral_salvaje, matorral_bosque). En B, la de los matorrales salvajes, matorral a matorral
     (registro_C16: la fruta de cada matorral cada turno; lo que baja sin que nadie lo coja de un matorral pegado), y si alguna criatura viva de la aldea lo
     había visto alguna vez. Comprobado contra el libro.
   python3 cuentas_C17.py -> salida/cuentas_C17.md y salida/cuentas_C17.json (las cachés por partida, cuentas_C17.json, fuera del commit)"""
import gzip, json, os, statistics as st, sys
from collections import Counter, defaultdict, deque
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import cuentas_C16 as K16
K7, K8, EV = K16.K7, K16.K8, K16.EV
from jugadores import Mapa
A_, B_, C_, D_ = K16.A_, K16.B_, K16.C_, K16.D_; JUG, NJ = K16.JUG, K16.NJ
MUNDOS, NOM, DIA, DIA_F, VF, CASA, her = K7.MUNDOS, K7.NOM, K7.DIA, K7.DIA_F, K7.VF, K7.CASA, K7.her
SEM = K16.SEM; ruta = K16.ruta; HERIDA = 70.0; ESQ = 12
VARS = ("hambre", "bolsa", "vida", "cansancio", "casa_recta", "casa_pasos", "hermana", "bal_cuerpo", "bal_recursos", "bal_vinculo", "feliz")


def una(x):
    v, mu, s = x; d = ruta(v, mu, s); cache = os.path.join(d, "cuentas_C17.json")
    if os.path.exists(cache): return json.load(open(cache))
    mp = json.load(open(os.path.join(d, "mapa_C7.json"))); W, H = mp["ancho"], mp["alto"]; TER = mp["terreno"]; M = Mapa(mp)
    DC = {h: M.distancias([tuple(q) for q in c["celdas"]]) for h, c in mp["casas"].items()}
    L_ = list(K7.gz(os.path.join(d, "mundo.jsonl.gz"))); R = json.load(gzip.open(os.path.join(d, "registro_C16.json.gz"), "rt", encoding="utf-8"))
    FE = R["feliz"]; FR = R["fruta"]; ORD = [tuple(q) for q in R["matorrales_C16"]]
    DEC = defaultdict(list)
    for o in K7.gz(os.path.join(d, "dec_C7.jsonl.gz")): DEC[o[1]].append(o)
    mira = lambda q: q in K7.MIRA if v in (B_, D_) else q == "ir_frontera"
    VIA = {a: [] for a in DEC}
    for a, DL in DEC.items():
        DL.sort(key=lambda o: o[0])
        for j, o in enumerate(DL):
            if o[2] in DIA_F and mira(o[3]) and j + 1 < len(DL): VIA[a].append((o[0], DL[j + 1][0], o[4]))
    en_viaje = lambda a, u: any(t0 < u <= t1 for t0, t1, _ in VIA.get(a, []))
    zona = lambda p: {"s": "salvaje", "b": "bosque"}.get(TER[p[1]][p[0]] if 0 <= p[1] < len(TER) and 0 <= p[0] < len(TER[0]) else "?", "otra")
    vis = defaultdict(set); mat_vis = defaultdict(set); MAT = {(m[0], m[1]): m[2] for m in mp["matorrales"]}
    med = {}; med_id = 0; med_cel = defaultdict(deque); med_visto = defaultdict(set); chk_med = [0, 0]
    out = {"v": v, "mu": mu, "s": s}
    if L_[0].get("objetos"):
        for c in L_[0]["objetos"].get("suelo", []):
            if c[2] == "medicina": med_id += 1; med[med_id] = (c[0], c[1]); med_cel[(c[0], c[1])].append(med_id)
    Cmed = defaultdict(lambda: {"ve": 0, "coge": 0, "usa": 0, "vida_usa": [], "coge_en_viaje": 0, "coge_fuera": 0, "coge_sin_ver": 0})
    epis = defaultdict(lambda: [0, 0]); en_epi = {}; ARB = defaultdict(lambda: {"ve": None, "coge": 0, "casa": 0, "da": 0})
    union_dia = {}; rot = [0, 0]; rot_total = 0
    prev = None
    for i, L in enumerate(L_):
        t = L["turno"]; r = VF[L["fase"]]; src = prev if prev is not None else L
        act = [(a_[0], a_[1]) for a_ in (L.get("arboles") or []) if a_[2] is not None]
        presentes = dict(med)
        for a, g in src["agentes"].items():
            if g["cuerpo"]["muerta"] or L["agentes"][a]["cuerpo"]["muerta"]: continue
            x0, y0 = g["pos"]; S = vis[a]
            for y in range(max(1, y0 - r), min(H, y0 + r) + 1):
                for x_ in range(max(1, x0 - r), min(W, x0 + r) + 1): S.add((x_, y))
            for q in MAT:
                if max(abs(q[0] - x0), abs(q[1] - y0)) <= r: mat_vis[a].add(q)
            for k, q in presentes.items():
                if k not in med_visto[a] and max(abs(q[0] - x0), abs(q[1] - y0)) <= r: med_visto[a].add(k); Cmed[a]["ve"] += 1
            # herida y sabe dónde hay una medicina (lo del turno anterior)
            sabe = any(k in med_visto[a] for k in presentes); her_ = g["cuerpo"]["vida"] < HERIDA; Ep = en_epi.setdefault(a, {"on": False, "pick": False, "gracia": False})
            if her_ and sabe:
                if not Ep["on"]: epis[a][0] += 1; Ep.update(on=True, pick=False)
                Ep["gracia"] = False
            else: Ep["gracia"] = Ep["on"]; Ep["on"] = False
        # el árbol (como cuentas_C7: desde la casilla de ahora)
        for a, g in L["agentes"].items():
            if g["cuerpo"]["muerta"]: continue
            p = tuple(g["pos"])
            if ARB[a]["ve"] is None and any(max(abs(p[0] - q[0]), abs(p[1] - q[1])) <= VF[L["fase"]] for q in act): ARB[a]["ve"] = t
        # lo que pasa este turno
        for e in L.get("eventos") or []:
            if isinstance(e, dict) and e.get("aparece") == "medicina":
                med_id += 1; q = tuple(e["en"]); med[med_id] = q; med_cel[q].append(med_id)
        for a, g in L["agentes"].items():
            if g.get("resultado") != "ok": continue
            ac, tp = g.get("accion"), g.get("tipo"); p = tuple(g["pos"])
            if tp == "medicina" and ac == "coger" and g.get("de") == "suelo":
                Cmed[a]["coge"] += 1
                if med_cel[p]:
                    k = med_cel[p].popleft(); med.pop(k, None)
                    if k in med_visto[a]:
                        if en_viaje(a, t): Cmed[a]["coge_en_viaje"] += 1
                        else: Cmed[a]["coge_fuera"] += 1
                    else: Cmed[a]["coge_sin_ver"] += 1
                Ep = en_epi.get(a)
                if Ep and (Ep["on"] or Ep["gracia"]) and not Ep["pick"]: epis[a][1] += 1; Ep["pick"] = True
            if tp == "medicina" and ac == "dejar" and g.get("en") == "suelo": med_id += 1; med[med_id] = p; med_cel[p].append(med_id)
            if tp == "medicina" and ac == "comer": Cmed[a]["usa"] += 1; Cmed[a]["vida_usa"].append(prev["agentes"][a]["cuerpo"]["vida"] if prev else None)
            if tp == "comida" and ac == "coger" and g.get("de") == "matorral" and any(max(abs(p[0] - q[0]), abs(p[1] - q[1])) <= 1 for q in act): ARB[a]["coge"] += 1
            if prev is not None and ac in ("comer", "dejar", "dar"):
                n0 = (prev["agentes"][a].get("bolsa_origen") or []).count("dulce"); n1 = (g.get("bolsa_origen") or []).count("dulce")
                if n0 > n1 and CASA.get(p) == a[0]: ARB[a]["casa"] += n0 - n1
                if ac == "dar" and g.get("origen") == "dulce": ARB[a]["da"] += 1
        if "objetos" in L:                                                      # (la comprobación de la medicina, cada 4 turnos)
            real = Counter((c[0], c[1]) for c in L["objetos"].get("suelo", []) if c[2] == "medicina"); mio = Counter(med.values()); chk_med[0] += 1; chk_med[1] += real == mio
        # la fruta que se pudre en los matorrales salvajes (B)
        if v == B_ and i > 0 and i < len(FR):
            coge = Counter()
            for a, g in L["agentes"].items():
                if g.get("resultado") == "ok" and g.get("accion") == "coger" and g.get("de") == "matorral":
                    p = tuple(g["pos"]); cand = [q for q in ORD if max(abs(p[0] - q[0]), abs(p[1] - q[1])) <= 1]
                    if cand: coge[cand[0]] += 1
            for j, q in enumerate(ORD):
                if FR[i][j] == "~" or FR[i - 1][j] == "~": continue
                dlt = ord(FR[i - 1][j]) - ord(FR[i][j]) - coge.get(q, 0)
                if dlt > 0 and MAT.get(q) == "salvaje":
                    rot_total += dlt; sabido = any(q in mat_vis[a] for a, g in L["agentes"].items() if not g["cuerpo"]["muerta"])
                    rot[0] += dlt * sabido; rot[1] += dlt
        if (t + 1) % DIA == 0 and (t + 1) // DIA in (10, 40):
            U = set().union(*vis.values()) if vis else set()
            union_dia[(t + 1) // DIA] = {"union": len(U) / (W * H), "sin_ver": [[q[0], q[1]] for q in ((x_, y) for y in range(1, H + 1) for x_ in range(1, W + 1)) if q not in U]}
        prev = L
    out["chk_med"] = chk_med
    out["med"] = {a: dict(z) for a, z in Cmed.items()}; out["epis"] = {a: z for a, z in epis.items()}
    out["arbol"] = {a: dict(z, ve_en_viaje=(en_viaje(a, z["ve"]) if z["ve"] is not None else None)) for a, z in ARB.items()}
    ar = json.load(open(os.path.join(d, "arbol.json"))); out["arbol_frutos"] = [ar.get("frutos_puestos"), ar.get("frutos_se_pierden")]
    lib = json.load(open(os.path.join(d, "libro_C7.json"))); pps = lib["stats"].get("podrido_por_sitio", {})
    out["podrido_mata"] = {"salvaje": pps.get("comida:matorral_salvaje", 0), "bosque": pps.get("comida:matorral_bosque", 0)}
    if v == B_: out["rot_salvaje_sabido"] = rot
    dias = {o["dia"]: o["c"] for o in K7.gz(os.path.join(d, "dia_C7.jsonl.gz"))}
    out["mapa"] = {k: {"union": union_dia.get(k, {}).get("union"), "cada_una": st.mean(y["vistas"] / y["n_arena"] for y in (dias.get(k - 1) or {}).values()) if dias.get(k - 1) else None,
                       "sin_ver": union_dia.get(k, {}).get("sin_ver")} for k in (10, 40)}
    sv = [tuple(q) for q in (out["mapa"][40]["sin_ver"] or [])]
    esq = lambda q: (min(q[0] - 1, W - q[0]) < ESQ) and (min(q[1] - 1, H - q[1]) < ESQ)
    out["sin_ver_40"] = {"total": len(sv), "bosque": sum(1 for q in sv if zona((q[0], q[1])) == "bosque"), "salvaje": sum(1 for q in sv if zona((q[0], q[1])) == "salvaje"),
                         "otra": sum(1 for q in sv if zona((q[0], q[1])) not in ("bosque", "salvaje")), "esquinas": sum(1 for q in sv if esq(q))}
    for k in (10, 40): out["mapa"][k].pop("sin_ver", None)
    # muertes
    fin = json.load(open(os.path.join(d, "fin.json"))); out["causas"] = dict(Counter(m["causa"] for m in fin["muertes"]))
    if mu == "normal" and v in (B_, D_):
        ML = []
        for m in fin["muertes"]:
            a = m["criatura"]; tm = m["turno"]; lv = max(u for u in range(max(0, tm - DIA), min(tm, len(L_) - 1) + 1) if not L_[u]["agentes"][a]["cuerpo"]["muerta"])
            p = tuple(L_[lv]["agentes"][a]["pos"]); dm = tm // DIA
            def fuera(dd):
                n0 = next((u for u in range(dd * DIA, min((dd + 1) * DIA, len(L_))) if L_[u]["fase"] == "noche"), None)
                if n0 is None or n0 > lv: return None
                return CASA.get(tuple(L_[n0]["agentes"][a]["pos"])) != a[0]
            md = {o[0] // DIA for o in VIA.get(a, [])}
            ser = [[u - tm, L_[u]["agentes"][a]["cuerpo"]["hambre"], L_[u]["agentes"][a]["cuerpo"]["vida"]] for u in range(max(0, tm - 200), lv + 1, 20)]
            ML.append({"semilla": s, "criatura": a, "dia": dm + 1, "turno_dia": tm % DIA, "fase": L_[min(tm, len(L_) - 1)]["fase"], "causa": m["causa"], "pos": list(p), "zona": zona(p),
                       "casa_recta": K8.d_casa(a, p), "casa_pasos": DC[a[0]].get(p), "fuera_esa_noche": fuera(dm), "fuera_la_anterior": fuera(dm - 1) if dm else None,
                       "mira_hoy": dm in md, "mira_ayer": (dm - 1) in md, "hambre_vida_200": ser})
        out["muertes_normal"] = ML
    # 1. quién sale (B y D) y 5. hasta dónde (B)
    if v in (B_, D_):
        need = {t0 for a in VIA for t0, _, _ in VIA[a]}; SE = {}
        for Lc in K7.gz(os.path.join(d, "criaturas.jsonl.gz")):
            if Lc["turno"] in need: SE[Lc["turno"]] = {a: c.get("seis") for a, c in (Lc.get("criaturas") or {}).items()}
        def estado(a, t):
            g = L_[t - 1]["agentes"][a] if t > 0 else L_[0]["agentes"][a]; c = g["cuerpo"]; p = tuple(g["pos"]); s6 = (SE.get(t) or {}).get(a)
            h_ = L_[t - 1]["agentes"].get(her(a)) if t > 0 else None
            return {"hambre": c["hambre"], "bolsa": (g.get("bolsa") or []).count("comida"), "vida": c["vida"], "cansancio": c["cansancio"], "casa_recta": K8.d_casa(a, p),
                    "casa_pasos": DC[a[0]].get(p), "hermana": max(abs(p[0] - h_["pos"][0]), abs(p[1] - h_["pos"][1])) if h_ and not h_["cuerpo"]["muerta"] else None,
                    "bal_cuerpo": s6["placer"] - s6["displacer"] if s6 else None, "bal_recursos": s6["alegria"] - s6["enfado"] if s6 else None,
                    "bal_vinculo": s6["amor"] - s6["tristeza"] if s6 else None, "feliz": int(FE[a][t]) if len(FE.get(a, "")) > t and FE[a][t] in "01" else None}
        Q = []
        for a in VIA:
            for t0, t1, zn in VIA[a]:
                yo = estado(a, t0)
                if yo["feliz"] is None: continue
                otras = [estado(b, t0) for b in FE if b != a and len(FE[b]) > t0 and FE[b][t0] in "01"]
                if not otras: continue
                dif = {k: (yo[k] - st.mean(o[k] for o in otras if o[k] is not None)) if yo[k] is not None and any(o[k] is not None for o in otras) else None for k in VARS}
                fo = sorted(o["feliz"] for o in otras)
                Q.append({"zona": zn, "dia": t0 // DIA + 1, "dif": dif, "yo": yo, "sobre_mediana": yo["feliz"] > st.median(fo)})
        out["sale"] = Q
        if v == B_:
            T5 = []
            for a in VIA:
                for t0, t1, zn in VIA[a]:
                    ps = [tuple(L_[u]["agentes"][a]["pos"]) for u in range(t0, min(t1, len(L_) - 1) + 1) if not L_[u]["agentes"][a]["cuerpo"]["muerta"]]
                    T5.append([t1 - t0, max((K8.d_casa(a, p) for p in ps), default=None), max((DC[a[0]].get(p, 0) for p in ps), default=None)])
            out["viajes"] = T5
    json.dump(out, open(cache, "w"), ensure_ascii=False)
    return out


def f(x, n=3): return "—" if x is None else f"{x:+.{n}f}".replace(".", ",")
def g(x, n=3): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def fb(b, n=3): return "—" if not b["n"] else f"{f(b['media'], n)} [{f(b['lo'], n)}, {f(b['hi'], n)}] ({b['n']})"
def pct(L, q): L = sorted(L); return L[min(len(L) - 1, int(q * (len(L) - 1) + 0.5))] if L else None


if __name__ == "__main__":
    with Pool(8) as p: Rs = p.map(una, [(v, mu, s) for v in JUG for mu in MUNDOS for s in SEM])
    G = {(r["v"], r["mu"], r["s"]): r for r in Rs}; out = []; w = out.append; J = {}
    w("# C17: los límites, con las 800 partidas selladas del C16\n"); w("**Todo esto es observación, no apuesta.** Solo cuentas sobre las partidas ya jugadas.\n")
    ck = [sum(r["chk_med"][i] for r in Rs) for i in range(2)]
    w(f"Comprobación de la medicina seguida: {ck[1]} de {ck[0]} registros de objetos (cada 4 turnos) con las mismas medicinas en las mismas casillas.\n")
    # ── 1 ──
    w("## 1. Quién sale a mirar\n")
    w("La que sale menos la media de las demás vivas y despiertas de su aldea, en el turno en que decide. Por partida, la media de las diferencias; intervalo del ocho sobre las partidas. Los balances son CON las filas de la pieza (el registro no guarda los de sin ella turno a turno). «Feliz» es la felicidad sin la pieza de ese turno (0 o 1).\n")
    NOMV = {"hambre": "hambre", "bolsa": "comida en la bolsa", "vida": "vida", "cansancio": "cansancio", "casa_recta": "distancia a casa (recta)", "casa_pasos": "distancia a casa (pasos)",
            "hermana": "distancia a la hermana (recta)", "bal_cuerpo": "balance de cuerpo (con)", "bal_recursos": "balance de recursos (con)", "bal_vinculo": "balance de vínculo (con)", "feliz": "felicidad sin la pieza (0/1)"}
    GRUP = [("todas", lambda q, mu: True), ("bosque", lambda q, mu: q["zona"] == "bosque"), ("salvaje", lambda q, mu: q["zona"] == "salvaje"), ("días 1-10", lambda q, mu: q["dia"] <= 10), ("días 11-40", lambda q, mu: q["dia"] > 10)] + [(NOM[m], (lambda m: lambda q, mu: mu == m)(m)) for m in MUNDOS]
    for v in (B_, D_):
        w(f"\n### {NJ[v]}\n"); w("| | " + " | ".join(n for n, _ in GRUP) + " |"); w("|---|" + "---|" * len(GRUP))
        for k in VARS:
            cel = []
            for nm, fl in GRUP:
                P_ = [st.mean(q["dif"][k] for q in r["sale"] if fl(q, r["mu"]) and q["dif"][k] is not None) for r in Rs if r["v"] == v and any(fl(q, r["mu"]) and q["dif"][k] is not None for q in r["sale"])]
                cel.append(fb(EV.boot(P_), 2)); J[f"1|{NJ[v]}|{k}|{nm}"] = EV.boot(P_)
            w(f"| {NOMV[k]} | " + " | ".join(cel) + " |")
        for nm, fl in GRUP[:5]:
            Q = [q for r in Rs if r["v"] == v for q in r["sale"] if fl(q, r["mu"])]
            if Q: w(f"\n- {nm}: salidas {len(Q)}; la que sale está feliz (sin la pieza) en el {g(100 * st.mean(q['yo']['feliz'] for q in Q), 1)} %; por encima de la mediana de su aldea en el {g(100 * st.mean(q['sobre_mediana'] for q in Q), 1)} %; su hambre media {g(st.mean(q['yo']['hambre'] for q in Q), 1)}, su vida media {g(st.mean(q['yo']['vida'] for q in Q), 1)}, a {g(st.mean(q['yo']['casa_recta'] for q in Q), 1)} de casa en línea recta.")
    # ── 2 ──
    w("\n## 2. Cómo mueren\n"); w("| mundo | criatura | hambre | bestia | terreno (heridas) | total |"); w("|---|---|---|---|---|---|")
    for mu in MUNDOS + ("todos",):
        for v in JUG:
            c = Counter()
            for r in Rs:
                if r["v"] == v and (mu == "todos" or r["mu"] == mu): c.update(r["causas"])
            w(f"| {NOM.get(mu, '**los cinco**')} | {NJ[v]} | {c['hambre']} | {c['bestia']} | {c['terreno']} | {sum(c.values())} |")
    for v in (B_, D_):
        ML = [m for r in Rs if r["v"] == v and r["mu"] == "normal" for m in r.get("muertes_normal", [])]
        w(f"\n### Las muertes de {NJ[v]} en el mundo normal ({len(ML)})\n")
        w("| semilla | criatura | día | turno del día (fase) | causa | dónde (zona) | a casa: recta · pasos | fuera esa noche · la anterior | fue a mirar ese día · el anterior | hambre (200 antes → al final) | vida (200 antes → al final; la menor) |"); w("|---|---|---|---|---|---|---|---|---|---|---|")
        for m in sorted(ML, key=lambda m: (m["semilla"], m["dia"])):
            hv = m["hambre_vida_200"]; sn = lambda b: "—" if b is None else ("sí" if b else "no")
            w(f"| {m['semilla']} | {m['criatura']} | {m['dia']} | {m['turno_dia']} ({m['fase']}) | {m['causa']} | {m['pos']} ({m['zona']}) | {m['casa_recta']} · {m['casa_pasos']} | {sn(m['fuera_esa_noche'])} · {sn(m['fuera_la_anterior'])} | {sn(m['mira_hoy'])} · {sn(m['mira_ayer'])} | "
              f"{g(hv[0][1], 1)} → {g(hv[-1][1], 1)} | {g(hv[0][2], 1)} → {g(hv[-1][2], 1)}; {g(min(x[2] for x in hv), 1)} |")
    J["2"] = {NJ[v]: [m for r in Rs if r["v"] == v and r["mu"] == "normal" for m in r.get("muertes_normal", [])] for v in (B_, D_)}
    # ── 3 ──
    w("\n## 3. La medicina\n")
    pc = lambda r, k: sum(z[k] for z in r["med"].values()) / 8.0
    w("| | " + " | ".join(NJ[v] for v in JUG) + " | B − A | D − C |"); w("|---|" + "---|" * 6)
    for k, nm in (("ve", "medicinas distintas que ve, por criatura"), ("coge", "que coge, por criatura"), ("usa", "que usa, por criatura")):
        mm = [st.mean(pc(r, k) for r in Rs if r["v"] == v) for v in JUG]
        w(f"| {nm} | " + " | ".join(g(x, 2) for x in mm) + f" | {fb(EV.boot([pc(G[(B_, mu, s)], k) - pc(G[(A_, mu, s)], k) for mu in MUNDOS for s in SEM]), 2)} | {fb(EV.boot([pc(G[(D_, mu, s)], k) - pc(G[(C_, mu, s)], k) for mu in MUNDOS for s in SEM]), 2)} |")
    vu = {v: [x for r in Rs if r["v"] == v for z in r["med"].values() for x in z["vida_usa"] if x is not None] for v in JUG}
    w("| vida al usarla (media · mediana) | " + " | ".join(f"{g(st.mean(vu[v]), 1)} · {g(st.median(vu[v]), 1)}" if vu[v] else "—" for v in JUG) + " | | |")
    for v in (A_, B_):
        cv = sum(z["coge_en_viaje"] for r in Rs if r["v"] == v for z in r["med"].values()); cf = sum(z["coge_fuera"] for r in Rs if r["v"] == v for z in r["med"].values()); cs = sum(z["coge_sin_ver"] for r in Rs if r["v"] == v for z in r["med"].values())
        ep = [sum(z[i] for r in Rs if r["v"] == v for z in r["epis"].values()) for i in range(2)]
        w(f"\n- {NJ[v]}: de las medicinas que coge, vistas por primera vez dentro de un viaje de {'mirar' if v == B_ else 'ir_frontera'}: {cv}; fuera: {cf}; sin haberla visto antes de cogerla (la ve y la coge el mismo turno, o no se pudo seguir): {cs}.")
        w(f"- {NJ[v]}: episodios herida (vida < 70) sabiendo dónde hay una medicina: {ep[0]}; en {ep[1]} ({g(100 * ep[1] / ep[0], 1)} %) coge una medicina en la racha o el turno siguiente." if ep[0] else f"- {NJ[v]}: ningún episodio herida sabiendo dónde hay una medicina.")
    # ── 4 ──
    w("\n## 4. El árbol de fruta dulce\n")
    w("| | " + " | ".join(NJ[v] for v in JUG) + " |"); w("|---|" + "---|" * 4)
    def arb(v, fn): return [fn(z) for r in Rs if r["v"] == v for z in r["arbol"].values()]
    filas = [("criaturas que lo ven", lambda v: sum(1 for z in arb(v, lambda z: z) if z["ve"] is not None)),
             ("de ellas, cogen fruta", lambda v: sum(1 for z in arb(v, lambda z: z) if z["ve"] is not None and z["coge"] > 0)),
             ("fruta cogida", lambda v: sum(z["coge"] for z in arb(v, lambda z: z))), ("fruta dulce que sale de su bolsa en su casa", lambda v: sum(z["casa"] for z in arb(v, lambda z: z))),
             ("fruta dulce dada", lambda v: sum(z["da"] for z in arb(v, lambda z: z))), ("lo ven por primera vez dentro de un viaje", lambda v: sum(1 for z in arb(v, lambda z: z) if z["ve_en_viaje"])),
             ("… fuera de viaje", lambda v: sum(1 for z in arb(v, lambda z: z) if z["ve"] is not None and not z["ve_en_viaje"])),
             ("día en que lo ven por primera vez (mediana)", lambda v: st.median([z["ve"] // DIA + 1 for z in arb(v, lambda z: z) if z["ve"] is not None]) if any(z["ve"] is not None for z in arb(v, lambda z: z)) else None),
             ("frutos que pone el árbol (todas las partidas)", lambda v: sum(r["arbol_frutos"][0] or 0 for r in Rs if r["v"] == v)), ("frutos que se pierden sin coger", lambda v: sum(r["arbol_frutos"][1] or 0 for r in Rs if r["v"] == v))]
    for nm, fn in filas: w(f"| {nm} | " + " | ".join((g(fn(v), 1) if isinstance(fn(v), float) else str(fn(v))) for v in JUG) + " |")
    # ── 5 ──
    w("\n## 5. Hasta dónde llega (B)\n")
    T5 = [x for r in Rs if r["v"] == B_ for x in r["viajes"]]
    for i, nm in ((0, "turnos que dura un viaje"), (1, "distancia máxima a casa en el viaje, en línea recta"), (2, "… en pasos")):
        L5 = [x[i] for x in T5 if x[i] is not None]; w(f"- {nm}: mediana {g(st.median(L5), 1)}, percentil 90 {pct(L5, 0.9)}, máximo {max(L5)} ({len(L5)} viajes).")
    w("\n| | " + " | ".join(NJ[v] for v in JUG) + " |"); w("|---|" + "---|" * 4)
    for k in ("total", "bosque", "salvaje", "otra", "esquinas"): w(f"| casillas sin ver por ninguna el día 40, {k} (media por partida, de 2 304) | " + " | ".join(g(st.mean(r["sin_ver_40"][k] for r in Rs if r["v"] == v), 1) for v in JUG) + " |")
    for k in (10, 40):
        w(f"| mapa visto por la aldea entre todas, día {k} | " + " | ".join(g(st.mean(r["mapa"][str(k)]["union"] for r in Rs if r["v"] == v and r["mapa"][str(k)]["union"] is not None), 3) for v in JUG) + " |")
        w(f"| … por cada una de media, día {k} | " + " | ".join(g(st.mean(r["mapa"][str(k)]["cada_una"] for r in Rs if r["v"] == v and r["mapa"][str(k)]["cada_una"] is not None), 3) for v in JUG) + " |")
    # ── 6 ──
    w("\n## 6. La fruta que se pudre en la mata\n"); w("| mundo | sitio | A | B | B − A |"); w("|---|---|---|---|---|")
    for mu in MUNDOS + ("todos",):
        ms = MUNDOS if mu == "todos" else (mu,)
        for k in ("salvaje", "bosque"):
            a_ = [G[(A_, m, s)]["podrido_mata"][k] for m in ms for s in SEM]; b_ = [G[(B_, m, s)]["podrido_mata"][k] for m in ms for s in SEM]
            w(f"| {NOM.get(mu, '**los cinco**')} | matorral {k} | {g(st.mean(a_), 1)} | {g(st.mean(b_), 1)} | {fb(EV.boot([y - x for x, y in zip(a_, b_)]), 1)} |")
    rs = [r["rot_salvaje_sabido"] for r in Rs if r["v"] == B_]; li = sum(r["podrido_mata"]["salvaje"] for r in Rs if r["v"] == B_)
    w(f"\nEn B, de la fruta podrida en los matorrales salvajes ({sum(x[1] for x in rs)} contada matorral a matorral; el libro dice {li}), estaba en un matorral que alguna criatura viva de la aldea había visto: {sum(x[0] for x in rs)} ({g(100 * sum(x[0] for x in rs) / max(1, sum(x[1] for x in rs)), 1)} %).")
    for mu in MUNDOS:
        q = [G[(B_, mu, s)]["rot_salvaje_sabido"] for s in SEM]; w(f"- {NOM[mu]}: {sum(x[0] for x in q)} de {sum(x[1] for x in q)}.")
    json.dump(J, open(os.path.join(AQUI, "salida", "cuentas_C17.json"), "w"), ensure_ascii=False, indent=1, default=str)
    open(os.path.join(AQUI, "salida", "cuentas_C17.md"), "w", encoding="utf-8").write("\n".join(out) + "\n"); print(len(out))
