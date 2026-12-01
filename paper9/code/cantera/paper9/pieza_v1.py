"""[P9] Prompt C5: la pieza v1, el placer de ir a mirar, como funciones, sin tocar la criatura. Solo lee la criatura que se le pasa.

LA FILA NUEVA (una ganancia, apetitiva), solo en la foto de las dos opciones de ir a mirar: k × nuevo × motivo × (1 − amenaza).
  - nuevo: las casillas pisables de esa zona (c.celdas_de[zona]) nunca vistas (no en c.vistas, en el turno de la decisión) que quedarían a la vista desde la
    casilla donde acaba la foto (f["pos"]), con la vista de esa parte del día (el cuadrado de radio r del mundo, valle/mundo.py:1118-1124 y :491-494),
    dividido por las casillas que caben en esa vista, (2r + 1)²; de 0 a 1;
  - motivo y amenaza: los del C4 (curiosidad_cruce.motivo_motor / motivo_suma, con las filas de la foto de ahora sin la fila vieja; c.amenaza5[0]);
  - la cautela: con la bestia a la vista, si la casilla donde acaba la foto queda más cerca de la bestia que la de ahora (la distancia de la amenaza,
    cuerpo_valle.py:788: la mayor de las dos diferencias), la fila vale 0 en esa opción.
  Reparto: la media de los de G-F-HAMBRE (el de F-HAMBRE, cuerpo_valle.py:2236), G-R-CARENCIA (el de R-CARENCIA) y S-DAR, leídos de CV.REPARTO, no copiados.
  V1r: el reparto de la fila vieja (C5.REPARTO_CUR, el de R-CURIOSIDAD-FRONTERA), como ganancia.
Las dos filas se dan de alta en CV.REPARTO y CV.APETITIVAS solo mientras se valora a la sombra (con), y se quitan después: la criatura nunca las ve."""
import os, sys
from contextlib import contextmanager
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8"))
if P8 not in sys.path: sys.path.insert(0, P8)
import cuerpo_valle as CV
FILA = "G-MIRAR"; FILA_R = "G-MIRAR-RECURSOS"
K_V = (0.2, 0.4, 0.8)
ZONAS = ("salvaje", "bosque")
_ZS = {}


def reparto_comida():
    R = [CV.REPARTO["F-HAMBRE"], CV.REPARTO["R-CARENCIA"], CV.REPARTO["S-DAR"]]
    return tuple(sum(r[i] for r in R) / 3.0 for i in range(3))


@contextmanager
def con():
    """las dos filas nuevas, de alta solo mientras dura la valoración a la sombra"""
    assert FILA not in CV.REPARTO and FILA_R not in CV.REPARTO
    CV.REPARTO[FILA] = reparto_comida(); CV.REPARTO[FILA_R] = tuple(CV.C5.REPARTO_CUR); CV.APETITIVAS.update((FILA, FILA_R))
    try: yield
    finally:
        CV.REPARTO.pop(FILA, None); CV.REPARTO.pop(FILA_R, None); CV.APETITIVAS.discard(FILA); CV.APETITIVAS.discard(FILA_R)


def mas_cercana(c, pos, zona):
    """la casilla pisable de la zona nunca vista más cercana andando desde pos, con los pasos de la criatura (c._dist_a), como el viaje del C4"""
    D = c._dist_a(pos); S = [q for q in c.celdas_de.get(zona, []) if q not in c.vistas and q in D]
    return min(S, key=lambda q: (D[q], q)) if S else None


def nuevo(c, zona, pos, r):
    if pos is None: return None
    Z = _ZS.get((id(c), zona))
    if Z is None: Z = _ZS[(id(c), zona)] = set(c.celdas_de.get(zona, []))
    n = 0
    for y in range(pos[1] - r, pos[1] + r + 1):
        for x in range(pos[0] - r, pos[0] + r + 1):
            q = (x, y)
            if q in Z and q not in c.vistas: n += 1
    return n / float((2 * r + 1) ** 2)


def cheb(a, b): return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


def mas_cerca_bestia(bestia, pos0, pos):
    return bestia is not None and pos is not None and cheb(pos, bestia) < cheb(pos0, bestia)


def fila(k, nu, mot, am, cerca):
    if cerca or not nu: return 0.0
    return k * nu * mot * (1.0 - am)
