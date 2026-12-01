"""[P9] Prompt C4 (la curiosidad): la pieza nueva a la sombra, sobre las diez partidas selladas del C2 (RG69r+voz, cinco mundos, semillas 30161 y 30162).
Hereda lanza_C2.py (que hereda el del v6 sellado): la criatura decide y actúa exactamente como en la partida sellada, y se comprueba igual, turno a turno.
No se toca ninguna clase de criatura, ni el mundo, ni motor/model.py: aquí solo se envuelven en memoria, para LEER, tres cosas más:
  - la clase de la protagonista (cuerpo_vr1.RG69V).filas: apunta, de cada foto que valora, su casilla de llegada (f["pos"]), por la identidad de sus filas;
  - lanza_medida_v3.pregunta (encima de la del C2): en cada decisión de día (mañana y tarde) con opción elegida, guarda las opciones, sus filas, sus «d» y su
    casilla de llegada, la amenaza, la bestia a la vista, lo visto (hueco, distancias a la zona salvaje no vista y a lo no visto), y LA FOTO NUEVA DEL VIAJE: la
    opción ir_frontera de la sombra apunta a la casilla salvaje no vista más cercana; para eso se rehace su foto con la propia c.foto y c.filas de la criatura
    (como hace ella con sus candidatos; solo se lee). Si su primer paso no es un paso válido de ese turno, no hay viaje en la sombra;
  - Valle.step (encima del del C2): al acabar el paso, con las filas de la foto de ahora de ese turno (c._filas_v4, las que guarda el C2), sin la fila vieja,
    saca el motivo y valora a la sombra las tres variantes con los tres k (curiosidad_cruce.py). La «ganadora» de cada valoración sale con el mismo
    desempate que usa la medida para los otros valoradores (lanza_medida_v3.desempata, sobre el select_tiebreak original), y se compara con la ganadora del
    mismo procedimiento sin cambio (V1 y V3: el motor con la fila vieja; V2: compone_sumas con la fila vieja). -> sombra_C4.jsonl.gz, una línea por decisión.
   python3 lanza_C4.py prueba     -> normal 30161, 2 días (solo para ver que corre; no se compara con la sellada: el mundo de 2 días sortea otro árbol)
   python3 lanza_C4.py juega [10] -> las diez en partidas_C4/ (fuera del commit) -> salida/identidad_C4.json"""
import gzip, json, os, sys, time
MODO = sys.argv[1] if len(sys.argv) > 1 else "prueba"; PROC = int(sys.argv[2]) if len(sys.argv) > 2 else 10
if __name__ == "__main__" and os.environ.get("VALLE_CAFE") != "1":
    os.environ["VALLE_CAFE"] = "1"; os.execvp("caffeinate", ["caffeinate", "-ims", sys.executable] + sys.argv)
sys.argv = sys.argv[:1]
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import lanza_C2 as L2                                                           # (instala los registros del C2)
import curiosidad_cruce as CC
LM, L, CV, MU = L2.LM, L2.L, L2.CV, L2.MU
import cuerpo_vr1 as ZV
assert CC.PCT is not None, "falta salida/percentiles_C4.json (percentiles_C4.py)"
S4 = {"fh": None, "pend": [], "pos": {}, "sin_g": 0}
FZ = ("mañana", "tarde")


# ── la casilla de llegada de cada foto ──
_fo = ZV.RG69V.filas
def filas(self, f):
    F = _fo(self, f)
    if S4["fh"] is not None: S4["pos"][id(F)] = tuple(f["pos"])
    return F
ZV.RG69V.filas = filas


def fase(t):
    r = t % int(CV.MUNDO_CFG["dia"]["turnos"]); a = 0
    for n, k in ((x, int(y)) for x, y in CV.MUNDO_CFG["dia"]["fases"]):
        if r < a + k: return n
        a += k


# ── en la decisión: guardar lo que hace falta (y la foto del viaje de la sombra) ──
_pg = LM.pregunta
def pregunta(c, acc):
    ult = LM.CUR.get("ult"); _pg(c, acc); P = S4["pos"]
    try:
        if S4["fh"] is None or ult is None or fase(c.obs["turno"]) not in FZ: return
        nombres, preds, meta, uk = ult
        f0 = next((n for n in nombres if preds[n]["acc"] is acc), None)
        if f0 is None and acc.get("_ir") and not acc.get("_compromiso"):
            if acc["_ir"] == "trabajar_planta": f0 = next((n for n in nombres if preds[n]["acc"].get("que") == "trabajar_planta" and preds[n]["acc"].get("planta") == acc.get("planta")), None)
            elif c.dest is not None and c.dest.get("t0") == c.obs["turno"]: f0 = next((n for n in nombres if preds[n]["acc"] == c.dest["acc"]), None)
        if f0 is None: return
        pos0 = tuple(c.obs["yo"]["pos"]); llegada = {n: P.get(id(preds[n]["F"])) for n in nombres}
        # el viaje de la sombra: ir_frontera hacia la casilla salvaje no vista más cercana
        viaje = None; qs = CC.salvaje_mas_cercana(c, pos0)
        if qs is not None and qs != pos0:
            a2 = {"accion": "ir", "que": "ir_frontera", "destino": qs}; cam = c.camina(pos0, a2)
            dirs = {preds[n]["acc"].get("dir") for n in nombres if preds[n]["acc"]["accion"] in ("mover", "ir")}
            if cam:
                dd = (cam[0][0] - pos0[0], cam[0][1] - pos0[1]); dr = next((k for k, v in CV.DIRS.items() if v == dd), None)
                if dr in dirs:
                    a2["dir"] = dr; F2 = c.filas(c.foto(a2)); viaje = {"acc": a2, "F": F2, "pos": P.get(id(F2))}
        S4["pend"].append({"c": c, "t": c.obs["turno"], "a": c.a, "nombres": list(nombres), "preds": preds, "meta": meta, "ult": uk, "f0": f0, "llegada": llegada,
                           "viaje": viaje, "am": float(c.amenaza5[0]), "bestia": c.bestia is not None, "hu": CC.hueco(c), "ds": CC.dist_salvaje(c), "fs": CC.falta_saber_sin_plantas(c),
                           "front": c._front, "arbol": any(m.get("zona") == "arbol" for m in c.mat.values()), "pos0": pos0,
                           "vida": c.obs["yo"]["vida"], "hambre": c.obs["yo"]["hambre"], "bolsa": list(c.obs["bolsa"]).count("comida")})
    finally:
        P.clear()
LM.pregunta = pregunta


def gana(c, nombres, p2, ult, f0, meta):
    """como pregunta (lanza_medida_v3.py:83-84): select_tiebreak original y después las reglas de empate de ahora"""
    return LM.desempata(c, nombres, p2, LM._st(nombres, p2, {n: p2[n]["d"] for n in nombres}, meta), ult, f0)


def valora(D, F_ahora):
    """las tres variantes a la sombra, con los tres k; la ganadora de cada una frente a la de su valorador sin cambio"""
    c = D["c"]; F0 = CC.sin_frontera(F_ahora); ap1, ho1, term1, d1 = CC.motivo_motor(c, F0); ap2, ho2, x2, d2 = CC.motivo_suma(F0)
    nombres = list(D["nombres"]); preds = dict(D["preds"]); llegada = dict(D["llegada"])
    vn = None
    if D["viaje"] is not None:                                                  # el viaje de la sombra reemplaza al ir_frontera de la criatura (o se añade)
        vieja = [n for n in nombres if preds[n]["acc"].get("que") == "ir_frontera"]
        for n in vieja: nombres.remove(n)
        vn = "sombra:" + json.dumps(D["viaje"]["acc"], sort_keys=True, default=list)
        nombres.append(vn); preds[vn] = {"acc": D["viaje"]["acc"], "F": D["viaje"]["F"], "d": None}; llegada[vn] = D["viaje"]["pos"]
    tiene_g = CC.GFRONT in CV.REPARTO
    if not tiene_g: S4["sin_g"] += 1
    def evalua(valor_de, ahora, val, con_viaje=True):
        Nn, Pp = (nombres, preds) if con_viaje else (D["nombres"], D["preds"])          # V3 (la fila vieja): las opciones de la criatura, con su ir_frontera
        p2 = {}
        for n in Nn:
            G = CC.con_fila(Pp[n]["F"], valor_de(n), ahora)
            if not tiene_g: G.pop(CC.GFRONT, None)
            p2[n] = dict(Pp[n], d=round(val(G), 9))
        return gana(c, Nn, p2, D["ult"], D["f0"], D["meta"])
    motor = lambda G: c._compone(G)[1]; suma = lambda G: CV.compone_sumas(G)[1]
    base_nombres = D["nombres"]
    b_m = gana(c, base_nombres, {n: dict(D["preds"][n], d=round(motor(D["preds"][n]["F"]), 9)) for n in base_nombres}, D["ult"], D["f0"], D["meta"])
    b_s = gana(c, base_nombres, {n: dict(D["preds"][n], d=round(suma(D["preds"][n]["F"]), 9)) for n in base_nombres}, D["ult"], D["f0"], D["meta"])
    ds = D["ds"]; dsal = lambda p: ds.get(p) if p is not None else None; am = D["am"]; hu = D["hu"]; fr = D["front"]
    out = {}
    for k in CC.K_V:
        m1 = max(ap1, ho1); m2 = max(ap2, ho2)
        r1 = lambda n, k=k, m1=m1: CC.tiron(k, hu, m1, am, dsal(llegada[n])); a1_ = CC.tiron(k, hu, m1, am, dsal(D["pos0"]))
        r2 = lambda n, k=k, m2=m2: CC.tiron(k, hu, m2, am, dsal(llegada[n])); a2_ = CC.tiron(k, hu, m2, am, dsal(D["pos0"]))
        def r3(n, k=k):
            p = D["llegada"][n]; d = fr.get(p) if p is not None else None
            return 0.0 if not d else k * (1.0 - am) * (1.0 - CV.C5.g_llamada(d)) * D["fs"]
        d0 = fr.get(D["pos0"]); a3_ = 0.0 if not d0 else k * (1.0 - am) * (1.0 - CV.C5.g_llamada(d0)) * D["fs"]
        for V, rf, ah, val in (("V1", r1, a1_, motor), ("V2", r2, a2_, suma), ("V3", r3, a3_, motor)):
            w = evalua(rf, ah, val, con_viaje=(V != "V3")); out[f"{V}_{k}"] = [preds[w]["acc"].get("que") or preds[w]["acc"]["accion"], w == vn, round(ah, 6), _dest(c, D["pos0"], preds[w]["acc"]), w]
    nom = lambda n: D["preds"][n]["acc"].get("que") or D["preds"][n]["acc"]["accion"]
    return {"t": D["t"], "a": D["a"], "am": round(D["am"], 4), "bestia": D["bestia"], "hu": round(hu, 4), "ap1": round(ap1, 4), "ho1": round(ho1, 4), "term1": round(term1, 4),
            "d1": round(d1, 4), "ap2": round(ap2, 4), "ho2": round(ho2, 4), "x2": round(x2, 4), "d2": round(d2, 4), "arbol": D["arbol"], "vida": D["vida"], "hambre": D["hambre"],
            "bolsa": D["bolsa"], "viaje": vn is not None, "elegida": nom(D["f0"]), "b_m": b_m, "b_s": b_s, "b_m_que": nom(b_m), "b_s_que": nom(b_s), "f0": D["f0"], "v": out}


def _dest(c, pos0, acc):
    q = acc.get("destino")
    if q is None: return None
    try: return c.lejos(pos0, tuple(q))
    except Exception: return None


_st4 = MU.Valle.step
def step(self, acciones):
    out = _st4(self, acciones)
    if S4["fh"] is None: return out
    t = self.turno - 1; P = S4["pend"]; S4["pend"] = []
    for D in P:
        q = getattr(D["c"], "_filas_v4", None)
        if q is None or q[0] != D["t"]: S4["fh"].write(json.dumps({"t": D["t"], "a": D["a"], "sin_filas_ahora": True}) + "\n"); continue
        r = valora(D, q[1])
        S4["fh"].write(json.dumps(r, ensure_ascii=False, default=str, separators=(",", ":")) + "\n")
    return out
MU.Valle.step = step


def una4(x):
    mu, s, dias, carp = x; n = f"{L2.PROTA}_{mu}_s{s}_d{dias}"; d = os.path.join(carp, n); os.makedirs(d, exist_ok=True)
    if os.path.exists(os.path.join(d, "fin.json")): return {"id": n, "saltada": True}
    S4.update(fh=gzip.open(os.path.join(d, "sombra_C4.jsonl.gz"), "wt", encoding="utf-8"), pend=[], pos={}, sin_g=0)
    try: r = L2.una(x)
    finally:
        S4["fh"].close(); S4["fh"] = None
    return dict(r, sin_ganancia_g=S4["sin_g"])


if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    if MODO == "prueba":
        carp = os.path.join(AQUI, "partidas_C4_prueba"); r = una4(("normal+sabores", 30161, 2, carp)); print(json.dumps({k: r.get(k) for k in ("id", "segundos", "sin_ganancia_g")}))
        d = os.path.join(carp, r["id"]); L_ = LM.lee_gz(os.path.join(d, "sombra_C4.jsonl.gz")); print(len(L_)); print(L_[len(L_) // 2][:1500]); sys.exit()
    carp = os.path.join(AQUI, "partidas_C4"); T = [(mu, s, L2.DIAS, carp) for mu in L2.MUNDOS for s in L2.SEMILLAS]; res = []
    with Pool(min(PROC, len(T))) as p:
        for r in p.imap_unordered(una4, T):
            res.append(r); print(json.dumps({k: r.get(k) for k in ("id", "identica", "diferencia", "segundos", "saltada", "sin_ganancia_g")}, ensure_ascii=False), flush=True)
            if not r.get("identica") and not r.get("saltada"):
                print("NO ES IDÉNTICA: paro", flush=True); p.terminate(); break
    json.dump(res, open(os.path.join(AQUI, "salida", "identidad_C4.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print("hecho", len(res), "idénticas", sum(1 for r in res if r.get("identica")))
