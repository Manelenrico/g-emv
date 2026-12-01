"""[P9] Prompt C20, parte dos: el motivo en B y en D, de lo ya guardado en las 800 partidas selladas del C16 (sin rejugar; no se escribe nada en ellas).
De cada decisión de día (mañana y tarde) de cada criatura viva: el motivo y N de dec_C7.jsonl.gz (las columnas 9 y 8: lanza_C7 apunta z["mot"] y z["N"] de la
pieza de ese turno, cuerpo_c7.py:62-68) y la amenaza de dec_C16.jsonl.gz (la columna 3, en las mismas líneas y el mismo orden que dec_C7, lanza_C16). Si la
elegida es ir a mirar y cuál (dec_C7, columna 3).
LAS DOS MITADES DEL MOTIVO (en B apuro y holgura, en D las de motivo_suma) NO ESTÁN GUARDADAS: solo su mayor, el motivo. La cuenta dos (qué mitad manda) no se hace.
Los cuartiles, de un histograma con cajas de 0,0001 (el motivo va de 0 a 1). Diferencia B − D del motivo medio, emparejada por partida (misma semilla y mundo), con
el intervalo del ocho (evalua_experimento_v5.boot).
   python3 motivo_C20.py -> salida/motivo_C20.md y salida/motivo_C20.json"""
import gzip, json, os, statistics as st, sys
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import cuentas_C16 as K16
EV, K7 = K16.EV, K16.K7; B_, D_ = K16.B_, K16.D_; MUNDOS, NOM, SEM, DIA = K16.MUNDOS, K16.NOM, K16.SEM, K16.DIA; ruta = K16.ruta
NJ = {B_: "B", D_: "D"}; NB = 10001; GR = ("todas", "días 1-10", "días 11-40", "mirar", "mirar_bosque", "mirar_salvaje")


def una(x):
    v, mu, s = x; d = ruta(v, mu, s); H = {g: [0] * NB for g in GR}; S = {g: [0, 0.0, 0.0] for g in GR}
    with gzip.open(os.path.join(d, "dec_C7.jsonl.gz"), "rt", encoding="utf-8") as a, gzip.open(os.path.join(d, "dec_C16.jsonl.gz"), "rt", encoding="utf-8") as b:
        for la, lb in zip(a, b):
            o, p = json.loads(la), json.loads(lb)
            assert o[0] == p[0] and o[1] == p[1], (d, o[:2], p[:2])
            if o[2] not in K7.DIA_F or o[9] is None: continue
            mot, N, am, q = o[9], o[8], p[3], o[3]; gs = ["todas", "días 1-10" if o[0] // DIA < 10 else "días 11-40"]
            if q in K7.MIRA: gs += ["mirar", q]
            for g in gs: H[g][min(NB - 1, int(round(mot * 10000)))] += 1; S[g][0] += 1; S[g][1] += mot; S[g][2] += mot * N * (1.0 - am)
    return {"v": v, "mu": mu, "s": s, "H": H, "S": S}


def cuart(h):
    n = sum(h); out = []
    for q in (0.25, 0.5, 0.75):
        c = 0; k = q * (n - 1)
        for i, x in enumerate(h):
            c += x
            if c > k: out.append(i / 10000); break
    return out


def f(x, n=3): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def fb(b, n=3): return "—" if not b["n"] else f"{b['media']:+.{n}f} [{b['lo']:+.{n}f}, {b['hi']:+.{n}f}] ({b['n']})".replace(".", ",")


if __name__ == "__main__":
    with Pool(8) as p: R = p.map(una, [(v, mu, s) for v in (B_, D_) for mu in MUNDOS for s in SEM])
    G = {(r["v"], r["mu"], r["s"]): r for r in R}; out = []; w = out.append; J = {}
    def junta(v, mus, g):
        h = [0] * NB; S = [0, 0.0, 0.0]
        for mu in mus:
            for s in SEM:
                r = G[(v, mu, s)]
                for i, x in enumerate(r["H"][g]):
                    if x: h[i] += x
                for i in range(3): S[i] += r["S"][g][i]
        return h, S
    w("# C20, parte dos: el motivo en B y en D\n")
    w("De las 800 partidas selladas del C16, sin rejugar: el motivo y N de `dec_C7`, la amenaza de `dec_C16`, en cada decisión de día de cada criatura viva. Las dos mitades del motivo no están guardadas: no se puede decir cuál manda.\n")
    filas = [("todas las decisiones de día", MUNDOS, "todas")] + [(f"todas, {NOM[mu]}", (mu,), "todas") for mu in MUNDOS] + [("días 1-10", MUNDOS, "días 1-10"), ("días 11-40", MUNDOS, "días 11-40"),
             ("las que eligen ir a mirar", MUNDOS, "mirar"), ("las que eligen mirar_bosque", MUNDOS, "mirar_bosque"), ("las que eligen mirar_salvaje", MUNDOS, "mirar_salvaje")]
    w("| decisiones | criatura | cuántas | motivo: media | 1.er cuartil | mediana | 3.er cuartil | motivo × N × (1 − amenaza): media |"); w("|---|---|---|---|---|---|---|---|")
    for nm, mus, g in filas:
        for v in (B_, D_):
            h, S = junta(v, mus, g); q = cuart(h) if S[0] else [None] * 3
            w(f"| {nm} | {NJ[v]} | {S[0]} | {f(S[1] / S[0] if S[0] else None)} | {f(q[0])} | {f(q[1])} | {f(q[2])} | {f(S[2] / S[0] if S[0] else None, 4)} |")
            J[f"{nm}|{NJ[v]}"] = {"n": S[0], "media": S[1] / S[0] if S[0] else None, "cuartiles": q, "peso_sin_kp": S[2] / S[0] if S[0] else None}
    w("\n## B − D del motivo medio, emparejada por partida (misma semilla y mundo)\n"); w("| decisiones | B − D [95 %] (parejas) |"); w("|---|---|")
    for nm, g in (("todas las de día", "todas"), ("las que eligen ir a mirar", "mirar")):
        L = [G[(B_, mu, s)]["S"][g][1] / G[(B_, mu, s)]["S"][g][0] - G[(D_, mu, s)]["S"][g][1] / G[(D_, mu, s)]["S"][g][0] for mu in MUNDOS for s in SEM if G[(B_, mu, s)]["S"][g][0] and G[(D_, mu, s)]["S"][g][0]]
        b = EV.boot(L); w(f"| {nm} | {fb(b)} |"); J[f"B-D|{g}"] = b
    json.dump(J, open(os.path.join(AQUI, "salida", "motivo_C20.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(AQUI, "salida", "motivo_C20.md"), "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out))
