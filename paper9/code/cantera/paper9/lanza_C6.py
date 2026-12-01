"""[P9] Prompt C6 (la curiosidad): la pieza v2 a la sombra, el saber como recurso, con peso y placer, sobre las diez partidas selladas del C2.
Reutiliza el lanzador y la sombra del C5 (lanza_C5.py, que hereda lanza_C4.py y lanza_C2.py): la criatura decide y actúa exactamente como en la partida
sellada, y se comprueba igual, turno a turno. No se toca ninguna clase de criatura, ni el mundo, ni motor/model.py. Del C5 se quedan, tal cual, lo que
guarda de cada decisión de día (las dos opciones de ir a mirar, su «nuevo», el radio de vista, dónde está la bestia) y la comprobación del radio de vista;
solo se cambia la valoración (lanza_C4.valora) por la de aquí: como en el C5, en la sombra se quitan R-CURIOSIDAD-FRONTERA y su ganancia de todas las
fotos, la opción ir_frontera de la criatura no cuenta y entran las dos opciones de ir a mirar; encima, la pieza v2 (pieza_v2.py). Variantes W1 (la pieza
entera, con el motor), W1p (solo el peso, con el motor) y W2 (la pieza entera con compone_sumas y el motivo de la suma), con kp = 0,1 · 0,2 · 0,4. La
ganadora, con el mismo desempate que la medida (lanza_C4.gana), frente a la del mismo valorador con la fila vieja. -> sombra_C6.jsonl.gz, una línea por
decisión, en el mismo orden que la del C5 (las opciones, con los mismos índices), para ponerlas al lado del V1r y el V3 del C5.
   python3 lanza_C6.py prueba     -> normal 30161, 2 días (solo para ver que corre; no se compara con la sellada)
   python3 lanza_C6.py juega [10] -> las diez en partidas_C6/ (fuera del commit) -> salida/identidad_C6.json"""
import gzip, json, os, sys
MODO = sys.argv[1] if len(sys.argv) > 1 else "prueba"; PROC = int(sys.argv[2]) if len(sys.argv) > 2 else 10
if __name__ == "__main__" and os.environ.get("VALLE_CAFE") != "1":
    os.environ["VALLE_CAFE"] = "1"; os.execvp("caffeinate", ["caffeinate", "-ims", sys.executable] + sys.argv)
sys.argv = sys.argv[:1]
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import lanza_C5 as L5                                                           # (instala la sombra del C5, la del C4 y los registros del C2)
import pieza_v1 as PV
import pieza_v2 as P2
L4, L2, LM, CV, CC, S4, S5 = L5.L4, L5.L2, L5.LM, L5.CV, L5.CC, L5.S4, L5.S5


def valora(D, F_ahora):
    c = D["c"]; F0 = CC.sin_frontera(F_ahora); ap1, ho1, term1, d1 = CC.motivo_motor(c, F0); ap2, ho2, x2, d2 = CC.motivo_suma(F0)
    N = list(D["nombres"]); Pr = dict(D["preds"]); lleg = dict(D["llegada"]); pos0 = D["pos0"]; bp = D["bpos"]; am = D["am"]
    base = [n for n in N if Pr[n]["acc"].get("que") != "ir_frontera"]
    mir = {}
    for z, V in (("salvaje", D["viaje"]), ("bosque", D["viaje_b"])):
        if V is None: continue
        nm = f"mirar:{z}:" + json.dumps(V["acc"], sort_keys=True, default=list); mir[z] = nm
        Pr[nm] = {"acc": V["acc"], "F": V["F"], "d": None}; lleg[nm] = V["pos"]
    U = N + list(mir.values()); zona_de = {nm: z for z, nm in mir.items()}; S = base + list(mir.values())
    cerca = {n: PV.mas_cerca_bestia(bp, pos0, lleg.get(n)) for n in U}
    Fs = {n: CC.sin_frontera(Pr[n]["F"]) for n in S}
    nu = {z: (D["nu"][z] or 0.0) for z in mir}; NN = P2.N_de(nu)
    motor = lambda G: c._compone(G)[1]; suma = lambda G: CV.compone_sumas(G)[1]
    que = lambda n: Pr[n]["acc"].get("que") or Pr[n]["acc"]["accion"]
    def gana(nombres, dv): return L4.gana(c, nombres, {n: dict(Pr[n], d=round(dv[n], 9)) for n in nombres}, D["ult"], D["f0"], D["meta"])
    def apunta(w): return [U.index(w), que(w), zona_de.get(w), cerca[w], L4._dest(c, pos0, Pr[w]["acc"])]
    def bal_m(G): st, _ = c._compone(G); return st.pR - st.nR
    def bal_s(G): su, _ = CV.compone_sumas(G); return su.pR - su.nR
    out = {}; vals = {}; bal = {"s0": round(bal_s(F0), 6), "m0": round(bal_m(F0), 6)}
    with P2.con():
        b_m = gana(N, {n: motor(Pr[n]["F"]) for n in N}); b_s = gana(N, {n: suma(Pr[n]["F"]) for n in N})
        dsin = {"m": {nm: motor(Fs[nm]) for nm in mir.values()}, "s": {nm: suma(Fs[nm]) for nm in mir.values()}}   # la «d» de ir a mirar sin la pieza
        for kp in P2.KP_V:
            for V, val, mot, con_placer, ms in (("W1", motor, max(ap1, ho1), True, "m"), ("W1p", motor, max(ap1, ho1), False, "m"), ("W2", suma, max(ap2, ho2), True, "s")):
                pa = P2.peso(kp, mot, NN, am); dv = {}; vv = {"pa": round(pa, 6)}
                for n in base: dv[n] = val(P2.filas(Fs[n], pa, pa))
                for z, nm in mir.items():
                    p = P2.peso_mirar(kp, mot, NN, nu[z], am, cerca[nm]); pl = P2.placer(kp, mot, nu[z], am, cerca[nm]) if con_placer else 0.0
                    dv[nm] = val(P2.filas(Fs[nm], p, pa, pl)); vv[z] = [round(p, 6), round(pl, 6), round(dsin[ms][nm] - dv[nm], 6)]   # peso, placer y lo que baja la «d»
                out[f"{V}_{kp}"] = apunta(gana(S, dv)); vals[f"{V}_{kp}"] = vv
                if V != "W1p":                                                  # el balance de recursos de la foto de ahora, con el peso
                    Fa = P2.filas(F0, pa, pa); bal[f"{V}_{kp}"] = [round(bal_s(Fa), 6), round(bal_m(Fa), 6)]
    return {"t": D["t"], "a": D["a"], "am": round(am, 4), "bestia": D["bestia"], "bpos": bp, "ap1": round(ap1, 4), "ho1": round(ho1, 4),
            "ap2": round(ap2, 4), "ho2": round(ho2, 4), "vida": D["vida"], "hambre": D["hambre"], "bolsa": D["bolsa"], "r": D["r"],
            "nu": {z: (round(v, 4) if v is not None else None) for z, v in D["nu"].items()}, "N": round(NN, 4), "existe": {z: z in mir for z in PV.ZONAS},
            "cerca": {z: cerca[nm] for z, nm in mir.items()}, "ir_frontera": len(base) < len(N), "f0": U.index(D["f0"]), "b_m": U.index(b_m), "b_s": U.index(b_s),
            "b_m_que": que(b_m), "b_s_que": que(b_s), "v": out, "fila": vals, "bal": bal}
L4.valora = valora                                                              # el paso del C4 (lanza_C4.step) llama a esta


def una6(x):
    mu, s, dias, carp = x; n = f"{L2.PROTA}_{mu}_s{s}_d{dias}"; d = os.path.join(carp, n); os.makedirs(d, exist_ok=True)
    if os.path.exists(os.path.join(d, "fin.json")): return {"id": n, "saltada": True}
    S4.update(fh=gzip.open(os.path.join(d, "sombra_C6.jsonl.gz"), "wt", encoding="utf-8"), pend=[], pos={}, sin_g=0); S5.update(vista_mal=0, con_rep=0); PV._ZS.clear()
    try: r = L2.una(x)
    finally:
        S4["fh"].close(); S4["fh"] = None
    return dict(r, sin_ganancia_g=S4["sin_g"], vista_mal=S5["vista_mal"], con_rep=S5["con_rep"])


if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    K = ("id", "identica", "diferencia", "segundos", "saltada", "sin_ganancia_g", "vista_mal", "con_rep")
    if MODO == "prueba":
        carp = os.path.join(AQUI, "partidas_C6_prueba"); r = una6(("normal+sabores", 30161, 2, carp)); print(json.dumps({k: r.get(k) for k in K}))
        d = os.path.join(carp, r["id"]); L_ = LM.lee_gz(os.path.join(d, "sombra_C6.jsonl.gz")); print(len(L_)); print(L_[len(L_) // 2][:2500]); sys.exit()
    carp = os.path.join(AQUI, "partidas_C6"); T = [(mu, s, L2.DIAS, carp) for mu in L2.MUNDOS for s in L2.SEMILLAS]; res = []
    with Pool(min(PROC, len(T))) as p:
        for r in p.imap_unordered(una6, T):
            res.append(r); print(json.dumps({k: r.get(k) for k in K}, ensure_ascii=False), flush=True)
            if not r.get("identica") and not r.get("saltada"):
                print("NO ES IDÉNTICA: paro", flush=True); p.terminate(); break
    json.dump(res, open(os.path.join(AQUI, "salida", "identidad_C6.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print("hecho", len(res), "idénticas", sum(1 for r in res if r.get("identica")))
