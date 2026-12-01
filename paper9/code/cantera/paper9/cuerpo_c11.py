"""[P9] Prompt C11 (la curiosidad): la pieza v3, los dos premios de encontrar. Clase hija de la del C7 (cuerpo_c7.RG69VP, sin tocar) con tres interruptores;
con los tres apagados, cada método llama al de siempre y la criatura es la del C7. La pieza v2 no cambia: kp 0,2, kg 0,4, en todo, solo de día, la misma cautela.
Las tres cosas, solo de día (cuando existe la pieza de ese turno, self._pz) y con el (1 − amenaza) de la pieza; los dos premios van por el mecanismo de lo
sentido de la criatura (cuerpo_valle.py:2282-2294 y :2247-2251): entran en todas las fotos, bajan a la mitad cada mirada y, si se repiten, se queda la mayor.
  - premio_nuevo (el pequeño): en su observa, antes del de siempre, las casillas que ve por primera vez ese turno (las de obs["casillas"] que no están en
    self.vistas). «Nuevo de verdad»: cuántas son, en la unidad de pieza_v1.nuevo (sobre las (2r + 1)² casillas del cuadrado de la vista de esa parte del día;
    todas las nuevas, de cualquier terreno: el prompt dice «esas casillas»). Si hay alguna, siente P-SABER-NUEVO = kg × motivo × nuevo de verdad × (1 − amenaza),
    con el motivo y la amenaza de la pieza de ese turno. Reparto: el de la pieza (C5.REPARTO_CUR).
  - premio_fruto (el gordo): el turno en que ve por primera vez fruto en un matorral (bosque o salvaje) o en el árbol dulce (en el mundo, el árbol es un matorral
    de zona «arbol», valle/mundo.py:410) en una casilla donde no lo había visto con fruto, siente P-SABER-HALLAZGO = motivo × valor_fuente × (1 − amenaza), con la
    fuente de un matorral (valor_fuente("cajones"): cuerpo_valle.py:750 y RAD_FUENTES, :1773; también la fruta del árbol, que se coge de un matorral). Reparto:
    el de R-CARENCIA (0,15 · 0,7 · 0,15). Un matorral visto sin fruto no lo da; la medicina y la bestia no cuentan. Las casillas con fruto vistas se apuntan
    también de noche (sin premio), para que «por primera vez» sea de verdad.
  - aprende_mirar (lo que aprende): un viaje empieza cuando fija como destino una opción de ir a mirar (self.dest con «que» mirar_<zona>, el turno en que la elige)
    y acaba cuando lo suelta (self.dest deja de ser ese). Al acabar, en el cuaderno, «mirar:<zona>» · «valle», recursos = el terreno nuevo visto en el viaje (la
    suma del nuevo de verdad de sus turnos, del siguiente al de salir hasta el último) / el «nuevo» de la opción con la que salió, como mucho 1 (corrección
    de Manel), + el mayor premio gordo sentido
    en el viaje / la ilusión de esa opción (pieza_v2.placer, sin la creencia). Si ese «nuevo» o esa ilusión eran 0, no apunta. Origen «vivido», importancia 0.
    Al valorar una opción de ir a mirar, su placer (G-SABER-PLACER) es el de la v2 × lo que cree de esa zona. NACE CREYENDO 1: un recuerdo heredado (recursos 1,
    intensidad 1, que no se olvida: cultura_sin_olvido_v22, cuaderno_P7.py:61) por zona, y la creencia se lee sin el recuerdo neutro (cuaderno.creencia con
    con_neutro=False, como lee el radar sus cosas, cuerpo_valle.py:1808-1810): con solo el heredado, 1 exacto. El peso y su alivio no cambian.
CORRECCIÓN DE MANEL (antes del taller): lo que ve en los turnos 0 y 1 es lo que ve al nacer, y no cuenta como nuevo para ningún premio ni para ningún viaje
(se apunta como visto, igual que siempre).
Lo que se apunta para contar (no cambia nada): p3_ev, por turno con algo (turno, casillas nuevas, nuevo de verdad, premio pequeño, premio gordo, frutos nuevos);
p3_viajes, por viaje (zona, turnos, «nuevo» e ilusión de salida, terreno visto, premio gordo, lo apuntado, la creencia antes y después)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8"))
for p_ in (AQUI, P8):
    if p_ not in sys.path: sys.path.insert(0, p_)
import cuerpo_c7 as C7
CV, PV, P2 = C7.CV, C7.PV, C7.P2
KP = C7.KP; KG = 2 * KP; LOOK = C7.LOOK
PREMIO_NUEVO, PREMIO_FRUTO = "P-SABER-NUEVO", "P-SABER-HALLAZGO"
PREMIOS = (PREMIO_NUEVO, PREMIO_FRUTO)
CV.REPARTO.setdefault(PREMIO_NUEVO, tuple(CV.C5.REPARTO_CUR)); CV.REPARTO.setdefault(PREMIO_FRUTO, tuple(CV.REPARTO["R-CARENCIA"]))
CV.APETITIVAS.update(PREMIOS)
OBJ = "mirar:"
NACER = 1                                                                       # (Manel) los turnos 0 y 1: lo que ve al nacer


class RG69VP3(C7.RG69VP):
    def __init__(self, *a, premio_nuevo=False, premio_fruto=False, aprende_mirar=False, **k):
        super().__init__(*a, **k)
        self.premio_nuevo = bool(premio_nuevo); self.premio_fruto = bool(premio_fruto); self.aprende_mirar = bool(aprende_mirar)
        self.p3_on = self.premio_nuevo or self.premio_fruto or self.aprende_mirar
        self._p3_fruto = set(); self._p3_turno = None; self._p3_viaje = None; self._p3_cree = (None, None, {})
        self.p3_ev = []; self.p3_viajes = []; self.p3_cree_dia = []
        if self.aprende_mirar:
            for z in PV.ZONAS:
                r = {"dia": self.cuaderno.dia_actual(), "tick": None, "efecto": {d: (1.0 if d == "recursos" else 0.0) for d in CV.CU.DOMINIOS},
                     "importancia": {d: 0.0 for d in CV.CU.DOMINIOS}, "intensidad": 1.0, "creencia_antes": None, "al_menos": False, "origen": "heredado", "hecho": "ir a mirar " + z}
                self.cuaderno._obj(OBJ + z)["situaciones"].setdefault("valle", []).append(r)

    # ── lo que cree de cada zona (sin el neutro) ──
    def cree_mirar(self, zona):
        t = self.obs["turno"]; v = self.cuaderno.version
        if self._p3_cree[0] != t or self._p3_cree[1] != v: self._p3_cree = (t, v, {})
        C = self._p3_cree[2]
        if zona not in C: C[zona] = float((self.cuaderno.creencia(OBJ + zona, "valle", con_neutro=False) or {}).get("recursos", 0.0))
        return C[zona]

    def _p3_pon(self, fila, v, t):
        if v <= 0: return
        v0 = self.sentido.get(fila); v0 = v0[0] * 0.5 ** ((t - v0[1]) / CV.T["mirada"]) if v0 else 0.0
        self.sentido[fila] = (max(v0, v), t)

    def observa(self, obs):
        if not self.p3_on: return super().observa(obs)
        t = obs["turno"]; pos = tuple(obs["yo"]["pos"])
        nuevas = {tuple(c["pos"]) for c in obs["casillas"] if tuple(c["pos"]) not in self.vistas}
        if pos not in self.vistas: nuevas.add(pos)
        r = int(C7.VPF.get(obs["fase"], C7.CR["vista"])); nv = len(nuevas) / float((2 * r + 1) ** 2)
        frutos = 0
        for c in obs["casillas"]:
            m = c.get("matorral")
            if m and m.get("frutos") and tuple(c["pos"]) not in self._p3_fruto: self._p3_fruto.add(tuple(c["pos"])); frutos += 1
        if t <= NACER: nv = 0.0; frutos = 0; nuevas = set()                        # (Manel, prompt C11) lo que ve en los turnos 0 y 1 es lo que ve al nacer: no es nuevo
        super().observa(obs)
        z = self._pz if (self._pz is not None and self._pz["t"] == t) else None
        peq = gor = 0.0
        if z is not None:
            if self.premio_nuevo and nv > 0: peq = KG * z["mot"] * nv * (1.0 - z["am"]); self._p3_pon(PREMIO_NUEVO, peq, t)
            if self.premio_fruto and frutos: gor = z["mot"] * self.valor_fuente(CV.CFG["fuentes_de_botin"]["comida_vista"]) * (1.0 - z["am"]); self._p3_pon(PREMIO_FRUTO, gor, t)
        V = self._p3_viaje
        if V is not None and t > V["t0"]: V["terreno"] += nv; V["gordo"] = max(V["gordo"], gor)
        if nuevas or peq or gor: self.p3_ev.append([t, len(nuevas), round(nv, 5), round(peq, 6), round(gor, 6), frutos])

    def _p3_cierra(self, t):
        V = self._p3_viaje; self._p3_viaje = None
        V["fin"] = t; z_ = V["zona"]; antes = self.cuaderno.creencia(OBJ + z_, "valle", con_neutro=False) if self.aprende_mirar else None
        if self.aprende_mirar and V["nu0"] > 0 and V["il0"] > 0:
            ef = min(1.0, V["terreno"] / V["nu0"]) + V["gordo"] / V["il0"]         # (Manel, prompt C11) la parte del terreno, como mucho 1
            self.cuaderno.apunta(OBJ + z_, "valle", {"recursos": ef}, {}, tick=t)["origen"] = "vivido"; V["apunta"] = ef
        else: V["apunta"] = None
        V["cree_antes"] = (antes or {}).get("recursos"); V["cree_despues"] = (self.cuaderno.creencia(OBJ + z_, "valle", con_neutro=False) or {}).get("recursos") if self.aprende_mirar else None
        self.p3_viajes.append({k: (round(x, 6) if isinstance(x, float) else x) for k, x in V.items()})

    def actua(self, obs, info):
        acc = super().actua(obs, info)
        if not self.p3_on: return acc
        t = obs["turno"]; d = self.dest
        if self._p3_viaje is not None and (d is None or d.get("t0") != self._p3_viaje["t0"]): self._p3_cierra(t)
        if self._p3_viaje is None and d is not None and d.get("t0") == t and d["acc"].get("que") in LOOK:
            zona = LOOK[d["acc"]["que"]]; z = self._pz if (self._pz is not None and self._pz["t"] == t) else None; m = (z or {}).get("mir", {}).get(zona)
            nu0 = m["nu"] if m else 0.0; il0 = P2.placer(KP, z["mot"], nu0, z["am"], PV.mas_cerca_bestia(z["bpos"], z["pos0"], m["pos"])) if m else 0.0
            self._p3_viaje = {"t0": t, "zona": zona, "nu0": nu0, "il0": il0, "terreno": 0.0, "gordo": 0.0}
        return acc

    def _filas_orig(self, f):
        F = super()._filas_orig(f)
        if self.aprende_mirar and f.get("_mirar") is not None and P2.PLACER in F:
            v = F[P2.PLACER] * self.cree_mirar(f["_mirar"])
            if v > 0: F[P2.PLACER] = v
            else: F.pop(P2.PLACER)
        return F
