"""[P9] Prompt C16, paso 2: B y D siguen siendo las del C7. Rejuega con el lanzador del C7 (lanza_C7.una, importado sin tocar) la partida de B y la de D de la
semilla 30201, mundo normal, 40 días, en partidas_C16_puerta/, y las compara con las guardadas del taller C7 (partidas_C7/): el registro del mundo, las
criaturas y las muertes (lanza_experimento_v5.iguales) y, decisión a decisión, dec_C7.jsonl.gz entero.
   python3 puerta_C16.py -> salida/puerta_C16.json"""
import gzip, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.argv = sys.argv[:1]
import lanza_C7 as L7
CARP = os.path.join(AQUI, "partidas_C16_puerta")

def una(v):
    mu, s = "normal+sabores", 30201; r = L7.una((v, mu, s, L7.DIAS, CARP)); n = f"{v}_{mu}_s{s}_d{L7.DIAS}"
    d, dr = os.path.join(CARP, n), os.path.join(AQUI, "partidas_C7", n)
    a_ = gzip.open(os.path.join(d, "dec_C7.jsonl.gz"), "rt").read().split("\n"); b_ = gzip.open(os.path.join(dr, "dec_C7.jsonl.gz"), "rt").read().split("\n")
    k = next((i for i, (x, y) in enumerate(zip(a_, b_)) if x != y), None)
    return dict(L7.L5.iguales(d, dr), id=n, segundos=r.get("segundos"), dec_lineas=[len(a_) - 1, len(b_) - 1], dec_iguales=a_ == b_, dec_primera_distinta=k)

if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(2, maxtasksperchild=1) as p: R = p.map(una, [L7.B_, L7.D_])
    json.dump(R, open(os.path.join(AQUI, "salida", "puerta_C16.json"), "w"), ensure_ascii=False, indent=1, default=str)
    for r in R: print(json.dumps(r, ensure_ascii=False, default=str))
