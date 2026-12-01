"""[P9] Prompt C7 (la curiosidad): taller pequeño de la pieza v2 (cuerpo_c7.RG69VP), con partidas nuevas. No se sella nada. No se toca cantera/paper8.
Es el lanzador del v6 (lanza_experimento_v6.una, sellado e importado sin tocar: su forma de jugar, sus registros, la clase de cada jugador), con los jugadores
de la escalera v6 (lanza_escalera_v6: S69+voz) y los nuevos añadidos a sus tablas, como hace la escalera:
  A = RG69r+voz («RG69rvoz»), sin tocar;                      B = RG69VP con los interruptores de A y pieza_v2 («RG69rvozP»);
  C = S69+voz («S69voz», la gemela que suma), sin tocar;       D = RG69VP con los interruptores de C, pieza_v2 y pieza_suma («S69vozP»).
  Para la comprobación uno, B y D con la pieza apagada («RG69rvozP0», «S69vozP0»).
LOS REGISTROS NUEVOS (en memoria y solo para LEER, como lanza_C2.py; en las cuatro):
  - cada decisión (lo que eligió la criatura cuando decide, no cuando sigue un destino ni cuando llama): turno, criatura, parte del día, la opción («que» o
    acción), la zona si es ir a mirar, si ve la bestia, si la casilla donde acaba su foto queda más cerca de la bestia que la de ahora, los pasos al destino;
    en B y D, también N, el motivo y el «nuevo» de la elegida -> dec_C7.jsonl.gz;
  - al acabar cada día, de cada criatura viva: los matorrales que conoce por zona (self.mat), las casillas vistas y las del valle -> dia_C7.jsonl.gz;
  - cada turno, de cada criatura viva: en B y D, la fuerza que se expresa con las filas de la foto de ahora con la pieza y sin ella, el balance de recursos con
    y sin ella, y si los tres balances son > 0 sin ella (para la felicidad sin la pieza); en las cuatro, las llamadas (acc["llama"]) -> pieza_C7.json;
  - el mapa (Valle.mapa_publico) -> mapa_C7.json; al acabar, el libro diario del mundo (Valle.cuadre y Valle.stats, como lanza_C2.py) -> libro_C7.json.
   python3 lanza_C7.py puerta     -> comprobaciones uno y dos -> salida/puerta_C7.json
   python3 lanza_C7.py prueba     -> comprobación tres: B, normal 30201, 2 días -> salida/prueba_C7.json
   python3 lanza_C7.py taller [10] -> 4 × 5 × 10 = 200 partidas en partidas_C7/ (fuera del commit)"""
import gzip, json, os, sys, time
MODO = sys.argv[1] if len(sys.argv) > 1 else "prueba"; PROC = int(sys.argv[2]) if len(sys.argv) > 2 else 10
if __name__ == "__main__" and os.environ.get("VALLE_CAFE") != "1":
    os.environ["VALLE_CAFE"] = "1"; os.execvp("caffeinate", ["caffeinate", "-ims", sys.executable] + sys.argv)
sys.argv = sys.argv[:1]
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8")); sys.path.insert(0, AQUI); sys.path.insert(0, P8)
import lanza_escalera_v6 as LE                                                  # (importa lanza_experimento_v6 y da de alta S69+voz)
sys.argv = sys.argv[:1]
LE6 = LE.LE6; L5, B7, ZV, LM, CV = LE6.L5, LE6.B7, LE6.ZV, LE6.LM, LE6.CV; MU = LE6.L.MU; L = LE6.L
import cuerpo_c7 as C7
A_, B_, C_, D_ = "RG69rvoz", "RG69rvozP", "S69voz", "S69vozP"; JUG = (A_, B_, C_, D_)
B7.VARS[B_] = dict(B7.VARS[A_], pieza_v2=True); B7.VARS["RG69rvozP0"] = dict(B7.VARS[A_], pieza_v2=False)
B7.VARS[D_] = dict(B7.VARS[C_], pieza_v2=True, pieza_suma=True); B7.VARS["S69vozP0"] = dict(B7.VARS[C_], pieza_v2=False, pieza_suma=True)
for v in (B_, D_, "RG69rvozP0", "S69vozP0"): LE6.CLASE[v] = C7.RG69VP
L5.CRIATURAS = tuple(L5.CRIATURAS) + tuple(v for v in (B_, D_, "RG69rvozP0", "S69vozP0") if v not in L5.CRIATURAS)
MUNDOS = [m + "+sabores" for m in LE6.MUNDOS]; SEMILLAS = range(30201, 30211); DIAS = 40
SELL_A = LE6.OFICIAL; SELL_C = LE.OFICIAL                                        # (valle_experimento_v6 y valle_escalera_v6)
R7 = {"on": False, "fd": None, "fdia": None, "cap": None, "pos": {}, "pz": {}, "llama": {}}
cheb = lambda p, q: max(abs(p[0] - q[0]), abs(p[1] - q[1]))


# ── la casilla donde acaba cada foto ──
_fo = ZV.RG69V.filas
def filas(self, f):
    F = _fo(self, f)
    if R7["on"]: R7["pos"][id(F)] = tuple(f["pos"])
    return F
ZV.RG69V.filas = filas

# ── lo que había al decidir ──
_st = CV.PL.select_tiebreak
def st(nombres, preds, terminal, meta, *a, **k):
    e = _st(nombres, preds, terminal, meta, *a, **k)
    if R7["on"] and R7["cap"] is not None and not R7["cap"]: R7["cap"].append((list(nombres), preds))
    return e
CV.PL.select_tiebreak = st

_ac = ZV.RG69V.actua
def actua(self, obs, info):
    if not R7["on"]: return _ac(self, obs, info)
    R7["cap"] = []; R7["pos"].clear()
    try: acc = _ac(self, obs, info)
    except Exception: R7["cap"] = None; raise
    cap = R7["cap"]; R7["cap"] = None
    if acc.get("llama"): R7["llama"][self.a] = R7["llama"].get(self.a, 0) + 1
    el = (self.ultima or {}).get("elegido")
    if cap and el in cap[0][1]:
        nombres, preds = cap[0]; a_ = preds[el]["acc"]; q = a_.get("que") or a_["accion"]; pos0 = tuple(obs["yo"]["pos"]); pf = R7["pos"].get(id(preds[el]["F"]))
        b = tuple(self.bestia) if self.bestia is not None else None
        dist = None
        if a_.get("destino") is not None:
            try: dist = self.lejos(pos0, tuple(a_["destino"]))
            except Exception: dist = None
        z = getattr(self, "_pz", None) if getattr(self, "pieza_v2", False) else None
        zona = C7.LOOK.get(q); nu = z["mir"][zona]["nu"] if (z is not None and zona in (z.get("mir") or {})) else None
        R7["fd"].write(json.dumps([obs["turno"], self.a, obs["fase"], q, zona, b is not None, bool(b is not None and pf is not None and cheb(pf, b) < cheb(pos0, b)), dist,
                                   None if z is None else round(z["N"], 4), None if z is None else round(z["mot"], 4), None if nu is None else round(nu, 4),
                                   bool(acc.get("suena"))], ensure_ascii=False, separators=(",", ":")) + "\n")
    return acc
ZV.RG69V.actua = actua


def _fuerza(st): return max(CV.Criatura.FUERZA, key=lambda x: (getattr(st, x), x))


_vs = MU.Valle.step
def step(self, acciones):
    out = _vs(self, acciones)
    if not R7["on"]: return out
    t = self.turno - 1
    for a, c in L.CRI.items():
        if self.cuerpo[a]["muerta"] or not getattr(c, "pieza_v2", False): continue
        q = getattr(c, "_filas_v4", None)
        if q is None or q[0] != t: continue
        F = q[1]; F0 = {k: v for k, v in F.items() if k not in C7.PIEZA}
        s1, s0 = CV.seis(F, c._rep), CV.seis(F0, c._rep); x = R7["pz"].setdefault(a, {"turnos": 0, "despierta": 0, "feliz_sin": 0, "feliz_con": 0, "rec_cambia_signo": 0,
                                                                                    "rec_baja": 0.0, "fuerza_distinta": 0, "fuerza_distinta_recursos": 0, "con_pieza": 0})
        x["turnos"] += 1; x["con_pieza"] += any(k in F for k in C7.PIEZA)
        r1, r0 = s1["alegria"] - s1["enfado"], s0["alegria"] - s0["enfado"]; x["rec_baja"] += r0 - r1; x["rec_cambia_signo"] += (r0 > 0) != (r1 > 0)
        if not self.cuerpo[a].get("dormida"):
            x["despierta"] += 1
            x["feliz_con"] += (s1["placer"] - s1["displacer"]) > 0 and r1 > 0 and (s1["amor"] - s1["tristeza"]) > 0
            x["feliz_sin"] += (s0["placer"] - s0["displacer"]) > 0 and r0 > 0 and (s0["amor"] - s0["tristeza"]) > 0
        if F0 != F:
            f1, f0 = _fuerza(c._compone(F)[0]), _fuerza(c._compone(F0)[0])
            if f1 != f0: x["fuerza_distinta"] += 1; x["fuerza_distinta_recursos"] += f1 in ("pR", "nR")
    if self.turno % self.dia_turnos == 0:
        cr = {}
        for a, c in L.CRI.items():
            if self.cuerpo[a]["muerta"]: continue
            z = {"bosque": 0, "salvaje": 0}
            for m in c.mat.values():
                if m.get("zona") in z: z[m["zona"]] += 1
            cr[a] = {"mat": z, "vistas": len(c.vistas), "n_arena": c.n_arena}
        R7["fdia"].write(json.dumps({"dia": t // self.dia_turnos, "c": cr}, ensure_ascii=False) + "\n")
    return out
MU.Valle.step = step


def una(x, registros=True):
    v, mu, s, dias, carp = x; n = f"{v}_{mu}_s{s}_d{dias}"; d = os.path.join(carp, n); os.makedirs(d, exist_ok=True); t0 = time.time()
    if os.path.exists(os.path.join(d, "fin.json")): return {"id": n, "saltada": True}
    if registros:
        R7.update(on=True, pz={}, llama={}, fd=gzip.open(os.path.join(d, "dec_C7.jsonl.gz"), "wt", encoding="utf-8"), fdia=gzip.open(os.path.join(d, "dia_C7.jsonl.gz"), "wt", encoding="utf-8"))
    try: r = LE6.una((v, mu, s, dias, carp))
    finally:
        if registros:
            for k in ("fd", "fdia"): R7[k].close(); R7[k] = None
            R7["on"] = False
    if registros:
        e = L.LOG.get("e")
        json.dump({"pieza": R7["pz"], "llamadas": R7["llama"]}, open(os.path.join(d, "pieza_C7.json"), "w"), ensure_ascii=False)
        if e is not None:
            json.dump(e.mapa_publico(), open(os.path.join(d, "mapa_C7.json"), "w"), ensure_ascii=False)
            json.dump({"cuadre": e.cuadre, "stats": e.stats}, open(os.path.join(d, "libro_C7.json"), "w"), ensure_ascii=False, default=str)
    return dict(r, id=n, segundos=round(time.time() - t0, 1))


def puerta(x):
    """uno: B y D apagadas frente a A y C selladas (sequía 30161), línea a línea; dos: B y D encendidas, la misma partida, solo para leer su primera decisión"""
    v, ref = x; carp = os.path.join(AQUI, "partidas_C7_puerta"); mu, s = "sequia+sabores", 30161
    r = una((v, mu, s, DIAS if ref else 1, carp)); d = os.path.join(carp, r["id"])
    if ref:
        vr = A_ if v.startswith("RG") else C_; dr = os.path.join(ref, f"{vr}_{mu}_s{s}_d{DIAS}")
        return dict(L5.iguales(d, dr), id=r["id"], frente_a=dr, segundos=r.get("segundos"))
    prim = {}
    for l in gzip.open(os.path.join(d, "dec_C7.jsonl.gz"), "rt", encoding="utf-8"):
        o = json.loads(l)
        if o[2] in C7.DIA_F and o[1] not in prim: prim[o[1]] = o
    return {"id": r["id"], "primera": prim, "segundos": r.get("segundos")}


if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    if MODO == "puerta":
        T = [("RG69rvozP0", SELL_A), ("S69vozP0", SELL_C), (B_, None), (D_, None)]
        with Pool(4) as p: R = p.map(puerta, T)
        json.dump(R, open(os.path.join(AQUI, "salida", "puerta_C7.json"), "w"), ensure_ascii=False, indent=1, default=str)
        for r in R: print(json.dumps({k: r.get(k) for k in ("id", "identica", "segundos")}, ensure_ascii=False))
        sys.exit()
    if MODO == "prueba":
        r = una((B_, "normal+sabores", 30201, 2, os.path.join(AQUI, "partidas_C7_prueba")))
        json.dump(r, open(os.path.join(AQUI, "salida", "prueba_C7.json"), "w"), ensure_ascii=False, indent=1, default=str); print(json.dumps(r, ensure_ascii=False, default=str)[:1500]); sys.exit()
    carp = os.path.join(AQUI, "partidas_C7"); T = [(v, mu, s, DIAS, carp) for s in SEMILLAS for mu in MUNDOS for v in JUG]; res = []
    with Pool(min(PROC, len(T))) as p:
        for r in p.imap_unordered(una, T):
            res.append(r); print(json.dumps({k: r.get(k) for k in ("id", "segundos", "saltada")}, ensure_ascii=False), flush=True)
    json.dump(res, open(os.path.join(AQUI, "salida", "taller_C7.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print("hecho", len(res))
