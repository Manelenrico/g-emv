"""[P9] Prompt C24, pregunta 4: cuánto pesa, como mucho, la fila vieja de explorar de la de antes (A), que su felicidad «sin la pieza» no quita, frente al
peso de la pieza de la curiosa (B). Solo lee las partidas selladas del C16 (partidas_C16/); no rejuega nada.
LA FILA VIEJA (cantera/paper8/cuerpo_valle.py:1655 y :2199-2200): F[FILA_FRONT] = K_FRONT × falta_saber × (1 − amenaza) × (1 − g(distancia a lo no visto)),
con falta_saber = max(0, 1 − len(self.mat) / esperados) (:2316-2320) y esperados = por_100_casillas / 100 × casillas de bosque. No está guardada turno a turno.
Lo guardado es, al acabar cada día, los matorrales que conoce cada criatura viva en el bosque y en la zona salvaje (dia_C7.jsonl.gz, lanza_C7.py:104-112),
SIN las plantas del huerto, que self.mat también cuenta. Así que se da su TECHO: K_FRONT × max(0, 1 − (bosque + salvaje) / esperados), con la amenaza a 0 y la
distancia a 0. El de verdad es menor o igual (las plantas bajan falta_saber; la amenaza y la distancia lo rebajan).
EL PESO DE B (pieza_v2.peso, cuerpo_c7.py:76): kp × motivo × N × (1 − amenaza). La amenaza no está guardada; dec_C7 guarda N y el motivo de cada decisión.
Se da su techo, kp × motivo × N, en las decisiones de día. Las dos cuentas son techos, hechas igual de toscas.
UN TECHO MÁS AJUSTADO para A: self.mat guarda todo matorral o planta que ha tenido a la vista (cuerpo_valle.py:737-742: las plantas del huerto como zona
«huerto», y el árbol activo, que en el mundo es un matorral de zona «arbol»). Aquí se reconstruye qué plantas (mapa_C7.json, «plantas») y qué sitios de árbol
activo (mundo.jsonl.gz, «arboles» con estado) ha tenido a la vista cada criatura al acabar cada día, como cuentas_C17 (desde la casilla del turno anterior, con
la vista de la parte del día del turno, K7.VF), y se suman a los de dia_C7. Sigue sin la amenaza ni la distancia, y al acabar el día: es un techo.
   python3 peso_viejo_C24.py -> salida/peso_viejo_C24.md"""
import gzip, json, os, statistics as st, sys
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8")); sys.path.insert(0, AQUI)
import cuentas_C16 as K16
import cuerpo_c7 as C7                                                                 # (KP; importa cuerpo_valle sin tocarlo)
K_FRONT = float(json.load(open(os.path.join(P8, "config_cuerpo_valle.json"), encoding="utf-8"))["curiosidad_frontera"]["k"])
DENS = next(e["por_100_casillas"] for e in json.load(open(os.path.join(P8, "cultura_matorrales_medio.json"), encoding="utf-8"))["entradas"] if "por_100_casillas" in e)
A_, B_ = K16.A_, K16.B_
VF = K16.K7.VF


def una(x):
    v, mu, s = x; d = K16.ruta(v, mu, s)
    m = json.load(open(os.path.join(d, "mapa_C7.json"), encoding="utf-8")); ley = m["leyenda"]
    esperados = DENS / 100.0 * sum(1 for fila in m["terreno"] for ch in fila if ley.get(ch) == "bosque")
    out = {"v": v, "esperados": esperados, "dia": {}}
    if v == A_:
        PL = [tuple(q) for q in m["plantas"]]; vistos = {}; prev = None; extra = {}
        for l in gzip.open(os.path.join(d, "mundo.jsonl.gz"), "rt", encoding="utf-8"):
            L = json.loads(l); t = L["turno"]; r = VF[L["fase"]]; src = prev if prev is not None else L
            cand = PL + [("arbol", a_[0], a_[1]) for a_ in (L.get("arboles") or []) if a_[2] is not None]
            for a, g in src["agentes"].items():
                if g["cuerpo"]["muerta"] or L["agentes"][a]["cuerpo"]["muerta"]: continue
                x0, y0 = g["pos"]; S = vistos.setdefault(a, set())
                for q in cand:
                    qq = q[1:] if q[0] == "arbol" else q
                    if max(abs(qq[0] - x0), abs(qq[1] - y0)) <= r: S.add(q)
            if (t + 1) % K16.DIA == 0: extra[(t + 1) // K16.DIA - 1] = {a: len(S) for a, S in vistos.items()}
            prev = L
        out["dia2"] = {}
        for l in gzip.open(os.path.join(d, "dia_C7.jsonl.gz"), "rt", encoding="utf-8"):
            o = json.loads(l); ex = extra.get(o["dia"], {})
            out["dia"][o["dia"]] = [K_FRONT * max(0.0, 1.0 - (z["mat"]["bosque"] + z["mat"]["salvaje"]) / esperados) for z in o["c"].values()]
            out["dia2"][o["dia"]] = [K_FRONT * max(0.0, 1.0 - (z["mat"]["bosque"] + z["mat"]["salvaje"] + ex.get(a, 0)) / esperados) for a, z in o["c"].items()]
    else:
        for l in gzip.open(os.path.join(d, "dec_C7.jsonl.gz"), "rt", encoding="utf-8"):
            o = json.loads(l)
            if o[2] in C7.DIA_F and o[8] is not None and o[9] is not None: out["dia"].setdefault(o[0] // K16.DIA, []).append(C7.KP * o[9] * o[8])
    return out


if __name__ == "__main__":
    with Pool(8) as p: R = p.map(una, [(v, mu, s) for v in (A_, B_) for mu in K16.MUNDOS for s in K16.SEM])
    out = ["# C24, pregunta 4: el techo de la fila vieja de explorar de la de antes, frente al techo del peso de la pieza de la curiosa", "",
           f"K_FRONT = {K_FRONT} (cantera/paper8/config_cuerpo_valle.json, curiosidad_frontera.k); kp = {C7.KP}; matorrales esperados = {DENS:.4f} / 100 × casillas de bosque = "
           f"{st.mean(r['esperados'] for r in R):.2f} (media de los mapas).", "",
           "La de antes: por criatura viva al acabar cada día, K_FRONT × max(0, 1 − matorrales conocidos de bosque y zona salvaje / esperados) (sin las plantas del huerto, "
           "la amenaza ni la distancia: es un techo). La curiosa: por decisión de día, kp × motivo × N (sin la amenaza: es un techo). Media de las partidas.", "",
           "Dos techos para la de antes: el tosco (sin las plantas ni el árbol) y el ajustado (con las plantas y los sitios de árbol activo que ha tenido a la vista).", "",
           "| días | la de antes: techo tosco | criaturas-día con techo tosco > 0 | la de antes: techo ajustado | criaturas-día con techo ajustado > 0 | la curiosa: techo del peso |", "|---|---|---|---|---|---|"]
    for a, b in ((1, 1), (2, 2), (3, 3), (4, 5), (6, 10), (11, 40), (1, 40)):
        LA = [st.mean(x) for r in R if r["v"] == A_ for k, xs in r["dia"].items() if a <= k + 1 <= b for x in [xs] if xs]
        PA = [sum(1 for y in xs if y > 0) / len(xs) for r in R if r["v"] == A_ for k, xs in r["dia"].items() if a <= k + 1 <= b and xs]
        LB = [st.mean(xs) for r in R if r["v"] == B_ for k, xs in r["dia"].items() if a <= k + 1 <= b and xs]
        LA2 = [st.mean(xs) for r in R if r["v"] == A_ for k, xs in r["dia2"].items() if a <= k + 1 <= b and xs]
        PA2 = [sum(1 for y in xs if y > 0) / len(xs) for r in R if r["v"] == A_ for k, xs in r["dia2"].items() if a <= k + 1 <= b and xs]
        out.append(f"| {a}{'' if a == b else '-' + str(b)} | {st.mean(LA):.4f} | {st.mean(PA):.3f} | {st.mean(LA2):.4f} | {st.mean(PA2):.3f} | {st.mean(LB):.4f} |")
    open(os.path.join(AQUI, "salida", "peso_viejo_C24.md"), "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out))
