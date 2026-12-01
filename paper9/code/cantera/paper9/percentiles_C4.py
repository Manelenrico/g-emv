"""[P9] Prompt C4, antes de jugar: los percentiles 10 y 90 que usa la variante V2 (el motivo leído de la suma), sobre las decisiones de día de las diez
partidas del C2 (partidas_C2/), con las filas de la foto de ahora (filas_ahora_C2) SIN la fila de frontera vieja (R-CURIOSIDAD-FRONTERA ni su ganancia
G-R-CURIOSIDAD-FRONTERA), valoradas con compone_sumas:
  apuro de la suma  = la pérdida neta de recursos (pérdida − ganancia repartidas en recursos);
  holgura de la suma = la «d» de la suma (−(suma de las tres posiciones)): cuanto más alta, menos holgura.
Y, para ver de dónde salen los números fijados del prompt para V1, los mismos percentiles del término de recursos en d² y de la d del motor sin la fila vieja.
   python3 percentiles_C4.py  -> salida/percentiles_C4.json"""
import json, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import cuentas_C3 as K
import curiosidad_cruce as CC

if __name__ == "__main__":
    ap = []; hol = []; tm = []; dm = []
    for mu in K.MUNDOS:
        for s in K.SEM:
            d_ = os.path.join(K.CARP, f"RG69rvoz_{mu}_s{s}_d40"); dec = set()
            for r in K.gz(os.path.join(d_, "decisiones.jsonl.gz")):
                if K.fase_de(r[0]) in ("mañana", "tarde"): dec.add((r[0], r[1]))
            for r in K.gz(os.path.join(d_, "filas_ahora_C2.jsonl.gz")):
                for a, F in r["c"].items():
                    if (r["t"], a) not in dec: continue
                    F0 = CC.sin_frontera(F); su, ds = K.CV.compone_sumas(F0); ap.append(su.nR - su.pR); hol.append(ds)
                    _, _, term, _, d = K.motor(F0); tm.append(term[1]); dm.append(d)
    P = lambda v: [float(np.percentile(v, 10)), float(np.percentile(v, 90))]
    out = {"decisiones": len(ap), "V2_apuro_perdida_neta_recursos": P(ap), "V2_holgura_d_suma": P(hol),
           "motor_sin_frontera_termino_recursos": P(tm), "motor_sin_frontera_d": P(dm)}
    json.dump(out, open(os.path.join(AQUI, "salida", "percentiles_C4.json"), "w"), indent=1); print(json.dumps(out))
