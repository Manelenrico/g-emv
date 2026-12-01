"""[P9] Prompt C16, la apuesta 18 (nueva): sale la que está bien. Para cada viaje de mirar de B (cada decisión de día de ir a mirar, de dec_C7): la felicidad
de la criatura sin las filas de la pieza en el turno en que decide salir (el registro de lanza_C16: «1» feliz, «0» no, con la definición de lanza_C7.py:93-100),
menos la media, en ese mismo turno, de la de las demás criaturas vivas y despiertas de su aldea (las otras siete de la partida con «1» o «0» en ese turno).
Si la que sale no tiene «1» ni «0» en ese turno, o no hay ninguna otra despierta, ese viaje no cuenta. Media por partida.
   python3 medida_18_C16.py <carpeta de una partida de B>   -> dice solo si corre y cuántos viajes cuentan (no el valor)"""
import gzip, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
DIA_F = ("mañana", "tarde"); MIRA = ("mirar_salvaje", "mirar_bosque")


def una(d):
    R = json.load(gzip.open(os.path.join(d, "registro_C16.json.gz"), "rt", encoding="utf-8"))["feliz"]; difs = []; n_viajes = 0
    for l in gzip.open(os.path.join(d, "dec_C7.jsonl.gz"), "rt", encoding="utf-8"):
        o = json.loads(l); t, a, fz, q = o[0], o[1], o[2], o[3]
        if fz not in DIA_F or q not in MIRA: continue
        n_viajes += 1; yo = R.get(a, "")[t:t + 1]
        if yo not in ("0", "1"): continue
        otras = [int(z[t]) for b, z in R.items() if b != a and len(z) > t and z[t] in "01"]
        if otras: difs.append(int(yo) - sum(otras) / len(otras))
    return {"viajes": n_viajes, "cuentan": len(difs), "media": sum(difs) / len(difs) if difs else None}


if __name__ == "__main__":
    r = una(sys.argv[1]); print({"corre": True, "viajes": r["viajes"], "cuentan": r["cuentan"], "hay_media": r["media"] is not None})
