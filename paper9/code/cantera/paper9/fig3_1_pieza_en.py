"""Figure 3.1 of paper nine, English labels: the piece and its two poles (a diagram, not data).

Usage: python3 fig3_1_pieza_en.py [output_folder]
Saves fig3_1_pieza_en.png and fig3_1_pieza_en.pdf at 300 dpi. Without a folder, in the current one.
Same drawing as fig3_1_pieza.py; only the labels change. The lengths of the bars are illustrative.
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

PERDIDA = "#d1742a"
ALIVIO = "#8fcdb9"
ILUSION = "#1f8a70"
TINTA = "#1c1c1c"
GRIS = "#6b6b6b"
MARCO = "#c9c9c9"
plt.rcParams["font.family"] = "DejaVu Sans"

fig = plt.figure(figsize=(13, 9.2), dpi=300)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 130)
ax.set_ylim(0, 92)
ax.axis("off")


def caja(x, y, w, h):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.6", fc="white", ec=MARCO, lw=1.6))


def barra(x, y, largo, color, texto, hueco=False):
    ax.add_patch(Rectangle((x, y), largo, 5.2, fc="white" if hueco else color, ec=color, lw=2.2,
                           hatch="////" if hueco else None))
    ax.text(x + largo + 1.6, y + 2.6, texto, va="center", ha="left", fontsize=21, color=TINTA)


U = 22
caja(4, 66, 122, 22)
ax.text(8, 83.5, "What it feels, by day", fontsize=26, weight="bold", color=TINTA, va="center")
barra(8, 71.5, U, PERDIDA, "the weight of not knowing: it carries it whatever it does")

caja(4, 6, 122, 56)
ax.text(8, 57, "What it imagines when deciding", fontsize=26, weight="bold", color=TINTA, va="center")
ax.text(8, 49.5, "any other path", fontsize=23, color=GRIS, va="center", style="italic")
barra(8, 41.5, U, PERDIDA, "the weight stays the same")
ax.plot([8, 122], [37, 37], color=MARCO, lw=1.2)
ax.text(8, 32.5, "going to look", fontsize=23, color=GRIS, va="center", style="italic")
barra(8, 24.5, U * 0.2, PERDIDA, "")
barra(8 + U * 0.2, 24.5, U * 0.8, PERDIDA, "the weight is smaller…", hueco=True)
barra(8, 17.0, U * 0.8, ALIVIO, "…and what stops weighing is a relief")
barra(8, 9.5, U * 1.6, ILUSION, "the hope of the new it would see: worth double")

salida = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(salida, exist_ok=True)
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(salida, f"fig3_1_pieza_en.{ext}"), dpi=300, facecolor="white")
print("done:", salida)
