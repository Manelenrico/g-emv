"""[P9] Prompt C5 (la curiosidad): la pieza v1 a la sombra, el placer de ir a mirar, sobre las diez partidas selladas del C2.
Reutiliza el lanzador y la sombra del C4 (lanza_C4.py, que hereda lanza_C2.py): la criatura decide y actúa exactamente como en la partida sellada, y se
comprueba igual, turno a turno. No se toca ninguna clase de criatura, ni el mundo, ni motor/model.py. Encima de lo del C4, solo en memoria y para LEER:
  - lanza_medida_v3.pregunta (encima de la del C4): a lo que guarda el C4 de cada decisión de día (con su viaje a la casilla pisable salvaje nunca vista
    más cercana, que aquí es «mirar la zona salvaje») le añade el otro viaje, a la casilla pisable de bosque nunca vista más cercana («mirar el bosque»),
    construido igual (la propia c.foto y c.filas de la criatura; solo si su primer paso es un paso válido de ese turno), el «nuevo» de cada uno, el radio de
    vista de esa parte del día y dónde está la bestia;
  - Valle.step (encima del del C4): comprueba que el radio de vista usado es el del mundo en ese turno (self.vista());
  - la valoración del C4 (lanza_C4.valora) se cambia por la de aquí: en la sombra se quitan R-CURIOSIDAD-FRONTERA y su ganancia de todas las fotos, la
    opción ir_frontera de la criatura no cuenta, y entran las dos opciones de ir a mirar con la fila nueva (pieza_v1.py). Variantes V1, V1a, V1h, V1r, V2 y
    el control V3 del C4 tal cual, con k = 0,2 · 0,4 · 0,8; y, de referencia, la sombra sin la fila nueva (R1 con el motor, R2 con la suma). La ganadora,
    con el mismo desempate que la medida (lanza_C4.gana), frente a la del mismo valorador con la fila vieja. -> sombra_C5.jsonl.gz, una línea por decisión.
   python3 lanza_C5.py prueba     -> normal 30161, 2 días (solo para ver que corre; no se compara con la sellada)
   python3 lanza_C5.py juega [10] -> las diez en partidas_C5/ (fuera del commit) -> salida/identidad_C5.json"""
import gzip, json, os, sys
MODO = sys.argv[1] if len(sys.argv) > 1 else "prueba"; PROC = int(sys.argv[2]) if len(sys.argv) > 2 else 10
if __name__ == "__main__" and os.environ.get("VALLE_CAFE") != "1":
    os.environ["VALLE_CAFE"] = "1"; os.execvp("caffeinate", ["caffeinate", "-ims", sys.executable] + sys.argv)
sys.argv = sys.argv[:1]
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import lanza_C4 as L4                                                           # (instala la sombra del C4 y los registros del C2)
import curiosidad_cruce as CC
import pieza_v1 as PV
L2, LM, CV, MU, S4 = L4.L2, L4.LM, L4.CV, L4.MU, L4.S4
CR = CV.MUNDO_CFG["criaturas"]; VPF = CR.get("vista_por_fase") or {}
S5 = {"vista_mal": 0, "con_rep": 0}


def _viaje(c, pos0, q, nombres, preds):
    """como el viaje del C4 (lanza_C4.pregunta): ir_frontera hacia q, solo si su primer paso es uno de los pasos válidos de ese turno"""
    if q is None or q == pos0: return None
    a2 = {"accion": "ir", "que": "ir_frontera", "destino": q}; cam = c.camina(pos0, a2)
    dirs = {preds[n]["acc"].get("dir") for n in nombres if preds[n]["acc"]["accion"] in ("mover", "ir")}
    if not cam: return None
    dd = (cam[0][0] - pos0[0], cam[0][1] - pos0[1]); dr = next((k for k, v in CV.DIRS.items() if v == dd), None)
    if dr not in dirs: return None
    a2["dir"] = dr; F2 = c.filas(c.foto(a2)); return {"acc": a2, "F": F2, "pos": S4["pos"].get(id(F2))}


_pg4 = LM.pregunta
def pregunta(c, acc):
    n0 = len(S4["pend"]); _pg4(c, acc)
    if S4["fh"] is None or len(S4["pend"]) == n0: return
    D = S4["pend"][-1]
    try:
        pos0 = D["pos0"]; r = int(VPF.get(L4.fase(D["t"]), CR["vista"]))
        D["viaje_b"] = _viaje(c, pos0, PV.mas_cercana(c, pos0, "bosque"), D["nombres"], D["preds"])
        D["r"] = r; D["bpos"] = tuple(c.bestia) if c.bestia is not None else None
        D["nu"] = {z: (PV.nuevo(c, z, V["pos"], r) if V is not None else None) for z, V in (("salvaje", D["viaje"]), ("bosque", D["viaje_b"]))}
        if getattr(c, "_rep", None) is not None: S5["con_rep"] += 1
    finally:
        S4["pos"].clear()
LM.pregunta = pregunta


_st4 = MU.Valle.step
def step(self, acciones):
    if S4["fh"] is not None:
        v = self.vista()
        for D in S4["pend"]:
            if D.get("r") != v: S5["vista_mal"] += 1
    return _st4(self, acciones)
MU.Valle.step = step


def valora(D, F_ahora):
    c = D["c"]; F0 = CC.sin_frontera(F_ahora); ap1, ho1, term1, d1 = CC.motivo_motor(c, F0); ap2, ho2, x2, d2 = CC.motivo_suma(F0)
    N = list(D["nombres"]); Pr = dict(D["preds"]); lleg = dict(D["llegada"]); pos0 = D["pos0"]; bp = D["bpos"]; am = D["am"]
    base = [n for n in N if Pr[n]["acc"].get("que") != "ir_frontera"]
    mir = {}                                                                    # zona -> nombre de la opción de ir a mirar
    for z, V in (("salvaje", D["viaje"]), ("bosque", D["viaje_b"])):
        if V is None: continue
        nm = f"mirar:{z}:" + json.dumps(V["acc"], sort_keys=True, default=list); mir[z] = nm
        Pr[nm] = {"acc": V["acc"], "F": V["F"], "d": None}; lleg[nm] = V["pos"]
    U = N + list(mir.values()); zona_de = {nm: z for z, nm in mir.items()}
    cerca = {n: PV.mas_cerca_bestia(bp, pos0, lleg.get(n)) for n in U}
    Fs = {n: CC.sin_frontera(Pr[n]["F"]) for n in base + list(mir.values())}
    motor = lambda G: c._compone(G)[1]; suma = lambda G: CV.compone_sumas(G)[1]
    que = lambda n: Pr[n]["acc"].get("que") or Pr[n]["acc"]["accion"]
    def gana(nombres, dv): return L4.gana(c, nombres, {n: dict(Pr[n], d=round(dv[n], 9)) for n in nombres}, D["ult"], D["f0"], D["meta"])
    def apunta(w): return [U.index(w), que(w), zona_de.get(w), cerca[w], L4._dest(c, pos0, Pr[w]["acc"])]
    out = {}; vals = {}
    with PV.con():
        b_m = gana(N, {n: motor(Pr[n]["F"]) for n in N}); b_s = gana(N, {n: suma(Pr[n]["F"]) for n in N})
        dm = {n: motor(Fs[n]) for n in base}; dsu = {n: suma(Fs[n]) for n in base}
        S = base + list(mir.values())
        dsin = {}                                                               # la «d» de cada opción de ir a mirar sin la fila nueva (motor y suma)
        for key, val, d0 in (("R1", motor, dm), ("R2", suma, dsu)):
            dv = dict(d0); dv.update({nm: val(Fs[nm]) for nm in mir.values()}); dsin[key] = dv; out[key] = apunta(gana(S, dv))
        for k in PV.K_V:
            for V, val, d0, mot, nombre_fila in (("V1", motor, dm, max(ap1, ho1), PV.FILA), ("V1a", motor, dm, ap1, PV.FILA), ("V1h", motor, dm, ho1, PV.FILA),
                                                 ("V1r", motor, dm, max(ap1, ho1), PV.FILA_R), ("V2", suma, dsu, max(ap2, ho2), PV.FILA)):
                dv = dict(d0); vv = {}
                for z, nm in mir.items():
                    v = PV.fila(k, D["nu"][z], mot, am, cerca[nm]); G = dict(Fs[nm])
                    if v > 0: G[nombre_fila] = v
                    dv[nm] = val(G); vv[z] = [round(v, 6), round(dsin["R2" if V == "V2" else "R1"][nm] - dv[nm], 6)]      # lo que vale la fila y lo que baja la «d»
                out[f"{V}_{k}"] = apunta(gana(S, dv)); vals[f"{V}_{k}"] = vv
            # V3: el control del C4 tal cual (la fila vieja con el fallo del huerto arreglado), con las opciones de la criatura
            fr = D["front"]; fs = D["fs"]
            def r3(p):
                d = fr.get(p) if p is not None else None
                return 0.0 if not d else k * (1.0 - am) * (1.0 - CV.C5.g_llamada(d)) * fs
            ah = r3(pos0); dv = {}
            for n in N:
                G = CC.con_fila(Pr[n]["F"], r3(D["llegada"][n]), ah)
                if CC.GFRONT not in CV.REPARTO: G.pop(CC.GFRONT, None)
                dv[n] = motor(G)
            out[f"V3_{k}"] = apunta(gana(N, dv))
    return {"t": D["t"], "a": D["a"], "am": round(am, 4), "bestia": D["bestia"], "bpos": bp, "hu": round(D["hu"], 4), "ap1": round(ap1, 4), "ho1": round(ho1, 4),
            "ap2": round(ap2, 4), "ho2": round(ho2, 4), "vida": D["vida"], "hambre": D["hambre"], "bolsa": D["bolsa"], "r": D["r"],
            "nu": {z: (round(v, 4) if v is not None else None) for z, v in D["nu"].items()}, "existe": {z: z in mir for z in PV.ZONAS},
            "cerca": {z: cerca[nm] for z, nm in mir.items()}, "ir_frontera": len(base) < len(N), "f0": U.index(D["f0"]), "b_m": U.index(b_m), "b_s": U.index(b_s),
            "b_m_que": que(b_m), "b_s_que": que(b_s), "b_m_cerca": cerca[b_m], "v": out, "fila": vals}
L4.valora = valora                                                              # el paso del C4 (lanza_C4.step) llama a esta


def una5(x):
    mu, s, dias, carp = x; n = f"{L2.PROTA}_{mu}_s{s}_d{dias}"; d = os.path.join(carp, n); os.makedirs(d, exist_ok=True)
    if os.path.exists(os.path.join(d, "fin.json")): return {"id": n, "saltada": True}
    S4.update(fh=gzip.open(os.path.join(d, "sombra_C5.jsonl.gz"), "wt", encoding="utf-8"), pend=[], pos={}, sin_g=0); S5.update(vista_mal=0, con_rep=0); PV._ZS.clear()
    try: r = L2.una(x)
    finally:
        S4["fh"].close(); S4["fh"] = None
    return dict(r, sin_ganancia_g=S4["sin_g"], vista_mal=S5["vista_mal"], con_rep=S5["con_rep"])


if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    K = ("id", "identica", "diferencia", "segundos", "saltada", "sin_ganancia_g", "vista_mal", "con_rep")
    if MODO == "prueba":
        carp = os.path.join(AQUI, "partidas_C5_prueba"); r = una5(("normal+sabores", 30161, 2, carp)); print(json.dumps({k: r.get(k) for k in K}))
        d = os.path.join(carp, r["id"]); L_ = LM.lee_gz(os.path.join(d, "sombra_C5.jsonl.gz")); print(len(L_)); print(L_[len(L_) // 2][:2500]); sys.exit()
    carp = os.path.join(AQUI, "partidas_C5"); T = [(mu, s, L2.DIAS, carp) for mu in L2.MUNDOS for s in L2.SEMILLAS]; res = []
    with Pool(min(PROC, len(T))) as p:
        for r in p.imap_unordered(una5, T):
            res.append(r); print(json.dumps({k: r.get(k) for k in K}, ensure_ascii=False), flush=True)
            if not r.get("identica") and not r.get("saltada"):
                print("NO ES IDÉNTICA: paro", flush=True); p.terminate(); break
    json.dump(res, open(os.path.join(AQUI, "salida", "identidad_C5.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print("hecho", len(res), "idénticas", sum(1 for r in res if r.get("identica")))
