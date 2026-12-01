"""[P9] Prompt C11 (la curiosidad): taller de la pieza v3 (cuerpo_c11.RG69VP3), con partidas nuevas. No se sella nada. No se toca cantera/paper8.
Es el lanzador del C7 (lanza_C7.una, importado sin tocar: el del v6, sus registros y los del C7: dec_C7, dia_C7, pieza_C7, mapa_C7, libro_C7) con tres jugadores más:
  E1 = RG69VP3 con los interruptores de B (RG69r+voz, pieza_v2) y premio_nuevo y premio_fruto («RG69rvozE1»);
  E2 = lo mismo, con las tres (premio_nuevo, premio_fruto, aprende_mirar) («RG69rvozE2»);
  F  = RG69VP3 con los interruptores de D (S69+voz, pieza_v2, pieza_suma) y las tres («S69vozF»).
  Para la comprobación uno, E2 y F con las tres apagadas («RG69rvozE2_0», «S69vozF_0»). B y D no se vuelven a jugar: son las del C7 (partidas_C7/).
LA FELICIDAD SIN: lanza_C7 cuenta la felicidad «sin» quitando de las filas de cada turno las de cuerpo_c7.PIEZA; aquí esa lista lleva además las dos filas
de los premios (PIEZA + PREMIOS), así que en pieza_C7.json «sin» es sin la pieza ni los premios.
EL REGISTRO NUEVO (p3_C11.json, por criatura): p3_ev (turno, casillas nuevas, nuevo de verdad, premio pequeño, premio gordo, frutos nuevos) y p3_viajes.
EL GIF: en la partida de E2 de la sequía 30201 del taller se guardan, cada 20 turnos de los días 9-16, las mismas fotos que gif_C7.juega (partidas_C11/gif_C11_E2.json.gz).
   python3 lanza_C11.py puerta     -> comprobaciones uno y dos -> salida/puerta_C11.json
   python3 lanza_C11.py puerta2    -> la comprobación dos sola (repetida con las correcciones de Manel) -> salida/puerta2_C11.json
   python3 lanza_C11.py prueba     -> comprobación tres: E2, normal 30201, 2 días -> salida/prueba_C11.json
   python3 lanza_C11.py taller [10] -> 3 × 5 × 10 = 150 partidas en partidas_C11/ (fuera del commit)"""
import gzip, json, os, sys, time
MODO = sys.argv[1] if len(sys.argv) > 1 else "prueba"; PROC = int(sys.argv[2]) if len(sys.argv) > 2 else 10
if __name__ == "__main__" and os.environ.get("VALLE_CAFE") != "1":
    os.environ["VALLE_CAFE"] = "1"; os.execvp("caffeinate", ["caffeinate", "-ims", sys.executable] + sys.argv)
sys.argv = sys.argv[:1]
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import lanza_C7 as L7
import cuerpo_c11 as C11
LE6, L5, B7, L, MU, C7 = L7.LE6, L7.L5, L7.B7, L7.L, L7.MU, L7.C7
A_, B_, C_, D_ = L7.A_, L7.B_, L7.C_, L7.D_
E1, E2, F_ = "RG69rvozE1", "RG69rvozE2", "S69vozF"; JUG = (E1, E2, F_); APAG = {E2: "RG69rvozE2_0", F_: "S69vozF_0"}
TRES = dict(premio_nuevo=True, premio_fruto=True, aprende_mirar=True)
B7.VARS[E1] = dict(B7.VARS[B_], premio_nuevo=True, premio_fruto=True); B7.VARS[E2] = dict(B7.VARS[B_], **TRES); B7.VARS[F_] = dict(B7.VARS[D_], **TRES)
B7.VARS[APAG[E2]] = dict(B7.VARS[B_]); B7.VARS[APAG[F_]] = dict(B7.VARS[D_])
for v in JUG + tuple(APAG.values()): LE6.CLASE[v] = C11.RG69VP3
L5.CRIATURAS = tuple(L5.CRIATURAS) + tuple(v for v in JUG + tuple(APAG.values()) if v not in L5.CRIATURAS)
C7.PIEZA = tuple(C7.PIEZA) + C11.PREMIOS                                        # (la felicidad «sin»: sin la pieza ni los premios; lanza_C7.step la lee de aquí)
MUNDOS, SEMILLAS, DIAS = L7.MUNDOS, L7.SEMILLAS, L7.DIAS
CARP = os.path.join(AQUI, "partidas_C11"); MU_G, SEM_G, D0, D1, CADA = "sequia+sabores", 30201, 9, 16, 20
GIF = {"on": False, "fotos": []}
_vs = MU.Valle.step
def step(self, acciones):
    r = _vs(self, acciones)
    if self.turno % self.dia_turnos == 0:                                       # al acabar cada día, lo que cree de cada zona (solo se lee el cuaderno)
        for a, c in L.CRI.items():
            if getattr(c, "aprende_mirar", False) and not self.cuerpo[a]["muerta"]:
                c.p3_cree_dia.append([self.turno // self.dia_turnos, {z: (c.cuaderno.creencia(C11.OBJ + z, "valle", con_neutro=False) or {}).get("recursos") for z in C11.PV.ZONAS}])
    if GIF["on"]:
        t = self.turno; D = self.dia_turnos
        if (D0 - 1) * D <= t < D1 * D and t % CADA == 0:
            cr = {a: {"pos": list(self.pos[a]), "vistas": sorted(map(list, L.CRI[a].vistas))} for a in L.CRI if not self.cuerpo[a]["muerta"]}
            GIF["fotos"].append({"t": t, "c": cr, "bestias": [list(B["pos"]) for B in self.bestias], "arboles": [list(q) for q, x in self.arboles.items() if x.get("activo")]})
    return r
MU.Valle.step = step
PARA = {"turno": None}
class Para(Exception): pass
_vs2 = MU.Valle.step
def step2(self, acciones):
    if PARA["turno"] is not None and self.turno >= PARA["turno"]: raise Para()
    return _vs2(self, acciones)
MU.Valle.step = step2


def una(x):
    v, mu, s, dias, carp = x; n = f"{v}_{mu}_s{s}_d{dias}"; d = os.path.join(carp, n)
    if os.path.exists(os.path.join(d, "fin.json")): return {"id": n, "saltada": True}
    gif = v == E2 and mu == MU_G and s == SEM_G and dias == DIAS and carp == CARP; GIF.update(on=gif, fotos=[])
    try: r = L7.una(x)
    finally: GIF["on"] = False
    P = {a: {"ev": c.p3_ev, "viajes": c.p3_viajes, "cree_dia": c.p3_cree_dia} for a, c in L.CRI.items() if hasattr(c, "p3_ev")}
    with gzip.open(os.path.join(d, "p3_C11.json.gz"), "wt", encoding="utf-8") as f: json.dump(P, f)
    if gif:
        e = L.LOG["e"]
        with gzip.open(os.path.join(carp, "gif_C11_E2.json.gz"), "wt", encoding="utf-8") as f: json.dump({"mapa": e.mapa_publico(), "dia_turnos": e.dia_turnos, "fotos": GIF["fotos"]}, f)
    return dict(r, id=n, viajes=sum(len(z["viajes"]) for z in P.values()), apuntados=sum(1 for z in P.values() for y in z["viajes"] if y.get("apunta") is not None),
                premio_peq=sum(1 for z in P.values() for e_ in z["ev"] if e_[3] > 0), premio_gordo=sum(1 for z in P.values() for e_ in z["ev"] if e_[4] > 0))


def puerta(x):
    """uno: E2 y F apagadas frente a B y D del taller C7 (sequía 30201), línea a línea; dos: E2 encendida (y F), la misma partida con la configuración de 40 días,
    parada al acabar el primer día: su primera decisión de día de cada criatura frente a la de B (y D) en el taller C7"""
    v, ref = x; mu, s = "sequia+sabores", 30201; carp = os.path.join(AQUI, "partidas_C11_puerta"); os.makedirs(carp, exist_ok=True)
    if ref is not None:
        r = una((v, mu, s, DIAS, carp)); d = os.path.join(carp, r["id"]); dr = os.path.join(AQUI, "partidas_C7", f"{ref}_{mu}_s{s}_d{DIAS}")
        return dict(L5.iguales(d, dr), id=r["id"], frente_a=dr, segundos=r.get("segundos"))
    PARA["turno"] = DIA_T; n = f"{v}_{mu}_s{s}_d{DIAS}"; d = os.path.join(carp, n)
    try: una((v, mu, s, DIAS, carp))
    except Para: pass
    finally: PARA["turno"] = None
    prim = {}
    for l in gzip.open(os.path.join(d, "dec_C7.jsonl.gz"), "rt", encoding="utf-8"):
        o = json.loads(l)
        if o[2] in C7.DIA_F and o[1] not in prim: prim[o[1]] = o
    return {"id": n, "primera": prim, "parada_en": DIA_T}
DIA_T = 400


if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    if MODO in ("puerta", "puerta2"):
        T = [(APAG[E2], B_), (APAG[F_], D_), (E2, None), (F_, None)] if MODO == "puerta" else [(E2, None), (F_, None)]      # (puerta2: la dos sola, con la definición final)
        with Pool(4) as p: R = p.map(puerta, T)
        for r in R:
            if "primera" in r:
                ref = os.path.join(AQUI, "partidas_C7", f"{B_ if r['id'].startswith('RG') else D_}_sequia+sabores_s30201_d40", "dec_C7.jsonl.gz"); pb = {}
                for l in gzip.open(ref, "rt", encoding="utf-8"):
                    o = json.loads(l)
                    if o[2] in C7.DIA_F and o[1] not in pb: pb[o[1]] = o
                r["frente_a"] = pb; r["iguales"] = sum(1 for a in r["primera"] if a in pb and r["primera"][a][:4] == pb[a][:4])
        json.dump(R, open(os.path.join(AQUI, "salida", MODO + "_C11.json"), "w"), ensure_ascii=False, indent=1, default=str)
        for r in R: print(json.dumps({k: r.get(k) for k in ("id", "identica", "iguales", "segundos")}, ensure_ascii=False))
        sys.exit()
    if MODO == "prueba":
        r = una((E2, "normal+sabores", 30201, 2, os.path.join(AQUI, "partidas_C11_prueba")))
        json.dump(r, open(os.path.join(AQUI, "salida", "prueba_C11.json"), "w"), ensure_ascii=False, indent=1, default=str); print(json.dumps(r, ensure_ascii=False, default=str)[:1500]); sys.exit()
    T = [(v, mu, s, DIAS, CARP) for s in SEMILLAS for mu in MUNDOS for v in JUG]; res = []
    with Pool(min(PROC, len(T))) as p:
        for r in p.imap_unordered(una, T):
            res.append(r); print(json.dumps({k: r.get(k) for k in ("id", "segundos", "saltada", "viajes", "apuntados")}, ensure_ascii=False), flush=True)
    json.dump(res, open(os.path.join(AQUI, "salida", "taller_C11.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print("hecho", len(res))
