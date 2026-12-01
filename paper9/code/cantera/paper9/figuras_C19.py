"""[P9] Prompt C19, las figuras del nueve con las 800 partidas selladas del C16 (partidas_C16/). Solo lee (las cachés de cuentas_C16 y cuentas_C17 de cada
partida, dia_C7 y registro_C16). El estilo es el de las figuras del ocho (cantera/paper8/estilo_170.py, que usa estilo_171: letra 15, sin marco arriba ni a
la derecha, rejilla gris, intervalo del 95 % con evalua_experimento_v5.boot, 300 ppp, PNG y PDF), importado sin tocar. Colores: A y C, los del ocho (el
motor y la suma); B y D, dos colores más de la misma paleta del ocho. Los textos en español, con sufijo _es, en figuras/. Junto a cada figura, un .csv
con los números que dibuja.
LOS NOMBRES DE LAS CRIATURAS están aquí, en NOMBRE, y en ningún otro sitio.
   python3 figuras_C19.py -> figuras/fig4_1_valle_visto_es.(png|pdf|csv), fig5_1_coste_es, fig6_1_da_y_quita_es, fig8_1_sabe_y_usa_es"""
import csv, gzip, json, os, statistics as st, sys
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8"))
for p_ in (AQUI, P8):
    if p_ not in sys.path: sys.path.insert(0, p_)
sys.argv = sys.argv[:1]
import estilo_170 as S0
import cuentas_C16 as K16
plt, boot, REJILLA, DPI = S0.plt, S0.boot, S0.REJILLA, S0.DPI
A_, B_, C_, D_ = K16.A_, K16.B_, K16.C_, K16.D_; JUG = (A_, B_, C_, D_); MUNDOS, SEM, DIA = K16.MUNDOS, K16.SEM, K16.DIA; ruta = K16.ruta
NOMBRE = {A_: "la de antes", B_: "la curiosa", C_: "la gemela", D_: "la gemela curiosa"}          # (los nombres, en un solo sitio)
COLOR = {A_: S0.COLOR["RG69rvoz"], B_: S0.COLOR["RG68r"], C_: S0.COLOR["S69voz"], D_: S0.COLOR["RG068r"]}
FIG = os.path.join(AQUI, "figuras"); SEP = ","
coma = lambda x, n=3: "" if x is None else f"{x:.{n}f}".replace(".", SEP)


def una(x):
    v, mu, s = x; d = ruta(v, mu, s)
    c16 = json.load(open(os.path.join(d, "cuentas_C16.json"))); c17 = json.load(open(os.path.join(d, "cuentas_C17.json")))
    dias = {o["dia"]: o["c"] for o in K16.K7.gz(os.path.join(d, "dia_C7.jsonl.gz"))}
    vista = [st.mean(y["vistas"] / y["n_arena"] for y in dias[k].values()) if dias.get(k) else None for k in range(40)]
    FE = json.load(gzip.open(os.path.join(d, "registro_C16.json.gz"), "rt", encoding="utf-8"))["feliz"]; feliz = []
    for k in range(40):
        L = []
        for z in FE.values():
            seg = z[k * DIA:(k + 1) * DIA]; n = seg.count("1") + seg.count("0")
            if n: L.append(seg.count("1") / n)
        feliz.append(st.mean(L) if L else None)
    c7 = c16["c7"]
    return {"v": v, "mu": mu, "s": s, "vista": vista, "feliz": feliz, "dano": c7["dano_salvaje"], "noches": c7["noches_fuera"],
            "vista_10": c7["vista_10"], "vista_40": c7["vista_40"], "feliz_sin": c7.get("feliz_aldea_sin", c7["feliz_aldea"]),
            "bal_cuerpo": c16["bal_sin_cuerpo"], "bal_recursos": c16["bal_sin_recursos"], "bal_vinculo": c16["bal_sin_vinculo"],
            "rec_salvaje": c7["rec_salvaje"], "rot_sabido": (c17.get("rot_salvaje_sabido") or [None])[0], "arbol_coge": c7["fruta_arbol"], "arbol_perdida": c17["arbol_frutos"][1],
            "cada_una_10": c17["mapa"]["10"]["cada_una"], "aldea_10": c17["mapa"]["10"]["union"]}


def guarda(fig, nom, filas, cab):
    os.makedirs(FIG, exist_ok=True); rutas = []
    for ext in ("png", "pdf"): p = os.path.join(FIG, f"{nom}_es.{ext}"); fig.savefig(p, dpi=DPI); rutas.append(p)
    with open(os.path.join(FIG, f"{nom}_es.csv"), "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow(cab); w.writerows(filas)
    plt.close(fig); return [os.path.relpath(p, os.path.dirname(os.path.dirname(AQUI))) for p in rutas]


def ok(L): return [x for x in L if x is not None]


if __name__ == "__main__":
    with Pool(8) as p: R = p.map(una, [(v, mu, s) for v in JUG for mu in MUNDOS for s in SEM])
    G = {(r["v"], r["mu"], r["s"]): r for r in R}; por = {v: [r for r in R if r["v"] == v] for v in JUG}
    def par(a, b, k): return [G[(a, mu, s)][k] - G[(b, mu, s)][k] for mu in MUNDOS for s in SEM if G[(a, mu, s)][k] is not None and G[(b, mu, s)][k] is not None]
    S0.estilo(); hechos = []
    # ── 4.1 el valle visto día a día ──
    fig, ax = plt.subplots(figsize=(11, 5.8)); filas = []
    for v in JUG:
        B = [boot(ok([r["vista"][k] for r in por[v]])) for k in range(40)]; x = list(range(1, 41))
        ax.plot(x, [b["media"] for b in B], color=COLOR[v], lw=2.2, label=NOMBRE[v], zorder=3)
        ax.fill_between(x, [b["lo"] for b in B], [b["hi"] for b in B], color=COLOR[v], alpha=0.22, lw=0, zorder=2)
        filas += [[NOMBRE[v], k + 1, coma(b["media"], 4), coma(b["lo"], 4), coma(b["hi"], 4), b["n"]] for k, b in enumerate(B)]
    ax.set_xlabel("día"); ax.set_ylabel("parte del valle vista por cada criatura"); ax.set_xlim(1, 40); ax.set_ylim(0, 1); ax.grid(axis="y", color=REJILLA, lw=0.8, zorder=0)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:.1f}".replace(".", SEP))); ax.legend(frameon=False, fontsize=13, loc="lower right")
    fig.tight_layout(); hechos += guarda(fig, "fig4_1_valle_visto", filas, ["criatura", "día", "media", "margen_bajo", "margen_alto", "partidas"])
    # ── 5.1 lo que cuesta ──
    fig = plt.figure(figsize=(13, 5.8)); gs = fig.add_gridspec(1, 3, width_ratios=[2.4, 1, 1], wspace=0.45); ax = fig.add_subplot(gs[0]); filas = []
    for v in (A_, B_):
        B = [boot(ok([r["feliz"][k] for r in por[v]])) for k in range(40)]; x = list(range(1, 41))
        ax.plot(x, [b["media"] for b in B], color=COLOR[v], lw=2.2, label=NOMBRE[v], zorder=3); ax.fill_between(x, [b["lo"] for b in B], [b["hi"] for b in B], color=COLOR[v], alpha=0.22, lw=0, zorder=2)
        filas += [["felicidad de la aldea sin la pieza", NOMBRE[v], k + 1, coma(b["media"], 4), coma(b["lo"], 4), coma(b["hi"], 4), b["n"]] for k, b in enumerate(B)]
    ax.set_xlabel("día"); ax.set_ylabel("felicidad de la aldea (sin la pieza)"); ax.set_xlim(1, 40); ax.set_ylim(0, 1); ax.grid(axis="y", color=REJILLA, lw=0.8, zorder=0)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:.1f}".replace(".", SEP))); ax.legend(frameon=False, fontsize=13, loc="upper right")
    for i, (k, t) in enumerate((("dano", "daño en la zona salvaje\n(vida, por partida)"), ("noches", "noches fuera de casa\n(por partida)"))):
        a2 = fig.add_subplot(gs[1 + i]); bs = [boot([r[k] for r in por[v]]) for v in (A_, B_)]
        a2.bar([0, 1], [b["media"] for b in bs], color=[COLOR[A_], COLOR[B_]], width=0.7, zorder=3)
        a2.errorbar([0, 1], [b["media"] for b in bs], yerr=[[b["media"] - b["lo"] for b in bs], [b["hi"] - b["media"] for b in bs]], fmt="none", ecolor="#333333", elinewidth=1.4, capsize=3, zorder=4)
        a2.set_xticks([0, 1]); a2.set_xticklabels([NOMBRE[A_], NOMBRE[B_]], rotation=20, ha="right"); a2.set_title(t, fontsize=13); a2.grid(axis="y", color=REJILLA, lw=0.8, zorder=0)
        filas += [[t.replace("\n", " "), NOMBRE[v], "", coma(b["media"], 2), coma(b["lo"], 2), coma(b["hi"], 2), b["n"]] for v, b in zip((A_, B_), bs)]
    fig.subplots_adjust(left=0.07, right=0.98, bottom=0.2, top=0.9); hechos += guarda(fig, "fig5_1_coste", filas, ["medida", "criatura", "día", "media", "margen_bajo", "margen_alto", "partidas"])
    # ── 6.1 lo que la pieza da y quita ──
    MED = [("vista_10", "mapa visto, día 10"), ("vista_40", "mapa visto, día 40"), ("feliz_sin", "felicidad de la aldea\n(sin la pieza)"),
           ("bal_cuerpo", "balance de cuerpo\n(sin la pieza)"), ("bal_recursos", "balance de recursos\n(sin la pieza)"), ("bal_vinculo", "balance de vínculo\n(sin la pieza)")]
    fig, axs = plt.subplots(2, 3, figsize=(13, 7.2)); filas = []
    for ax, (k, t) in zip(axs.flat, MED):
        for j, (a, b, nm) in enumerate(((B_, A_, f"{NOMBRE[B_]} −\n{NOMBRE[A_]}"), (D_, C_, f"{NOMBRE[D_]} −\n{NOMBRE[C_]}"))):
            bb = boot(par(a, b, k)); lado = bb["lo"] > 0 or bb["hi"] < 0
            ax.errorbar([j], [bb["media"]], yerr=[[bb["media"] - bb["lo"]], [bb["hi"] - bb["media"]]], fmt="o", ms=9, color=COLOR[a], mfc=COLOR[a] if lado else "white", mew=2, elinewidth=2, capsize=5, zorder=3)
            filas.append([t.replace("\n", " "), nm.replace("\n", " "), coma(bb["media"], 4), coma(bb["lo"], 4), coma(bb["hi"], 4), bb["n"], "sí" if lado else "no"])
        ax.axhline(0, color="#333333", lw=1); ax.set_xlim(-0.6, 1.6); ax.set_xticks([0, 1]); ax.set_xticklabels([f"{NOMBRE[B_]} −\n{NOMBRE[A_]}", f"{NOMBRE[D_]} −\n{NOMBRE[C_]}"], fontsize=11)
        ax.set_title(t, fontsize=13); ax.grid(axis="y", color=REJILLA, lw=0.8, zorder=0); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:.3f}".rstrip("0").rstrip(".").replace(".", SEP) if y else "0"))
    fig.text(0.5, 0.005, "punto relleno: el margen queda entero a un lado del cero · punto hueco: el margen cruza el cero", ha="center", fontsize=11, color="#555555")
    fig.tight_layout(rect=(0, 0.03, 1, 1)); hechos += guarda(fig, "fig6_1_da_y_quita", filas, ["medida", "diferencia", "media", "margen_bajo", "margen_alto", "partidas", "a un lado del cero"])
    # ── 8.1 lo que sabe frente a lo que usa (B) ──
    PAR = [("fruta salvaje (por partida)", ("rec_salvaje", "recogida"), ("rot_sabido", "se pudre en matorrales\nque conoce la aldea")),
           ("fruta del árbol dulce (por partida)", ("arbol_coge", "cogida"), ("arbol_perdida", "perdida")),
           ("valle visto el día 10", ("cada_una_10", "por cada una\n(media)"), ("aldea_10", "por la aldea\nentera"))]
    fig, axs = plt.subplots(1, 3, figsize=(13, 5.8)); filas = []
    for ax, (t, (k1, n1), (k2, n2)) in zip(axs, PAR):
        bs = [boot(ok([r[k] for r in por[B_]])) for k in (k1, k2)]
        ax.bar([0, 1], [b["media"] for b in bs], color=[COLOR[B_], "#b8b6b0"], width=0.7, zorder=3)
        ax.errorbar([0, 1], [b["media"] for b in bs], yerr=[[b["media"] - b["lo"] for b in bs], [b["hi"] - b["media"] for b in bs]], fmt="none", ecolor="#333333", elinewidth=1.4, capsize=3, zorder=4)
        ax.set_xticks([0, 1]); ax.set_xticklabels([n1, n2], fontsize=12); ax.set_title(t, fontsize=13); ax.grid(axis="y", color=REJILLA, lw=0.8, zorder=0)
        if k1 == "cada_una_10": ax.set_ylim(0, 1); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:.1f}".replace(".", SEP)))
        filas += [[t, n.replace("\n", " "), coma(b["media"], 3), coma(b["lo"], 3), coma(b["hi"], 3), b["n"]] for n, b in ((n1, bs[0]), (n2, bs[1]))]
    fig.suptitle(f"en la aldea de {NOMBRE[B_]}", fontsize=14, y=0.99); fig.tight_layout(); hechos += guarda(fig, "fig8_1_sabe_y_usa", filas, ["pareja", "barra", "media", "margen_bajo", "margen_alto", "partidas"])
    print("\n".join(hechos))
