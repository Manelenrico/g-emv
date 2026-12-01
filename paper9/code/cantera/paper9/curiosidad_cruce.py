"""[P9] Prompt C4: la fila nueva de curiosidad (el «cruce»), como funciones, sin tocar la criatura. Solo lee la criatura que se le pasa; no cambia nada de ella.

LA FILA NUEVA: tirón = k × hueco × motivo × (1 − amenaza) × (1 − g(d)).
  - amenaza: la de la fila del valle de hoy, la que la criatura tiene calculada en ese turno (c.amenaza5[0], cuerpo_valle.py:782-794);
  - g: la caída de la frontera del cinco (curiosidad.g_llamada, la de R-LLAMADA), importada como la usa la fila del valle (cuerpo_valle.py:796-800);
  - d: los pasos desde la casilla de llegada de la opción hasta la casilla pisable de zona salvaje no vista más cercana (BFS en las cuatro direcciones con
    el mapa de la criatura, M.pasa, como dist_a_frontera, cuerpo_valle.py:765-776, pero con fuentes solo en la zona salvaje no vista). Sin ninguna: 0;
  - hueco: la parte de las casillas pisables de la zona salvaje (c.celdas_de["salvaje"]) que la criatura no ha visto nunca (c.vistas), de 0 a 1;
  - motivo: el mayor de apuro y holgura, con las filas de la foto de ahora sin la fila de frontera vieja (ni su ganancia).
      V1 (con el motor, _compone tal cual): apuro = (término de recursos en d² − 1,35) / (4,75 − 1,35); holgura = (3,21 − d) / (3,21 − 1,42); recortados a 0-1.
          Los cuatro números los fija el prompt C4 (son los percentiles 10 y 90 del C3, salida/cuentas_C3.md, 3.1);
      V2 (con la suma): apuro = la pérdida neta de recursos de compone_sumas, y holgura = la d de la suma, pasadas a 0-1 con sus percentiles 10 y 90 en las
          decisiones de día de las diez partidas (percentiles_C4.py → salida/percentiles_C4.json).
  La fila entra con el nombre, el reparto y el signo de la vieja (R-CURIOSIDAD-FRONTERA: recursos, pérdida); su ganancia, G-R-CURIOSIDAD-FRONTERA, se rehace
  igual que la rehace la criatura (cuerpo_valle.py:2225-2236): lo que la foto alivia respecto de ahora, si es más de 1e-9.
V3 (control): la fila vieja de la regla general (cuerpo_valle.py:2199-2200: k × (1 − amenaza) × (1 − g(d a lo no visto)) × falta_saber) con un solo cambio:
  falta_saber cuenta solo los matorrales del bosque y salvajes de self.mat, no las plantas del huerto ni el árbol (cuerpo_valle.py:2316-2320)."""
import json, os, sys
from collections import deque
AQUI = os.path.dirname(os.path.abspath(__file__)); P8 = os.path.normpath(os.path.join(AQUI, "..", "..", "..", "..", "paper8", "code", "cantera", "paper8"))
if P8 not in sys.path: sys.path.insert(0, P8)
import cuerpo_valle as CV
from motor.model import DEFAULT_CONFIG as C
FRONT = CV.C5.FILA_FRONT; GFRONT = "G-" + FRONT
K_V = (0.1, 0.2, 0.4)
V1_APURO = (1.35, 4.75); V1_HOLGURA = (1.42, 3.21)                             # fijados en el prompt C4 (percentiles 10 y 90 del C3)
_PCT = os.path.join(AQUI, "salida", "percentiles_C4.json")
PCT = json.load(open(_PCT)) if os.path.exists(_PCT) else None
_DS = {}


def sin_frontera(F):
    return {k: v for k, v in F.items() if k not in (FRONT, GFRONT)}


def clip(x): return max(0.0, min(1.0, x))


def salvaje_no_vista(c):
    return [q for q in c.celdas_de.get("salvaje", []) if q not in c.vistas]


def hueco(c):
    S = c.celdas_de.get("salvaje", []); return (len(salvaje_no_vista(c)) / len(S)) if S else 0.0


def dist_salvaje(c):
    """BFS multi-fuente desde las casillas pisables de zona salvaje no vistas (como dist_a_frontera, con otras fuentes); guardado mientras no cambie lo visto"""
    k = (id(c), len(c.vistas))
    if k in _DS: return _DS[k]
    dist = {}; dq = deque()
    for q in salvaje_no_vista(c): dist[q] = 0; dq.append(q)
    while dq:
        p = dq.popleft(); d = dist[p] + 1
        for dx, dy in CV.DIRS.values():
            q = (p[0] + dx, p[1] + dy)
            if q in dist or not c.M.pasa(p, q): continue
            dist[q] = d; dq.append(q)
    if len(_DS) > 64: _DS.clear()
    _DS[k] = dist; return dist


def salvaje_mas_cercana(c, pos):
    """la casilla salvaje no vista más cercana andando desde pos (la meta del viaje de la sombra), con los pasos de la criatura (c._dist_a)"""
    D = c._dist_a(pos); S = [q for q in salvaje_no_vista(c) if q in D]
    return min(S, key=lambda q: (D[q], q)) if S else None


def motivo_motor(c, F0):
    st, d = c._compone(F0); pos = st.pR - st.nR; ten = st.pR + st.nR
    term = C.w_r_pos * (pos - C.r_pos_target) ** 2 + C.w_r_ten * (ten - C.r_ten_target) ** 2
    ap = clip((term - V1_APURO[0]) / (V1_APURO[1] - V1_APURO[0])); ho = clip((V1_HOLGURA[1] - d) / (V1_HOLGURA[1] - V1_HOLGURA[0]))
    return ap, ho, term, d


def motivo_suma(F0):
    su, ds = CV.compone_sumas(F0); x = su.nR - su.pR
    a0, a1 = PCT["V2_apuro_perdida_neta_recursos"]; h0, h1 = PCT["V2_holgura_d_suma"]
    return clip((x - a0) / (a1 - a0)), clip((h1 - ds) / (h1 - h0)), x, ds


def tiron(k, hu, mot, am, d):
    if d is None: return 0.0
    return k * hu * mot * (1.0 - am) * (1.0 - CV.C5.g_llamada(d))


def falta_saber_sin_plantas(c):
    dens = c.campo("matorral", "por_100_casillas") or 0.0; esp = dens / 100.0 * len(c.celdas_de.get("bosque", []))
    if esp <= 0: return 0.0
    n = sum(1 for m in c.mat.values() if m.get("zona") in ("bosque", "salvaje"))
    return max(0.0, 1.0 - n / esp)


def v3(k, c, pos, fs):
    d = c._front.get(pos)
    if not d: return 0.0                                                    # sin frontera alcanzable, o ya en ella (como frontera_M y la regla general)
    return k * (1.0 - c.amenaza5[0]) * (1.0 - CV.C5.g_llamada(d)) * fs


def con_fila(F, v, v_ahora):
    """las filas de una foto con la fila de frontera cambiada por v, y su ganancia rehecha frente a la de ahora"""
    G = dict(F); G[FRONT] = v; G.pop(GFRONT, None)
    if v_ahora - v > 1e-9: G[GFRONT] = v_ahora - v
    return G
