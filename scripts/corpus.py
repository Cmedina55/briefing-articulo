"""Paso 2 del briefing: descarga el texto y los encabezados del top de la principal (y de las keywords que comparten su SERP)
y un fondo de artículos de otros temas del mismo sector para el TF-IDF.

Uso:
  python3 corpus.py CARPETA_DATOS --kw "principal" [--kw "secundaria con la misma SERP" ...]
                    --fondo "tema 1, tema 2, ..." [--serps DIR ...]

--fondo: 6 a 10 keywords de OTROS temas del mismo sector y del mismo tipo de página (guías), por ejemplo, en una
clínica dental, «brackets autoligables, carillas de porcelana, bruxismo…». Sin fondo el TF-IDF no distingue lo
propio del tema de lo propio del sector.

Salida: CARPETA_DATOS/corpus.json y CARPETA_DATOS/encabezados.txt (H1-H3 de cada página del top).
"""
import html, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse
import urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import Serps, SOCIALES

args = sys.argv[1:]
datos = args.pop(0)
kws, fondo_kw, dirs = [], [], []
i = 0
while i < len(args):
    if args[i] == "--kw":
        kws.append(args[i + 1]); i += 2
    elif args[i] == "--fondo":
        fondo_kw = [x.strip() for x in args[i + 1].split(",") if x.strip()]; i += 2
    elif args[i] == "--serps":
        dirs.append(args[i + 1]); i += 2
    else:
        sys.exit("Argumento no reconocido: " + args[i])
if not kws:
    sys.exit("Falta --kw")
if not fondo_kw:
    print("AVISO: sin --fondo el TF-IDF solo compara el top consigo mismo.")
os.makedirs(datos, exist_ok=True)
S = Serps(os.path.join(datos, "serps.json"), dirs)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36"}

top = []
for k in kws:
    for o in S.get(k)["organic"][:10]:
        u = o["link"]
        if not any(x in u for x in SOCIALES) and u not in top:
            top.append(u)
fondo = []
for k in fondo_kw:
    for o in S.get(k)["organic"][:10]:
        u = o["link"]
        if not any(x in u for x in SOCIALES) and "wikipedia" not in u and u not in fondo and u not in top:
            fondo.append(u)
            break


def get(u):
    try:
        h = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25).read().decode("utf-8", "ignore")
    except Exception as e:
        return {"url": u, "error": str(e)}
    h = re.sub(r"<script.*?</script>|<style.*?</style>|<nav.*?</nav>|<footer.*?</footer>|<header.*?</header>", " ", h, flags=re.S | re.I)
    heads = [(t.lower(), re.sub(r"<[^>]+>|\s+", " ", html.unescape(x)).strip()) for t, x in re.findall(r"<(h[1-4])[^>]*>(.*?)</\1>", h, re.S | re.I)]
    m = re.search(r"<(article|main)[^>]*>(.*?)</\1>", h, re.S | re.I)
    body = m.group(2) if m else h
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body))).strip()
    return {"url": u, "dominio": urlparse(u).netloc.replace("www.", ""), "headings": heads, "texto": text, "palabras": len(text.split())}


with ThreadPoolExecutor(8) as ex:
    res_top = list(ex.map(get, top))
    res_fondo = list(ex.map(get, fondo))
json.dump({"kws": kws, "top": res_top, "fondo": res_fondo}, open(os.path.join(datos, "corpus.json"), "w", encoding="utf-8"), ensure_ascii=False)
with open(os.path.join(datos, "encabezados.txt"), "w", encoding="utf-8") as f:
    for r in res_top:
        if "texto" not in r:
            continue
        f.write(f"## {r['dominio']} - {r['palabras']} palabras - {r['url']}\n")
        for t, x in r["headings"]:
            if t in ("h1", "h2", "h3") and x:
                f.write(f"   {t} {x[:120]}\n")
for r in res_top:
    print("TOP", r.get("dominio", r["url"])[:32].ljust(32), r.get("palabras", r.get("error")))
print("fondo:", sum(1 for r in res_fondo if "texto" in r), "de", len(res_fondo))
print("Encabezados en", os.path.join(datos, "encabezados.txt"))
S.guardar()
