"""Figura 3.1 del nueve: la pieza y sus dos polos (esquema, no datos).

Uso: python3 fig3_1_pieza.py [carpeta_de_salida]
Guarda fig3_1_pieza_es.png y fig3_1_pieza_es.pdf a 300 ppp. Sin carpeta, en la actual.
Los largos de las barras son de ejemplo: no salen de ninguna partida.
"""
import os
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

PERDIDA = "#d1742a"   # lo que pesa
ALIVIO = "#8fcdb9"    # el peso que deja de estar
ILUSION = "#1f8a70"   # lo que ilusiona
TINTA = "#1c1c1c"
GRIS = "#6b6b6b"
MARCO = "#c9c9c9"

plt.rcParams["font.family"] = "DejaVu Sans"
fig = plt.figure(figsize=(13, 9.2), dpi=300)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 130); ax.set_ylim(0, 92); ax.axis("off")

def caja(x, y, w, h):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.6", fc="white", ec=MARCO, lw=1.6))

def barra(x, y, largo, color, texto, hueco=False):
    ax.add_patch(Rectangle((x, y), largo, 5.2, fc="white" if hueco else color, ec=color, lw=2.2, hatch="////" if hueco else None))
    ax.text(x + largo + 1.6, y + 2.6, texto, va="center", ha="left", fontsize=21, color=TINTA)

U = 22  # largo del peso entero

# arriba: lo que siente
caja(4, 66, 122, 22)
ax.text(8, 83.5, "Lo que siente, de día", fontsize=26, weight="bold", color=TINTA, va="center")
barra(8, 71.5, U, PERDIDA, "el peso de no saber: lo lleva encima haga lo que haga")

# abajo: lo que imagina
caja(4, 6, 122, 56)
ax.text(8, 57, "Lo que imagina al decidir", fontsize=26, weight="bold", color=TINTA, va="center")

ax.text(8, 49.5, "cualquier otro camino", fontsize=23, color=GRIS, va="center", style="italic")
barra(8, 41.5, U, PERDIDA, "el peso sigue igual")

ax.plot([8, 122], [37, 37], color=MARCO, lw=1.2)

ax.text(8, 32.5, "ir a mirar", fontsize=23, color=GRIS, va="center", style="italic")
barra(8, 24.5, U * 0.2, PERDIDA, "")
barra(8 + U * 0.2, 24.5, U * 0.8, PERDIDA, "el peso es menor…", hueco=True)
barra(8, 17.0, U * 0.8, ALIVIO, "…y lo que deja de pesar es un alivio")
barra(8, 9.5, U * 1.6, ILUSION, "la ilusión por lo nuevo que vería: vale el doble")

salida = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(salida, exist_ok=True)
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(salida, f"fig3_1_pieza_es.{ext}"), dpi=300, facecolor="white")
print("hecho:", salida)
