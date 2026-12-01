"""[P9] Prompt C15 (la curiosidad): la v4 corregida (cuerpo_c15.RG69VP5) y su taller. No se sella nada. No se toca cantera/paper8.
Es el lanzador del C13 (lanza_C13, importado sin tocar: el del C7, sus registros, la felicidad «sin» y v4_C13.json.gz) con los jugadores nuevos:
  H3 = H2 con v5_alivio («RG69rvozH3»);   K3 = K con v5_alivio («S69vozK3»);   para la comprobación uno, H3 con v5_alivio apagado («RG69rvozH3_0»).
A, B, D, H1, H2 y K son las ya jugadas (partidas_C7/ y partidas_C13/).
EL GIF: en la partida de H3 de la sequía 30201 del taller, lo mismo que guardaba lanza_C13 para H2 (partidas_C15/gif_C15_H3.json.gz).
   python3 lanza_C15.py puerta              -> comprobación uno: H3 apagada frente a H2 del C13 (sequía 30201, 40 días) -> salida/puerta_C15.json
   python3 lanza_C15.py taller [N] [jugador] -> las 50 partidas de H3 (o de K3) en partidas_C15/ (fuera del commit), N a la vez"""
import gzip, json, os, sys
MODO = sys.argv[1] if len(sys.argv) > 1 else "puerta"; PROC = int(sys.argv[2]) if len(sys.argv) > 2 else 10; SOLO = sys.argv[3] if len(sys.argv) > 3 else "RG69rvozH3"
if __name__ == "__main__" and os.environ.get("VALLE_CAFE") != "1":
    os.environ["VALLE_CAFE"] = "1"; os.execvp("caffeinate", ["caffeinate", "-ims", sys.executable] + sys.argv)
sys.argv = sys.argv[:1]
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import lanza_C13 as L13
import cuerpo_c15 as C15
L7, LE6, L5, B7, L = L13.L7, L13.LE6, L13.L5, L13.B7, L13.L
H3, K3, H30 = "RG69rvozH3", "S69vozK3", "RG69rvozH3_0"; JUG = (H3, K3)
B7.VARS[H3] = dict(B7.VARS[L13.H2], v5_alivio=True); B7.VARS[K3] = dict(B7.VARS[L13.K_], v5_alivio=True); B7.VARS[H30] = dict(B7.VARS[L13.H2])
for v in JUG + (H30,): LE6.CLASE[v] = C15.RG69VP5
L5.CRIATURAS = tuple(L5.CRIATURAS) + tuple(v for v in JUG + (H30,) if v not in L5.CRIATURAS)
MUNDOS, SEMILLAS, DIAS = L13.MUNDOS, L13.SEMILLAS, L13.DIAS
CARP = os.path.join(AQUI, "partidas_C15"); PRUEBA = os.path.join(AQUI, "partidas_C15_prueba")


def una(x):
    v, mu, s, dias, carp = x; n = f"{v}_{mu}_s{s}_d{dias}"; d = os.path.join(carp, n)
    if os.path.exists(os.path.join(d, "fin.json")): return {"id": n, "saltada": True}
    gif = v == H3 and mu == L13.MU_G and s == L13.SEM_G and carp == CARP; L13.GIF.update(on=gif, fotos=[])
    try: r = L7.una(x)
    finally: L13.GIF["on"] = False
    P = {a: {"dec": c.v4_dec, "viajes": c.v4_viajes, "hall": c.v4_hall, "serie": c.v4_serie, "max": c.v4_max, "premio": c.p3_ev} for a, c in L.CRI.items() if hasattr(c, "v4_dec")}
    with gzip.open(os.path.join(d, "v4_C13.json.gz"), "wt", encoding="utf-8") as f: json.dump(P, f)
    if gif:
        e = L.LOG["e"]
        with gzip.open(os.path.join(carp, "gif_C15_H3.json.gz"), "wt", encoding="utf-8") as f: json.dump({"mapa": e.mapa_publico(), "dia_turnos": e.dia_turnos, "fotos": L13.GIF["fotos"]}, f)
    try:
        import resource; mem = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 1)
    except Exception: mem = None
    return dict(r, id=n, pico_memoria_mb=mem, viajes=sum(len(z["viajes"]) for z in P.values()), vacios=sum(1 for z in P.values() for y in z["viajes"] if y["vacio"]))


if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    if MODO == "puerta":
        mu, s = "sequia+sabores", 30201; os.makedirs(PRUEBA, exist_ok=True)
        r = una((H30, mu, s, DIAS, PRUEBA)); d = os.path.join(PRUEBA, r["id"]); dr = os.path.join(AQUI, "partidas_C13", f"{L13.H2}_{mu}_s{s}_d{DIAS}")
        R = dict(L5.iguales(d, dr), id=r["id"], frente_a=dr, segundos=r.get("segundos"), pico_memoria_mb=r.get("pico_memoria_mb"))
        a_ = gzip.open(os.path.join(d, "dec_C7.jsonl.gz"), "rt").read(); b_ = gzip.open(os.path.join(dr, "dec_C7.jsonl.gz"), "rt").read()
        R["dec_iguales"] = a_ == b_; R["dec_lineas"] = b_.count("\n")
        json.dump(R, open(os.path.join(AQUI, "salida", "puerta_C15.json"), "w"), ensure_ascii=False, indent=1, default=str); print(json.dumps(R, ensure_ascii=False, default=str)); sys.exit()
    T = [(v, mu, s, DIAS, CARP) for s in SEMILLAS for mu in MUNDOS for v in JUG if v == SOLO]; res = []
    with Pool(min(PROC, len(T)), maxtasksperchild=1) as p:
        for r in p.imap_unordered(una, T):
            res.append(r); print(json.dumps({k: r.get(k) for k in ("id", "segundos", "saltada", "pico_memoria_mb", "viajes", "vacios")}, ensure_ascii=False), flush=True)
    json.dump(res, open(os.path.join(AQUI, "salida", f"taller_C15_{SOLO}.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print("hecho", len(res))
