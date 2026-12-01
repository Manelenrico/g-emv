"""[P9] Prompt C11, las cuentas del taller de la pieza v3 (partidas_C11/, lanza_C11.py; B y D, las del C7 en partidas_C7/). Solo lee.
Con las cuentas del C7 (cuentas_C7.una: la vida, el saber, la comida, el coste, la curiosidad, las llamadas, con los programas del ocho donde existen) y las del C9
(cuentas_C9.una: los viajes de ir a mirar y lo que encuentra en cada uno, de lo que ve cada turno), importadas sin tocar, con la carpeta de cada jugador cambiada.
Lo nuevo, de p3_C11.json.gz (E1, E2, F) y de dec_C7 (todas):
  - viajes de ir a mirar: las decisiones de día que eligen mirar_salvaje o mirar_bosque (las mismas en todas: dec_C7), por zona y por tramos de cinco días;
  - parte de los viajes que acaba sin ningún matorral ni árbol nuevo, por zona (cuentas_C9: desde la decisión hasta la siguiente);
  - la creencia de cada zona (E2 y F), al acabar cada día (lo que apunta el lanzador), por tramos de cinco días: la media y la máxima entre las criaturas vivas;
    y cuántos viajes apuntan más de 3;
  - los premios sentidos (E1, E2, F), por criatura viva al empezar el tramo;
  - las muertes por la bestia en bestias que crían, con la distancia a su casa (la casilla del último turno viva; cuentas_C8.d_casa).
La felicidad, de dos maneras (cuentas_C7): como la mide el ocho (con las filas de la pieza y de los premios, que están en la foto de ahora) y sin ellas (lanza_C11:
la lista de lanza_C7 con los premios añadidos).
LA REGLA (prompt C11), a E2 − B, emparejada por semilla con el intervalo del ocho: aprende, si la parte de los viajes sin ningún matorral ni árbol nuevo baja,
con el intervalo por debajo de cero en las 50 parejas; no sabe menos, si en los matorrales salvajes conocidos al día 10 el intervalo no queda entero por debajo
de cero; no hace daño, si en las vivas al acabar el intervalo no queda entero por debajo de cero ni en las 50 parejas ni en las 20 de las dos sequías. Pasa si
cumple las tres.
   python3 cuentas_C11.py -> salida/cuentas_C11.md, salida/regla_C11.json"""
import gzip, json, os, statistics as st, sys
from collections import Counter, defaultdict
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import cuentas_C7 as K7
import cuentas_C8 as K8
import cuentas_C9 as K9
EV, C46 = K7.EV, K7.C46
B_, D_ = K7.B_, K7.D_; E1, E2, F_ = "RG69rvozE1", "RG69rvozE2", "S69vozF"
JUG = (B_, D_, E1, E2, F_); NJ = {B_: "B", D_: "D", E1: "E1", E2: "E2", F_: "F"}; K7.NJ.update(NJ)
MUNDOS, NOM, SEM, DIA, SEQ = K7.MUNDOS, K7.NOM, K7.SEM, K7.DIA, K7.SEQ
C7_, C11_ = os.path.join(AQUI, "partidas_C7"), os.path.join(AQUI, "partidas_C11")
def ruta(v, mu, s): return os.path.join(C7_ if v in (B_, D_) else C11_, f"{v}_{mu}+sabores_s{s}_d40")
def mira(v, q): return q in K7.MIRA
for M_ in (K7, K9, K8): M_.ruta = ruta; M_.mira = mira
EV.ruta = ruta; C46.ruta = ruta
PARES = ((E1, B_), (E2, B_), (E2, E1), (F_, D_), (E2, F_))


def una(x):
    v, mu, s = x; d = ruta(v, mu, s); c7 = K7.una(x); c9 = K9.una(x); out = {"v": v, "mu": mu, "s": s, "c7": c7}
    V = c9["viajes"]; out["viajes"] = len(V)
    for z in ("salvaje", "bosque"):
        Q = [y for y in V if y["que"] == "mirar_" + z]; out[f"viajes_{z}"] = len(Q)
        out[f"sin_nada_{z}"] = sum(1 for y in Q if not y["matorral"] and not y["arbol"]) / len(Q) if Q else None
    out["sin_nada"] = sum(1 for y in V if not y["matorral"] and not y["arbol"]) / len(V) if V else None
    out["viajes_tramo"] = {z: [sum(1 for y in V if y["que"] == "mirar_" + z and y["t"] // DIA // 5 == k) for k in range(8)] for z in ("salvaje", "bosque")}
    dias = {o["dia"]: o["c"] for o in K7.gz(os.path.join(d, "dia_C7.jsonl.gz"))}
    out["vivas_tramo"] = [len(dias.get(5 * k - 1, {})) if k else 8 for k in range(8)]
    p3 = os.path.join(d, "p3_C11.json.gz")
    if os.path.exists(p3):
        P = json.load(gzip.open(p3, "rt", encoding="utf-8")); pq = [0.0] * 8; gd = [0.0] * 8; cr = {z: [[] for _ in range(8)] for z in ("salvaje", "bosque")}; ap = []
        for a, z_ in P.items():
            for e in z_["ev"]: k = min(7, e[0] // DIA // 5); pq[k] += e[3]; gd[k] += e[4]
            for dd, c in z_["cree_dia"]:
                k = min(7, (dd - 1) // 5)
                for zz in cr:
                    if c.get(zz) is not None: cr[zz][k].append(c[zz])
            ap += [y["apunta"] for y in z_["viajes"] if y.get("apunta") is not None]
        out.update(premio_peq=pq, premio_gordo=gd, cree=cr, apuntados=len(ap), apunta_mas3=sum(1 for y in ap if y > 3), apunta_max=max(ap) if ap else None)
    if mu == "bestias_crian":
        fin = json.load(open(os.path.join(d, "fin.json"))); last = {}
        for L in K7.gz(os.path.join(d, "mundo.jsonl.gz")):
            for a, g in L["agentes"].items():
                if not g["cuerpo"]["muerta"]: last[a] = tuple(g["pos"])
        out["muertes_bestia"] = [{"a": m["criatura"], "dia": m["turno"] // DIA + 1, "d_casa": K8.d_casa(m["criatura"], last[m["criatura"]])} for m in fin["muertes"] if m["causa"] == "bestia" and m["criatura"] in last]
    return out


def f(x, n=2): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def fb(b, n=2): return "—" if not b["n"] else f"{K7.f(b['media'], n)} [{K7.f(b['lo'], n)}, {K7.f(b['hi'], n)}]"
def m_(L, n=2): L = [x for x in L if x is not None]; return f(st.mean(L), n) if L else "—"


if __name__ == "__main__":
    T = [(v, mu, s) for v in JUG for mu in MUNDOS for s in SEM if os.path.exists(os.path.join(ruta(v, mu, s), "fin.json"))]
    with Pool(10) as p: R = p.map(una, T)
    G = {(r["v"], r["mu"], r["s"]): r for r in R}; out = []; w = out.append
    w(f"Partidas leídas: {len(R)} (B y D, del C7; E1, E2 y F, del C11).\n")
    def val(v, mu, s, k):
        r = G.get((v, mu, s))
        if r is None: return None
        if callable(k): return k(r)
        return r[k] if k in r else r["c7"].get(k)
    def pares(a, b, mus, k):
        return [val(a, mu, s, k) - val(b, mu, s, k) for mu in mus for s in SEM if val(a, mu, s, k) is not None and val(b, mu, s, k) is not None]
    def tabla(k, titulo, n=2, nota=None):
        w(f"\n#### {titulo}\n")
        if nota: w(nota + "\n")
        w("| mundo | " + " | ".join(NJ[v] for v in JUG) + " | " + " | ".join(f"{NJ[a]} − {NJ[b]}" for a, b in PARES) + " |"); w("|---|" + "---|" * (len(JUG) + len(PARES)))
        for g, mus in [(NOM[mu], (mu,)) for mu in MUNDOS] + [("**las cinco**", MUNDOS)]:
            med = [m_([val(v, mu, s, k) for mu in mus for s in SEM], n) for v in JUG]
            w(f"| {g} | " + " | ".join(med) + " | " + " | ".join(fb(EV.boot(pares(a, b, mus, k)), n) for a, b in PARES) + " |")
    w("## Uno. La vida\n")
    tabla("vivas", "Vivas al acabar (de 8)")
    w("\nLas dos sequías juntas (20 parejas): " + "; ".join(f"{NJ[a]} − {NJ[b]} {fb(EV.boot(pares(a, b, SEQ, 'vivas')))}" for a, b in PARES) + ".\n")
    w("\n#### Muertes por causa (todas las partidas de cada mundo)\n")
    cs = sorted({c for r in R for c in r["c7"]["causas"]})
    w("| mundo | criatura | " + " | ".join(cs) + " | total |"); w("|---|---|" + "---|" * (len(cs) + 1))
    for mu in MUNDOS + ("las cinco",):
        for v in JUG:
            C_t = Counter()
            for r in R:
                if r["v"] == v and (mu == "las cinco" or r["mu"] == mu): C_t.update(r["c7"]["causas"])
            w(f"| {NOM.get(mu, '**las cinco**')} | {NJ[v]} | " + " | ".join(str(C_t[c]) for c in cs) + f" | {sum(C_t.values())} |")
    tabla("feliz_aldea", "Felicidad de la aldea, como la mide el ocho (con las filas de la pieza y de los premios, que están en su foto de ahora)", 3)
    tabla(lambda r: r["c7"].get("feliz_aldea_sin", r["c7"]["feliz_aldea"]), "Felicidad de la aldea sin las filas de la pieza ni de los premios", 3)
    tabla("feliz_peor", "Felicidad de la peor parada, como la mide el ocho", 3)
    tabla(lambda r: r["c7"].get("feliz_peor_sin", r["c7"]["feliz_peor"]), "Felicidad de la peor parada, sin la pieza ni los premios", 3)
    w("\n#### Muertes por la bestia en bestias que crían, y a qué distancia de su casa\n")
    w("| criatura | muertes | a su casa: media · mediana | a más de 10 casillas |"); w("|---|---|---|---|")
    for v in JUG:
        M = [m for r in R if r["v"] == v and r.get("muertes_bestia") is not None for m in r["muertes_bestia"]]; dc = sorted(m["d_casa"] for m in M)
        w(f"| {NJ[v]} | {len(M)} | {m_(dc, 1)} · {dc[len(dc) // 2] if dc else '—'} | {sum(1 for x in dc if x > 10)} |")
    w("## Dos. El saber\n")
    for k in (3, 10, 40):
        tabla(f"mat_bosque_{k}", f"Matorrales del bosque conocidos por criatura, día {k}")
        tabla(f"mat_salvaje_{k}", f"Matorrales salvajes conocidos por criatura, día {k}")
    tabla("vista_10", "Parte del mapa vista por criatura, día 10", 3); tabla("vista_40", "Parte del mapa vista por criatura, día 40", 3)
    tabla("arbol_ven", "Criaturas que ven el árbol dulce alguna vez", 2); tabla("fruta_arbol", "Fruta del árbol recogida", 1)
    w("## Tres. La comida\n")
    for k, t_ in (("rec_huerto", "huerto"), ("rec_bosque", "bosque"), ("rec_salvaje", "zona salvaje"), ("rec_arbol", "árbol")):
        tabla(k, f"Comida recogida: {t_} (por partida)", 1)
    tabla("comida", "Comida comida (por partida)", 1); tabla("hambre", "Hambre media (criaturas-turno vivas)", 2)
    w("## Cuatro. El coste\n")
    tabla("dano_salvaje", "Daño recibido en la zona salvaje (vida, por partida)", 1); tabla("terreno_hiere", "Veces que el terreno salvaje hiere", 1)
    tabla("med_usadas", "Medicinas usadas", 1); tabla("noches_fuera", "Noches fuera de casa (criaturas-noche)", 1)
    tabla("lejos_hermana", "Parte del día lejos de la hermana (más de 7 casillas)", 3); tabla("golpes_bestia", "Golpes de la bestia", 1)
    w("## Cinco. La curiosidad misma\n")
    tabla("mira", "Parte de las decisiones de día que son ir a mirar", 4)
    tabla("viajes_salvaje", "Viajes de ir a mirar la zona salvaje (por partida)", 1); tabla("viajes_bosque", "Viajes de ir a mirar el bosque (por partida)", 1)
    tabla("sin_nada", "Parte de los viajes que acaba sin ningún matorral ni árbol nuevo", 3)
    tabla("sin_nada_salvaje", "Lo mismo, viajes a la zona salvaje", 3); tabla("sin_nada_bosque", "Lo mismo, viajes al bosque", 3)
    w("\n#### Viajes por tramos de cinco días (por partida; las cinco)\n")
    w("| criatura | zona | " + " | ".join(f"días {5 * i + 1}-{5 * i + 5}" for i in range(8)) + " |"); w("|---|---|" + "---|" * 8)
    for v in JUG:
        for z in ("salvaje", "bosque"): w(f"| {NJ[v]} | {z} | " + " | ".join(m_([G[(v, mu, s)]["viajes_tramo"][z][i] for mu in MUNDOS for s in SEM if (v, mu, s) in G], 1) for i in range(8)) + " |")
    w("\n#### Lo que cree de cada zona, al acabar los días de cada tramo (E2 y F; las criaturas vivas; media · máxima)\n")
    w("| criatura | zona | " + " | ".join(f"días {5 * i + 1}-{5 * i + 5}" for i in range(8)) + " |"); w("|---|---|" + "---|" * 8)
    for v in (E2, F_):
        for z in ("salvaje", "bosque"):
            cel = []
            for i in range(8):
                X = [y for mu in MUNDOS for s in SEM if (v, mu, s) in G for y in G[(v, mu, s)]["cree"][z][i]]; cel.append(f"{m_(X, 2)} · {f(max(X), 2) if X else '—'}")
            w(f"| {NJ[v]} | {z} | " + " | ".join(cel) + " |")
    for v in (E2, F_):
        Q = [G[(v, mu, s)] for mu in MUNDOS for s in SEM if (v, mu, s) in G]; ap = sum(r["apuntados"] for r in Q); m3 = sum(r["apunta_mas3"] for r in Q)
        w(f"\n{NJ[v]}: viajes apuntados {ap}; apuntan más de 3: {m3} ({K7.f(100 * m3 / ap, 1) if ap else '—'} %); lo más alto apuntado: {f(max(r['apunta_max'] for r in Q if r['apunta_max'] is not None), 2)}.")
    w("\n#### Los premios sentidos, por criatura viva al empezar el tramo (E1, E2, F; las cinco; suma del tamaño de lo sentido cada turno)\n")
    w("| criatura | premio | " + " | ".join(f"días {5 * i + 1}-{5 * i + 5}" for i in range(8)) + " |"); w("|---|---|" + "---|" * 8)
    for v in (E1, E2, F_):
        for k, nm in (("premio_peq", "pequeño"), ("premio_gordo", "gordo")):
            Q = [G[(v, mu, s)] for mu in MUNDOS for s in SEM if (v, mu, s) in G]
            w(f"| {NJ[v]} | {nm} | " + " | ".join(f(sum(r[k][i] for r in Q) / max(1, sum(r["vivas_tramo"][i] for r in Q)), 3) for i in range(8)) + " |")
    w("## Seis. Las llamadas\n")
    tabla("llamadas", "Las llamadas (por partida)", 1); tabla("voces_a_casa", "La voz de ir a casa (por partida)", 1)
    # ── la regla ──
    w("\n## La regla (E2 − B)\n")
    b1 = EV.boot(pares(E2, B_, MUNDOS, "sin_nada")); b2 = EV.boot(pares(E2, B_, MUNDOS, "mat_salvaje_10")); b3 = EV.boot(pares(E2, B_, MUNDOS, "vivas")); b4 = EV.boot(pares(E2, B_, SEQ, "vivas"))
    aprende = b1["n"] == 50 and b1["hi"] < 0; sabe = not (b2["n"] == 50 and b2["hi"] < 0); dano = (b3["n"] == 50 and b3["hi"] < 0) or (b4["n"] == 20 and b4["hi"] < 0)
    w(f"- **Aprende:** parte de los viajes sin ningún matorral ni árbol nuevo, E2 − B, {b1['n']} parejas: {fb(b1, 3)}. {'Cumple' if aprende else 'No cumple'}.")
    w(f"- **No sabe menos:** matorrales salvajes conocidos al día 10, E2 − B, {b2['n']} parejas: {fb(b2)}. {'Cumple' if sabe else 'No cumple'}.")
    w(f"- **No hace daño:** vivas al acabar, E2 − B: las {b3['n']} parejas {fb(b3)}; las {b4['n']} de las dos sequías {fb(b4)}. {'No cumple' if dano else 'Cumple'}.")
    pasa = aprende and sabe and not dano
    w(f"\n**{'Pasa el taller.' if pasa else 'No pasa el taller.'}**\n")
    json.dump({"aprende": b1, "sabe": b2, "vivas": b3, "vivas_sequias": b4, "pasa": pasa}, open(os.path.join(AQUI, "salida", "regla_C11.json"), "w"), indent=1)
    open(os.path.join(AQUI, "salida", "cuentas_C11.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[-8:]))
