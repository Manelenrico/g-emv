"""[P9] Prompt C7, las cuentas del taller pequeño de la pieza v2 (partidas_C7/, lanza_C7.py). Solo lee.
Con los programas de medida del ocho donde existen (importados de cantera/paper8, sin tocar; sin escribir nada allí):
  - cierre_v46.una: vivas al acabar, muertes por causa y los turnos con la bestia a la vista fuera de casa (las criaturas-turno);
  - evalua_experimento_v5.v5: la felicidad funcional (por criatura, la parte de sus turnos despierta con los tres balances de las seis > 0; la aldea, la media; la
    peor parada, la menor), de criaturas.jsonl.gz, como la mide el ocho: en B y D, con la pieza dentro, porque es su foto de ahora;
  - evalua_experimento_v5.boot: el intervalo del ocho (bootstrap de la media de las diferencias emparejadas por semilla, 10.000 remuestras, semilla 8, 95 %).
Lo demás, de mundo.jsonl.gz, de libro_C7.json y de los registros del taller (dec_C7, dia_C7, pieza_C7, mapa_C7), con estas definiciones:
  - matorrales conocidos: los de self.mat de cada criatura viva al acabar el día 3, el 10 y el 40, por zona, en media por criatura viva; parte del mapa vista:
    sus casillas vistas entre las del valle (n_arena);
  - el árbol dulce: «lo ve» con un árbol activo a la vista de esa parte del día (como analiza_arbol_v50); veces, las veces que entra a la vista; fruta del
    árbol, coger con éxito de un matorral junto a un árbol activo (como analiza_arbol_v50);
  - comida recogida: coger comida con éxito de una planta (huerto), de un matorral (bosque o salvaje según la casilla donde está; junto a un árbol activo, el
    árbol) o del suelo (aparte: no se sabe de dónde vino); comida comida: comer comida con éxito; podrida: el libro del mundo (cuadre, comida podrido);
  - hambre media y comida media en la bolsa: en cada criatura-turno viva; hambre > 60: criaturas-turno;
  - daño en la zona salvaje: la vida que baja de un turno al siguiente estando en una casilla salvaje; medicinas cogidas (no de la despensa ni del almacén) y
    usadas (comer medicina); noches fuera de casa: criaturas-noche con el primer turno de la noche fuera de su casa; lejos de la hermana: la parte de los
    turnos de mañana y tarde, las dos vivas, a más de 7 casillas (el alcance medio de la voz, cuerpo_vc1.ALCANCE); golpes de la bestia: eventos bestia_pega;
  - ir a mirar: en B y D, las decisiones de día que eligen mirar_salvaje o mirar_bosque; en A y C, su ir_frontera (de referencia).
LA REGLA (fijada en el prompt): sabe más si los matorrales salvajes conocidos al día 10, B − A, en las 50 parejas, tienen el intervalo por encima de cero; no
hace daño si las vivas al acabar, B − A, no tienen el intervalo entero por debajo de cero ni en las 50 parejas ni en las 20 de la sequía y la sequía dura. Pasa
el taller si cumple las dos.
   python3 cuentas_C7.py  -> partidas_C7/*/cuentas_C7.json (por partida, fuera del commit) y salida/cuentas_C7.md"""
import gzip, json, os, statistics as st, sys
from collections import Counter, defaultdict
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8")); sys.path.insert(0, AQUI); sys.path.insert(0, P8)
sys.argv = sys.argv[:1]
import evalua_experimento_v5 as EV
import cuerpo_vc1 as VC
C46 = EV.C46
CARP = os.path.join(AQUI, "partidas_C7")
A_, B_, C_, D_ = "RG69rvoz", "RG69rvozP", "S69voz", "S69vozP"; JUG = (A_, B_, C_, D_); NJ = {A_: "A", B_: "B", C_: "C", D_: "D"}
MUNDOS = ("abundancia", "normal", "sequia", "sequia_dura", "bestias_crian"); SEQ = ("sequia", "sequia_dura")
NOM = {"abundancia": "abundancia", "normal": "normal", "sequia": "sequía", "sequia_dura": "sequía dura", "bestias_crian": "bestias que crían"}
SEM = range(30201, 30211); DIA = C46.DIA; VF = C46.VF; CASA = C46.CASA; cheb = C46.cheb; her = C46.her
DIA_F = ("mañana", "tarde"); LEJOS = VC.ALCANCE; MIRA = ("mirar_salvaje", "mirar_bosque"); DIAS_SABER = (3, 10, 40)
def ruta(v, mu, s): return os.path.join(CARP, f"{v}_{mu}+sabores_s{s}_d40")
EV.ruta = ruta; C46.ruta = ruta


def gz(p):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        for l in f: yield json.loads(l)


def epoca(t):
    """(como el C3b y el C5) días 11-15 y 31-35, escasez; antes, los cinco de antes; después, los cinco de después"""
    return {1: "antes", 2: "escasez", 3: "después"}.get((t // DIA // 5) % 4)


def mira(v, q): return q in MIRA if v in (B_, D_) else q == "ir_frontera"


def una(x):
    v, mu, s = x; d = ruta(v, mu, s); cache = os.path.join(d, "cuentas_C7.json")
    if os.path.exists(cache): return json.load(open(cache))
    r = {"v": v, "mu": mu, "s": s}
    # ── la vida, con el ocho ──
    c46 = C46.una((v, mu, s)); r["vivas"] = c46["vivas"]; r["causas"] = c46["causas"]; r["bestia_vista"] = c46["C"].get("bestia_vista", 0)
    v5 = EV.v5((v, mu, s)); r["feliz_aldea"] = v5["feliz_aldea"]; r["feliz_peor"] = v5["feliz_peor"]
    # ── el mundo, turno a turno ──
    mp = json.load(open(os.path.join(d, "mapa_C7.json")))["terreno"]; zona = lambda p: {"s": "salvaje", "b": "bosque"}.get(mp[p[1]][p[0]], "otra")
    rec = Counter(); com = med_c = med_u = hiere = golpes = h60 = 0; dano_s = 0.0; ham = []; bol = []; lej = [0, 0]; prev = {}; noche = set(); nf = 0
    arb_t = Counter(); arb_v = Counter(); arb_prev = set()
    for L in gz(os.path.join(d, "mundo.jsonl.gz")):
        t = L["turno"]; fz = L["fase"]; act = [(a_[0], a_[1]) for a_ in (L.get("arboles") or []) if a_[2] is not None]; ve = set()
        for e in L.get("eventos") or []:
            golpes += "bestia_pega" in e; hiere += "terreno_hiere" in e
        for a, g in L["agentes"].items():
            cu = g["cuerpo"]
            if cu["muerta"]: prev.pop(a, None); continue
            p = tuple(g["pos"]); ac = g.get("accion"); ok = g.get("resultado") == "ok"; tp = g.get("tipo")
            if ac == "coger" and ok and tp == "comida":
                de = g.get("de")
                if de == "planta": rec["huerto"] += 1
                elif de == "matorral": rec["arbol" if any(cheb(p, q) <= 1 for q in act) else ("salvaje" if zona(p) == "salvaje" else "bosque")] += 1
                elif de == "suelo": rec["suelo"] += 1
            if ac == "coger" and ok and tp == "medicina" and g.get("de") not in ("despensa", "almacen"): med_c += 1
            if ac == "comer" and ok: com += tp == "comida"; med_u += tp == "medicina"
            if a in prev and zona(p) == "salvaje": dano_s += max(0.0, prev[a] - cu["vida"])
            prev[a] = cu["vida"]; h = cu["hambre"]; ham.append(h); h60 += h > 60; bol.append((g.get("bolsa") or []).count("comida"))
            if fz == "noche" and (a, t // DIA) not in noche: noche.add((a, t // DIA)); nf += CASA.get(p) != a[0]
            if fz in DIA_F:
                hh = L["agentes"].get(her(a))
                if hh is not None and not hh["cuerpo"]["muerta"]: lej[1] += 1; lej[0] += cheb(p, tuple(hh["pos"])) > LEJOS
            if any(cheb(p, q) <= VF[fz] for q in act): ve.add(a); arb_t[a] += 1
        for a in ve - arb_prev: arb_v[a] += 1
        arb_prev = ve
    lib = json.load(open(os.path.join(d, "libro_C7.json")))
    r.update(rec_huerto=rec["huerto"], rec_bosque=rec["bosque"], rec_salvaje=rec["salvaje"], rec_arbol=rec["arbol"], rec_suelo=rec["suelo"], comida=com,
             podrida=sum((z.get("comida") or {}).get("podrido", 0) for z in lib["cuadre"]), hambre=st.mean(ham), hambre60=h60, bolsa=st.mean(bol),
             med_cogidas=med_c, med_usadas=med_u, dano_salvaje=dano_s, terreno_hiere=hiere, golpes_bestia=golpes, noches_fuera=nf,
             lejos_hermana=lej[0] / lej[1] if lej[1] else None, arbol_ven=len(arb_t), arbol_veces=sum(arb_v.values()), arbol_turnos=sum(arb_t.values()), fruta_arbol=rec["arbol"])
    # ── el saber ──
    dias = {o["dia"]: o["c"] for o in gz(os.path.join(d, "dia_C7.jsonl.gz"))}
    for k in DIAS_SABER:
        c = dias.get(k - 1) or {}
        for z in ("bosque", "salvaje"): r[f"mat_{z}_{k}"] = st.mean(y["mat"][z] for y in c.values()) if c else None
        r[f"vista_{k}"] = st.mean(y["vistas"] / y["n_arena"] for y in c.values()) if c else None
    # ── la curiosidad misma ──
    tr = [[0, 0] for _ in range(8)]; ep = {k: [0, 0] for k in ("antes", "escasez", "después")}; Nt = [[0.0, 0] for _ in range(8)]; nd = nm = 0; bv = [0, 0, 0]; casos = []
    for o in gz(os.path.join(d, "dec_C7.jsonl.gz")):
        t, a, fz, q, zn, bes, cerca, dist, N, mot, nu, suena = o
        if fz not in DIA_F: continue
        m_ = mira(v, q); i = min(7, t // DIA // 5); nd += 1; nm += m_; tr[i][0] += 1; tr[i][1] += m_
        e_ = epoca(t)
        if e_: ep[e_][0] += 1; ep[e_][1] += m_
        if N is not None: Nt[i][0] += N; Nt[i][1] += 1
        if bes:
            bv[0] += 1; bv[1] += m_; bv[2] += m_ and cerca
            if m_ and cerca: casos.append([t, a, q, dist, nu])
    r.update(dec_dia=nd, mira=nm / nd if nd else None, mira_tramo=[z[1] / z[0] if z[0] else None for z in tr], mira_epoca={k: (z[1] / z[0] if z[0] else None) for k, z in ep.items()},
             N_tramo=[z[0] / z[1] if z[1] else None for z in Nt], bestia_dec=bv[0], bestia_mira=bv[1], bestia_mira_cerca=bv[2], casos_cerca=casos)
    # ── las tres cuentas de lado ──
    pz = json.load(open(os.path.join(d, "pieza_C7.json"))); vz = json.load(open(os.path.join(d, "voz_vc1.json")))
    r["llamadas"] = sum(pz["llamadas"].values()); r["voces_a_casa"] = sum(len(z["voces"]) for z in vz.values())
    P = pz["pieza"]
    if P:
        fs = [z["feliz_sin"] / z["despierta"] for z in P.values() if z["despierta"]]; fc = [z["feliz_con"] / z["despierta"] for z in P.values() if z["despierta"]]
        r.update(feliz_aldea_sin=st.mean(fs) if fs else None, feliz_peor_sin=min(fs) if fs else None, feliz_aldea_con_aqui=st.mean(fc) if fc else None,
                 turnos_pz=sum(z["turnos"] for z in P.values()), con_pieza=sum(z["con_pieza"] for z in P.values()),
                 fuerza_distinta=sum(z["fuerza_distinta"] for z in P.values()), fuerza_distinta_recursos=sum(z["fuerza_distinta_recursos"] for z in P.values()),
                 rec_cambia_signo=sum(z["rec_cambia_signo"] for z in P.values()), rec_baja=sum(z["rec_baja"] for z in P.values()) / max(1, sum(z["turnos"] for z in P.values())))
    json.dump(r, open(cache, "w"), ensure_ascii=False)
    return r


def f(x, n=2): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def fb(b, n=2): return "—" if not b["n"] else f"{f(b['media'], n)} [{f(b['lo'], n)}, {f(b['hi'], n)}]"
def m_(L, n=2): L = [x for x in L if x is not None]; return f(st.mean(L), n) if L else "—"


if __name__ == "__main__":
    T = [(v, mu, s) for v in JUG for mu in MUNDOS for s in SEM if os.path.exists(os.path.join(ruta(v, mu, s), "fin.json"))]
    with Pool(10) as p: R = p.map(una, T)
    G = {(r["v"], r["mu"], r["s"]): r for r in R}; out = []; w = out.append
    w(f"Partidas leídas: {len(R)} de 200.\n")
    def val(v, mu, s, k):
        r = G.get((v, mu, s)); return None if r is None else (r[k] if not callable(k) else k(r))
    def pares(a, b, mus, k):
        return [val(a, mu, s, k) - val(b, mu, s, k) for mu in mus for s in SEM if val(a, mu, s, k) is not None and val(b, mu, s, k) is not None]
    def tabla(k, titulo, n=2, nota=None):
        w(f"\n#### {titulo}\n")
        if nota: w(nota + "\n")
        w("| mundo | A | B | C | D | B − A | D − C | B − D |"); w("|---|---|---|---|---|---|---|---|")
        for g, mus in [(NOM[mu], (mu,)) for mu in MUNDOS] + [("**las cinco**", MUNDOS)]:
            med = [m_([val(v, mu, s, k) for mu in mus for s in SEM], n) for v in JUG]
            w(f"| {g} | " + " | ".join(med) + " | " + " | ".join(fb(EV.boot(pares(a, b, mus, k)), n) for a, b in ((B_, A_), (D_, C_), (B_, D_))) + " |")
    w("## Uno. La vida\n")
    tabla("vivas", "Vivas al acabar (de 8)")
    w("\nLas dos sequías juntas (20 parejas): B − A " + fb(EV.boot(pares(B_, A_, SEQ, "vivas"))) + "; D − C " + fb(EV.boot(pares(D_, C_, SEQ, "vivas"))) + "; B − D " + fb(EV.boot(pares(B_, D_, SEQ, "vivas"))) + ".\n")
    w("\n#### Muertes por causa (todas las partidas de cada mundo)\n")
    cs = sorted({c for r in R for c in r["causas"]})
    w("| mundo | criatura | " + " | ".join(cs) + " | total |"); w("|---|---|" + "---|" * (len(cs) + 1))
    for mu in MUNDOS + ("las cinco",):
        for v in JUG:
            C_t = Counter()
            for r in R:
                if r["v"] == v and (mu == "las cinco" or r["mu"] == mu): C_t.update(r["causas"])
            w(f"| {NOM.get(mu, '**las cinco**')} | {NJ[v]} | " + " | ".join(str(C_t[c]) for c in cs) + f" | {sum(C_t.values())} |")
    tabla("feliz_aldea", "Felicidad de la aldea, como la mide el ocho (en B y D, con la pieza dentro)", 3)
    tabla("feliz_peor", "Felicidad de la peor parada, como la mide el ocho", 3)
    tabla(lambda r: r.get("feliz_aldea_sin", r["feliz_aldea"]), "Felicidad de la aldea sin las filas de la pieza (en A y C, la misma del ocho)", 3)
    tabla(lambda r: r.get("feliz_peor_sin", r["feliz_peor"]), "Felicidad de la peor parada sin las filas de la pieza", 3)
    w("## Dos. El saber\n")
    for k in DIAS_SABER:
        tabla(f"mat_bosque_{k}", f"Matorrales del bosque conocidos por criatura, día {k}")
        tabla(f"mat_salvaje_{k}", f"Matorrales salvajes conocidos por criatura, día {k}")
    tabla("vista_10", "Parte del mapa vista por criatura, día 10", 3); tabla("vista_40", "Parte del mapa vista por criatura, día 40", 3)
    tabla("arbol_ven", "Criaturas que ven el árbol dulce alguna vez", 2); tabla("arbol_veces", "Veces que lo ven (entradas a la vista, todas las criaturas)", 1)
    tabla("fruta_arbol", "Fruta del árbol recogida", 1)
    w("## Tres. La comida\n")
    for k, t_ in (("rec_huerto", "huerto"), ("rec_bosque", "bosque"), ("rec_salvaje", "zona salvaje"), ("rec_arbol", "árbol"), ("rec_suelo", "del suelo (aparte)")):
        tabla(k, f"Comida recogida: {t_} (por partida)", 1)
    tabla("comida", "Comida comida (por partida)", 1); tabla("podrida", "Comida podrida en el mundo (por partida)", 1)
    tabla("hambre", "Hambre media (criaturas-turno vivas)", 2); tabla("hambre60", "Criaturas-turno con hambre de más de 60", 0); tabla("bolsa", "Comida media en la bolsa", 2)
    w("## Cuatro. El coste\n")
    tabla("dano_salvaje", "Daño recibido en la zona salvaje (vida, por partida)", 1); tabla("terreno_hiere", "Veces que el terreno salvaje hiere", 1)
    tabla("med_cogidas", "Medicinas cogidas", 1); tabla("med_usadas", "Medicinas usadas", 1); tabla("noches_fuera", "Noches fuera de casa (criaturas-noche)", 1)
    tabla("lejos_hermana", "Parte del día lejos de la hermana (más de 7 casillas)", 3); tabla("bestia_vista", "Criaturas-turno con la bestia a la vista fuera de casa (cierre_v46)", 0)
    tabla("golpes_bestia", "Golpes de la bestia", 1)
    w("## Cinco. La curiosidad misma\n")
    tabla("mira", "Parte de las decisiones de día que son ir a mirar (en A y C, su ir_frontera)", 3)
    w("\n#### Por tramos de cinco días (las cinco)\n")
    w("| criatura | " + " | ".join(f"días {5 * i + 1}-{5 * i + 5}" for i in range(8)) + " |"); w("|---|" + "---|" * 8)
    for v in JUG: w(f"| {NJ[v]} | " + " | ".join(m_([G[(v, mu, s)]["mira_tramo"][i] for mu in MUNDOS for s in SEM if (v, mu, s) in G], 3) for i in range(8)) + " |")
    w("\n#### En las dos sequías, antes, durante y después de cada escasez (días 6-10 y 26-30; 11-15 y 31-35; 16-20 y 36-40)\n")
    w("| mundo | criatura | antes | escasez | después |"); w("|---|---|---|---|---|")
    for mu in SEQ:
        for v in JUG: w(f"| {NOM[mu]} | {NJ[v]} | " + " | ".join(m_([G[(v, mu, s)]["mira_epoca"][k] for s in SEM if (v, mu, s) in G], 3) for k in ("antes", "escasez", "después")) + " |")
    w("\n#### N medio por tramo (B y D, decisiones de día)\n")
    w("| criatura | mundo | " + " | ".join(f"días {5 * i + 1}-{5 * i + 5}" for i in range(8)) + " |"); w("|---|---|" + "---|" * 8)
    for v in (B_, D_):
        for g, mus in [(NOM[mu], (mu,)) for mu in MUNDOS] + [("**las cinco**", MUNDOS)]:
            w(f"| {NJ[v]} | {g} | " + " | ".join(m_([G[(v, mu, s)]["N_tramo"][i] for mu in mus for s in SEM if (v, mu, s) in G], 3) for i in range(8)) + " |")
    w("\n#### Con la bestia a la vista (decisiones de día; las 50 partidas de cada una)\n")
    w("| criatura | decisiones con la bestia a la vista | de ellas, ir a mirar | de esas, acaban más cerca de ella |"); w("|---|---|---|---|")
    for v in JUG: w(f"| {NJ[v]} | {sum(r['bestia_dec'] for r in R if r['v'] == v)} | {sum(r['bestia_mira'] for r in R if r['v'] == v)} | {sum(r['bestia_mira_cerca'] for r in R if r['v'] == v)} |")
    cas = [(r, c) for r in R for c in r["casos_cerca"]]
    w("\n**Todos los viajes de ir a mirar que acaban más cerca de la bestia, con ella a la vista:**" + (" ninguno.\n" if not cas else "\n"))
    if cas:
        w("| criatura | mundo | semilla | turno | quién | opción | pasos al destino | «nuevo» |"); w("|---|---|---|---|---|---|---|---|")
        for r, c in cas: w(f"| {NJ[r['v']]} | {NOM[r['mu']]} | {r['s']} | {c[0]} | {c[1]} | {c[2]} | {c[3]} | {f(c[4], 3)} |")
    w("\n## Seis. Las tres cuentas de lado (prompt C7, Manel)\n")
    w("#### La fuerza que se expresa (B y D)\n")
    w("Por criatura-turno viva, la fuerza que más pesa (la que expresa la voz: cuerpo_valle.Criatura._expresion) con las filas de la foto de ahora y con esas filas "
      "sin las de la pieza. «Distinta»: la pieza cambia la fuerza que se expresa; «a recursos»: y la que sale con la pieza es de recursos (alegría o enfado), donde van sus filas.\n")
    w("| criatura | mundo | criaturas-turno | con alguna fila de la pieza | fuerza distinta | de ellas, a recursos |"); w("|---|---|---|---|---|---|")
    for v in (B_, D_):
        for g, mus in [(NOM[mu], (mu,)) for mu in MUNDOS] + [("**las cinco**", MUNDOS)]:
            Q = [r for r in R if r["v"] == v and r["mu"] in mus]; tt = sum(r["turnos_pz"] for r in Q)
            w(f"| {NJ[v]} | {g} | {tt} | {sum(r['con_pieza'] for r in Q)} | {sum(r['fuerza_distinta'] for r in Q)} | {sum(r['fuerza_distinta_recursos'] for r in Q)} |")
    tabla("voces_a_casa", "La voz de ir a casa: cuántas veces suena (por partida)", 1); tabla("llamadas", "Las llamadas (por partida)", 1)
    w("\n#### El peso y el balance de recursos con que se mide la felicidad (B y D)\n")
    w("| criatura | mundo | criaturas-turno | el peso le cambia el signo | baja media por turno |"); w("|---|---|---|---|---|")
    for v in (B_, D_):
        for g, mus in [(NOM[mu], (mu,)) for mu in MUNDOS] + [("**las cinco**", MUNDOS)]:
            Q = [r for r in R if r["v"] == v and r["mu"] in mus]; tt = sum(r["turnos_pz"] for r in Q)
            w(f"| {NJ[v]} | {g} | {tt} | {sum(r['rec_cambia_signo'] for r in Q)} | {f(sum(r['rec_baja'] * r['turnos_pz'] for r in Q) / tt, 4) if tt else '—'} |")
    ig = [abs(r["feliz_aldea_con_aqui"] - r["feliz_aldea"]) for r in R if r.get("feliz_aldea_con_aqui") is not None and r["feliz_aldea"] is not None]
    w(f"\nLa felicidad de la aldea con la pieza contada aquí (de las filas de cada turno) frente a la del ocho (de criaturas.jsonl), en {len(ig)} partidas de B y D: "
      f"diferencia media {f(st.mean(ig), 5) if ig else '—'}, la mayor {f(max(ig), 5) if ig else '—'}. La felicidad sin la pieza se cuenta igual que la de aquí con ella.\n")
    # ── la regla ──
    w("\n## La regla\n")
    b1 = EV.boot(pares(B_, A_, MUNDOS, "mat_salvaje_10")); b2 = EV.boot(pares(B_, A_, MUNDOS, "vivas")); b3 = EV.boot(pares(B_, A_, SEQ, "vivas"))
    sabe = b1["n"] == 50 and b1["lo"] > 0; dano = (b2["n"] == 50 and b2["hi"] < 0) or (b3["n"] == 20 and b3["hi"] < 0)
    w(f"- **Sabe más:** matorrales salvajes conocidos al día 10, B − A, {b1['n']} parejas: {fb(b1)}. {'Cumple' if sabe else 'No cumple'}: el intervalo {'queda' if sabe else 'no queda'} por encima de cero.")
    w(f"- **No hace daño:** vivas al acabar, B − A: las {b2['n']} parejas {fb(b2)}; las {b3['n']} de la sequía y la sequía dura {fb(b3)}. {'Falla' if dano else 'Cumple'}.")
    w(f"\n**{'Pasa el taller.' if sabe and not dano else 'No pasa el taller.'}**\n")
    json.dump({"sabe": b1, "vivas": b2, "vivas_sequias": b3, "pasa": sabe and not dano}, open(os.path.join(AQUI, "salida", "regla_C7.json"), "w"), indent=1)
    open(os.path.join(AQUI, "salida", "cuentas_C7.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[-6:]))
