"""[P9] Prompt C8 (la curiosidad): lectura de las 200 partidas del taller C7 (partidas_C7/, lanza_C7.py). Solo lee: no se juega ni se rejuega nada.
Importa del ocho, sin tocarlo: cierre_v46 (la casa de cada casilla, la vista por fase, la hermana, el día), evalua_experimento_v5.boot (el intervalo del
ocho: bootstrap de la media, 10.000 remuestras, semilla 8, 95 %) y cuerpo_vc1.ALCANCE (lejos de la hermana: a más de 7, la voz media); y de cuentas_C7 la
ruta, la parte del día, los nombres y qué es ir a mirar (en A y C, su ir_frontera, solo de referencia).
POR CRIATURA Y PARTIDA (lo que el prompt no define, lo más simple, dicho aquí):
  - ir a mirar: parte de sus decisiones de día (mañana y tarde, de dec_C7) que lo son; viajes: cuántas son;
  - matorrales salvajes y del bosque conocidos y parte del mapa vista, al acabar el día 10 y el 40 (dia_C7; si ya no está viva, no cuenta);
  - daño en la zona salvaje: la vida que le baja de un turno al siguiente estando en una casilla salvaje (como cuentas_C7);
  - noches fuera: la parte de sus noches (primer turno de cada noche viva) que empieza fuera de su casa; lejos de la hermana: la parte de los turnos de día,
    las dos vivas, a más de 7 casillas; muerte: 1 si muere, y su causa (fin.json);
  - felicidad: la del ocho (evalua_experimento_v5.v5): la parte de sus turnos despierta con los tres balances de las seis > 0; también en los días 1-10 y 11-40;
  - LOS TRES BALANCES (los de esa felicidad, de las seis de criaturas.jsonl): cuerpo = placer − displacer, recursos = alegría − enfado, vínculo = amor −
    tristeza; la parte de sus turnos despierta por debajo de cero y su valor medio. En B y D las seis llevan la pieza dentro (es su foto de ahora); el
    registro no guarda turno a turno el balance de recursos sin la pieza, solo, por criatura, cuánto baja de media y en cuántos turnos cambia de signo
    (pieza_C7.json, en todos sus turnos vivos, también dormida): se dan aparte, como corrección;
  - VALIENTE MENOS PRUDENTE: en cada casa y partida, la hermana 1 (valiente) menos la 2 (prudente), si las dos tienen el dato; la media de las casas de
    la partida es la diferencia de la partida; el intervalo, el del ocho sobre las partidas (10 por mundo, 50 en conjunto).
  - B MENOS A, D MENOS C: la media de la aldea en cada partida, emparejada por semilla y mundo, con el intervalo del ocho.
LAS LLAMADAS (criaturas.jsonl, el campo «llama» de cada turno: la llamada que hace; su clase y su fuerza):
  - en el turno de la llamada: el hambre, la comida en la bolsa y la distancia a la hermana (viva) de quien llama, y la parte del día; de referencia, lo
    mismo en sus turnos despierta sin llamar;
  - «LLEGA ALGUIEN»: otra criatura viva que al llamar estaba a más de 3 casillas de donde se llamó llega a 1 casilla o menos en los 44 turnos siguientes (los
    44 de la voz de ir a casa; elegido así, no lo dice el prompt). A la primera que llega: si esa noche (la que sigue a la llamada, si se llamó de día) la
    empieza fuera de su casa, la vida que le baja en esos 44 turnos y si tiene una bestia a la vista (la vista de esa parte del día) en alguno;
  - la pieza en la foto de ahora: el registro no lo guarda turno a turno; solo puede estar de día (cuerpo_c7: las filas de la pieza solo de día), así que se
    dan las llamadas de día y de noche, y por criatura la parte de sus turnos con la pieza en la foto (pieza_C7.json).
LA BESTIA:
  - los viajes de ir a mirar que acaban más cerca de una bestia a la vista (los casos_cerca de cuentas_C7, en B y D): adónde (la zona, los pasos), y en los
    50 turnos siguientes: la vida, los golpes de la bestia, si muere, la menor distancia a una bestia y dónde acaba; las filas no están guardadas;
  - las muertes por la bestia en bestias que crían, en A y B: dónde (casilla y zona), la hora (turno del día y fase), la distancia a su casa y a su hermana,
    y si ese día o el anterior eligió ir a mirar (en A, ir_frontera).
   python3 cuentas_C8.py  -> partidas_C7/*/cuentas_C8.json (por partida, fuera del commit) y salida/cuentas_C8.md, salida/cuentas_C8.json"""
import gzip, json, os, statistics as st, sys
from collections import Counter, defaultdict
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8")); sys.path.insert(0, AQUI); sys.path.insert(0, P8)
sys.argv = sys.argv[:1]
import cuentas_C7 as K7
EV, C46, VC = K7.EV, K7.C46, K7.VC
A_, B_, C_, D_, JUG, NJ, MUNDOS, NOM, SEM, DIA, VF, CASA, cheb, her = K7.A_, K7.B_, K7.C_, K7.D_, K7.JUG, K7.NJ, K7.MUNDOS, K7.NOM, K7.SEM, K7.DIA, K7.VF, K7.CASA, K7.cheb, K7.her
DIA_F, LEJOS, ruta, gz, mira = K7.DIA_F, K7.LEJOS, K7.ruta, K7.gz, K7.mira
VENT = 44; LLEGA, LEJOS_LLAMADA, TRAS = 1, 3, 50
CASAS = defaultdict(list)
for p_, h_ in CASA.items(): CASAS[h_].append(p_)
def d_casa(a, p): return min(cheb(p, q) for q in CASAS[a[0]])


def una(x):
    v, mu, s = x; d = ruta(v, mu, s); cache = os.path.join(d, "cuentas_C8.json")
    if os.path.exists(cache): return json.load(open(cache))
    mp = json.load(open(os.path.join(d, "mapa_C7.json")))["terreno"]; zona = lambda p: {"s": "salvaje", "b": "bosque"}.get(mp[p[1]][p[0]], "otra")
    fin = json.load(open(os.path.join(d, "fin.json"))); muere = {m["criatura"]: m for m in fin["muertes"]}
    # ── el mundo, turno a turno ──
    POS = {}; VIDA = {}; DORM = {}; FASE = {}; BES = {}; PEGA = defaultdict(list); HAM = {}; BOL = {}
    for L in gz(os.path.join(d, "mundo.jsonl.gz")):
        t = L["turno"]; FASE[t] = L["fase"]; BES[t] = [tuple(b["pos"]) for b in (L.get("bestias") or []) if b.get("pos") is not None]
        for e in L.get("eventos") or []:
            if "bestia_pega" in e: PEGA[e["bestia_pega"]].append(t)
        for a, g in L["agentes"].items():
            if g["cuerpo"]["muerta"]: continue
            POS[(t, a)] = tuple(g["pos"]); VIDA[(t, a)] = g["cuerpo"]["vida"]; DORM[(t, a)] = bool(g["cuerpo"].get("dormida"))
            HAM[(t, a)] = g["cuerpo"]["hambre"]; BOL[(t, a)] = (g.get("bolsa") or []).count("comida")
    T = sorted(FASE); CR = sorted({a for _, a in POS})
    R = {a: {"dano_salvaje": 0.0, "noches": 0, "noches_fuera": 0, "lejos": [0, 0], "muere": int(a in muere), "causa": (muere.get(a) or {}).get("causa"),
             "desp": [0, 0], "desp_p": {"1-10": [0, 0], "11-40": [0, 0]}, "bal": {k: [0, 0, 0.0] for k in ("cuerpo", "recursos", "vinculo")},
             "dec_dia": 0, "mira": 0, "llamadas": Counter(), "llama_fase": Counter(), "llama_ctx": [0, 0.0, 0.0, 0.0, 0], "ref_ctx": [0, 0.0, 0.0, 0.0, 0]} for a in CR}
    noche_vista = set()
    for t in T:
        fz = FASE[t]
        for a in CR:
            p = POS.get((t, a))
            if p is None: continue
            if (t - 1, a) in VIDA and zona(p) == "salvaje": R[a]["dano_salvaje"] += max(0.0, VIDA[(t - 1, a)] - VIDA[(t, a)])
            if fz == "noche" and (a, t // DIA) not in noche_vista:
                noche_vista.add((a, t // DIA)); R[a]["noches"] += 1; R[a]["noches_fuera"] += CASA.get(p) != a[0]
            if fz in DIA_F and (t, her(a)) in POS: R[a]["lejos"][1] += 1; R[a]["lejos"][0] += cheb(p, POS[(t, her(a))]) > LEJOS
    # ── las seis, la felicidad, los balances y las llamadas ──
    LL = []
    for L in gz(os.path.join(d, "criaturas.jsonl.gz")):
        t = L["turno"]
        for a, c in (L.get("criaturas") or {}).items():
            if (t, a) not in POS: continue
            s_ = c.get("seis"); ll = c.get("llama"); dh = cheb(POS[(t, a)], POS[(t, her(a))]) if (t, her(a)) in POS else None
            if ll:
                R[a]["llamadas"][ll["llamada"]] += 1; R[a]["llama_fase"][FASE[t]] += 1; LL.append((t, a, ll["llamada"]))
                z = R[a]["llama_ctx"]; z[0] += 1; z[1] += HAM[(t, a)]; z[2] += BOL[(t, a)]
                if dh is not None: z[3] += dh; z[4] += 1
            if not s_ or DORM[(t, a)]: continue
            if not ll:
                z = R[a]["ref_ctx"]; z[0] += 1; z[1] += HAM[(t, a)]; z[2] += BOL[(t, a)]
                if dh is not None: z[3] += dh; z[4] += 1
            b = {"cuerpo": s_["placer"] - s_["displacer"], "recursos": s_["alegria"] - s_["enfado"], "vinculo": s_["amor"] - s_["tristeza"]}
            f = all(x > 0 for x in b.values()); R[a]["desp"][0] += 1; R[a]["desp"][1] += f
            pp = R[a]["desp_p"]["1-10" if t // DIA < 10 else "11-40"]; pp[0] += 1; pp[1] += f
            for k, x in b.items(): R[a]["bal"][k][0] += 1; R[a]["bal"][k][1] += x < 0; R[a]["bal"][k][2] += x
    # ── qué pasa después de llamar ──
    ll_out = Counter(); llega_c = Counter()
    for t, a, cl in LL:
        pc = POS[(t, a)]; ll_out[cl] += 1; quien = None
        for k in range(1, VENT + 1):
            for b in CR:
                if b == a or (t, b) not in POS or cheb(POS[(t, b)], pc) <= LEJOS_LLAMADA: continue
                if (t + k, b) in POS and cheb(POS[(t + k, b)], pc) <= LLEGA: quien = (b, k); break
            if quien: break
        if not quien: continue
        b, k = quien; llega_c[cl + "|llega"] += 1; llega_c[cl + "|hermana"] += b == her(a)
        vb = sum(max(0.0, VIDA[(u - 1, b)] - VIDA[(u, b)]) for u in range(t + 1, t + VENT + 1) if (u, b) in VIDA and (u - 1, b) in VIDA)
        llega_c[cl + "|dano"] += vb; llega_c[cl + "|con_dano"] += vb > 0
        llega_c[cl + "|bestia"] += any((u, b) in POS and any(cheb(POS[(u, b)], q) <= VF[FASE[u]] for q in BES.get(u, [])) for u in range(t, t + VENT + 1) if u in FASE)
        n0 = (t // DIA) * DIA + next((i for i in range(DIA) if FASE.get((t // DIA) * DIA + i) == "noche"), 280)
        if n0 < t: n0 += DIA
        if (n0, b) in POS and n0 - t <= DIA: llega_c[cl + "|noche"] += 1; llega_c[cl + "|noche_fuera"] += CASA.get(POS[(n0, b)]) != b[0]
    # ── las decisiones ──
    MIRA_T = defaultdict(set)
    for o in gz(os.path.join(d, "dec_C7.jsonl.gz")):
        t, a, fz, q = o[0], o[1], o[2], o[3]
        if fz not in DIA_F or a not in R: continue
        R[a]["dec_dia"] += 1
        if mira(v, q): R[a]["mira"] += 1; MIRA_T[a].add(t // DIA)
    dias = {o["dia"]: o["c"] for o in gz(os.path.join(d, "dia_C7.jsonl.gz"))}
    for a in CR:
        for k_ in (10, 40):
            y = (dias.get(k_ - 1) or {}).get(a)
            R[a][f"mat_salvaje_{k_}"] = y["mat"]["salvaje"] if y else None; R[a][f"mat_bosque_{k_}"] = y["mat"]["bosque"] if y else None
            R[a][f"vista_{k_}"] = y["vistas"] / y["n_arena"] if y else None
    pz = json.load(open(os.path.join(d, "pieza_C7.json")))["pieza"]
    for a in CR:
        z = pz.get(a)
        if z: R[a]["pz"] = {"turnos": z["turnos"], "con_pieza": z["con_pieza"], "rec_baja": z["rec_baja"] / z["turnos"] if z["turnos"] else None,
                            "rec_cambia_signo": z["rec_cambia_signo"] / z["turnos"] if z["turnos"] else None}
    # ── la bestia: los casos de cuentas_C7 y las muertes ──
    casos = []
    for t, a, q, dist, nu in json.load(open(os.path.join(d, "cuentas_C7.json")))["casos_cerca"]:
        p0 = POS.get((t, a)); bb = BES.get(t, []); fut = [u for u in range(t + 1, t + TRAS + 1) if (u, a) in POS]
        dmin = min((cheb(POS[(u, a)], q_) for u in fut for q_ in BES.get(u, [])), default=None)
        casos.append({"t": t, "dia": t // DIA + 1, "turno_dia": t % DIA, "fase": FASE[t], "a": a, "que": q, "pasos": dist, "nuevo": nu, "pos": p0, "zona_pos": zona(p0) if p0 else None,
                      "bestia_a": min((cheb(p0, q_) for q_ in bb), default=None) if p0 else None, "vida0": VIDA.get((t, a)),
                      "vida50": VIDA.get((fut[-1], a)) if fut else None, "golpes50": sum(1 for u in PEGA[a] if t < u <= t + TRAS), "muere50": int(a in muere and muere[a]["turno"] <= t + TRAS),
                      "dmin_bestia50": dmin, "pos50": POS.get((fut[-1], a)) if fut else None, "zona50": zona(POS[(fut[-1], a)]) if fut else None,
                      "casa50": d_casa(a, POS[(fut[-1], a)]) if fut else None, "causa": (muere.get(a) or {}).get("causa")})
    muertes_b = []
    if mu == "bestias_crian" and v in (A_, B_):
        for a, m in muere.items():
            if m["causa"] != "bestia": continue
            t = max(u for u in range(m["turno"] - DIA, m["turno"] + 1) if (u, a) in POS); p = POS[(t, a)]
            muertes_b.append({"a": a, "turno": m["turno"], "dia": m["turno"] // DIA + 1, "turno_dia": m["turno"] % DIA, "fase": FASE.get(t), "pos": p, "zona": zona(p),
                              "en_casa": CASA.get(p) == a[0], "d_casa": d_casa(a, p), "d_hermana": cheb(p, POS[(t, her(a))]) if (t, her(a)) in POS else None,
                              "dormida": DORM[(t, a)], "mira_hoy": (m["turno"] // DIA) in MIRA_T[a], "mira_ayer": (m["turno"] // DIA - 1) in MIRA_T[a]})
    for a in CR:
        R[a]["llamadas"] = dict(R[a]["llamadas"]); R[a]["llama_fase"] = dict(R[a]["llama_fase"])
    out = {"v": v, "mu": mu, "s": s, "R": R, "ll": dict(ll_out), "llega": dict(llega_c), "casos": casos, "muertes_b": muertes_b}
    json.dump(out, open(cache, "w"), ensure_ascii=False)
    return out


# ── las tablas ──
def f(x, n=2): return "—" if x is None else f"{x:+.{n}f}".replace(".", ",")
def g(x, n=2): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def fb(b, n=2): return "—" if not b["n"] else f"{f(b['media'], n)} [{f(b['lo'], n)}, {f(b['hi'], n)}]"
def pc(a, b): return "—" if not b else f"{100 * a / b:.1f} %".replace(".", ",")
def boot(L): return EV.boot([x for x in L if x is not None])


VARS1 = [("ir a mirar (parte de las decisiones de día)", lambda r: r["mira"] / r["dec_dia"] if r["dec_dia"] else None, 4),
         ("matorrales salvajes, día 10", lambda r: r["mat_salvaje_10"], 2), ("matorrales salvajes, día 40", lambda r: r["mat_salvaje_40"], 2),
         ("matorrales del bosque, día 10", lambda r: r["mat_bosque_10"], 2), ("matorrales del bosque, día 40", lambda r: r["mat_bosque_40"], 2),
         ("mapa visto, día 10", lambda r: r["vista_10"], 3), ("mapa visto, día 40", lambda r: r["vista_40"], 3),
         ("daño en la zona salvaje", lambda r: r["dano_salvaje"], 1), ("noches fuera (parte de sus noches)", lambda r: r["noches_fuera"] / r["noches"] if r["noches"] else None, 3),
         ("lejos de la hermana (parte del día)", lambda r: r["lejos"][0] / r["lejos"][1] if r["lejos"][1] else None, 3),
         ("muere", lambda r: r["muere"], 2), ("muere de hambre", lambda r: int(r["causa"] == "hambre"), 2), ("muere por la bestia", lambda r: int(r["causa"] == "bestia"), 2),
         ("felicidad", lambda r: r["desp"][1] / r["desp"][0] if r["desp"][0] else None, 3)]


def val_pru(P, fn):
    """por partida: la media, sobre las casas, de la valiente menos la prudente"""
    out = []
    for x in P:
        D_ = [fn(x["R"][h + "1"]) - fn(x["R"][h + "2"]) for h in "ABCD" if h + "1" in x["R"] and h + "2" in x["R"]
              and fn(x["R"][h + "1"]) is not None and fn(x["R"][h + "2"]) is not None]
        out.append(st.mean(D_) if D_ else None)
    return out


def aldea(x, fn):
    L = [fn(r) for r in x["R"].values()]; L = [y for y in L if y is not None]; return st.mean(L) if L else None


def par(P, v1, v0, mu, fn):
    a = {x["s"]: aldea(x, fn) for x in P if x["v"] == v1 and (mu is None or x["mu"] == mu)}; b = {(x["s"]): aldea(x, fn) for x in P if x["v"] == v0 and (mu is None or x["mu"] == mu)}
    if mu is None:
        a = {(x["mu"], x["s"]): aldea(x, fn) for x in P if x["v"] == v1}; b = {(x["mu"], x["s"]): aldea(x, fn) for x in P if x["v"] == v0}
    return boot([a[k] - b[k] for k in a if k in b and a[k] is not None and b[k] is not None])


def rango(xs, p): xs = sorted(xs); return xs[min(len(xs) - 1, int(p * (len(xs) - 1) + 0.5))]


def spearman(x, y):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
            for k in range(i, j + 1): r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    rx, ry = rk(x), rk(y); mx, my = st.mean(rx), st.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry)); den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den if den else None


if __name__ == "__main__":
    with Pool(10) as p: P = p.map(una, [(v, mu, s) for mu in MUNDOS for s in SEM for v in JUG])
    out = []; w = out.append; J = {}
    G = lambda v, mu=None: [x for x in P if x["v"] == v and (mu is None or x["mu"] == mu)]
    # ── uno ──
    w("## Uno. El temperamento: valiente menos prudente, en cada casa y partida\n")
    w("Media de las cuatro casas de la partida; intervalo del ocho sobre las partidas (10 por mundo; 50 en «las cinco»). Si a una de las dos le falta el dato (muerta), esa casa no cuenta.\n")
    for v in (B_, D_, A_, C_):
        w(f"\n### {NJ[v]}\n"); w("| medida | " + " | ".join(NOM[m] for m in MUNDOS) + " | **las cinco** |"); w("|---|" + "---|" * 6)
        for nm, fn, n in VARS1:
            w(f"| {nm} | " + " | ".join(fb(boot(val_pru(G(v, mu), fn)), n) for mu in MUNDOS) + f" | **{fb(boot(val_pru(G(v), fn)), n)}** |")
    w("\nLas medias de cada temperamento (las cinco, todas las criaturas-partida):\n")
    w("| medida | " + " | ".join(f"{NJ[v]} valiente | {NJ[v]} prudente" for v in (B_, D_, A_, C_)) + " |"); w("|---|" + "---|" * 8)
    for nm, fn, n in VARS1:
        cel = []
        for v in (B_, D_, A_, C_):
            for t_ in "12":
                L = [fn(r) for x in G(v) for a, r in x["R"].items() if a[1] == t_]; L = [y for y in L if y is not None]; cel.append(g(st.mean(L), n) if L else "—")
        w(f"| {nm} | " + " | ".join(cel) + " |")
    w("\nLas causas de muerte por temperamento (criaturas, las 50 partidas de cada jugador):\n")
    w("| jugador | valiente: hambre · bestia · terreno | prudente: hambre · bestia · terreno |"); w("|---|---|---|")
    for v in JUG:
        c = {t_: Counter(r["causa"] for x in G(v) for a, r in x["R"].items() if a[1] == t_ and r["causa"]) for t_ in "12"}
        w(f"| {NJ[v]} | " + " | ".join(f"{c[t_]['hambre']} · {c[t_]['bestia']} · {c[t_]['terreno']}" for t_ in "12") + " |")
    w("\n**Cuánto se parecen las ocho de cada aldea: la parte del mapa vista al día 10, por criatura** (todas las criaturas-partida vivas el día 10):\n")
    w("| jugador | criaturas | mínimo | primer cuartil | mediana | tercer cuartil | máximo | dentro de cada partida, de la que menos a la que más (media) |"); w("|---|---|---|---|---|---|---|---|")
    J["parecido"] = {}
    for v in JUG:
        xs = [r["vista_10"] for x in G(v) for r in x["R"].values() if r["vista_10"] is not None]
        rg = [max(L) - min(L) for x in G(v) for L in [[r["vista_10"] for r in x["R"].values() if r["vista_10"] is not None]] if len(L) > 1]
        J["parecido"][NJ[v]] = [min(xs), rango(xs, .25), rango(xs, .5), rango(xs, .75), max(xs), st.mean(rg)]
        w(f"| {NJ[v]} | {len(xs)} | {g(min(xs), 3)} | {g(rango(xs, .25), 3)} | {g(rango(xs, .5), 3)} | {g(rango(xs, .75), 3)} | {g(max(xs), 3)} | {g(st.mean(rg), 3)} |")
    # ── dos ──
    w("\n## Dos. Qué baja en la felicidad y en quién\n")
    w("Los tres balances de la felicidad del ocho, en los turnos despierta, media de la aldea por partida; B − A y D − C emparejados por semilla. En B y D, «recursos» lleva la pieza (es lo que guarda criaturas.jsonl); la corrección sin la pieza va después.\n")
    BAL = [(f"{k}: parte del tiempo bajo cero", (lambda k: lambda r: r["bal"][k][1] / r["bal"][k][0] if r["bal"][k][0] else None)(k), 3) for k in ("cuerpo", "recursos", "vinculo")] + \
          [(f"{k}: valor medio", (lambda k: lambda r: r["bal"][k][2] / r["bal"][k][0] if r["bal"][k][0] else None)(k), 3) for k in ("cuerpo", "recursos", "vinculo")]
    for v1, v0 in ((B_, A_), (D_, C_)):
        w(f"\n### {NJ[v1]} − {NJ[v0]}\n"); w("| balance | " + " | ".join(NOM[m] for m in MUNDOS) + " | **las cinco** |"); w("|---|" + "---|" * 6)
        for nm, fn, n in BAL + [("felicidad", VARS1[-1][1], 3)]:
            w(f"| {nm} | " + " | ".join(fb(par(P, v1, v0, mu, fn), n) for mu in MUNDOS) + f" | **{fb(par(P, v1, v0, None, fn), n)}** |")
        w(f"\n{NJ[v0]} y {NJ[v1]}, los valores (las cinco): " + "; ".join(f"{nm} {g(st.mean([aldea(x, fn) for x in G(v0)]), n)} → {g(st.mean([aldea(x, fn) for x in G(v1)]), n)}" for nm, fn, n in BAL) + ".")
    w("\n**La corrección de recursos sin la pieza** (pieza_C7.json, en todos sus turnos vivos, también dormida): media por criatura de cuánto sube el balance de recursos al quitar la pieza, y parte de sus turnos en que cambia de signo:\n")
    w("| jugador | " + " | ".join(NOM[m] for m in MUNDOS) + " | **las cinco** |"); w("|---|" + "---|" * 6)
    for v in (B_, D_):
        cel = []
        for mu in list(MUNDOS) + [None]:
            L = [r["pz"] for x in G(v, mu) for r in x["R"].values() if r.get("pz")]
            cel.append(f"+{g(st.mean(z['rec_baja'] for z in L), 4)} · {pc(sum(z['rec_cambia_signo'] * z['turnos'] for z in L), sum(z['turnos'] for z in L))}")
        w(f"| {NJ[v]} | " + " | ".join(cel[:-1]) + f" | **{cel[-1]}** |")
    w("\n**Dentro de B, criatura a criatura** (las 400 criaturas-partida; Spearman): lo que explora frente a su felicidad. Con todas juntas y, para quitar lo que pone el mundo y la partida, con cada valor menos la media de su partida.\n")
    w("| pareja | todas | menos la media de su partida | por mundo (menos la media de su partida) |"); w("|---|---|---|---|")
    J["spearman"] = {}
    for nm, fx in (("viajes de ir a mirar · felicidad", lambda r: r["mira"]), ("mapa visto el día 40 · felicidad", lambda r: r["vista_40"])):
        def pares(PP, cen):
            X, Y = [], []
            for x in PP:
                L = [(fx(r), r["desp"][1] / r["desp"][0]) for r in x["R"].values() if fx(r) is not None and r["desp"][0]]
                if not L: continue
                mx, my = st.mean(a for a, _ in L), st.mean(b for _, b in L)
                for a, b in L: X.append(a - mx if cen else a); Y.append(b - my if cen else b)
            return spearman(X, Y)
        r0, r1 = pares(G(B_), False), pares(G(B_), True); J["spearman"][nm] = [r0, r1]
        w(f"| {nm} | {g(r0, 3)} | {g(r1, 3)} | " + " · ".join(f"{NOM[mu]} {g(pares(G(B_, mu), True), 2)}" for mu in MUNDOS) + " |")
    w("\n**La felicidad en los días 1 a 10 y 11 a 40** (media de la aldea; B − A emparejado):\n")
    w("| días | A | B | B − A [95 %] | C | D | D − C [95 %] |"); w("|---|---|---|---|---|---|---|")
    for k in ("1-10", "11-40"):
        fn = (lambda k: lambda r: r["desp_p"][k][1] / r["desp_p"][k][0] if r["desp_p"][k][0] else None)(k)
        w(f"| {k} | {g(st.mean(aldea(x, fn) for x in G(A_)), 3)} | {g(st.mean(aldea(x, fn) for x in G(B_)), 3)} | {fb(par(P, B_, A_, None, fn), 3)} | "
          f"{g(st.mean(aldea(x, fn) for x in G(C_)), 3)} | {g(st.mean(aldea(x, fn) for x in G(D_)), 3)} | {fb(par(P, D_, C_, None, fn), 3)} |")
    for k in ("1-10", "11-40"):
        fn = (lambda k: lambda r: r["desp_p"][k][1] / r["desp_p"][k][0] if r["desp_p"][k][0] else None)(k)
        w(f"\nB − A, días {k}, por mundo: " + "; ".join(f"{NOM[mu]} {fb(par(P, B_, A_, mu, fn), 3)}" for mu in MUNDOS) + ".")
    # ── tres ──
    w("\n## Tres. Las llamadas\n")
    CL = sorted({k for x in P for k in x["ll"]})
    w("**Por clase, llamadas por partida** (media de las 10 de cada mundo):\n")
    w("| clase | mundo | A | B | B − A [95 %] | C | D | D − C [95 %] |"); w("|---|---|---|---|---|---|---|---|")
    for cl in CL:
        for mu in list(MUNDOS) + [None]:
            def n_(v): return {(x["mu"], x["s"]): x["ll"].get(cl, 0) for x in G(v, mu)}
            def dif(v1, v0): a, b = n_(v1), n_(v0); return boot([a[k] - b[k] for k in a if k in b])
            w(f"| {cl} | {NOM[mu] if mu else '**las cinco**'} | {g(st.mean(n_(A_).values()), 0)} | {g(st.mean(n_(B_).values()), 0)} | {fb(dif(B_, A_), 0)} | "
              f"{g(st.mean(n_(C_).values()), 0)} | {g(st.mean(n_(D_).values()), 0)} | {fb(dif(D_, C_), 0)} |")
    w("\n**Quién llama** (las cinco; por criatura-partida; «al llamar» frente a sus turnos despierta sin llamar):\n")
    w("| jugador | temperamento | llamadas por criatura | hambre al llamar · sin llamar | comida en la bolsa al llamar · sin llamar | distancia a la hermana al llamar · sin llamar | de día · al anochecer · de noche |")
    w("|---|---|---|---|---|---|---|")
    for v in JUG:
        for t_, tn in (("1", "valiente"), ("2", "prudente")):
            Rs = [r for x in G(v) for a, r in x["R"].items() if a[1] == t_]; lc = [sum(r["llamadas"].values()) for r in Rs]
            S = lambda k, i: sum(r[k][i] for r in Rs); fa = Counter()
            for r in Rs: fa.update(r["llama_fase"])
            nl = sum(fa.values()); dia_ = fa.get("mañana", 0) + fa.get("tarde", 0)
            w(f"| {NJ[v]} | {tn} | {g(st.mean(lc), 0)} | {g(S('llama_ctx', 1) / max(1, S('llama_ctx', 0)), 1)} · {g(S('ref_ctx', 1) / max(1, S('ref_ctx', 0)), 1)} | "
              f"{g(S('llama_ctx', 2) / max(1, S('llama_ctx', 0)), 2)} · {g(S('ref_ctx', 2) / max(1, S('ref_ctx', 0)), 2)} | {g(S('llama_ctx', 3) / max(1, S('llama_ctx', 4)), 1)} · "
              f"{g(S('ref_ctx', 3) / max(1, S('ref_ctx', 4)), 1)} | {pc(dia_, nl)} · {pc(fa.get('anochecer', 0), nl)} · {pc(fa.get('noche', 0), nl)} |")
    w("\nLas fases que salen en las llamadas: " + ", ".join(f"{k} {n}" for k, n in sorted(sum((Counter(r['llama_fase']) for x in P for r in x['R'].values()), Counter()).items())) + ".")
    w("\n**La pieza en la foto de ahora** (B y D): el registro no guarda turno a turno si el peso está en la foto. Las filas de la pieza solo existen de día, así que solo pueden estar en las llamadas de día (arriba). Por criatura, la parte de sus turnos vivos con la pieza en la foto (pieza_C7.json):\n")
    for v in (B_, D_):
        L = [r["pz"] for x in G(v) for r in x["R"].values() if r.get("pz")]
        w(f"- {NJ[v]}: {pc(sum(z['con_pieza'] for z in L), sum(z['turnos'] for z in L))} de sus turnos vivos.")
    w("\n**Qué pasa después de llamar** (en los 44 turnos siguientes; «llega»: otra que estaba a más de 3 casillas llega a 1 o menos; de la primera que llega):\n")
    w("| jugador | clase | llamadas | llega alguien | es la hermana | a la que llega: le baja la vida | vida que le baja (media) | ve una bestia | esa noche, fuera de casa |"); w("|---|---|---|---|---|---|---|---|---|")
    for v in JUG:
        for cl in CL:
            n = sum(x["ll"].get(cl, 0) for x in G(v)); Lg = Counter()
            for x in G(v): Lg.update(x["llega"])
            ll = Lg[cl + "|llega"]
            w(f"| {NJ[v]} | {cl} | {n} | {pc(ll, n)} | {pc(Lg[cl + '|hermana'], ll)} | {pc(Lg[cl + '|con_dano'], ll)} | {g(Lg[cl + '|dano'] / ll if ll else None, 2)} | {pc(Lg[cl + '|bestia'], ll)} | {pc(Lg[cl + '|noche_fuera'], Lg[cl + '|noche'])} |")
    # ── cuatro ──
    w("\n## Cuatro. La bestia\n")
    CS = [dict(c, v=NJ[x["v"]], mu=x["mu"], s=x["s"]) for x in P for c in x["casos"] if x["v"] in (B_, D_)]
    w(f"**Los viajes de ir a mirar que acaban más cerca de una bestia a la vista** ({len(CS)}: B {sum(c['v'] == 'B' for c in CS)}, D {sum(c['v'] == 'D' for c in CS)}). Las filas de la ganadora y de la segunda no están guardadas (ver el informe).\n")
    w("| jugador | mundo | semilla | criatura | día · turno · fase | adónde | pasos | «nuevo» | a la bestia | vida, ahora → a los 50 | golpes en 50 | muere en 50 | lo más cerca de una bestia en 50 | dónde está a los 50 (zona, a su casa) |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for c in sorted(CS, key=lambda c: (c["v"], c["s"], c["t"])):
        w(f"| {c['v']} | {NOM[c['mu']]} | {c['s']} | {c['a']} | {c['dia']} · {c['turno_dia']} · {c['fase']} | {c['que']} | {c['pasos']} | {g(c['nuevo'], 3)} | {c['bestia_a']} | "
          f"{g(c['vida0'], 0)} → {g(c['vida50'], 0)} | {c['golpes50']} | {'sí' if c['muere50'] else 'no'} | {c['dmin_bestia50']} | {c['zona50']}, {c['casa50']} |")
    MB = [dict(m, v=NJ[x["v"]], s=x["s"]) for x in P for m in x["muertes_b"]]
    w(f"\n**Las muertes por la bestia en bestias que crían** (A {sum(m['v'] == 'A' for m in MB)}, B {sum(m['v'] == 'B' for m in MB)}):\n")
    w("| jugador | semilla | criatura | día · turno del día · fase | casilla (zona) | en su casa | a su casa | a su hermana | dormida | ir a mirar ese día · el anterior |"); w("|---|---|---|---|---|---|---|---|---|---|")
    for m in sorted(MB, key=lambda m: (m["v"], m["s"], m["turno"])):
        w(f"| {m['v']} | {m['s']} | {m['a']} | {m['dia']} · {m['turno_dia']} · {m['fase']} | {tuple(m['pos'])} ({m['zona']}) | {'sí' if m['en_casa'] else 'no'} | {m['d_casa']} | "
          f"{m['d_hermana'] if m['d_hermana'] is not None else '— (muerta)'} | {'sí' if m['dormida'] else 'no'} | {'sí' if m['mira_hoy'] else 'no'} · {'sí' if m['mira_ayer'] else 'no'} |")
    for v in ("A", "B"):
        M = [m for m in MB if m["v"] == v]
        if M:
            w(f"\n{v}: {len(M)} muertes; de noche {sum(m['fase'] == 'noche' for m in M)}; en su casa {sum(m['en_casa'] for m in M)}; dormidas {sum(m['dormida'] for m in M)}; "
              f"a su casa de media {g(st.mean(m['d_casa'] for m in M), 1)}; valientes {sum(m['a'][1] == '1' for m in M)}; con ir a mirar ese día o el anterior {sum(m['mira_hoy'] or m['mira_ayer'] for m in M)}.")
    J.update(casos=CS, muertes_b=MB)
    open(os.path.join(AQUI, "salida", "cuentas_C8.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    json.dump(J, open(os.path.join(AQUI, "salida", "cuentas_C8.json"), "w"), ensure_ascii=False, indent=1, default=list)
    print("\n".join(out))
