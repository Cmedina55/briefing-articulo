"""Fase 8: verifica el artículo publicado en vivo.

Uso:
  python3 verificar_live.py URL [--kw "principal"] [--h2 N] [--title "…"] [--meta "…"]

Comprueba: código 200; sin noindex; canonical a sí misma; un solo H1; número de H2; sin shortcodes sin procesar;
imágenes del contenido con alt; title y meta description (iguales a los esperados, si se pasan); og:image.
Para saltar la caché, añade a la URL un parámetro (?v=123).
"""
import html, re, sys, urllib.error, urllib.request
from urllib.parse import urlparse

args = sys.argv[1:]
if not args:
    sys.exit(__doc__)
url = args.pop(0)
v = {}
while args:
    k = args.pop(0)
    v[k.lstrip("-")] = args.pop(0)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36"}
out = []
F = lambda m: out.append("FALLO " + m)
A = lambda m: out.append("AVISO " + m)
try:
    r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30)
    code, h = r.status, r.read().decode("utf-8", "ignore")
except urllib.error.HTTPError as e:
    sys.exit(f"FALLO código {e.code}")
print("Código:", code)
txt = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
meta = lambda n: (re.search(r'<meta[^>]+(?:name|property)=["\']' + n + r'["\'][^>]*content=["\']([^"\']*)', h, re.I)
                  or re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*(?:name|property)=["\']' + n, h, re.I))
title = txt((re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I) or [None, ""])[1])
desc = html.unescape(meta("description").group(1)) if meta("description") else ""
robots = meta("robots").group(1) if meta("robots") else ""
canon = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', h, re.I)
ogimg = meta("og:image")
h1 = [txt(x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)]
h2 = [txt(x) for x in re.findall(r"<h2[^>]*>(.*?)</h2>", h, re.S | re.I)]
print("Title:", title)
print("Meta:", desc)
print("H1:", h1)
print(f"H2 ({len(h2)}):")
for x in h2:
    print("   ", x)
if "noindex" in robots.lower():
    F("noindex en meta robots")
if not canon:
    A("Sin canonical")
elif urlparse(canon.group(1)).path.rstrip("/") != urlparse(url).path.rstrip("/"):
    F(f"Canonical a otra URL: {canon.group(1)}")
if len(h1) != 1:
    F(f"{len(h1)} H1 en la página")
if v.get("h2") and len(h2) < int(v["h2"]):
    F(f"Se esperaban al menos {v['h2']} H2 y hay {len(h2)} (cuenta también los del tema: barra lateral, pie)")
cuerpo = re.search(r"<(article|main)[^>]*>(.*?)</\1>", h, re.S | re.I)
cuerpo = cuerpo.group(2) if cuerpo else h
crudos = re.findall(r"\[/?su_[a-z_]+[^\]]*\]", txt(cuerpo))
if crudos:
    F("Shortcodes sin procesar: " + ", ".join(crudos[:5]))
for img in re.findall(r"<img[^>]+>", cuerpo):
    alt = re.search(r'alt=["\']([^"\']*)', img)
    if not alt or not alt.group(1).strip():
        src = re.search(r'src=["\']([^"\']+)', img)
        A("Imagen sin alt: " + (src.group(1)[-60:] if src else img[:60]))
if v.get("title") and v["title"] != title:
    F(f"Title distinto del esperado: «{title}»")
if v.get("meta") and v["meta"] != desc:
    F(f"Meta distinta de la esperada: «{desc}»")
if len(title) > 65:
    A(f"Title de {len(title)} caracteres")
if not desc:
    F("Sin meta description")
if not ogimg:
    A("Sin og:image")
if v.get("kw") and v["kw"].lower() not in (title + " " + " ".join(h1)).lower():
    A("La keyword no está en el title ni en el H1")
if "·" in title + desc + " ".join(h1 + h2):
    F("Punto medio «·» en title, meta o encabezados")
print()
print("\n".join(out) if out else "Sin incidencias")
fallos = sum(1 for o in out if o.startswith("FALLO"))
print(f"\n{fallos} FALLO")
sys.exit(1 if fallos else 0)
