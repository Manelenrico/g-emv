"""[P9] Prompt C13: las comprobaciones dos a cinco de la pieza v4, sobre la partida de H2 de la puerta (sequía 30201, 40 días, partidas_C13_prueba/, su
v4_C13.json.gz y su dec_C7), más, para la dos, las filas de verdad de cada foto de mirar en una partida corta de H2 (normal 30201, 2 días), cogidas de la
primera llamada a select_tiebreak de cada decisión (como rejuega_C12): la ilusión partida en sus tres filas tiene que sumar lo de la v2,
pieza_v2.placer(kp, motivo, nuevo de esa foto, amenaza, cautela).
  dos: diez decisiones de mirar con c, t, g, el reparto y el tamaño, y la suma de las tres filas frente a la v2;
  tres: tres viajes vacíos seguidos de una criatura, con la desilusión, la confianza y el alivio de cada uno, y un hallazgo con lo que enciende y lo que quita;
  cuatro: lo más alto de la desilusión sumada (no pasa de 0,15) y de cada número de la pieza, en la partida;
  cinco: en los turnos 0 y 1 no nace nada (ni desilusión, ni hallazgo, ni premio).
   python3 comprueba_C13.py -> salida/comprueba_C13.json y salida/comprueba_C13.md"""
import copy, gzip, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import lanza_C13 as L13
C13, CV, P2, PV, ZV = L13.C13, L13.C7.CV, L13.C7.P2, L13.C7.PV, L13.L7.ZV
OUT = {}; W = []; w = W.append
g = lambda x, n=4: "—" if x is None else f"{x:.{n}f}".replace(".", ",")

# ── dos: las filas de verdad, en una partida corta ──
CAP = {"on": False, "dec": []}
_st = CV.PL.select_tiebreak
def st(nombres, preds, terminal, meta, *a, **k):
    if CAP["on"] and CAP["cur"] is None: CAP["cur"] = {n: {"F": dict(preds[n]["F"]), "acc": copy.deepcopy(preds[n]["acc"]), "d": preds[n]["d"]} for n in nombres}
    return _st(nombres, preds, terminal, meta, *a, **k)
CV.PL.select_tiebreak = st
_ac = ZV.RG69V.actua
def actua(self, obs, info):
    if not getattr(self, "v4_reparto", False): return _ac(self, obs, info)
    CAP["on"] = True; CAP["cur"] = None
    try: acc = _ac(self, obs, info)
    finally: CAP["on"] = False
    z = self._pz if (self._pz is not None and self._pz["t"] == obs["turno"]) else None
    if CAP["cur"] and z is not None and self._v4 is not None:
        for n, p in CAP["cur"].items():
            m = p["acc"].get("que")
            if m in L13.C7.LOOK and len(CAP["dec"]) < 400:
                zona = L13.C7.LOOK[m]; mz = z["mir"].get(zona)
                pl_v2 = P2.placer(C13.KP, z["mot"], mz["nu"], z["am"], PV.mas_cerca_bestia(z["bpos"], z["pos0"], mz["pos"])) if mz else None
                CAP["dec"].append({"t": obs["turno"], "a": self.a, "opcion": m, "c": self._v4["c"], "t_": self._v4["t"], "g": self._v4["g"], "w": self._v4["w"],
                                   "filas": {k: p["F"].get(k, 0.0) for k in C13.ILU}, "suma": sum(p["F"].get(k, 0.0) for k in C13.ILU), "v2": pl_v2,
                                   "sin_partir": p["F"].get(P2.PLACER), "elegida": (self.dest or {}).get("t0") == obs["turno"] and (self.dest or {}).get("acc", {}).get("que") == m})
    return acc
ZV.RG69V.actua = actua

if __name__ == "__main__":
    import shutil
    corta = os.path.join(L13.PRUEBA, "corta"); shutil.rmtree(corta, ignore_errors=True)
    L13.una((L13.H2, "normal+sabores", 30201, 2, corta))
    D2 = CAP["dec"]; dif = max(abs(x["suma"] - x["v2"]) for x in D2 if x["v2"] is not None)
    sin = sum(1 for x in D2 if x["sin_partir"]); el = [x for x in D2 if x["elegida"]] or D2
    OUT["dos"] = {"opciones_de_mirar_valoradas": len(D2), "mayor_diferencia_suma_v2": dif, "con_la_fila_sin_partir": sin, "diez": el[:10]}
    w("## Comprobación dos: la ilusión de la v4 tiene el tamaño de la v2\n")
    w(f"Partida corta de H2 (normal 30201, 2 días): {len(D2)} fotos de opciones de mirar valoradas. La suma de las tres filas frente a la ilusión de la v2: diferencia mayor **{dif:.2e}**. "
      f"Fotos con la fila de la v2 sin partir: {sin}.\n")
    w("| turno | criatura | opción | c | t | g | reparto (cuerpo · recursos · vínculo) | filas | suma | v2 |"); w("|---|---|---|---|---|---|---|---|---|---|")
    for x in el[:10]:
        w(f"| {x['t']} | {x['a']} | {x['opcion']} | {g(x['c'])} | {g(x['t_'])} | {g(x['g'])} | {' · '.join(g(v, 3) for v in x['w'])} | {' · '.join(g(v) for v in x['filas'].values())} | {g(x['suma'])} | {g(x['v2'])} |")
    # ── tres, cuatro y cinco: la partida de 40 días ──
    n = f"{L13.H2}_sequia+sabores_s30201_d40"; P = json.load(gzip.open(os.path.join(L13.PRUEBA, n, "v4_C13.json.gz"), "rt", encoding="utf-8"))
    w(f"\n## Comprobaciones tres a cinco: la partida de H2 de la sequía 30201, 40 días (`partidas_C13_prueba/{n}`)\n")
    dec10 = [dict(x, a=a) for a, z in sorted(P.items()) for x in z["dec"]][:10]
    w("Diez decisiones de mirar de esta partida (las primeras, por criatura):\n")
    w("| turno | criatura | zona | c | t | g | manda | reparto | ilusión | amenaza | desilusión | racha | confianza |"); w("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for x in dec10:
        w(f"| {x['t']} | {x['a']} | {x['zona']} | {g(x['c'])} | {g(x['t_'])} | {g(x['g'])} | {x['manda']} | {' · '.join(g(v, 3) for v in x['w'])} | {g(x['ilusion'])} | {g(x['am'], 2)} | {g(x['D'])} | {x['racha']} | {g(x['conf'], 3)} |")
    # tres: tres vacíos seguidos y un hallazgo
    caso = None
    for a, z in sorted(P.items()):
        V = z["viajes"]
        for i in range(len(V) - 2):
            if [y["racha_despues"] for y in V[i:i + 3]] == [1, 2, 3] and all(y["vacio"] for y in V[i:i + 3]): caso = (a, i); break
        if caso: break
    if caso:
        a, i = caso; V = P[a]["viajes"][i:i + 3]; DE = {x["t"]: x for x in P[a]["dec"]}
        tr = []
        for y in V:
            sig = next((x for x in P[a]["dec"] if x["t"] >= y["t1"]), None)        # la decisión de mirar siguiente: lo que trae a la foto de mirar
            tr.append({"viaje": y, "al_salir": DE.get(y["t0"]), "siguiente_mirar": sig, "alivio_en_la_siguiente": round(sig["D"] * sig["conf"], 6) if sig else None})
        hall = next((h for h in P[a]["hall"] if h[0] > V[-1]["t1"] and h[2]), None)
        OUT["tres"] = {"criatura": a, "viajes": tr, "hallazgo": hall}
        w(f"\n### Comprobación tres: tres viajes vacíos seguidos ({a})\n")
        w("| sale | vuelve (decisión siguiente) | zona | ilusión al salir | desilusión que nace | desilusión sumada después | racha | confianza | alivio en la siguiente foto de mirar |"); w("|---|---|---|---|---|---|---|---|---|")
        for x in tr:
            y = x["viaje"]; w(f"| {y['t0']} | {y['t1']} | {y['zona']} | {g(y['il0'])} | {g(y['nace'])} | {g(y['D_despues'])} | {y['racha_despues']} | {g(0.7 ** y['racha_despues'], 3)} | {g(x['alivio_en_la_siguiente'])} |")
        if hall:
            w(f"\nEl hallazgo siguiente de {a}: turno {hall[0]}, {hall[1]} casilla(s) con fruta vista(s) por primera vez, de día. Enciende en lo sentido G-F-HAMBRE {g(hall[3])}, G-R-CARENCIA {g(hall[4])} y S-DAR {g(hall[5])} (la mitad de c, t y g de ese turno). "
              f"Quita una desilusión sumada de {g(hall[6])} (a 0) y una racha de {hall[7]} (a 0).")
    else: OUT["tres"] = None; w("\n### Comprobación tres: no hay tres viajes vacíos seguidos en esta partida.\n")
    # cuatro
    mx = {k: max(z["max"][k] for z in P.values()) for k in ("D", "c", "t", "g", "ilusion", "alivio")}
    serie = max((s[1] for z in P.values() for s in z["serie"]), default=0.0); prem = max((e[3] for z in P.values() for e in z["premio"]), default=0.0)
    OUT["cuatro"] = {"maximos": mx, "D_en_la_serie": serie, "premio_nuevo_max": prem, "cumple": mx["D"] <= C13.DES_TOPE + 1e-9}
    w(f"\n### Comprobación cuatro: lo más alto en la partida\n")
    w(f"- desilusión sumada: **{g(mx['D'])}** (tope {g(C13.DES_TOPE, 2)}): {'no pasa' if OUT['cuatro']['cumple'] else 'PASA'}; en la serie de cada 20 turnos, {g(serie)};")
    w(f"- c {g(mx['c'])}, t {g(mx['t'])}, g {g(mx['g'])}; la ilusión al salir {g(mx['ilusion'])}; el alivio de la desilusión {g(mx['alivio'])}; el premio pequeño {g(prem)};")
    w("- esta pieza no apunta ninguna creencia (aprende_mirar del C11 va apagado).")
    # cinco
    t01 = {"hallazgos": [h for z in P.values() for h in z["hall"] if h[0] <= 1], "desilusion_nace": [y for z in P.values() for y in z["viajes"] if y["t1"] <= 1 and y["nace"] > 0],
           "premio": [e for z in P.values() for e in z["premio"] if e[0] <= 1 and (e[3] > 0 or e[4] > 0)], "serie_t0": [z["serie"][0] for z in P.values() if z["serie"]]}
    OUT["cinco"] = dict(t01, cumple=not t01["hallazgos"] and not t01["desilusion_nace"] and not t01["premio"])
    w(f"\n### Comprobación cinco: en los turnos 0 y 1 no nace nada\n")
    w(f"- hallazgos en los turnos 0 y 1: {len(t01['hallazgos'])}; desilusiones nacidas: {len(t01['desilusion_nace'])}; premios: {len(t01['premio'])}; la desilusión en el turno 0: {[s[1] for s in t01['serie_t0']]}.")
    json.dump(OUT, open(os.path.join(AQUI, "salida", "comprueba_C13.json"), "w"), ensure_ascii=False, indent=1, default=str)
    open(os.path.join(AQUI, "salida", "comprueba_C13.md"), "w", encoding="utf-8").write("\n".join(W) + "\n")
    print("\n".join(W))
