"""[P9] Prompt C9 (la curiosidad): el momento de encontrar, leído de las 200 partidas del taller C7 (partidas_C7/). Solo lee: no se juega ni se rejuega nada.
Importa de cuentas_C7 (rutas, nombres, la vista por fase, la casa de cada casilla, qué es ir a mirar) y de cuentas_C8 (el intervalo, Spearman, su caché por
partida para el mapa visto al día 40 y la felicidad de cada criatura).
LO QUE VE (valle/mundo.py:1119-1133): cada turno, las casillas de un cuadrado alrededor de donde está, de radio la vista de esa parte del día
(config_valle.json: vista_por_fase). Aquí, en el turno t, desde la casilla del registro del mundo del turno t − 1 (donde está al observar) y con la parte del
día del turno t. COMPROBACIÓN: los matorrales de cada zona que «ha visto» así al acabar cada día tienen que ser los que la criatura tenía en su memoria
(dia_C7.jsonl.gz, self.mat), en todas las criaturas-día.
UN HALLAZGO es el turno en que una criatura viva ve por primera vez:
  - un matorral salvaje, o uno del bosque (cada matorral, la primera vez; mapa_C7.json);
  - el árbol dulce: cada sitio donde aparece un árbol activo, la primera vez que lo ve (registro del mundo, «arboles»);
  - y aparte, la bestia: la primera vez que ve alguna, despierta (el mundo no se la enseña dormida, bestia.no_se_ve_dormida).
  La medicina no se puede: el registro del mundo no guarda lo que hay en el suelo.
  Si en un turno ve varias cosas nuevas de la misma clase, es un solo hallazgo de esa clase (con su número de cosas). Los de los turnos 0 y 1 son lo que ve al
  nacer, y se cuentan aparte: no entran en las cuentas de antes y después.
ALREDEDOR DE CADA HALLAZGO: la media de los tres balances (cuerpo = placer − displacer, recursos = alegría − enfado, vínculo = amor − tristeza, de las seis de
criaturas.jsonl) y de la felicidad (los tres > 0), en sus turnos despierta, en los 20 de antes (t − 20 a t − 1), en el turno y en los 20 de después (t + 1 a
t + 20). En B y D las seis llevan la pieza (su foto de ahora).
DENTRO DE UN VIAJE DE IR A MIRAR: su última decisión antes del turno (dec_C7: las decisiones, no los turnos en que sigue un destino) fue ir a mirar (en A y
C, ir_frontera, solo de referencia).
N Y EL PESO (B y D): N y el motivo, de dec_C7, en la última decisión antes del hallazgo y en la primera desde él (la del mismo turno, que ya lo ha visto). El
peso de la pieza es kp × motivo × N × (1 − amenaza) (pieza_v2.peso); la amenaza no está guardada, así que se da kp × motivo × N, el peso sin la amenaza (su
techo).
EL CUADERNO: solo se guardaron, al acabar, sus recuerdos de sitios (cuaderno_sitios.json: «sitio:<terreno>», con el día, no el turno). De cada hallazgo, los
recuerdos vividos de sitios del mismo día.
POR TRAMOS DE CINCO DÍAS: los hallazgos de cada clase por criatura; un tramo «sin ninguno» es el de una criatura viva al empezarlo y al acabarlo sin ningún
hallazgo de matorral ni de árbol. UN VIAJE DE IR A MIRAR: desde la decisión de ir a mirar hasta su siguiente decisión (incluido ese turno, porque observa
antes de decidir); «sin hallazgo»: sin ningún matorral ni árbol nuevo en ese tiempo.
   python3 cuentas_C9.py  -> partidas_C7/*/cuentas_C9.json (por partida, fuera del commit) y salida/cuentas_C9.md, salida/cuentas_C9.json"""
import json, os, statistics as st, sys
from bisect import bisect_left
from collections import Counter, defaultdict
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import cuentas_C7 as K7
import cuentas_C8 as K8
import cuerpo_c7 as C7
A_, B_, C_, D_, JUG, NJ, MUNDOS, NOM, SEM, DIA, VF, ruta, gz, mira = K7.A_, K7.B_, K7.C_, K7.D_, K7.JUG, K7.NJ, K7.MUNDOS, K7.NOM, K7.SEM, K7.DIA, K7.VF, K7.ruta, K7.gz, K7.mira
CLASES = ("matorral salvaje", "matorral del bosque", "árbol dulce", "bestia"); VENT = 20; TRAMO = 5; KP = C7.KP


def una(x):
    v, mu, s = x; d = ruta(v, mu, s); cache = os.path.join(d, "cuentas_C9.json")
    if os.path.exists(cache): return json.load(open(cache))
    mp = json.load(open(os.path.join(d, "mapa_C7.json"))); W, H = mp["ancho"], mp["alto"]; MAT = {(x_, y_): z for x_, y_, z in mp["matorrales"]}
    visto = defaultdict(set); arb = defaultdict(set); bes = set(); HZ = defaultdict(Counter); prev = None; DORM = {}; HAM = defaultdict(list); vivo = defaultdict(set)
    for L in gz(os.path.join(d, "mundo.jsonl.gz")):
        t = L["turno"]; v_ = VF[L["fase"]]
        for a, g in L["agentes"].items():
            if g["cuerpo"]["muerta"]: continue
            DORM[(t, a)] = bool(g["cuerpo"].get("dormida")); HAM[a].append(g["cuerpo"]["hambre"]); vivo[a].add(t)
        if prev is not None:
            act = {(a_[0], a_[1]) for a_ in (L.get("arboles") or []) if a_[2] is not None}; bp = [tuple(b["pos"]) for b in (L.get("bestias") or []) if b.get("pos") is not None]
            for a, g in prev["agentes"].items():
                if g["cuerpo"]["muerta"] or L["agentes"].get(a, {}).get("cuerpo", {}).get("muerta"): continue
                x0, y0 = g["pos"]
                for y in range(max(0, y0 - v_), min(H, y0 + v_ + 1)):
                    for x_ in range(max(0, x0 - v_), min(W, x0 + v_ + 1)):
                        q = (x_, y)
                        if q in MAT and q not in visto[a]: visto[a].add(q); HZ[(t, a)]["matorral " + ("salvaje" if MAT[q] == "salvaje" else "del bosque")] += 1
                for q in act:
                    if q not in arb[a] and max(abs(q[0] - x0), abs(q[1] - y0)) <= v_: arb[a].add(q); HZ[(t, a)]["árbol dulce"] += 1
                if a not in bes and not DORM.get((t, a)) and any(max(abs(q[0] - x0), abs(q[1] - y0)) <= v_ for q in bp): bes.add(a); HZ[(t, a)]["bestia"] += 1
        prev = L
    # la comprobación: lo visto así frente a la memoria de la criatura al acabar cada día
    dias = {o["dia"]: o["c"] for o in gz(os.path.join(d, "dia_C7.jsonl.gz"))}; mal = n_cd = 0; acum = defaultdict(Counter)
    porturno = sorted(HZ)
    j = 0
    for dia in sorted(dias):
        fin_d = (dia + 1) * DIA
        while j < len(porturno) and porturno[j][0] < fin_d:
            t, a = porturno[j]; acum[a]["salvaje"] += HZ[(t, a)]["matorral salvaje"]; acum[a]["bosque"] += HZ[(t, a)]["matorral del bosque"]; j += 1
        for a, y in dias[dia].items():
            n_cd += 1; mal += acum[a]["salvaje"] != y["mat"]["salvaje"] or acum[a]["bosque"] != y["mat"]["bosque"]
    # las seis
    SEIS = {}
    for L in gz(os.path.join(d, "criaturas.jsonl.gz")):
        t = L["turno"]
        for a, c in (L.get("criaturas") or {}).items():
            s_ = c.get("seis")
            if s_ and (t, a) in DORM and not DORM[(t, a)]:
                b = (s_["placer"] - s_["displacer"], s_["alegria"] - s_["enfado"], s_["amor"] - s_["tristeza"]); SEIS[(t, a)] = b + (float(all(z > 0 for z in b)),)
    # las decisiones
    DEC = defaultdict(list)
    for o in gz(os.path.join(d, "dec_C7.jsonl.gz")): DEC[o[1]].append((o[0], o[3], o[2], o[8], o[9]))
    for a in DEC: DEC[a].sort()
    # el cuaderno (sitios, por día)
    cs = json.load(open(os.path.join(d, "cuaderno_sitios.json"))); SIT = defaultdict(list)
    for a, O in cs.items():
        for ob, S in O.items():
            for sit, R in S.items():
                for r in R:
                    if r.get("origen") == "vivido": SIT[(a, r["dia"])].append((ob, sit, r["intensidad"], r["efecto"]))
    def media(a, lo, hi):
        L_ = [SEIS[(u, a)] for u in range(lo, hi + 1) if (u, a) in SEIS]
        return [sum(z[i] for z in L_) / len(L_) for i in range(4)] if L_ else None
    EV = []
    for (t, a), cn in sorted(HZ.items()):
        DL = DEC.get(a, []); i = bisect_left(DL, (t,)); antes = DL[i - 1] if i > 0 else None; desp = DL[i] if i < len(DL) else None
        viaje = bool(antes and mira(v, antes[1]))
        for cl, n in cn.items():
            e = {"t": t, "a": a, "clase": cl, "n": n, "nacer": t <= 1, "viaje": viaje, "antes": media(a, t - VENT, t - 1), "en": media(a, t, t), "despues": media(a, t + 1, t + VENT),
                 "sitios": [[ob, sit, it] for ob, sit, it, _ in SIT.get((a, t // DIA + 1), [])]}
            if v in (B_, D_):
                e["N"] = [antes[3] if antes else None, desp[3] if desp else None]
                e["peso"] = [KP * antes[4] * antes[3] if antes and antes[3] is not None else None, KP * desp[4] * desp[3] if desp and desp[3] is not None else None]
            EV.append(e)
    # los tramos y los viajes
    TR = {}
    for a in vivo:
        for k in range(40 // TRAMO):
            t0, t1 = k * TRAMO * DIA, (k + 1) * TRAMO * DIA - 1
            if t0 + 1 in vivo[a] or t0 in vivo[a]:
                c = Counter()
                for (t, b), cn in HZ.items():
                    if b == a and t0 <= t <= t1 and t > 1: c.update(cn)
                TR[f"{a}|{k}"] = {"entero": t1 in vivo[a], **c}
    viajes = []
    for a, DL in DEC.items():
        for i, (t, q, fz, *_r) in enumerate(DL):
            if fz in K7.DIA_F and mira(v, q):
                t1 = DL[i + 1][0] if i + 1 < len(DL) else t + 1
                h = Counter()
                for u in range(t + 1, t1 + 1): h.update(HZ.get((u, a), {}))
                viajes.append({"t": t, "a": a, "que": q, "turnos": t1 - t, "matorral": h["matorral salvaje"] + h["matorral del bosque"], "arbol": h["árbol dulce"]})
    out = {"v": v, "mu": mu, "s": s, "comprueba": [n_cd, mal], "EV": EV, "TR": TR, "viajes": viajes, "hambre": {a: st.mean(L_) for a, L_ in HAM.items()}}
    json.dump(out, open(cache, "w"), ensure_ascii=False)
    return out


def g(x, n=3): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def f(x, n=3): return "—" if x is None else f"{x:+.{n}f}".replace(".", ",")
def pc(a, b): return "—" if not b else f"{100 * a / b:.1f} %".replace(".", ",")
def mm(L): L = [x for x in L if x is not None]; return st.mean(L) if L else None
def fila(EE):
    """antes · en el turno · después, de los tres balances y la felicidad"""
    col = lambda k, i: g(mm([e[k][i] if e[k] else None for e in EE]))
    return " | ".join(f"{col('antes', i)} · {col('en', i)} · {col('despues', i)}" for i in range(4))


if __name__ == "__main__":
    with Pool(10) as p: P = p.map(una, [(v, mu, s) for mu in MUNDOS for s in SEM for v in JUG])
    out = []; w = out.append; J = {}
    G = lambda v, mu=None: [x for x in P if x["v"] == v and (mu is None or x["mu"] == mu)]
    nc, ml = sum(x["comprueba"][0] for x in P), sum(x["comprueba"][1] for x in P)
    w("## Comprobación\n")
    w(f"- Los matorrales de cada zona vistos así, al acabar cada día, frente a la memoria de la criatura (dia_C7): {nc} criaturas-día, {ml} distintas.")
    J["comprueba"] = [nc, ml]
    w("\n## Uno. Qué le pasa cuando encuentra algo\n")
    w("Hallazgos (turnos con alguna cosa nueva de esa clase) sin contar los de los turnos 0 y 1 (lo que ve al nacer); entre paréntesis, las cosas. Media, sobre los hallazgos, de la media de sus turnos despierta en cada ventana.\n")
    BAL = ("cuerpo", "recursos", "vínculo", "felicidad")
    for cl in CLASES:
        w(f"\n### {cl}\n")
        w("| jugador | hallazgos | al nacer | en un viaje de ir a mirar | " + " | ".join(f"{b}: antes · en el turno · después" for b in BAL) + " |"); w("|---|---|---|---|" + "---|" * 4)
        for v in (B_, A_, D_, C_):
            E = [e for x in G(v) for e in x["EV"] if e["clase"] == cl]; En = [e for e in E if not e["nacer"]]
            w(f"| {NJ[v]} | {len(En)} ({sum(e['n'] for e in En)}) | {sum(1 for e in E if e['nacer'])} | {sum(e['viaje'] for e in En)} | {fila(En)} |")
        w("\nSeparados: dentro de un viaje de ir a mirar (en A y C, ir_frontera) y haciendo otra cosa:\n")
        w("| jugador | dónde | hallazgos | " + " | ".join(f"{b}: antes · en el turno · después" for b in BAL) + " |"); w("|---|---|---|" + "---|" * 4)
        for v in (B_, A_, D_, C_):
            for vj, nm in ((True, "en un viaje"), (False, "otra cosa")):
                En = [e for x in G(v) for e in x["EV"] if e["clase"] == cl and not e["nacer"] and e["viaje"] == vj]
                w(f"| {NJ[v]} | {nm} | {len(En)} | {fila(En)} |")
        w("\nEn B y D, N y el peso de la pieza sin la amenaza (kp × motivo × N), en la última decisión antes del hallazgo y en la primera desde él:\n")
        w("| jugador | hallazgos con las dos decisiones | N antes · después · cambio | peso sin la amenaza antes · después · cambio |"); w("|---|---|---|---|")
        for v in (B_, D_):
            En = [e for x in G(v) for e in x["EV"] if e["clase"] == cl and not e["nacer"] and None not in e["N"] and None not in e["peso"]]
            w(f"| {NJ[v]} | {len(En)} | {g(mm([e['N'][0] for e in En]))} · {g(mm([e['N'][1] for e in En]))} · {f(mm([e['N'][1] - e['N'][0] for e in En]))} | "
              f"{g(mm([e['peso'][0] for e in En]), 4)} · {g(mm([e['peso'][1] for e in En]), 4)} · {f(mm([e['peso'][1] - e['peso'][0] for e in En]), 4)} |")
    w("\n## Dos. Qué apunta el cuaderno (lo guardado: los recuerdos vividos de sitios, del mismo día que el hallazgo)\n")
    w("| jugador | clase | hallazgos | con algún recuerdo de sitio ese día | recuerdos por hallazgo | peso (intensidad) medio | los sitios que más salen |"); w("|---|---|---|---|---|---|---|")
    for v in (B_, A_, D_, C_):
        for cl in CLASES:
            En = [e for x in G(v) for e in x["EV"] if e["clase"] == cl and not e["nacer"]]; S_ = [r for e in En for r in e["sitios"]]
            top = Counter(f"{r[0]} ({r[1]})" for r in S_).most_common(3)
            w(f"| {NJ[v]} | {cl} | {len(En)} | {pc(sum(1 for e in En if e['sitios']), len(En))} | {g(len(S_) / len(En) if En else None, 2)} | {g(mm([r[2] for r in S_]), 2)} | {', '.join(f'{k} {n}' for k, n in top)} |")
    w("\n## Tres. Cuántos hallazgos hay\n")
    w("Por criatura viva al empezar el tramo; sin los turnos 0 y 1. «Sin ninguno»: tramos enteros (viva al empezar y al acabar) sin ningún matorral ni árbol nuevo.\n")
    w("| jugador | clase | " + " | ".join(f"días {k * 5 + 1}-{k * 5 + 5}" for k in range(8)) + " |"); w("|---|---|" + "---|" * 8)
    for v in (B_, A_, D_, C_):
        for cl in CLASES[:3]:
            cel = []
            for k in range(8):
                T_ = [z for x in G(v) for key, z in x["TR"].items() if key.endswith(f"|{k}")]; cel.append(g(mm([z.get(cl, 0) for z in T_]), 2))
            w(f"| {NJ[v]} | {cl} (cosas por criatura) | " + " | ".join(cel) + " |")
        cel = []
        for k in range(8):
            T_ = [z for x in G(v) for key, z in x["TR"].items() if key.endswith(f"|{k}") and z["entero"]]
            cel.append(f"{sum(1 for z in T_ if not any(z.get(c, 0) for c in CLASES[:3]))} de {len(T_)}")
        w(f"| {NJ[v]} | **tramos enteros sin ninguno** | " + " | ".join(cel) + " |")
    w("\n**Los viajes de ir a mirar (en A y C, ir_frontera) y lo que encuentran:**\n")
    w("| jugador | viajes | sin ningún matorral ni árbol nuevo | turnos del viaje (media) | matorrales nuevos por viaje | árboles nuevos por viaje |"); w("|---|---|---|---|---|---|")
    for v in (B_, A_, D_, C_):
        V_ = [z for x in G(v) for z in x["viajes"]]
        w(f"| {NJ[v]} | {len(V_)} | {sum(1 for z in V_ if not z['matorral'] and not z['arbol'])} ({pc(sum(1 for z in V_ if not z['matorral'] and not z['arbol']), len(V_))}) | "
          f"{g(mm([z['turnos'] for z in V_]), 1)} | {g(mm([z['matorral'] for z in V_]), 2)} | {g(mm([z['arbol'] for z in V_]), 3)} |")
    for v in (B_, D_):
        V_ = [z for x in G(v) for z in x["viajes"]]
        w(f"\n{NJ[v]}, por zona: " + "; ".join(f"{q}: {len(Q)} viajes, sin nada {pc(sum(1 for z in Q if not z['matorral'] and not z['arbol']), len(Q))}" for q in ("mirar_salvaje", "mirar_bosque") for Q in [[z for z in V_ if z["que"] == q]]) + ".")
    w("\n## Cuatro. La comprobación: el mapa visto al día 40 y el hambre media frente a la felicidad, criatura a criatura (Spearman)\n")
    w("El mapa y la felicidad, de la caché del C8 (cuentas_C8: la parte del mapa vista al acabar el día 40, si está viva; la felicidad del ocho); el hambre media, de sus turnos vivos. «Menos la media de su partida»: cada valor menos la media de las criaturas de su partida.\n")
    w("| jugador | pareja | todas | menos la media de su partida | por mundo (menos la media de su partida) |"); w("|---|---|---|---|---|")
    J["spearman"] = {}
    for v in (A_, B_):
        for nm, fx in (("mapa visto el día 40 · felicidad", lambda r, h: r["vista_40"]), ("hambre media · felicidad", lambda r, h: h)):
            def pares(PP, cen):
                X, Y = [], []
                for x in PP:
                    c8 = K8.una((x["v"], x["mu"], x["s"]))
                    L_ = [(fx(r, x["hambre"].get(a)), r["desp"][1] / r["desp"][0]) for a, r in c8["R"].items() if fx(r, x["hambre"].get(a)) is not None and r["desp"][0]]
                    if not L_: continue
                    ma, mb = st.mean(a for a, _ in L_), st.mean(b for _, b in L_)
                    for a, b in L_: X.append(a - ma if cen else a); Y.append(b - mb if cen else b)
                return K8.spearman(X, Y)
            r0, r1 = pares(G(v), False), pares(G(v), True); J["spearman"][f"{NJ[v]}|{nm}"] = [r0, r1]
            w(f"| {NJ[v]} | {nm} | {g(r0)} | {g(r1)} | " + " · ".join(f"{NOM[mu]} {g(pares(G(v, mu), True), 2)}" for mu in MUNDOS) + " |")
    open(os.path.join(AQUI, "salida", "cuentas_C9.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    json.dump(J, open(os.path.join(AQUI, "salida", "cuentas_C9.json"), "w"), ensure_ascii=False, indent=1)
    print("\n".join(out))
