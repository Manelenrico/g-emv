"""[P9] Prompt C16, el experimento sellado de la pieza v2: el lanzador del C7 con registros añadidos. No se toca lanza_C7.py ni ninguna clase: se importa tal
cual (lanza_C7.una: la misma clase de cada jugador, los mismos registros del C7: dec_C7, dia_C7, pieza_C7, mapa_C7, libro_C7), y encima van envolturas que
solo leen. Ninguno de los registros nuevos cambia cómo se juega (comprobado rejugando B y D: puerta_C16b).
LOS REGISTROS NUEVOS, en registro_C16.json.gz y dec_C16.jsonl.gz de cada partida:
  - la felicidad sin las filas de la pieza de cada criatura en cada turno, con la definición de lanza_C7.py:93-100 (las filas de la foto de ahora, _filas_v4,
    sin las de cuerpo_c7.PIEZA; feliz si los tres balances de las seis son > 0), en las cuatro criaturas (en A y C no hay filas de pieza: es la de siempre).
    Una cadena por criatura, un carácter por turno: «1» feliz, «0» no, «z» dormida, «.» sin dato (muerta o sin foto de ese turno). Despierta = «1» o «0»,
    como el «despierta» de lanza_C7 (no dormida);
  - los tres balances (cuerpo, recursos, vínculo) por criatura y día, en los turnos despierta: con las filas de la pieza y sin ellas (sumas y turnos);
  - el contador de empates de cada criatura al acabar (Criatura.empates_v42, cuerpo_valle.py:525, :2991-2999);
  - en cada decisión (las mismas líneas que dec_C7, en el mismo orden): la amenaza (amenaza5[0]), cuántas opciones empatan exactamente (a 1e-9) con la que
    eligió select_tiebreak, y si la criatura la cambió por quedarse en un empate o la sorteó (lo que sube su contador ese turno);
  - la fruta de cada matorral (y del árbol, que en el mundo es un matorral) en cada turno: una cadena por turno, un carácter por matorral (chr(48 + frutos)),
    en el orden de matorrales_C16 (el de Valle.matorrales en el primer turno; «~» si ese turno no está).
EL ORDEN: semilla a semilla (las cuatro criaturas y los cinco mundos de una semilla en la cola antes de la siguiente). RETOMAR: una partida con fin.json y
registro_C16.json.gz no se vuelve a jugar; una con fin.json sin el registro (cortada justo al acabar) se borra y se juega otra vez.
EL GIF: en las partidas de A y B de la semilla 30211, mundo normal, se guardan cada 20 turnos de los días 9-16 dónde está cada criatura y lo que ha visto,
como lanza_C11 (gif_C16_<jugador>.json.gz).
   python3 lanza_C16.py puerta          -> B y D de la semilla 30201, normal, en partidas_C16_puerta2/ -> salida/puerta_C16b.json
   python3 lanza_C16.py prueba          -> una partida corta (2 días) de cada criatura, para la memoria -> salida/prueba_C16.json
   python3 lanza_C16.py taller [N]      -> las 800 partidas en partidas_C16/ (fuera del commit), N a la vez"""
import gzip, json, os, shutil, sys, time
MODO = sys.argv[1] if len(sys.argv) > 1 else "puerta"; PROC = int(sys.argv[2]) if len(sys.argv) > 2 else 10
if __name__ == "__main__" and os.environ.get("VALLE_CAFE") != "1":
    os.environ["VALLE_CAFE"] = "1"; os.execvp("caffeinate", ["caffeinate", "-ims", sys.executable] + sys.argv)
sys.argv = sys.argv[:1]
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import lanza_C7 as L7
CV, ZV, MU, L, C7 = L7.CV, L7.ZV, L7.MU, L7.L, L7.C7
JUG = L7.JUG; MUNDOS = L7.MUNDOS; DIAS = L7.DIAS; SEMILLAS = range(30211, 30251)
CARP = os.path.join(AQUI, "partidas_C16"); GIF_SEM, GIF_MU, D0, D1, CADA = 30211, "normal+sabores", 9, 16, 20
E = {"on": False, "fdec": None, "cap": None, "feliz": {}, "bal": {}, "fruta": [], "orden": None, "gif": None}

_st = CV.PL.select_tiebreak
def st(nombres, preds, terminal, meta, *a, **k):
    el = _st(nombres, preds, terminal, meta, *a, **k)
    if E["on"] and E["cap"] is not None and not E["cap"]: E["cap"].append((list(nombres), {n: preds[n]["d"] for n in nombres}, el))
    return el
CV.PL.select_tiebreak = st

_ac = ZV.RG69V.actua
def actua(self, obs, info):
    if not E["on"]: return _ac(self, obs, info)
    E["cap"] = []; ev = dict(getattr(self, "empates_v42", {}) or {})
    try: acc = _ac(self, obs, info)
    finally: cap = E["cap"]; E["cap"] = None
    el = (self.ultima or {}).get("elegido")
    if cap and el in cap[0][1]:                                                 # (la misma condición con que lanza_C7 escribe una línea de dec_C7)
        nombres, D, sel = cap[0]; e2 = getattr(self, "empates_v42", {}) or {}
        n_emp = sum(1 for n in nombres if abs(D[n] - D[sel]) <= 1e-9)
        E["fdec"].write(json.dumps([obs["turno"], self.a, obs["fase"], round(float(self.amenaza5[0]), 6), n_emp,
                                    int(e2.get("empates", 0) - ev.get("empates", 0)), int(e2.get("quedarse", 0) - ev.get("quedarse", 0))], separators=(",", ":")) + "\n")
    return acc
ZV.RG69V.actua = actua

_vs = MU.Valle.step
def step(self, acciones):
    out = _vs(self, acciones)
    if not E["on"]: return out
    t = self.turno - 1; dia = t // self.dia_turnos
    if E["orden"] is None: E["orden"] = sorted(self.matorrales)
    E["fruta"].append("".join(chr(48 + len(self.matorrales[q]["frutos"])) if q in self.matorrales else "~" for q in E["orden"]))
    for a, c in L.CRI.items():
        s_ = E["feliz"].setdefault(a, [])
        while len(s_) < t: s_.append(".")
        q = getattr(c, "_filas_v4", None)
        if self.cuerpo[a]["muerta"] or q is None or q[0] != t: s_.append("."); continue
        if self.cuerpo[a].get("dormida"): s_.append("z"); continue
        F = q[1]; F0 = {k: v for k, v in F.items() if k not in C7.PIEZA}
        s1, s0 = CV.seis(F, c._rep), CV.seis(F0, c._rep)
        b1 = (s1["placer"] - s1["displacer"], s1["alegria"] - s1["enfado"], s1["amor"] - s1["tristeza"]); b0 = (s0["placer"] - s0["displacer"], s0["alegria"] - s0["enfado"], s0["amor"] - s0["tristeza"])
        s_.append("1" if all(x > 0 for x in b0) else "0")
        B = E["bal"].setdefault(a, {}).setdefault(dia, [0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
        B[0] += 1
        for i in range(3): B[1 + i] += b1[i]; B[4 + i] += b0[i]
    G = E["gif"]
    if G is not None and (D0 - 1) * self.dia_turnos <= t + 1 < D1 * self.dia_turnos and (t + 1) % CADA == 0:
        G["fotos"].append({"t": t + 1, "c": {a: {"pos": list(self.pos[a]), "vistas": sorted(map(list, L.CRI[a].vistas))} for a in L.CRI if not self.cuerpo[a]["muerta"]},
                           "bestias": [list(B_["pos"]) for B_ in self.bestias], "arboles": [list(q) for q, x in self.arboles.items() if x.get("activo")]})
    return out
MU.Valle.step = step


def una(x):
    v, mu, s, dias, carp = x; n = f"{v}_{mu}_s{s}_d{dias}"; d = os.path.join(carp, n); reg = os.path.join(d, "registro_C16.json.gz")
    if os.path.exists(os.path.join(d, "fin.json")):
        if os.path.exists(reg): return {"id": n, "saltada": True}
        shutil.rmtree(d)                                                        # (cortada justo al acabar: se juega otra vez)
    os.makedirs(d, exist_ok=True); t0 = time.time()
    gif = (s == GIF_SEM and mu == GIF_MU and v in (L7.A_, L7.B_) and carp == CARP)
    E.update(on=True, feliz={}, bal={}, fruta=[], orden=None, gif={"fotos": []} if gif else None, fdec=gzip.open(os.path.join(d, "dec_C16.jsonl.gz"), "wt", encoding="utf-8"))
    try: r = L7.una(x)
    finally:
        E["on"] = False; E["fdec"].close(); E["fdec"] = None
    emp = {a: getattr(c, "empates_v42", None) for a, c in L.CRI.items()}
    R = {"feliz": {a: "".join(z) for a, z in E["feliz"].items()}, "bal": E["bal"], "empates": emp, "matorrales_C16": [list(q) for q in E["orden"] or []], "fruta": E["fruta"]}
    tmp = reg + ".tmp"
    with gzip.open(tmp, "wt", encoding="utf-8") as f: json.dump(R, f, separators=(",", ":"), default=str)
    os.replace(tmp, reg)
    if gif:
        e = L.LOG["e"]
        with gzip.open(os.path.join(carp, f"gif_C16_{v}.json.gz"), "wt", encoding="utf-8") as f: json.dump({"mapa": e.mapa_publico(), "dia_turnos": e.dia_turnos, "fotos": E["gif"]["fotos"]}, f)
    try:
        import resource; mem = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 1)
    except Exception: mem = None
    tam = sum(os.path.getsize(os.path.join(d, f_)) for f_ in os.listdir(d))
    return dict(r, id=n, segundos=round(time.time() - t0, 1), pico_memoria_mb=mem, bytes=tam, bytes_registro=os.path.getsize(reg) + os.path.getsize(os.path.join(d, "dec_C16.jsonl.gz")))


def puerta(v):
    mu, s = "normal+sabores", 30201; carp = os.path.join(AQUI, "partidas_C16_puerta2"); n = f"{v}_{mu}_s{s}_d{DIAS}"
    r = una((v, mu, s, DIAS, carp)); d, dr = os.path.join(carp, n), os.path.join(AQUI, "partidas_C7", n)
    a_ = gzip.open(os.path.join(d, "dec_C7.jsonl.gz"), "rt").read().split("\n"); b_ = gzip.open(os.path.join(dr, "dec_C7.jsonl.gz"), "rt").read().split("\n")
    k = next((i for i, (x, y) in enumerate(zip(a_, b_)) if x != y), None)
    R = json.load(gzip.open(os.path.join(d, "registro_C16.json.gz"), "rt", encoding="utf-8")); P = json.load(open(os.path.join(dr, "pieza_C7.json")))["pieza"]
    fel = {a: {"registro": [z.count("1"), z.count("1") + z.count("0")], "lanza_C7": [P[a]["feliz_sin"], P[a]["despierta"]] if a in P else None} for a, z in R["feliz"].items()}
    nd16 = sum(1 for _ in gzip.open(os.path.join(d, "dec_C16.jsonl.gz"), "rt"))
    return dict(L7.L5.iguales(d, dr), id=n, segundos=r.get("segundos"), bytes=r.get("bytes"), bytes_registro=r.get("bytes_registro"), dec_lineas=[len(a_) - 1, len(b_) - 1],
                dec_iguales=a_ == b_, dec_primera_distinta=k, dec_C16_lineas=nd16, felicidad=fel, felicidad_coincide=all(x["lanza_C7"] is not None and x["registro"] == x["lanza_C7"] for x in fel.values()))


if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    if MODO == "puerta":
        with Pool(2, maxtasksperchild=1) as p: R = p.map(puerta, [L7.B_, L7.D_])
        json.dump(R, open(os.path.join(AQUI, "salida", "puerta_C16b.json"), "w"), ensure_ascii=False, indent=1, default=str)
        for r in R: print(json.dumps({k: r.get(k) for k in ("id", "identica", "dec_iguales", "dec_lineas", "dec_C16_lineas", "felicidad_coincide", "segundos", "bytes", "bytes_registro")}, ensure_ascii=False))
        sys.exit()
    if MODO == "prueba":
        carp = os.path.join(AQUI, "partidas_C16_prueba")
        with Pool(4, maxtasksperchild=1) as p: R = p.map(una, [(v, "normal+sabores", 30201, 2, carp) for v in JUG])
        json.dump(R, open(os.path.join(AQUI, "salida", "prueba_C16.json"), "w"), ensure_ascii=False, indent=1, default=str)
        for r in R: print(json.dumps({k: r.get(k) for k in ("id", "segundos", "pico_memoria_mb", "bytes")}, ensure_ascii=False))
        sys.exit()
    T = [(v, mu, s, DIAS, CARP) for s in SEMILLAS for mu in MUNDOS for v in JUG]; res = []
    with Pool(min(PROC, len(T)), maxtasksperchild=1) as p:
        for r in p.imap_unordered(una, T):
            res.append(r); print(json.dumps({k: r.get(k) for k in ("id", "segundos", "saltada", "pico_memoria_mb", "bytes")}, ensure_ascii=False), flush=True)
    json.dump(res, open(os.path.join(AQUI, "salida", "taller_C16.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print("hecho", len(res))
