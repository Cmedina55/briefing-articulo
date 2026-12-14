"""Fase 9: busca en un artículo publicado (o en un borrador local) frases que ya hablan del tema del artículo nuevo,
para enlazar sobre texto que ya existe.

Uso:
  python3 anchors.py URL_O_FICHERO "patrón|otro patrón" [--destino URL]

Imprime cada coincidencia con su contexto, si está en negrita y si ya lleva enlace. Con --destino avisa si el
artículo ya enlaza a esa URL. Elige la frase más cercana a la intención del destino y envuelve SOLO esa frase
con el enlace, sin cambiar ni una palabra. Si ninguna encaja, no hay enlace desde ese artículo.
"""
import html, os, re, sys, urllib.request

args = sys.argv[1:]
if len(args) < 2:
    sys.exit(__doc__)
origen, patron = args[0], args[1]
destino = args[args.index("--destino") + 1] if "--destino" in args else None
if os.path.exists(origen):
    h = open(origen, encoding="utf-8").read()
else:
    UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36"}
    h = urllib.request.urlopen(urllib.request.Request(origen, headers=UA), timeout=30).read().decode("utf-8", "ignore")
    m = re.search(r"<(article|main)[^>]*>(.*?)</\1>", h, re.S | re.I)
    h = m.group(2) if m else h
if destino:
    ya = destino.rstrip("/") in h
    print("Ya enlaza al destino:", "SÍ" if ya else "no")
rx = re.compile(patron, re.I)
n = 0
for tag, bloque in re.findall(r"<(p|li|td|h[23])[^>]*>(.*?)</\1>", h, re.S | re.I):
    plano = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", bloque))).strip()
    for m in rx.finditer(plano):
        n += 1
        a, b = max(0, m.start() - 80), min(len(plano), m.end() + 80)
        frag = re.escape(m.group(0))
        en_negrita = bool(re.search(r"<strong>[^<]*" + frag, bloque, re.I))
        con_enlace = bool(re.search(r"<a [^>]*>[^<]*(?:<strong>)?[^<]*" + frag, bloque, re.I))
        print(f"\n[{n}] <{tag}> «{m.group(0)}»" + ("  (negrita)" if en_negrita else "") + ("  (YA ENLAZADO)" if con_enlace else ""))
        print("    …" + plano[a:b] + "…")
if not n:
    print("Ninguna frase coincide: no se enlaza desde este artículo (no se añaden frases).")
