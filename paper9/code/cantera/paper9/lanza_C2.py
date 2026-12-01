"""[P9] Prompt C2 (la curiosidad): diez partidas selladas del v6 rejugadas con registro completo. La protagonista RG69r+voz, los cinco mundos, semillas 30161 y
30162. Son partidas ya selladas: se rejuegan solo para escribir más registro; no cuentan como partidas nuevas ni se saca de ellas ninguna cifra de vidas.

Es lanza_experimento_v6.py (sellado, importado y sin tocar: su `una`, sus registros, la clase de cada jugador). No se toca ninguna clase de criatura ni el mundo:
aquí solo se envuelven, en memoria, tres funciones para LEER más cosas (como hace lanza_experimento_v5.py:33-58 con Valle.step):
  - lanza_medida_v3.pregunta (la que ya apunta cada decisión de la protagonista, lanza_medida_v3.py:73-90): después de llamarla, con lo mismo que ella ve
    (CUR["ult"]: las opciones, sus fotos, sus filas y su valor), apunta la opción elegida (la misma que casa la medida), su valor «d», la segunda mejor y su
    «d», y TODAS las filas de la opción elegida -> decisiones_C2.jsonl.gz: [turno, criatura, elegida, d, segunda, d2, n_opciones, {fila: valor}];
  - Valle.step: después del paso, (1) TODAS las filas de la foto de ahora de cada criatura (c._filas_v4, las que el lanzador ya calcula; el v5 escribía cinco)
    -> filas_ahora_C2.jsonl.gz: {"t", "c": {criatura: {fila: valor ≠ 0}}}; (2) los frutos nuevos de cada matorral del bosque y salvaje y las bayas sueltas
    nuevas (objetos con id nuevo en ese paso: mundo.py:170, :1090-1101); (3) al acabar cada día, de cada criatura viva: el volcado del cuaderno
    (cuaderno_P7.volcado: objetos, creencias, pesos, ignorancia), self.mat, self.frec, cuántas casillas ha visto (self.vistas) y las del valle (n_arena), y lo
    podrido por sitio del mundo hasta ese día (stats.podrido_por_sitio) -> dia_C2.jsonl.gz;
  - al acabar la partida: el libro diario del mundo (Valle.cuadre y Valle.stats, mundo.py:702-709), el reparto y el signo de cada fila vista (REPARTO y
    APETITIVAS de cuerpo_valle) -> libro_C2.json.
COMPROBACIÓN PRIMERA: cada partida rejugada se compara con la sellada (lanza_experimento_v5.iguales: muertes, criaturas al acabar, mundo.jsonl.gz y
criaturas.jsonl.gz línea a línea; y además decisiones.jsonl.gz, balance.jsonl.gz y filas.jsonl.gz). A la primera que no sea idéntica, para: dice en qué turno
difiere y no sigue.
   python3 lanza_C2.py prueba     -> normal 30161, 2 días, en partidas_C2_prueba/: sus líneas frente a las primeras de la sellada, y que los registros se escriben
   python3 lanza_C2.py juega [10] -> las diez, en partidas_C2/ (fuera del commit) -> salida/identidad_C2.json"""
import gzip, json, os, sys, time
MODO = sys.argv[1] if len(sys.argv) > 1 else "prueba"; PROC = int(sys.argv[2]) if len(sys.argv) > 2 else 10
if __name__ == "__main__" and os.environ.get("VALLE_CAFE") != "1":
    os.environ["VALLE_CAFE"] = "1"; os.execvp("caffeinate", ["caffeinate", "-ims", sys.executable] + sys.argv)
sys.argv = sys.argv[:1]
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8")); sys.path.insert(0, P8)
import lanza_experimento_v6 as LE6                                              # el lanzador sellado del v6, sin tocar
LM, L, CV, L5 = LE6.LM, LE6.L, LE6.CV, LE6.L5; MU = L.MU
PROTA = LE6.PROTA; SELLADA = LE6.OFICIAL; DIAS = LE6.DIAS
MUNDOS = [m + "+sabores" for m in LE6.MUNDOS]; SEMILLAS = (30161, 30162)
R2 = {"on": False, "fd": None, "fa": None, "fdia": None, "mat": None, "pps": None}


def _num(F):
    return {k: round(float(v), 6) for k, v in F.items() if not k.startswith("_") and isinstance(v, (int, float)) and not isinstance(v, bool) and v}


# ── 1 y 2: la decisión: lo que ve pregunta(), leído después de ella ──
_pg = LM.pregunta
def pregunta(c, acc):
    ult = LM.CUR.get("ult"); _pg(c, acc)
    if not R2["on"] or ult is None: return
    nombres, preds, meta, _ = ult
    f0 = next((n for n in nombres if preds[n]["acc"] is acc), None)            # como pregunta (lanza_medida_v3.py:74-80): la elegida
    if f0 is None and acc.get("_ir") and not acc.get("_compromiso"):
        if acc["_ir"] == "trabajar_planta": f0 = next((n for n in nombres if preds[n]["acc"].get("que") == "trabajar_planta" and preds[n]["acc"].get("planta") == acc.get("planta")), None)
        elif c.dest is not None and c.dest.get("t0") == c.obs["turno"]: f0 = next((n for n in nombres if preds[n]["acc"] == c.dest["acc"]), None)
    if f0 is None: return
    nom = lambda n: preds[n]["acc"].get("que") or preds[n]["acc"]["accion"]
    otras = sorted((n for n in nombres if n != f0), key=lambda n: preds[n]["d"])
    s = otras[0] if otras else None
    R2["fd"].write(json.dumps([c.obs["turno"], c.a, nom(f0), round(preds[f0]["d"], 9), nom(s) if s else None, round(preds[s]["d"], 9) if s else None,
                               len(nombres), _num(preds[f0]["F"])], ensure_ascii=False, separators=(",", ":")) + "\n")
LM.pregunta = pregunta


# ── las filas de ahora, los frutos nuevos de los matorrales y el final de cada día ──
_st = MU.Valle.step
def step(self, acciones):
    id0 = self._id; out = _st(self, acciones)
    if not R2["on"]: return out
    t = self.turno - 1; dia = t // self.dia_turnos; M = R2["mat"].setdefault(dia, {"bosque": 0, "salvaje": 0, "sueltas": 0})
    for q, Mt in self.matorrales.items():
        if Mt["zona"] in ("bosque", "salvaje"): M[Mt["zona"]] += sum(1 for o in Mt["frutos"] if o["id"] > id0)
    M["sueltas"] += sum(1 for Lq in self.suelo.values() for o in Lq if o.get("suelta") and o["id"] > id0)
    fl = {}
    for a, c in L.CRI.items():
        q = getattr(c, "_filas_v4", None)
        if self.cuerpo[a]["muerta"] or q is None or q[0] != t: continue
        fl[a] = _num(q[1])
    R2["fa"].write(json.dumps({"t": t, "c": fl}, ensure_ascii=False, separators=(",", ":")) + "\n")
    if self.turno % self.dia_turnos == 0:                                        # acaba el día (el mundo ya ha cerrado su cuadre)
        cr = {}
        for a, c in L.CRI.items():
            if self.cuerpo[a]["muerta"]: continue
            cr[a] = {"volcado": c.cuaderno.volcado(), "mat": [[q[0], q[1], m.get("zona"), m.get("t"), m.get("frutos")] for q, m in sorted(c.mat.items())],
                     "frec": [[list(k), v] for k, v in sorted(c.frec.items(), key=str)] if hasattr(c, "frec") else None,
                     "vistas": len(c.vistas), "n_arena": c.n_arena}
        R2["fdia"].write(json.dumps({"dia": dia, "c": cr, "podrido_por_sitio": dict(self.stats.get("podrido_por_sitio") or {})}, ensure_ascii=False, default=str) + "\n")
    return out
MU.Valle.step = step


def primera_diferencia(a, b):
    for n in ("mundo.jsonl.gz", "criaturas.jsonl.gz", "decisiones.jsonl.gz", "balance.jsonl.gz", "filas.jsonl.gz"):
        la, lb = LM.lee_gz(os.path.join(a, n)), LM.lee_gz(os.path.join(b, n))
        for i, (x, y) in enumerate(zip(la, lb)):
            if x != y:
                jx = json.loads(x); return {"fichero": n, "linea": i, "turno": jx.get("turno", jx.get("t")) if isinstance(jx, dict) else jx[0]}
        if len(la) != len(lb): return {"fichero": n, "linea": min(len(la), len(lb)), "largo": [len(la), len(lb)]}
    return None


def una(x):
    mu, s, dias, carp = x; n = f"{PROTA}_{mu}_s{s}_d{dias}"; d = os.path.join(carp, n); os.makedirs(d, exist_ok=True); t0 = time.time()
    if os.path.exists(os.path.join(d, "fin.json")): return {"id": n, "saltada": True}
    R2.update(on=True, mat={}, fd=gzip.open(os.path.join(d, "decisiones_C2.jsonl.gz"), "wt", encoding="utf-8"),
              fa=gzip.open(os.path.join(d, "filas_ahora_C2.jsonl.gz"), "wt", encoding="utf-8"), fdia=gzip.open(os.path.join(d, "dia_C2.jsonl.gz"), "wt", encoding="utf-8"))
    try: r = LE6.una((PROTA, mu, s, dias, carp))
    finally:
        for k in ("fd", "fa", "fdia"): R2[k].close(); R2[k] = None
        R2["on"] = False
    e = L.LOG.get("e"); nombres = set()
    for nm in ("decisiones_C2.jsonl.gz", "filas_ahora_C2.jsonl.gz"):
        for l in LM.lee_gz(os.path.join(d, nm)):
            o = json.loads(l); nombres |= set(o[7]) if isinstance(o, list) else {k for v in o["c"].values() for k in v}
    json.dump({"cuadre": e.cuadre, "stats": e.stats, "matorrales_dan": R2["mat"],
               "filas": {k: {"reparto": list(CV.REPARTO.get(k) or ()), "ganancia": k in CV.APETITIVAS} for k in sorted(nombres)}},
              open(os.path.join(d, "libro_C2.json"), "w"), ensure_ascii=False, default=str)
    ref = os.path.join(SELLADA, f"{PROTA}_{mu}_s{s}_d{DIAS}")
    if dias == DIAS:
        ig = L5.iguales(d, ref); dif = primera_diferencia(d, ref); ig["identica"] = ig["identica"] and dif is None
    else:                                                                       # la prueba: sus líneas frente a las primeras de la sellada
        dif = None
        for nm in ("mundo.jsonl.gz", "criaturas.jsonl.gz", "decisiones.jsonl.gz", "balance.jsonl.gz", "filas.jsonl.gz"):
            la, lb = LM.lee_gz(os.path.join(d, nm)), LM.lee_gz(os.path.join(ref, nm))
            k = next((i for i, (x_, y_) in enumerate(zip(la, lb)) if x_ != y_), None)
            if k is not None and dif is None: dif = {"fichero": nm, "linea": k}
        ig = {"identica": dif is None, "prefijo": True}
    return dict(ig, id=n, diferencia=dif, segundos=round(time.time() - t0, 1), r=r)


if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    if MODO == "prueba":
        carp = os.path.join(AQUI, "partidas_C2_prueba"); r = una(("normal+sabores", 30161, 2, carp))
        d = os.path.join(carp, r["id"]); tam = {n: os.path.getsize(os.path.join(d, n)) for n in sorted(os.listdir(d))}
        print(json.dumps(dict(r, tamanos=tam), ensure_ascii=False, default=str)); sys.exit()
    carp = os.path.join(AQUI, "partidas_C2"); T = [(mu, s, DIAS, carp) for mu in MUNDOS for s in SEMILLAS]; res = []
    with Pool(min(PROC, len(T))) as p:
        for r in p.imap_unordered(una, T):
            res.append(r); print(json.dumps({k: r.get(k) for k in ("id", "identica", "diferencia", "segundos", "saltada")}, ensure_ascii=False), flush=True)
            if not r.get("identica") and not r.get("saltada"):
                print("NO ES IDÉNTICA: paro", flush=True); p.terminate(); break
    json.dump(res, open(os.path.join(AQUI, "salida", "identidad_C2.json"), "w"), ensure_ascii=False, indent=1, default=str)
    print("hecho", len(res), "idénticas", sum(1 for r in res if r.get("identica")))
