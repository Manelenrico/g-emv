"""[P9] Prompt C15 (la curiosidad): la v4 corregida, el alivio mira lo que queda por ver. Clase hija de la del C13 (cuerpo_c13.RG69VP4, sin tocar) con un
interruptor nuevo, v5_alivio; apagado, cada método llama al de siempre y la criatura es la del C13.
LA CORRECCIÓN, y nada más cambia: en la foto de una opción de mirar, el alivio de la desilusión (G-DESILUSION-<dimensión>) deja de ser la desilusión × la
confianza en todas por igual y pasa a ser la desilusión × la confianza × la misma fracción que la v2 aplica al peso en esa opción: el alivio del peso de esa
opción dividido por el peso de ese turno.
  - El peso de ese turno es el de la pieza v2 (self._pz["pa"] = pieza_v2.peso: kp × motivo × N × (1 − amenaza)), el que va en la foto de ahora y en las demás.
  - El peso de la foto de esa opción, como lo pone cuerpo_c7.py:93-97 (pieza_v2.peso_mirar, con el nuevo y la cautela de esa foto).
  - El alivio del peso, como lo rehace la criatura con toda pérdida (cuerpo_valle.py:2229-2236): el peso de ahora − el de la foto, si es mayor que 1e-9; si no, 0.
  - La fracción es ese alivio / el peso de ese turno; si el peso de ese turno es 0, la fracción es 0. Queda entre 0 y 1: es nuevo / N sin la cautela, 0 con
    ella o con el nuevo a 0.
Todo lo demás de la v4 queda igual (el reparto, el premio pequeño, lo que enciende encontrar, cómo nace la desilusión, su tamaño, el tope, cómo se apaga, la
confianza y cuándo se quita)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
if AQUI not in sys.path: sys.path.insert(0, AQUI)
import cuerpo_c13 as C13
C7, CV, PV, P2 = C13.C7, C13.CV, C13.PV, C13.P2
KP = C13.KP; ALI = C13.ALI


class RG69VP5(C13.RG69VP4):
    def __init__(self, *a, v5_alivio=False, **k):
        super().__init__(*a, **k)
        self.v5_alivio = bool(v5_alivio)

    def v5_fraccion(self, f):
        """la fracción que la v2 aplica al peso en la foto de esta opción de mirar: su alivio del peso / el peso de ese turno"""
        z = self._pz; pa = z["pa"]
        if pa <= 0: return 0.0
        m = f["_mirar"]; pf = tuple(f["pos"]); nu = PV.nuevo(self, m, pf, z["r"]) or 0.0; cerca = PV.mas_cerca_bestia(z["bpos"], z["pos0"], pf)
        p = P2.peso_mirar(KP, z["mot"], z["N"], nu, z["am"], cerca); g = pa - p
        return g / pa if g > 1e-9 else 0.0

    def _filas_orig(self, f):
        F = super()._filas_orig(f)
        if not (self.v5_alivio and self.v4_desilusion) or f.get("_mirar") is None: return F
        z = self._pz
        if self._pz_off or z is None or z["t"] != self.obs["turno"]: return F
        fr = self.v5_fraccion(f)
        for k in ALI:
            if k in F:
                v = F[k] * fr
                if v > 0: F[k] = v
                else: F.pop(k)
        return F
