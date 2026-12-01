"""[P9] Prompt C24, preguntas 1 y 2. Solo lee las partidas selladas del C16 (partidas_C16/) y sus cachés; no rejuega nada.
  1. LAS MEDICINAS: de las cachés de cuentas_C17 (campo «med», cuentas_C17.py:97-104), por criatura: «coge» (cada coger medicina del suelo con resultado ok)
     y, de esas, las que se pudieron emparejar con una medicina seguida desde que apareció (en viaje, fuera, sin haberla visto) y las que no.
  2. LAS DECISIONES: de dec_C7.jsonl.gz (una línea por decisión; no cuando sigue un destino ni cuando llama, lanza_C7.py:8-10 y :56-75), las decisiones de día
     (mañana y tarde) por criatura y día, frente a los turnos de día en que estaba viva (mundo.jsonl.gz).
   python3 cuentas_C24.py -> salida/cuentas_C24.md"""
import gzip, json, os, statistics as st, sys
from collections import Counter
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cuentas_C16 as K16
JUG, NJ, MUNDOS, SEM, DIA = K16.JUG, {K16.A_: "A", K16.B_: "B", K16.C_: "C", K16.D_: "D"}, K16.MUNDOS, K16.SEM, K16.DIA
DIA_F = K16.K7.DIA_F
K_MED = ("coge", "coge_en_viaje", "coge_fuera", "coge_sin_ver", "usa", "ve")


def una(x):
    v, mu, s = x; d = K16.ruta(v, mu, s)
    med = json.load(open(os.path.join(d, "cuentas_C17.json"), encoding="utf-8"))["med"]
    m = {k: sum(z.get(k, 0) for z in med.values()) for k in K_MED}
    dec = Counter()
    for l in gzip.open(os.path.join(d, "dec_C7.jsonl.gz"), "rt", encoding="utf-8"):
        o = json.loads(l)
        if o[2] in DIA_F: dec[(o[1], o[0] // DIA)] += 1
    viva = Counter()
    for l in gzip.open(os.path.join(d, "mundo.jsonl.gz"), "rt", encoding="utf-8"):
        L = json.loads(l)
        if L["fase"] in DIA_F:
            for a, g in L["agentes"].items():
                if not g["cuerpo"]["muerta"]: viva[(a, L["turno"] // DIA)] += 1
    pares = [(dec.get(k, 0), n) for k, n in viva.items()]
    return {"v": v, "med": m, "dec_dia": [p[0] for p in pares], "turnos_dia": [p[1] for p in pares], "dec_total": sum(dec.values()), "turnos_total": sum(viva.values())}


if __name__ == "__main__":
    with Pool(8) as p: R = p.map(una, [(v, mu, s) for v in JUG for mu in MUNDOS for s in SEM])
    out = ["# C24, preguntas 1 y 2", "", "## 1. Las medicinas, en las 200 partidas de cada criatura (cachés de cuentas_C17, campo «med»)", "",
           "| | coge (todas) | por criatura (entre 1.600) | emparejadas: vista antes, en viaje | emparejadas: vista antes, fuera | emparejadas: sin haberla visto | sin emparejar | usa | ve (distintas) |",
           "|---|---|---|---|---|---|---|---|---|"]
    for v in JUG:
        t = {k: sum(r["med"][k] for r in R if r["v"] == v) for k in K_MED}; se = t["coge"] - t["coge_en_viaje"] - t["coge_fuera"] - t["coge_sin_ver"]
        out.append(f"| {NJ[v]} | {t['coge']} | {t['coge'] / 1600:.3f} | {t['coge_en_viaje']} | {t['coge_fuera']} | {t['coge_sin_ver']} | {se} | {t['usa']} | {t['ve']} |")
    out += ["", "## 2. Las decisiones de día, por criatura viva y día (dec_C7 frente a los turnos de mañana y tarde en que está viva)", "",
            "| | criaturas-día | decisiones de día por criatura-día (media · mediana) | turnos de día vivas por criatura-día (media) | decisiones entre turnos de día (todas juntas) |", "|---|---|---|---|---|"]
    for v in JUG:
        D = [x for r in R if r["v"] == v for x in r["dec_dia"]]; T = [x for r in R if r["v"] == v for x in r["turnos_dia"]]
        dt, tt = sum(r["dec_total"] for r in R if r["v"] == v), sum(r["turnos_total"] for r in R if r["v"] == v)
        out.append(f"| {NJ[v]} | {len(D)} | {st.mean(D):.1f} · {st.median(D):.0f} | {st.mean(T):.1f} | {dt / tt:.3f} |")
    open(os.path.join(AQUI, "salida", "cuentas_C24.md"), "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out))
