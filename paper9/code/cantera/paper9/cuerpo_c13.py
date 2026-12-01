"""[P9] Prompt C13 (la curiosidad): la pieza v4. Clase hija de la del C11 (cuerpo_c11.RG69VP3, sin tocar; y por ella la del C7, la pieza v2) con cuatro
interruptores; con los cuatro apagados (y premio_fruto y aprende_mirar del C11 apagados), cada método llama al de siempre y la criatura es la del C7.
Todo solo de día (cuando existe la pieza v2 de ese turno, self._pz, mañana y tarde), salvo que la desilusión se sigue apagando de noche.
  UNO, v4_reparto (el reparto de la ilusión): el tamaño de la ilusión de cada opción de mirar es el de la v2 (G-SABER-PLACER, pieza_v2.placer) y no cambia; su
     reparto pasa a ser la mezcla de los de comer (F-HAMBRE), tener (R-CARENCIA) y dar (S-DAR), leídos de CV.REPARTO, pesados por
       c = lo que valdría comer una comida ahora, con lo que cree que le quita (dh(h) − dh(h − cree_comida(h)), como el alivio de F-HAMBRE; 0 si está harta),
       t = lo que valdría tenerla en la bolsa (lo sentido al tener, cuerpo_valle.py:2293: min(lo que falta, 1/n) con n = comidas_dos_dias),
       g = valor_dar (cuerpo_valle.py:2094) a la hermana, o a una vecina si la hermana ha muerto, × p (P_DAR, medido en el paso cero, medida_p_C13.json);
           con la petición de la hermana oída y activa (self.ayuda_oida), p = 1 ese turno,
     normalizada a uno; si c, t y g valen 0, el de la v2 (C5.REPARTO_CUR). COMO EL DUELO: la ilusión se parte en tres filas, una por dimensión
     (G-SABER-PLACER-CUERPO, -RECURSOS, -VINCULO), cada una entera a la suya: su suma es el tamaño de la v2. El peso y su alivio no cambian.
  DOS, premio_nuevo (lo nuevo que ve): el premio pequeño del C11, P-SABER-NUEVO, tal como estaba (cuerpo_c11.py).
  TRES, v4_encuentro (encontrar se siente): la primera vez que ve fruta en una casilla (un matorral con fruta, o el árbol dulce, que en el mundo es un matorral
     de zona «arbol»), sin contar los turnos 0 y 1, enciende en lo sentido (el mismo mecanismo: el mayor, a la mitad cada mirada) G-F-HAMBRE = c/2,
     G-R-CARENCIA = t/2 y S-DAR = g/2, con c, t y g de ese turno. La medicina y la bestia no cuentan.
  CUATRO, v4_desilusion: un viaje de mirar va de la decisión de ir a mirar a la decisión siguiente. Si en ese tiempo (del turno siguiente al de salir al de la
     decisión siguiente, incluido) no hubo ninguna primera vista de fruta, nace una pérdida de 0,25 × la ilusión que tenía la opción elegida al salir, con el
     reparto de esa ilusión (tres filas R-DESILUSION-<dimensión>). Se suman, con tope 0,15 en total (si la suma pasa, se escala entera a 0,15); se apagan a la
     mitad cada 400 turnos; están en todas las fotos. Las opciones de mirar llevan además su alivio imaginado, la pérdida entera × la confianza
     (G-DESILUSION-<dimensión>); la confianza = 0,7 ^ viajes vacíos seguidos. Con una primera vista de fruta (en viaje o fuera), la desilusión se quita entera
     ese turno y la racha vuelve a 0 (y un viaje con alguna primera vista tampoco es vacío: la racha vuelve a 0).
LO QUE HE DECIDIDO YO (está en el informe): las filas del día solo de día (de noche no están en las fotos, aunque la desilusión siga apagándose); las primeras
vistas de noche o en los turnos 0 y 1 se apuntan como vistas (sin encender nada), como en el C11; un viaje que acaba en una decisión de noche se cierra igual.
LO QUE SE APUNTA (no cambia nada): v4_dec (cada decisión de mirar), v4_viajes (cada viaje), v4_hall (cada primera vista de fruta), v4_serie (cada 20 turnos:
la desilusión sumada y la racha) y v4_max (lo más alto de la desilusión sumada y de cada número de la pieza)."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8"))
for p_ in (AQUI, P8):
    if p_ not in sys.path: sys.path.insert(0, p_)
import cuerpo_c11 as C11
import cuerpo_rg69 as RZ
C7, CV, PV, P2 = C11.C7, C11.CV, C11.PV, C11.P2
KP = C7.KP; LOOK = C7.LOOK; NACER = C11.NACER
P_DAR = float(json.load(open(os.path.join(AQUI, "salida", "medida_p_C13.json"), encoding="utf-8"))["todos"]["dadas_entre_cogidas"])     # (Manel: p = 0,0105)
DES_K, DES_TOPE, DES_SEMI, CONF_B = 0.25, 0.15, 400.0, 0.7                     # (los del prompt C13)
DIM = ("CUERPO", "RECURSOS", "VINCULO"); EJE = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
ILU = tuple("G-SABER-PLACER-" + d for d in DIM); DES = tuple("R-DESILUSION-" + d for d in DIM); ALI = tuple("G-DESILUSION-" + d for d in DIM)
for n_, e in zip(ILU + DES + ALI, EJE * 3): CV.REPARTO.setdefault(n_, e)
CV.APETITIVAS.update(ILU + ALI)
FILAS_V4 = ILU + DES + ALI


class RG69VP4(C11.RG69VP3):
    def __init__(self, *a, v4_reparto=False, v4_encuentro=False, v4_desilusion=False, **k):
        super().__init__(*a, **k)
        self.v4_reparto = bool(v4_reparto); self.v4_encuentro = bool(v4_encuentro); self.v4_desilusion = bool(v4_desilusion)
        self.v4_on = self.v4_reparto or self.v4_encuentro or self.v4_desilusion or self.premio_nuevo
        self._v4 = None; self._v4_fruta = set(); self._v4_D = ([0.0, 0.0, 0.0], 0); self.v4_racha = 0; self._v4_viaje = None; self._v4_hall_t = []
        self.v4_dec = []; self.v4_viajes = []; self.v4_hall = []; self.v4_serie = []; self.v4_max = {"D": 0.0, "c": 0.0, "t": 0.0, "g": 0.0, "ilusion": 0.0, "alivio": 0.0}

    # ── la desilusión, apagada hasta t ──
    def v4_D(self, t):
        v, t0 = self._v4_D; f = 0.5 ** ((t - t0) / DES_SEMI); return [x * f for x in v]

    def v4_conf(self): return CONF_B ** self.v4_racha

    # ── c, t y g de este turno, y el reparto de la ilusión ──
    def _v4_ctg(self):
        h = float(self.obs["yo"]["hambre"])
        c = 0.0 if h < RZ.HARTA else max(0.0, self.dh(h) - self.dh(h - self.cree_comida(h)))
        n = max(1.0, self.comidas_dos_dias()); antes = self.obs["bolsa"].count("comida"); t_ = min(max(0.0, (n - antes) / n), 1.0 / n)
        x = self.hermana if not self.pareja_muerta else next(iter(sorted(y for y in self.otras if y not in self.muertas)), None)
        pide = (not self.pareja_muerta) and self.ayuda_oida is not None
        g = (self.valor_dar(x, "comida") if x is not None else 0.0) * (1.0 if pide else P_DAR)
        s = c + t_ + g
        if s > 0:
            R = (CV.REPARTO["F-HAMBRE"], CV.REPARTO["R-CARENCIA"], CV.REPARTO["S-DAR"])
            w = tuple((c * R[0][i] + t_ * R[1][i] + g * R[2][i]) / s for i in range(3)); s_w = sum(w); w = tuple(x_ / s_w for x_ in w)
        else: w = tuple(CV.C5.REPARTO_CUR)
        manda = None if s <= 0 else ("comer", "tener", "dar")[max(range(3), key=lambda i: (c, t_, g)[i])]
        return {"c": c, "t": t_, "g": g, "pide": pide, "w": w, "manda": manda}

    def observa(self, obs):
        super().observa(obs)
        if not self.v4_on: return
        t = obs["turno"]; z = self._pz if (self._pz is not None and self._pz["t"] == t) else None
        nuevas = []
        for c in obs["casillas"]:
            m = c.get("matorral")
            if m and m.get("frutos") and tuple(c["pos"]) not in self._v4_fruta: self._v4_fruta.add(tuple(c["pos"])); nuevas.append(tuple(c["pos"]))
        self._v4 = self._v4_ctg() if z is not None else None
        if self._v4 is not None:
            for k in ("c", "t", "g"): self.v4_max[k] = max(self.v4_max[k], self._v4[k])
        if nuevas and t > NACER:
            self._v4_hall_t.append(t); dia = z is not None
            ev = [t, len(nuevas), dia]
            if dia and self.v4_encuentro:
                V = self._v4
                for fila, x in (("G-F-HAMBRE", V["c"]), ("G-R-CARENCIA", V["t"]), ("S-DAR", V["g"])): self._p3_pon(fila, 0.5 * x, t)
                ev += [round(0.5 * V["c"], 6), round(0.5 * V["t"], 6), round(0.5 * V["g"], 6)]
            if dia and self.v4_desilusion:
                ev += [round(sum(self.v4_D(t)), 6), self.v4_racha]; self._v4_D = ([0.0, 0.0, 0.0], t); self.v4_racha = 0
            self.v4_hall.append(ev)
        if t % 20 == 0: self.v4_serie.append([t, round(sum(self.v4_D(t)), 6), self.v4_racha])

    def actua(self, obs, info):
        acc = super().actua(obs, info)
        if not self.v4_on: return acc
        t = obs["turno"]
        if (self.ultima or {}).get("n_cand", 0) <= 0: return acc                 # (no ha decidido: sigue un destino o llama)
        V = self._v4_viaje
        if V is not None:                                                       # la decisión siguiente: el viaje se cierra
            hubo = any(V["t0"] < u <= t for u in self._v4_hall_t); vacio = not hubo
            self.v4_racha = self.v4_racha + 1 if vacio else 0
            nace = 0.0
            if vacio and self.v4_desilusion and V["il0"] > 0:
                D = self.v4_D(t); add = [DES_K * V["il0"] * V["w0"][i] for i in range(3)]; D = [D[i] + add[i] for i in range(3)]; s = sum(D)
                if s > DES_TOPE: D = [x * DES_TOPE / s for x in D]
                self._v4_D = (D, t); nace = sum(add); self.v4_max["D"] = max(self.v4_max["D"], sum(D))
            self.v4_viajes.append({"t0": V["t0"], "t1": t, "zona": V["zona"], "vacio": vacio, "il0": round(V["il0"], 6), "nace": round(nace, 6),
                                   "D_despues": round(sum(self.v4_D(t)), 6), "racha_despues": self.v4_racha})
            self._v4_viaje = None
        q = acc.get("que") if isinstance(acc, dict) else None
        z = self._pz if (self._pz is not None and self._pz["t"] == t) else None
        zona = None                                                             # (la opción elegida: el destino fijado este turno, como en el C11)
        if z is not None and self.dest is not None and self.dest.get("t0") == t and self.dest["acc"].get("que") in LOOK: zona = LOOK[self.dest["acc"]["que"]]
        elif z is not None and q in LOOK: zona = LOOK[q]
        if zona is not None and zona in z["mir"]:
            m = z["mir"][zona]; il0 = P2.placer(KP, z["mot"], m["nu"], z["am"], PV.mas_cerca_bestia(z["bpos"], z["pos0"], m["pos"]))
            V4 = self._v4 or self._v4_ctg(); w0 = V4["w"] if self.v4_reparto else tuple(CV.C5.REPARTO_CUR)
            self._v4_viaje = {"t0": t, "zona": zona, "il0": il0, "w0": w0}; self.v4_max["ilusion"] = max(self.v4_max["ilusion"], il0)
            D = self.v4_D(t)
            self.v4_dec.append({"t": t, "zona": zona, "c": round(V4["c"], 6), "t_": round(V4["t"], 6), "g": round(V4["g"], 6), "pide": V4["pide"], "manda": V4["manda"],
                                "w": [round(x, 6) for x in w0], "ilusion": round(il0, 6), "nu": round(m["nu"], 6), "mot": round(z["mot"], 6), "am": round(z["am"], 6),
                                "D": round(sum(D), 6), "racha": self.v4_racha, "conf": round(self.v4_conf(), 6)})
        return acc

    def _filas_orig(self, f):
        F = super()._filas_orig(f)
        if not self.v4_on: return F
        z = self._pz
        if self._pz_off or z is None or z["t"] != self.obs["turno"]: return F
        if self.v4_reparto and P2.PLACER in F and self._v4 is not None:
            pl = F.pop(P2.PLACER); w = self._v4["w"]
            for i, k in enumerate(ILU):
                if pl * w[i] > 0: F[k] = pl * w[i]
        if self.v4_desilusion:
            D = self.v4_D(self.obs["turno"])
            for i, k in enumerate(DES):
                if D[i] > 0: F[k] = D[i]
            if f.get("_mirar") is not None:
                cf = self.v4_conf()
                for i, k in enumerate(ALI):
                    if D[i] * cf > 0: F[k] = D[i] * cf
                self.v4_max["alivio"] = max(self.v4_max["alivio"], sum(D) * cf)
        return F
