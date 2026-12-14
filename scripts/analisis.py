"""Paso 3 del briefing: cobertura de subtemas en el top (cuántas páginas lo tratan en el texto y cuántas en un encabezado)
y términos TF-IDF del top frente al fondo.

Uso:
  python3 analisis.py CARPETA_DATOS/corpus.json subtemas.json [--palabras 2000] [--json CARPETA_DATOS/tfidf.json]

subtemas.json: {"Nombre del subtema": "regex", ...}, escrito a mano tras leer encabezados.txt.
--palabras: extensión prevista del artículo, para orientar las repeticiones de cada término.
--json: guarda mediana, cobertura y términos para revisar.py y auditar.py.

Lectura: un subtema con encabezado propio en ~la mitad del top o más pide H2; con texto pero pocos encabezados, H3 o párrafo.
"""
import collections, json, math, re, statistics, sys

args = sys.argv[1:]
palabras_obj = None
salida = None
if "--json" in args:
    i = args.index("--json"); salida = args[i + 1]; del args[i:i + 2]
if "--palabras" in args:
    i = args.index("--palabras"); palabras_obj = int(args[i + 1]); del args[i:i + 2]
c = json.load(open(args[0], encoding="utf-8"))
SUB = json.load(open(args[1], encoding="utf-8"))
vistos = set()
top = [r for r in c["top"] if "texto" in r and r["palabras"] > 200 and not (r["url"] in vistos or vistos.add(r["url"]))]
fondo = [r for r in c["fondo"] if "texto" in r]
pal = [r["palabras"] for r in top]
print(f"Páginas con texto: {len(top)} ({', '.join(r['dominio'] for r in top)})")
print(f"Palabras: mediana {statistics.median(pal):.0f}, rango {min(pal)}-{max(pal)} | fondo: {len(fondo)} páginas")
print(f"\n{'Subtema':40} texto / encabezado")
filas = []
for k, rx in SUB.items():
    t = sum(1 for r in top if re.search(rx, r["texto"], re.I))
    h = sum(1 for r in top if any(re.search(rx, x, re.I) for tg, x in r["headings"] if tg in ("h1", "h2", "h3")))
    filas.append((h, t, k))
for h, t, k in sorted(filas, key=lambda x: (x[1], x[0]), reverse=True):
    print(f"{k:40} {t:>2} / {h}")

STOP = set("de la el en y a los las un una que por con para del se su sus es al lo como o más mas no si pero este esta estos estas "
           "ese esa son ser ha han hay muy también tambien puede pueden ya le les nos te tu tus mi entre sin sobre cuando donde qué "
           "cómo cual cuál esto eso todo toda todos todas otro otra otros otras porque pues tanto así hasta desde durante tras ante "
           "bajo the and for you".split())


def grams(t):
    w = [x for x in re.findall(r"[a-záéíóúñü]+", t.lower()) if len(x) > 2]
    out = []
    for n in (1, 2, 3):
        for i in range(len(w) - n + 1):
            g = w[i:i + n]
            if g[0] in STOP or g[-1] in STOP:
                continue
            out.append(" ".join(g))
    return out


dt_ = [collections.Counter(grams(r["texto"])) for r in top]
df_ = [collections.Counter(grams(r["texto"])) for r in fondo]
N = len(dt_) + len(df_)
df_top, df_all = collections.Counter(), collections.Counter()
for d in dt_:
    for g in d:
        df_top[g] += 1; df_all[g] += 1
for d in df_:
    for g in d:
        df_all[g] += 1
tot = sum(pal)
minimo = max(3, round(len(top) * 0.3))
res = []
for g, n in df_top.items():
    if n < minimo:
        continue
    tf = sum(d[g] for d in dt_)
    idf = math.log(N / df_all[g])
    if idf <= 0.15:
        continue
    por_mil = tf / tot * 1000
    res.append((tf * idf, g, n, por_mil))
res.sort(reverse=True)
print(f"\nTF-IDF (término: páginas del top / repeticiones por 1.000 palabras{' / para ' + str(palabras_obj) if palabras_obj else ''})")
print("; ".join(f"{g} ({n} / {r:.1f}{' / ' + str(round(r * palabras_obj / 1000)) if palabras_obj else ''})" for s, g, n, r in res[:70]))
med = statistics.median(pal)
print(f"\nExtensión objetivo: {round(med * 0.9, -1):.0f}-{round(med * 1.3, -1):.0f} palabras (mediana {med:.0f})")
print("H2 propio: subtemas con encabezado en ~la mitad del top o más; con texto pero pocos encabezados, H3 o párrafo.")
if salida:
    json.dump({"mediana": round(med), "palabras_objetivo": palabras_obj, "paginas": len(top),
               "cobertura": [{"subtema": k, "texto": t_, "encabezado": h} for h, t_, k in filas],
               "terminos": [{"termino": g, "paginas": n, "por_mil": round(r, 2)} for s, g, n, r in res[:80]]},
              open(salida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Guardado en", salida)
print("\nQuitar del TF-IDF lo que sea navegación, marca o ciudad de la competencia (cita, clínica, Madrid, leer más…).")
