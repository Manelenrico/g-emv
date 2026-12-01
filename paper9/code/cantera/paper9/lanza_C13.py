"""[P9] Prompt C13 (la curiosidad): la pieza v4 (cuerpo_c13.RG69VP4) y su taller. No se sella nada. No se toca cantera/paper8.
Es el lanzador del C7 (lanza_C7.una, importado sin tocar: el del v6, sus registros y los del C7) con los jugadores nuevos:
  H1 = RG69VP4 con los interruptores de B (RG69r+voz, pieza_v2) y uno y dos (v4_reparto, premio_nuevo)          («RG69rvozH1»);
  H2 = lo mismo con uno, dos, tres y cuatro (v4_reparto, premio_nuevo, v4_encuentro, v4_desilusion)             («RG69rvozH2»);
  K  = RG69VP4 con los interruptores de D (S69+voz, pieza_v2, pieza_suma) y los cuatro                          («S69vozK»);
  para la comprobación uno, H con los cuatro apagados («RG69rvozH0»). A, B y D son las del C7 (partidas_C7/), sin rejugar.
LA FELICIDAD SIN: lanza_C7 quita de las filas de cada turno las de cuerpo_c7.PIEZA; aquí esa lista lleva además el premio pequeño y las filas de la v4
(cuerpo_c13.FILAS_V4). Lo que enciende encontrar va a las filas de lo sentido de siempre (G-F-HAMBRE, G-R-CARENCIA, S-DAR): no se puede separar.
EL REGISTRO NUEVO (v4_C13.json.gz, por criatura): v4_dec, v4_viajes, v4_hall, v4_serie, v4_max (cuerpo_c13) y el premio pequeño (p3_ev).
EL GIF: en la partida de H2 de la sequía 30201 del taller se guardan, cada 20 turnos de los días 9-16, dónde está cada criatura y las bestias.
   python3 lanza_C13.py puerta      -> comprobación uno (H0 frente a B del C7, sequía 30201, 40 días) y la partida de H2 para las demás (sequía 30201,
                                       40 días, en partidas_C13_prueba/) -> salida/puerta_C13.json
   python3 lanza_C13.py taller [N] [jugador]  -> 3 × 5 × 10 = 150 partidas en partidas_C13/ (fuera del commit), N a la vez; con jugador, solo sus 50"""
import gzip, json, os, sys, time
MODO = sys.argv[1] if len(sys.argv) > 1 else "puerta"; PROC = int(sys.argv[2]) if len(sys.argv) > 2 else 10; SOLO = sys.argv[3] if len(sys.argv) > 3 else None
if __name__ == "__main__" and os.environ.get("VALLE_CAFE") != "1":
    os.environ["VALLE_CAFE"] = "1"; os.execvp("caffeinate", ["caffeinate", "-ims", sys.executable] + sys.argv)
sys.argv = sys.argv[:1]
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import lanza_C7 as L7
import cuerpo_c13 as C13
LE6, L5, B7, L, MU, C7, C11 = L7.LE6, L7.L5, L7.B7, L7.L, L7.MU, L7.C7, C13.C11
A_, B_, C_, D_ = L7.A_, L7.B_, L7.C_, L7.D_
H1, H2, K_, H0 = "RG69rvozH1", "RG69rvozH2", "S69vozK", "RG69rvozH0"; JUG = (H1, H2, K_)
CUATRO = dict(v4_reparto=True, premio_nuevo=True, v4_encuentro=True, v4_desilusion=True)
B7.VARS[H1] = dict(B7.VARS[B_], v4_reparto=True, premio_nuevo=True); B7.VARS[H2] = dict(B7.VARS[B_], **CUATRO); B7.VARS[K_] = dict(B7.VARS[D_], **CUATRO)
B7.VARS[H0] = dict(B7.VARS[B_])
for v in JUG + (H0,): LE6.CLASE[v] = C13.RG69VP4
L5.CRIATURAS = tuple(L5.CRIATURAS) + tuple(v for v in JUG + (H0,) if v not in L5.CRIATURAS)
C7.PIEZA = tuple(C7.PIEZA) + (C11.PREMIO_NUEVO,) + C13.FILAS_V4                   # (la felicidad «sin»; lanza_C7.step la lee de aquí)
MUNDOS, SEMILLAS, DIAS = L7.MUNDOS, L7.SEMILLAS, L7.DIAS
CARP = os.path.join(AQUI, "partidas_C13"); PRUEBA = os.path.join(AQUI, "partidas_C13_prueba"); MU_G, SEM_G, D0, D1, CADA = "sequia+sabores", 30201, 9, 16, 20
GIF = {"on": False, "fotos": []}
_vs = MU.Valle.step
def step(self, acciones):
    r = _vs(self, acciones)
    if GIF["on"]:
        t = self.turno; D = self.dia_turnos
        if (D0 - 1) * D <= t < D1 * D and t % CADA == 0:
            GIF["fotos"].append({"t": t, "c": {a: list(self.pos[a]) for a in L.CRI if not self.cuerpo[a]["muerta"]},
                                 "bestias": [list(B["pos"]) for B in self.bestias], "arboles": [list(q) for q, x in self.arboles.items() if x.get("activo")]})
    return r
MU.Valle.step = step


def una(x):
    v, mu, s, dias, carp = x; n = f"{v}_{mu}_s{s}_d{dias}"; d = os.path.join(carp, n)
    if os.path.exists(os.path.join(d, "fin.json")): return {"id": n, "saltada": True}
    gif = v == H2 and mu == MU_G and s == SEM_G and carp == CARP; GIF.update(on=gif, fotos=[])
    try: r = L7.una(x)
    finally: GIF["on"] = False
    P = {a: {"dec": c.v4_dec, "viajes": c.v4_viajes, "hall": c.v4_hall, "serie": c.v4_serie, "max": c.v4_max, "premio": c.p3_ev} for a, c in L.CRI.items() if hasattr(c, "v4_dec")}
    with gzip.open(os.path.join(d, "v4_C13.json.gz"), "wt", encoding="utf-8") as f: json.dump(P, f)
    if gif:
        e = L.LOG["e"]
        with gzip.open(os.path.join(carp, "gif_C13_H2.json.gz"), "wt", encoding="utf-8") as f: json.dump({"mapa": e.mapa_publico(), "dia_turnos": e.dia_turnos, "fotos": GIF["fotos"]}, f)
    try:
        import resource; mem = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 1)
    except Exception: mem = None
    return dict(r, id=n, pico_memoria_mb=mem, viajes=sum(len(z["viajes"]) for z in P.values()), vacios=sum(1 for z in P.values() for y in z["viajes"] if y["vacio"]))


def puerta(x):
    v, ref = x; mu, s = "sequia+sabores", 30201; os.makedirs(PRUEBA, exist_ok=True)
    r = una((v, mu, s, DIAS, PRUEBA)); d = os.path.join(PRUEBA, r["id"])
    if ref is None: return r
    dr = os.path.join(AQUI, "partidas_C7", f"{ref}_{mu}_s{s}_d{DIAS}")
    return dict(L5.iguales(d, dr), id=r["id"], frente_a=dr, segundos=r.get("segundos"), pico_memoria_mb=r.get("pico_memoria_mb"))


if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    if MODO == "puerta":
        with Pool(2, maxtasksperchild=1) as p: R = p.map(puerta, [(H0, B_), (H2, None)])
        json.dump(R, open(os.path.join(AQUI, "salida", "puerta_C13.json"), "w"), ensure_ascii=False, indent=1, default=str)
        for r in R: print(json.dumps({k: r.get(k) for k in ("id", "identica", "segundos", "pico_memoria_mb", "viajes", "vacios")}, ensure_ascii=False))
        sys.exit()
    T = [(v, mu, s, DIAS, CARP) for s in SEMILLAS for mu in MUNDOS for v in JUG if SOLO is None or v == SOLO]; res = []
    with Pool(min(PROC, len(T)), maxtasksperchild=1) as p:
        for r in p.imap_unordered(una, T):
            res.append(r); print(json.dumps({k: r.get(k) for k in ("id", "segundos", "saltada", "pico_memoria_mb", "viajes", "vacios")}, ensure_ascii=False), flush=True)
    json.dump(res, open(os.path.join(AQUI, "salida", f"taller_C13{'_' + SOLO if SOLO else ''}.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print("hecho", len(res))
