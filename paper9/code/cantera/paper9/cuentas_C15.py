"""[P9] Prompt C15, las cuentas de la v4 corregida (H3 y, si la regla pasa, K3, en partidas_C15/; B y D del C7; H1, H2 y K del C13). Solo lee.
Con las cuentas del C13 (cuentas_C13.una: vida, saber, felicidad, balances, daño, llamadas, muertes por la bestia en pasos, el árbol) y del C14 (cuentas_C14.una:
los viajes con la ilusión a cero sabido, las casillas nuevas, las primeras vistas de fruta en viaje y fuera), importadas sin tocar, con la carpeta de H3 y K3
añadida. Lo nuevo: tras cada viaje vacío (con su racha, cuentas_C13.insiste), los turnos hasta el siguiente viaje con la ilusión mayor que cero; «mayor que
cero» es lo contrario de «a cero sabido» del C14 (el nuevo > 0 y sin la cautela), porque en B y D la amenaza no está guardada.
LA REGLA (prompt C15), H3 − B, emparejada por partida con el intervalo del ocho:
  - no es ciego: viajes que salen con la ilusión a cero (sabido, como el C14), por criatura: la media de las diferencias vale menos de 1,6;
  - encuentra más: casillas con fruta vistas por primera vez por criatura en toda la partida (en viaje y fuera, como el C14): el intervalo entero por encima de 0;
  - no hace daño: vivas el día 40, con el umbral del C13 (no cumple si el intervalo queda entero por debajo de cero en las 50 parejas o en las 20 de las sequías).
   python3 cuentas_C15.py        -> salida/cuentas_C15.md, salida/regla_C15.json
   python3 cuentas_C15.py regla  -> solo la regla"""
import json, os, statistics as st, sys
from bisect import bisect_left
from multiprocessing import Pool
MODO = sys.argv[1] if len(sys.argv) > 1 else "todo"
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import cuentas_C14 as K14
K13 = K14.K13; K7, EV = K13.K7, K13.EV
B_, D_, H1, H2, K_ = K13.B_, K13.D_, K13.H1, K13.H2, K13.K_; H3, K3 = "RG69rvozH3", "S69vozK3"
K13.NJ.update({H3: "H3", K3: "K3"}); NJ = K13.NJ
MUNDOS, NOM, SEM, SEQ = K13.MUNDOS, K13.NOM, K13.SEM, K13.SEQ
_r13 = K13.ruta
def ruta(v, mu, s): return os.path.join(AQUI, "partidas_C15", f"{v}_{mu}+sabores_s{s}_d40") if v in (H3, K3) else _r13(v, mu, s)
for M_ in (K13, K14, K7, K13.K9, K13.K8): M_.ruta = ruta
K13.K12.K7.ruta = ruta; EV.ruta = ruta; K13.C46.ruta = ruta
GR = K13.GR


def una(x):
    v, mu, s = x; d = ruta(v, mu, s); cache = os.path.join(d, "cuentas_C15.json")
    if os.path.exists(cache): return json.load(open(cache))
    c13 = K13.una(x); c14 = K14.una(x); ins = K13.insiste(v, mu, s)
    out = {"v": v, "mu": mu, "s": s, "c13": {k: c13[k] for k in c13 if k not in ("c7",)}, "c7": c13["c7"], "n0": c14["n0"]}
    V = c14["viajes"]; n0 = c14["n0"]; pos = {}
    for e in V: pos.setdefault(e["a"], []).append((e["t0"], not e["cero_sabido"]))
    out.update(cero=sum(e["cero_sabido"] for e in V) / n0, mas_cero=sum(not e["cero_sabido"] for e in V) / n0, viajes=len(V) / n0,
               sin_nueva=sum(e["nuevas"] == 0 for e in V) / n0, nuevas_viaje=st.mean(e["nuevas"] for e in V) if V else None, nuevas_total=sum(e["nuevas"] for e in V) / n0,
               fruta=c14["fruta_en_viaje"] + c14["fruta_fuera"], fruta_en_viaje=c14["fruta_en_viaje"], fruta_fuera=c14["fruta_fuera"],
               arbol_ven=c14["arbol_ven"], arbol_cogen=c14["arbol_cogen"], arbol_fruta=c14["arbol_fruta"], vista_40=c14["vista_40"], mat_salvaje_40=c14["mat_salvaje_40"])
    gaps = {g[0]: [] for g in GR}
    for a, L_ in ins["lista"].items():
        P = sorted(t for t, ok in pos.get(a, []) if ok)
        for t0, t1, vacio, racha in L_:
            if not vacio: continue
            k = bisect_left(P, t1)
            if k < len(P):
                for nm, lo, hi in GR:
                    if lo <= racha <= hi: gaps[nm].append(P[k] - t1)
    for nm, _, _ in GR: out["sig_" + nm] = st.median(gaps[nm]) if gaps[nm] else None
    json.dump(out, open(cache, "w"), ensure_ascii=False)
    return out


def f(x, n=2): return "—" if x is None else f"{x:.{n}f}".replace(".", ",")
def fb(b, n=2): return "—" if not b["n"] else f"{K7.f(b['media'], n)} [{K7.f(b['lo'], n)}, {K7.f(b['hi'], n)}]" + ("" if b["n"] in (50, 20) else f" ({b['n']})")
def m_(L, n=2): L = [x for x in L if x is not None]; return f(st.mean(L), n) if L else "—"


if __name__ == "__main__":
    JUG = [v for v in (B_, D_, H1, H2, K_, H3, K3) if all(os.path.exists(os.path.join(ruta(v, mu, s), "fin.json")) for mu in MUNDOS for s in SEM)]
    PARES = [(H3, B_), (H3, H1), (H3, H2)] + ([(K3, K_), (K3, D_)] if K3 in JUG else [])
    with Pool(8) as p: R = p.map(una, [(v, mu, s) for v in JUG for mu in MUNDOS for s in SEM])
    G = {(r["v"], r["mu"], r["s"]): r for r in R}; out = []; w = out.append; J = {}
    def val(v, mu, s, k):
        r = G.get((v, mu, s))
        if r is None: return None
        if callable(k): return k(r)
        return r[k] if k in r else (r["c13"].get(k) if k in r["c13"] else r["c7"].get(k))
    def pares(a, b, mus, k): return [val(a, mu, s, k) - val(b, mu, s, k) for mu in mus for s in SEM if val(a, mu, s, k) is not None and val(b, mu, s, k) is not None]
    def tabla(k, titulo, n=2):
        w(f"\n#### {titulo}\n")
        w("| mundo | " + " | ".join(NJ[v] for v in JUG) + " | " + " | ".join(f"{NJ[a]} − {NJ[b]}" for a, b in PARES) + " |"); w("|---|" + "---|" * (len(JUG) + len(PARES)))
        for g, mus in [(NOM[mu], (mu,)) for mu in MUNDOS] + [("**las cinco**", MUNDOS)]:
            w(f"| {g} | " + " | ".join(m_([val(v, mu, s, k) for mu in mus for s in SEM], n) for v in JUG) + " | " + " | ".join(fb(EV.boot(pares(a, b, mus, k)), n) for a, b in PARES) + " |")
        J[titulo] = {f"{NJ[a]}-{NJ[b]}": EV.boot(pares(a, b, MUNDOS, k)) for a, b in PARES}
    w(f"Partidas leídas: {len(R)} ({', '.join(NJ[v] for v in JUG)}, 50 de cada una).\n")
    # ── la regla ──
    b1 = EV.boot(pares(H3, B_, MUNDOS, "cero")); b2 = EV.boot(pares(H3, B_, MUNDOS, "fruta")); b3 = EV.boot(pares(H3, B_, MUNDOS, "vivas")); b4 = EV.boot(pares(H3, B_, SEQ, "vivas"))
    ciego = not (b1["n"] == 50 and b1["media"] < 1.6); mas = b2["n"] == 50 and b2["lo"] > 0; dano = (b3["n"] == 50 and b3["hi"] < 0) or (b4["n"] == 20 and b4["hi"] < 0)
    pasa = (not ciego) and mas and not dano
    w("## La regla (H3 − B), fijada antes\n")
    w(f"- **No es ciego:** viajes que salen con la ilusión a cero (sabido), por criatura, H3 − B: {fb(b1)}. Umbral: menos de 1,6. **{'Cumple' if not ciego else 'No cumple'}.**")
    w(f"- **Encuentra más:** casillas con fruta vistas por primera vez, por criatura, en toda la partida, H3 − B: {fb(b2)}. Umbral: el intervalo entero por encima de cero. **{'Cumple' if mas else 'No cumple'}.**")
    w(f"- **No hace daño:** vivas el día 40, H3 − B: las 50 parejas {fb(b3)}; las 20 de las sequías {fb(b4)}. Umbral (el del C13): no cumple si alguno queda entero por debajo de cero. **{'No cumple' if dano else 'Cumple'}.**")
    w(f"\n**{'La regla pasa.' if pasa else 'La regla no pasa.'}**\n")
    json.dump({"no_ciego": b1, "encuentra": b2, "vivas": b3, "vivas_sequias": b4, "pasa": pasa}, open(os.path.join(AQUI, "salida", "regla_C15.json"), "w"), indent=1)
    if MODO == "regla": print("\n".join(out)); sys.exit()
    # ── lo demás ──
    w("## Lo demás (sin que sea condición)\n")
    for k, t_, n in (("arbol_ven", "Criaturas que ven el árbol dulce (por partida)", 2), ("arbol_cogen", "Criaturas que cogen fruta del árbol (por partida)", 2), ("arbol_fruta", "Fruta cogida del árbol (por partida)", 2),
                     ("viajes", "Viajes de mirar por criatura", 2), ("mas_cero", "Viajes que salen con la ilusión mayor que cero (sabido), por criatura", 2), ("cero", "Viajes que salen con la ilusión a cero (sabido), por criatura", 2),
                     ("sin_nueva", "Viajes que no ven ninguna casilla nueva, por criatura", 2), ("nuevas_viaje", "Casillas nuevas por viaje (media por partida)", 1), ("nuevas_total", "Casillas nuevas vistas en total en viajes, por criatura", 1),
                     ("fruta_en_viaje", "Primeras vistas de fruta por criatura, en viaje", 2), ("fruta_fuera", "Primeras vistas de fruta por criatura, fuera de viaje", 2)):
        tabla(k, t_, n)
    for nm, _, _ in GR: tabla("sig_" + nm, f"Turnos hasta el siguiente viaje con la ilusión mayor que cero, tras un viaje vacío con racha {nm} (mediana por partida)", 1)
    for k, t_, n in (("mat_salvaje_10", "Matorrales salvajes conocidos por criatura, día 10", 2), ("mat_salvaje_40", "Matorrales salvajes conocidos por criatura, día 40", 2),
                     ("vista_10", "Parte del mapa vista, día 10", 3), ("vista_40", "Parte del mapa vista, día 40", 3), ("vivas", "Vivas al acabar (de 8)", 2),
                     ("feliz_aldea", "Felicidad de la aldea, como la mide el ocho (con la pieza)", 3), (lambda r: r["c7"].get("feliz_aldea_sin", r["c7"]["feliz_aldea"]), "Felicidad de la aldea sin las filas de la pieza", 3),
                     ("bal_cuerpo", "Balance de cuerpo, con la pieza", 3), ("bal_recursos", "Balance de recursos, con la pieza", 3), ("bal_vinculo", "Balance de vínculo, con la pieza", 3),
                     ("bal_recursos_sin", "Balance de recursos, sin las filas de la pieza", 3), ("dano_salvaje", "Daño en la zona salvaje (vida, por partida)", 1), ("llamadas", "Llamadas (por partida)", 1)):
        tabla(k, t_, n)
    w("\n#### Muertes por la bestia y su distancia a casa en pasos (todas las partidas)\n")
    w("| criatura | muertes | a casa en pasos: media · mediana | a más de 10 pasos |"); w("|---|---|---|---|")
    for v in JUG:
        M_ = sorted(x for r in R if r["v"] == v for x in r["c13"]["muertes_bestia"] if x is not None)
        w(f"| {NJ[v]} | {len(M_)} | {m_(M_, 1)} · {M_[len(M_) // 2] if M_ else '—'} | {sum(1 for x in M_ if x > 10)} |")
    json.dump(J, open(os.path.join(AQUI, "salida", "cuentas_C15.json"), "w"), ensure_ascii=False, indent=1, default=str)
    open(os.path.join(AQUI, "salida", "cuentas_C15.md"), "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out[:12]))
