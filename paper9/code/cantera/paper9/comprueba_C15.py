"""[P9] Prompt C15: las comprobaciones dos y tres de la v4 corregida, en una partida de H3 (sequía 30201, 40 días, partidas_C15_prueba/), con las filas de
verdad de cada foto de opción de mirar (la primera llamada a select_tiebreak de cada decisión, como rejuega_C12 y comprueba_C13):
  dos: en todas esas fotos, donde el alivio del peso (G-R-SABER-PESO) vale 0, el alivio de la desilusión (la suma de G-DESILUSION-<dimensión>) vale 0, y nunca
       pasa de la desilusión × la confianza; y además, que vale exactamente la desilusión × la confianza × el alivio del peso / el peso de ese turno;
  tres: diez decisiones de mirar con lo nuevo de cada opción de mirar, el peso, el alivio del peso, la desilusión, la confianza y el alivio de la desilusión.
   python3 comprueba_C15.py -> salida/comprueba_C15.json y salida/comprueba_C15.md"""
import copy, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import lanza_C15 as L15
C15, C13 = L15.C15, L15.C15.C13; CV, P2, ZV = C13.CV, C13.P2, L15.L7.ZV; LOOK = C13.LOOK
CAP = {"on": False, "cur": None}; R = {"fotos": 0, "con_D": 0, "malas_cero": 0, "malas_tope": 0, "malas_igual": 0, "max_dif": 0.0, "ej": [], "decisiones": 0}
_st = CV.PL.select_tiebreak
def st(nombres, preds, terminal, meta, *a, **k):
    if CAP["on"] and CAP["cur"] is None: CAP["cur"] = {n: {"F": dict(preds[n]["F"]), "acc": copy.deepcopy(preds[n]["acc"]), "d": preds[n]["d"]} for n in nombres}
    return _st(nombres, preds, terminal, meta, *a, **k)
CV.PL.select_tiebreak = st
_ac = ZV.RG69V.actua
def actua(self, obs, info):
    if not getattr(self, "v5_alivio", False): return _ac(self, obs, info)
    CAP["on"] = True; CAP["cur"] = None
    try: acc = _ac(self, obs, info)
    finally: CAP["on"] = False
    t = obs["turno"]; z = self._pz if (self._pz is not None and self._pz["t"] == t) else None
    if CAP["cur"] and z is not None:
        D = sum(self.v4_D(t)); cf = self.v4_conf(); pa = z["pa"]; ops = []
        for n, p in CAP["cur"].items():
            q = p["acc"].get("que")
            if q not in LOOK: continue
            F = p["F"]; ap = F.get(P2.G_PESO, 0.0); al = sum(F.get(k, 0.0) for k in C13.ALI); esp = D * cf * (ap / pa) if pa > 0 else 0.0
            R["fotos"] += 1; R["con_D"] += D > 0
            R["malas_cero"] += ap <= 0 and al > 0; R["malas_tope"] += al > D * cf + 1e-12; dif = abs(al - esp); R["max_dif"] = max(R["max_dif"], dif); R["malas_igual"] += dif > 1e-9
            zona = LOOK[q]; ops.append({"opcion": q, "nuevo": (z["mir"].get(zona) or {}).get("nu"), "peso_foto": F.get(P2.PESO, 0.0), "alivio_peso": ap, "alivio_desilusion": al})
        if ops:
            R["decisiones"] += 1
            if D > 0 and len(R["ej"]) < 10 and (len(R["ej"]) < 5 or any(o["alivio_peso"] == 0 for o in ops)):
                R["ej"].append({"t": t, "a": self.a, "N": z["N"], "peso_turno": pa, "D": D, "conf": cf, "racha": self.v4_racha, "opciones": ops})
    return acc
ZV.RG69V.actua = actua

if __name__ == "__main__":
    r = L15.una((L15.H3, "sequia+sabores", 30201, L15.DIAS, L15.PRUEBA)); R["partida"] = r["id"]; R["segundos"] = r.get("segundos"); R["pico_memoria_mb"] = r.get("pico_memoria_mb")
    g = lambda x, n=4: "—" if x is None else f"{x:.{n}f}".replace(".", ",")
    W = [f"## Comprobaciones dos y tres: la partida de H3 de la sequía 30201, 40 días (`partidas_C15_prueba/{r['id']}`)\n",
         f"- Fotos de opciones de mirar valoradas: {R['fotos']}, en {R['decisiones']} decisiones; con desilusión > 0: {R['con_D']}.",
         f"- Con el alivio del peso a 0 y el de la desilusión > 0: **{R['malas_cero']}**.",
         f"- Con el alivio de la desilusión por encima de la desilusión × la confianza: **{R['malas_tope']}**.",
         f"- Donde no vale la desilusión × la confianza × el alivio del peso / el peso del turno (más de 1e-9): **{R['malas_igual']}** (la mayor diferencia, {R['max_dif']:.1e}).\n",
         "### Diez decisiones de mirar\n"]
    for e in R["ej"]:
        W.append(f"**Turno {e['t']}, {e['a']}:** N {g(e['N'])}; peso del turno {g(e['peso_turno'])}; desilusión {g(e['D'])}; racha {e['racha']}; confianza {g(e['conf'], 3)}; desilusión × confianza {g(e['D'] * e['conf'])}.\n")
        W.append("| opción | nuevo | peso en su foto | alivio del peso | alivio de la desilusión |"); W.append("|---|---|---|---|---|")
        for o in e["opciones"]: W.append(f"| {o['opcion']} | {g(o['nuevo'])} | {g(o['peso_foto'])} | {g(o['alivio_peso'])} | {g(o['alivio_desilusion'])} |")
        W.append("")
    json.dump(R, open(os.path.join(AQUI, "salida", "comprueba_C15.json"), "w"), ensure_ascii=False, indent=1, default=str)
    open(os.path.join(AQUI, "salida", "comprueba_C15.md"), "w", encoding="utf-8").write("\n".join(W) + "\n"); print("\n".join(W[:6]))
