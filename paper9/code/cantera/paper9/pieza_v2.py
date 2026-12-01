"""[P9] Prompt C6: la pieza v2, el saber como recurso, con peso y placer, como funciones, sin tocar la criatura. Solo lee la criatura que se le pasa.

N = el mayor «nuevo» (pieza_v1.nuevo) entre las opciones de ir a mirar que existen ese turno (0 si no existe ninguna). Motivo y amenaza, los del C5.
(1) EL PESO, una pérdida: en la foto de ahora y en la de todas las opciones vale kp × motivo × N × (1 − amenaza); en la foto de una opción de ir a mirar,
    kp × motivo × (N − nuevo de esa opción) × (1 − amenaza). Su alivio, como lo rehace la criatura con toda pérdida de la foto de ahora
    (cuerpo_valle.py:2225-2236): la ganancia G-<fila> = lo que vale ahora − lo que vale en la foto, si es más de 1e-9.
(2) EL PLACER, una ganancia, solo en la foto de las opciones de ir a mirar: kg × motivo × nuevo de esa opción × (1 − amenaza), kg = 2 × kp.
La cautela: con la bestia a la vista, si la opción acaba más cerca de ella que la casilla de ahora, en esa opción el peso vale como en las demás (sin alivio)
y no hay placer. Las tres filas, con el reparto de la fila vieja (CV.C5.REPARTO_CUR, el de R-CURIOSIDAD-FRONTERA), leído, no copiado; se dan de alta en
CV.REPARTO (y las dos ganancias en CV.APETITIVAS) solo mientras se valora a la sombra (con), y se quitan después: la criatura nunca las ve."""
import os, sys
from contextlib import contextmanager
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8"))
if P8 not in sys.path: sys.path.insert(0, P8)
import cuerpo_valle as CV
PESO = "R-SABER-PESO"; G_PESO = "G-" + PESO; PLACER = "G-SABER-PLACER"
FILAS = (PESO, G_PESO, PLACER)
KP_V = (0.1, 0.2, 0.4)


@contextmanager
def con():
    assert not any(n in CV.REPARTO for n in FILAS)
    for n in FILAS: CV.REPARTO[n] = tuple(CV.C5.REPARTO_CUR)
    CV.APETITIVAS.update((G_PESO, PLACER))
    try: yield
    finally:
        for n in FILAS: CV.REPARTO.pop(n, None)
        CV.APETITIVAS.discard(G_PESO); CV.APETITIVAS.discard(PLACER)


def N_de(nu):
    """nu: zona -> «nuevo» de las opciones de ir a mirar que existen"""
    return max(nu.values()) if nu else 0.0


def peso(kp, mot, N, am): return kp * mot * N * (1.0 - am)


def peso_mirar(kp, mot, N, nu, am, cerca):
    return peso(kp, mot, N, am) if cerca else kp * mot * (N - nu) * (1.0 - am)


def placer(kp, mot, nu, am, cerca):
    return 0.0 if cerca or not nu else 2.0 * kp * mot * nu * (1.0 - am)


def filas(F, p, p_ahora, pl=0.0):
    """las filas de una foto con el peso p (y su alivio frente al de ahora) y el placer pl"""
    G = dict(F)
    if p > 0: G[PESO] = p
    if p_ahora - p > 1e-9: G[G_PESO] = p_ahora - p
    if pl > 0: G[PLACER] = pl
    return G
