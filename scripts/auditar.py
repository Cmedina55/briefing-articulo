"""Modo revisión, paso 2: auditoría de un artículo publicado frente al top y a sus consultas de Search Console.

Uso:
  python3 auditar.py URL_O_FICHERO --kw "principal" DATOS [--gsc DATOS/gsc.csv] [--tfidf DATOS/tfidf.json]
                     [--subtemas DATOS/subtemas.json] [--corpus DATOS/corpus.json] [--marca "Marca"] [--boton-forzado]

- URL_O_FICHERO: la URL publicada o el HTML del editor (mejor el del editor: tiene los shortcodes).
- gsc.csv: consultas de la URL con columnas query,clicks,impressions,position (export de Search Console).
- tfidf.json / corpus.json / subtemas.json: de corpus.py y analisis.py --json con la keyword principal.

Imprime: estructura actual (H1-H3), las comprobaciones de estilo de revisar.py, extensión frente al top,
subtemas del top que faltan, términos TF-IDF ausentes, consultas de GSC sin respuesta y una propuesta de decisión.
Guarda el resumen en DATOS/auditoria.json.
"""
import csv, json, os, re, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import comprobar, plano, nk

args = sys.argv[1:]


def opt(n, flag=False):
    if n in args:
        i = args.index(n)
        if flag:
            del args[i]
            return True
        v = args[i + 1]
        del args[i:i + 2]
        return v
    return False if flag else None


kw = opt("--kw"); gsc = opt("--gsc"); tfidf = opt("--tfidf"); subt = opt("--subtemas"); corpus = opt("--corpus")
marca = opt("--marca"); forzado = opt("--boton-forzado", True)
def quitar_div(h, rx, sustituto):
    """Quita los <div> cuya clase casa con rx, con sus divs anidados, y deja un sustituto."""
    while True:
        m = re.search(r'<div[^>]*class="[^"]*(?:' + rx + r')[^"]*"[^>]*>', h, re.I)
        if not m:
            return h
        nivel, i = 1, m.end()
        for t_ in re.finditer(r"<div\b|</div>", h[i:], re.I):
            nivel += 1 if t_.group(0).lower().startswith("<div") else -1
            if nivel == 0:
                fin = i + t_.end()
                break
        else:
            return h
        bloque = h[m.start():fin]
        h = h[:m.start()] + sustituto(bloque) + h[fin:]


def limpiar_tema(h):
    """En la página publicada: fuera caja de autor, compartir, relacionados y comentarios; las cajas de
    Shortcodes Ultimate (su-note, su-box) pasan a un marcador de caja, con botón si lo tenían."""
    for marca in ('id="comments"', 'class="comments', 'class="post-navigation', 'class="related'):
        i = h.find(marca)
        if i > 0:
            h = h[:h.rfind("<", 0, i)]
    h = quitar_div(h, r"author|share|social|breadcrumb", lambda b: " ")
    h = quitar_div(h, r"su-note|su-box", lambda b: '[su_note]<a class="button">caja</a>[/su_note]'
                   if "su-button" in b else "[su_note]caja[/su_note]")
    return h


if len(args) < 2 or not kw:
    sys.exit(__doc__)
origen, datos = args[0], args[1]
os.makedirs(datos, exist_ok=True)
if os.path.exists(origen):
    h = open(origen, encoding="utf-8").read()
else:
    UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36"}
    full = urllib.request.urlopen(urllib.request.Request(origen, headers=UA), timeout=30).read().decode("utf-8", "ignore")
    full = re.sub(r"<script.*?</script>|<style.*?</style>|<nav.*?</nav>|<footer.*?</footer>|<aside.*?</aside>", " ", full, flags=re.S | re.I)
    m = re.search(r"<article[^>]*>(.*?)</article>", full, re.S | re.I) or re.search(r"<main[^>]*>(.*?)</main>", full, re.S | re.I)
    h = m.group(1) if m else full
    h = limpiar_tema(h)
    if "<h1" not in h:
        t1 = re.search(r"<h1[^>]*>.*?</h1>", full, re.S | re.I)
        h = (t1.group(0) if t1 else "") + h

print("== Estructura actual")
for tg, x in re.findall(r"<(h[1-3])[^>]*>(.*?)</\1>", h, re.S | re.I):
    print("  " * (int(tg[1]) - 1) + tg.upper(), plano(x))

res, info = comprobar(h, kw=kw, marca=marca, boton_forzado=forzado)
texto = nk(plano(h))
resumen = {"url": origen, "kw": kw, "palabras": info["palabras"], "h2": info["h2"]}
print(f"\n== Estilo ({info['palabras']} palabras)")
for n, m in res:
    print(n, m)
resumen["estilo"] = {"fallos": [m for n, m in res if n == "FALLO"], "avisos": [m for n, m in res if n == "AVISO"]}

if tfidf:
    d = json.load(open(tfidf, encoding="utf-8"))
    med = d.get("mediana")
    if med:
        print(f"\n== Extensión: {info['palabras']} frente a la mediana del top {med} ({info['palabras'] / med:.1f}x)")
    falt = [t["termino"] for t in d["terminos"][:50] if nk(t["termino"]) not in texto]
    print("\n== Términos TF-IDF del top que no están:", ", ".join(falt) or "ninguno")
    resumen["tfidf_faltan"] = falt
    resumen["mediana_top"] = med

if subt:
    S = json.load(open(subt, encoding="utf-8"))
    cob = {}
    if corpus:
        c = json.load(open(corpus, encoding="utf-8"))
        top = [r for r in c["top"] if "texto" in r and r.get("palabras", 0) > 200]
        cob = {k: sum(1 for r in top if re.search(rx, r["texto"], re.I)) for k, rx in S.items()}
    print("\n== Subtemas")
    faltan = []
    for k, rx in S.items():
        esta = bool(re.search(rx, plano(h), re.I))
        if not esta and (not cob or cob[k] >= 0.4 * len(top)):
            faltan.append(k)
        print(f"  {'OK   ' if esta else 'FALTA'} {k}" + (f"  (top: {cob[k]} páginas)" if k in cob else ""))
    resumen["subtemas_faltan"] = faltan

if gsc:
    filas = list(csv.DictReader(open(gsc, encoding="utf-8")))
    sin = []
    stop = {"de", "la", "el", "en", "y", "a", "los", "las", "un", "una", "que", "por", "con", "para", "es", "se", "mi", "me"}
    for f in filas:
        q = nk(f["query"])
        ws = [w for w in re.findall(r"\w+", q) if w not in stop and len(w) > 2]
        if ws and sum(1 for w in ws if w in texto) / len(ws) < 0.75:
            sin.append(f)
    sin.sort(key=lambda f: -float(f.get("impressions") or 0))
    print(f"\n== Consultas de GSC poco cubiertas por el texto ({len(sin)} de {len(filas)})")
    for f in sin[:25]:
        print(f"  {f['query'][:60]:60} impr {f.get('impressions')}  pos {float(f.get('position') or 0):.1f}")
    resumen["gsc_sin_respuesta"] = [f["query"] for f in sin[:25]]

# Propuesta orientativa: la decisión la toma quien revisa, con los datos
fallos = len(resumen["estilo"]["fallos"])
huecos = len(resumen.get("subtemas_faltan", []))
print("\n== Propuesta orientativa")
if huecos >= 2:
    print("Ampliar: faltan subtemas que trata al menos el 40 % del top: " + ", ".join(resumen["subtemas_faltan"])
          + ". Comprueba los H2 nuevos con h2_check.py.")
elif fallos:
    print("Optimizar estilo: la cobertura es suficiente, fallan las reglas de redacción.")
else:
    print("Contenido en orden: revisa title y meta (CTR) y el enlazado antes de reescribir.")
print("Mira además si las consultas de GSC apuntan a otra intención (separar) o a la de otro artículo (fusionar).")
json.dump(resumen, open(os.path.join(datos, "auditoria.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\nResumen en", os.path.join(datos, "auditoria.json"))
