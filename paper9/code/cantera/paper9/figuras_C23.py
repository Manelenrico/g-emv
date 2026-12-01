"""[P9] Prompt C23, parte tres: las figuras de datos 4.1, 5.1, 6.1 y 8.1 del nueve en las dos lenguas. Los rótulos salen de rotulos_figuras_paper9.csv (clave,
español, inglés; «\\n» es un salto de línea). El dibujo es el de figuras_C19.py (4.1, 6.1, 8.1) y figura5_1_C20.py (5.1), copiado aquí con los rótulos leídos del
fichero; los datos y el estilo se importan de figuras_C19 sin tocarlo (F.una, F.guarda no: aquí se guarda con el sufijo de la lengua). En inglés, punto decimal
en los ejes. No toca figuras_C19.py, figura5_1_C20.py ni figuras_C21.py.
   python3 figuras_C23.py <carpeta_es> <carpeta_en>
   (las españolas, a una carpeta aparte para compararlas byte a byte con figuras_v2/; las inglesas, a figuras_v2/: _en.png y _en.pdf, sin .csv)"""
import csv, os, sys
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
SALIDAS = sys.argv[1:3]; sys.argv = sys.argv[:1]
import figuras_C19 as F
S0, plt, boot, REJILLA, COLOR = F.S0, F.plt, F.boot, F.REJILLA, F.COLOR
A_, B_, C_, D_, JUG, MUNDOS, SEM = F.A_, F.B_, F.C_, F.D_, F.JUG, F.MUNDOS, F.SEM
ok = F.ok
ROT = {f["clave"]: {"es": f["español"].replace("\\n", "\n"), "en": f["inglés"].replace("\\n", "\n")}
       for f in csv.DictReader(open(os.path.join(AQUI, "rotulos_figuras_paper9.csv"), encoding="utf-8"))}


def guarda(fig, carpeta, nom, lg, filas=None, cab=None):
    os.makedirs(carpeta, exist_ok=True)
    for ext in ("png", "pdf"): fig.savefig(os.path.join(carpeta, f"{nom}_{lg}.{ext}"), dpi=F.DPI)
    if lg == "es":
        with open(os.path.join(carpeta, f"{nom}_es.csv"), "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow(cab); w.writerows(filas)
    plt.close(fig)


def dibuja(R, lg, carpeta):
    T = lambda k: ROT[k][lg]; SEP = "," if lg == "es" else "."
    coma = lambda x, n=3: "" if x is None else f"{x:.{n}f}".replace(".", SEP)
    NOMBRE = {v: T(k) for v, k in ((A_, "A"), (B_, "B"), (C_, "C"), (D_, "D"))}
    G = {(r["v"], r["mu"], r["s"]): r for r in R}; por = {v: [r for r in R if r["v"] == v] for v in JUG}
    def par(a, b, k): return [G[(a, mu, s)][k] - G[(b, mu, s)][k] for mu in MUNDOS for s in SEM if G[(a, mu, s)][k] is not None and G[(b, mu, s)][k] is not None]
    S0.estilo()
    # ── 4.1 (figuras_C19) ──
    fig, ax = plt.subplots(figsize=(11, 5.8)); filas = []
    for v in JUG:
        B = [boot(ok([r["vista"][k] for r in por[v]])) for k in range(40)]; x = list(range(1, 41))
        ax.plot(x, [b["media"] for b in B], color=COLOR[v], lw=2.2, label=NOMBRE[v], zorder=3)
        ax.fill_between(x, [b["lo"] for b in B], [b["hi"] for b in B], color=COLOR[v], alpha=0.22, lw=0, zorder=2)
        filas += [[NOMBRE[v], k + 1, coma(b["media"], 4), coma(b["lo"], 4), coma(b["hi"], 4), b["n"]] for k, b in enumerate(B)]
    ax.set_xlabel(T("dia")); ax.set_ylabel(T("eje_valle")); ax.set_xlim(1, 40); ax.set_ylim(0, 1); ax.grid(axis="y", color=REJILLA, lw=0.8, zorder=0)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:.1f}".replace(".", SEP))); ax.legend(frameon=False, fontsize=13, loc="lower right")
    fig.tight_layout(); guarda(fig, carpeta, "fig4_1_valle_visto", lg, filas, ["criatura", "día", "media", "margen_bajo", "margen_alto", "partidas"])
    # ── 5.1 (figura5_1_C20) ──
    fig = plt.figure(figsize=(13, 5.8)); gs = fig.add_gridspec(1, 3, width_ratios=[2.4, 1, 1], wspace=0.45); ax = fig.add_subplot(gs[0]); filas = []
    D = []
    for k in range(40):
        L = [G[(B_, mu, s)]["feliz"][k] - G[(A_, mu, s)]["feliz"][k] for mu in MUNDOS for s in SEM if G[(B_, mu, s)]["feliz"][k] is not None and G[(A_, mu, s)]["feliz"][k] is not None]
        D.append(boot(L))
    x = list(range(1, 41))
    ax.axhline(0, color="#333333", lw=1, zorder=2)
    ax.plot(x, [b["media"] for b in D], color=COLOR[B_], lw=2.2, zorder=3); ax.fill_between(x, [b["lo"] for b in D], [b["hi"] for b in D], color=COLOR[B_], alpha=0.22, lw=0, zorder=2)
    filas += [[f"felicidad de la aldea sin la pieza, {T('dif_BA')}", "", k + 1, coma(b["media"], 4), coma(b["lo"], 4), coma(b["hi"], 4), b["n"]] for k, b in enumerate(D)]
    ax.set_xlabel(T("dia")); ax.set_ylabel(f"{T('eje_feliz')}\n{T('dif_BA')}"); ax.set_xlim(1, 40); ax.grid(axis="y", color=REJILLA, lw=0.8, zorder=0)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:.2f}".replace(".", SEP) if abs(y) > 1e-12 else "0"))
    for i, k in enumerate(("dano", "noches")):
        t = T(k); a2 = fig.add_subplot(gs[1 + i]); bs = [boot([r[k] for r in por[v]]) for v in (A_, B_)]
        a2.bar([0, 1], [b["media"] for b in bs], color=[COLOR[A_], COLOR[B_]], width=0.7, zorder=3)
        a2.errorbar([0, 1], [b["media"] for b in bs], yerr=[[b["media"] - b["lo"] for b in bs], [b["hi"] - b["media"] for b in bs]], fmt="none", ecolor="#333333", elinewidth=1.4, capsize=3, zorder=4)
        a2.set_xticks([0, 1]); a2.set_xticklabels([NOMBRE[A_], NOMBRE[B_]], rotation=20, ha="right"); a2.set_title(t, fontsize=13); a2.grid(axis="y", color=REJILLA, lw=0.8, zorder=0)
        filas += [[t.replace("\n", " "), NOMBRE[v], "", coma(b["media"], 2), coma(b["lo"], 2), coma(b["hi"], 2), b["n"]] for v, b in zip((A_, B_), bs)]
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.2, top=0.9); guarda(fig, carpeta, "fig5_1_coste", lg, filas, ["medida", "criatura", "día", "media", "margen_bajo", "margen_alto", "partidas"])
    # ── 6.1 (figuras_C19) ──
    dif = [T("eje61_BA"), T("eje61_DC")]                     # (los rótulos del eje x de la 6.1, con sus saltos de línea)
    fig, axs = plt.subplots(2, 3, figsize=(13, 7.2)); filas = []
    for ax, k in zip(axs.flat, ("vista_10", "vista_40", "feliz_sin", "bal_cuerpo", "bal_recursos", "bal_vinculo")):
        t = T(k)
        for j, (a, b, nm) in enumerate(((B_, A_, dif[0]), (D_, C_, dif[1]))):
            bb = boot(par(a, b, k)); lado = bb["lo"] > 0 or bb["hi"] < 0
            ax.errorbar([j], [bb["media"]], yerr=[[bb["media"] - bb["lo"]], [bb["hi"] - bb["media"]]], fmt="o", ms=9, color=COLOR[a], mfc=COLOR[a] if lado else "white", mew=2, elinewidth=2, capsize=5, zorder=3)
            filas.append([t.replace("\n", " "), nm.replace("\n", " "), coma(bb["media"], 4), coma(bb["lo"], 4), coma(bb["hi"], 4), bb["n"], "sí" if lado else "no"])
        ax.axhline(0, color="#333333", lw=1); ax.set_xlim(-0.6, 1.6); ax.set_xticks([0, 1]); ax.set_xticklabels(dif, fontsize=11)
        ax.set_title(t, fontsize=13); ax.grid(axis="y", color=REJILLA, lw=0.8, zorder=0); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:.3f}".rstrip("0").rstrip(".").replace(".", SEP) if y else "0"))
    fig.text(0.5, 0.005, T("nota_puntos"), ha="center", fontsize=11, color="#555555")
    fig.tight_layout(rect=(0, 0.03, 1, 1)); guarda(fig, carpeta, "fig6_1_da_y_quita", lg, filas, ["medida", "diferencia", "media", "margen_bajo", "margen_alto", "partidas", "a un lado del cero"])
    # ── 8.1 (figuras_C19) ──
    PAR = [("fruta_salvaje", ("rec_salvaje", "recogida"), ("rot_sabido", "rot")), ("fruta_arbol", ("arbol_coge", "cogida"), ("arbol_perdida", "perdida")),
           ("valle_10", ("cada_una_10", "cada_una"), ("aldea_10", "aldea_entera"))]
    fig, axs = plt.subplots(1, 3, figsize=(13, 5.8)); filas = []
    for ax, (kt, (k1, c1), (k2, c2)) in zip(axs, PAR):
        t, n1, n2 = T(kt), T(c1), T(c2); bs = [boot(ok([r[k] for r in por[B_]])) for k in (k1, k2)]
        ax.bar([0, 1], [b["media"] for b in bs], color=[COLOR[B_], "#b8b6b0"], width=0.7, zorder=3)
        ax.errorbar([0, 1], [b["media"] for b in bs], yerr=[[b["media"] - b["lo"] for b in bs], [b["hi"] - b["media"] for b in bs]], fmt="none", ecolor="#333333", elinewidth=1.4, capsize=3, zorder=4)
        ax.set_xticks([0, 1]); ax.set_xticklabels([n1, n2], fontsize=12); ax.set_title(t, fontsize=13); ax.grid(axis="y", color=REJILLA, lw=0.8, zorder=0)
        if k1 == "cada_una_10": ax.set_ylim(0, 1); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:.1f}".replace(".", SEP)))
        filas += [[t, n.replace("\n", " "), coma(b["media"], 3), coma(b["lo"], 3), coma(b["hi"], 3), b["n"]] for n, b in ((n1, bs[0]), (n2, bs[1]))]
    fig.suptitle(T("aldea_de"), fontsize=14, y=0.99); fig.tight_layout(); guarda(fig, carpeta, "fig8_1_sabe_y_usa", lg, filas, ["pareja", "barra", "media", "margen_bajo", "margen_alto", "partidas"])


if __name__ == "__main__":
    with Pool(8) as p: R = p.map(F.una, [(v, mu, s) for v in JUG for mu in MUNDOS for s in SEM])
    for lg, carpeta in zip(("es", "en"), SALIDAS): dibuja(R, lg, carpeta)
