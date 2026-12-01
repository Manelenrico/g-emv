"""[P9] Prompt C7 (taller pequeño): la pieza v2 en una criatura que juega. Clase hija de RG69r+voz (cuerpo_vr1.RG69V, sin tocar) con el interruptor
`pieza_v2`; con él apagado, cada método llama al de siempre y la criatura es la de siempre. La misma clase, con los interruptores de RG69r+voz, es B; con los
de S69+voz (la gemela que suma del ocho, la misma RG69V con sumas_v29), es D, y entonces el motivo es el de la suma (`pieza_suma`).
LA PIEZA, sin retocar: la del C6 (pieza_v2.py) en su variante W1 (B) o W2 (D), con kp = 0,2 y kg = 2 × kp; el mismo N, el mismo motivo (sin el peso dentro), la
misma cautela con la bestia y el reparto de la fila vieja. Lo que la sombra hacía a mano, aquí lo hace la criatura con lo suyo:
  - la fila vieja (R-CURIOSIDAD-FRONTERA, frontera_M) vale 0 y no se pone en ninguna foto, y la opción ir_frontera no existe (a ninguna hora);
  - SOLO DE DÍA (mañana y tarde, como la sombra; decisión de Manel, prompt C7): las dos opciones de ir a mirar, construidas como en el C5 (pieza_v1.mas_cercana,
    un «ir» hacia la casilla pisable nunca vista más cercana de esa zona; solo si su primer paso es un paso válido de ese turno, como las demás de ir), con
    que = «mirar_salvaje» o «mirar_bosque» (como el ir_frontera de la sombra, la foto no tiene ninguna promesa); y las filas de la pieza;
  - EN TODO (decisión de Manel, prompt C7): las filas de la pieza son filas de la criatura. El peso va en _filas_orig, antes del alivio, así que la foto de
    ahora lo lleva y la criatura rehace su alivio (G-R-SABER-PESO) como con toda pérdida (cuerpo_valle.py:2225-2236); decide, se expresa, llama y oye con ellas;
  - al empezar el turno (observa), con lo que ve: las opciones de ir a mirar que existen, su «nuevo» (pieza_v1.nuevo, desde la casilla donde acaba su foto,
    con la vista de esa parte del día), N, el motivo (curiosidad_cruce.motivo_motor o motivo_suma, con las filas de la foto de ahora, seis_ahora, sin la pieza),
    la amenaza (amenaza5) y dónde está la bestia (para la cautela)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8"))
for p_ in (AQUI, P8):
    if p_ not in sys.path: sys.path.insert(0, p_)
import cuerpo_valle as CV
import cuerpo_vr1 as ZV
import curiosidad_cruce as CC
import pieza_v1 as PV
import pieza_v2 as P2
KP = 0.2                                                                        # (el del C6, fijado por su regla)
LOOK = {"mirar_" + z: z for z in PV.ZONAS}
DIA_F = ("mañana", "tarde")
CR = CV.MUNDO_CFG["criaturas"]; VPF = CR.get("vista_por_fase") or {}
PIEZA = (P2.PESO, P2.G_PESO, P2.PLACER)
for n_ in (P2.PESO, P2.PLACER): CV.REPARTO.setdefault(n_, tuple(CV.C5.REPARTO_CUR))   # (el alivio, G-R-SABER-PESO, lo da de alta la criatura al rehacerlo)
CV.APETITIVAS.add(P2.PLACER)


class RG69VP(ZV.RG69V):
    def __init__(self, *a, pieza_v2=False, pieza_suma=False, **k):
        super().__init__(*a, **k)
        self.pieza_v2 = bool(pieza_v2); self.pieza_suma = bool(pieza_suma)
        self._pz = None; self._pz_val = None; self._pz_off = False; self._pz_zs = set()

    def actua(self, obs, info):
        if self.pieza_v2: self._pz_val = info.get("acciones_validas") or [{"accion": "quedarse"}]; self._pz = None
        return super().actua(obs, info)

    def observa(self, obs):
        super().observa(obs)
        if self.pieza_v2 and self._pz_val is not None: self._pz = self._pz_contexto(); self._pz_val = None

    def _pz_contexto(self):
        o = self.obs
        if o["fase"] not in DIA_F: return None
        pos0 = tuple(o["yo"]["pos"]); r = int(VPF.get(o["fase"], CR["vista"])); movs = {v["dir"] for v in self._pz_val if v["accion"] == "mover"}
        for z in PV.ZONAS:
            if (id(self), z) not in self._pz_zs: PV._ZS[(id(self), z)] = set(self.celdas_de.get(z, [])); self._pz_zs.add((id(self), z))
        mir = {}
        for z in PV.ZONAS:
            q = PV.mas_cercana(self, pos0, z)
            if q is None or q == pos0: continue
            a2 = {"accion": "ir", "que": "mirar_" + z, "destino": q}; cam = self.camina(pos0, a2)
            if not cam: continue
            dd = (cam[0][0] - pos0[0], cam[0][1] - pos0[1]); dr = next((k for k, v in CV.DIRS.items() if v == dd), None)
            if dr not in movs: continue
            a2["dir"] = dr; f = CV.Criatura.foto(self, a2); mir[z] = {"q": q, "pos": tuple(f["pos"]), "nu": PV.nuevo(self, z, tuple(f["pos"]), r) or 0.0}
        N = P2.N_de({z: m["nu"] for z, m in mir.items()})
        self._pz_off = True
        try: _, Fa = self.seis_ahora()
        finally: self._pz_off = False; self._F_ahora = (None, None)
        ap, ho = (CC.motivo_suma(Fa) if self.pieza_suma else CC.motivo_motor(self, Fa))[:2]; mot = max(ap, ho); am = float(self.amenaza5[0])
        return {"t": o["turno"], "pos0": pos0, "r": r, "mir": mir, "N": N, "ap": ap, "ho": ho, "mot": mot, "am": am,
                "bpos": tuple(self.bestia) if self.bestia is not None else None, "pa": P2.peso(KP, mot, N, am)}

    def candidatos_ir(self):
        out = super().candidatos_ir()
        if not self.pieza_v2: return out
        out = [c for c in out if c.get("que") != "ir_frontera"]
        z = self._pz
        if z is not None and z["t"] == self.obs["turno"]:
            for zn, m in z["mir"].items(): out.append({"accion": "ir", "que": "mirar_" + zn, "destino": m["q"]})
        return out

    def frontera_M(self, pos):
        return 0.0 if self.pieza_v2 else super().frontera_M(pos)

    def foto(self, acc, *a, **k):
        f = super().foto(acc, *a, **k)
        if self.pieza_v2 and acc.get("que") in LOOK: f = dict(f, _mirar=LOOK[acc["que"]])
        return f

    def _filas_orig(self, f):
        F = super()._filas_orig(f)
        if not self.pieza_v2: return F
        F.pop(CV.C5.FILA_FRONT, None)
        z = self._pz
        if self._pz_off or z is None or z["t"] != self.obs["turno"]: return F
        m = f.get("_mirar"); p, pl = z["pa"], 0.0
        if m is not None:
            pf = tuple(f["pos"]); nu = PV.nuevo(self, m, pf, z["r"]) or 0.0; cerca = PV.mas_cerca_bestia(z["bpos"], z["pos0"], pf)
            p = P2.peso_mirar(KP, z["mot"], z["N"], nu, z["am"], cerca); pl = P2.placer(KP, z["mot"], nu, z["am"], cerca)
        if p > 0: F[P2.PESO] = p
        if pl > 0: F[P2.PLACER] = pl
        return F
