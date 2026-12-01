"""[P9] Rehace las figuras de datos del nueve (4.1, 5.1, 6.1 y 8.1) desde los datos resumidos por partida (por_partida.json), sin las partidas
completas. Dibuja con figuras_C23.dibuja (el mismo programa que hizo las figuras del paper), importado sin tocar, en la lengua que se pida.
   python3 rehace_figuras.py <es|en> <carpeta de salida> [<por_partida.json>]
Sin el tercer argumento, lee ../../../data/paper9/figuras/por_partida.json (la ruta de la carpeta pública). En español escribe también los .csv."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
lg, sal = sys.argv[1], sys.argv[2]
fich = sys.argv[3] if len(sys.argv) > 3 else os.path.join(AQUI, "..", "..", "..", "data", "paper9", "figuras", "por_partida.json")
sys.argv = sys.argv[:1]
import figuras_C23 as F23

if __name__ == "__main__":
    R = json.load(open(fich, encoding="utf-8"))
    F23.dibuja(R, lg, sal)
    print(f"{len(R)} partidas; figuras en {sal}")
