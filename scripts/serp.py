"""Paso 1 del briefing: SERPs de la principal, sus secundarias y los artículos hermanos, y URLs en común entre ellas.

Uso:
  python3 serp.py CARPETA_DATOS [--serps DIR ...] "kw principal" "otra kw" ...

Imprime el top 10 de cada keyword (dominio y título), las preguntas relacionadas y una matriz de URLs en común.
Sirve para decidir si dos artículos del calendario son la misma intención (fusionar) o no.
Guarda las búsquedas nuevas en CARPETA_DATOS/serps.json.
"""
import os, sys
from urllib.parse import urlparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import Serps, urls

args = sys.argv[1:]
datos = args.pop(0)
dirs = []
while "--serps" in args:
    i = args.index("--serps"); dirs.append(args[i + 1]); del args[i:i + 2]
S = Serps(os.path.join(datos, "serps.json"), dirs)
kws = args
res = {k: S.get(k) for k in kws}
for k, s in res.items():
    print(f"== {k}")
    for o in s["organic"][:10]:
        print("   ", urlparse(o["link"]).netloc.replace("www.", "")[:26].ljust(26), (o.get("title") or "")[:90])
    paa = s.get("peopleAlsoAsk") or []
    if paa:
        print("    PAA:", "; ".join(paa[:6]))
print("\nURLs en común (de 10)")
w = max(len(k) for k in kws)
print(" " * (w + 2) + " ".join(f"{i + 1:>3}" for i in range(len(kws))))
for i, a in enumerate(kws):
    print(f"{i + 1}. {a:<{w}}" + " ".join(f"{len(urls(res[a]) & urls(res[b])):>3}" for b in kws))
S.guardar()
