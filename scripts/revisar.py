"""Paso 6: repaso automático del borrador antes de leerlo frase a frase (no lo sustituye).

Uso: python3 revisar.py borrador.html [--kw "palabra clave"]

Comprueba: palabras totales, dos puntos en H2/H3, párrafos sin negrita, párrafos largos (más de 60 palabras),
palabras vacías o absolutas y las palabras de más de 5 letras que más se repiten.
"""
import collections, html, re, sys

args = sys.argv[1:]
kw = None
if "--kw" in args:
    i = args.index("--kw"); kw = args[i + 1].lower(); del args[i:i + 2]
t = open(args[0], encoding="utf-8").read()
cuerpo = re.sub(r"<!--.*?-->", "", t, flags=re.S)
txt = html.unescape(re.sub(r"<[^>]+>|\[[^\]]+\]", " ", cuerpo))
w = re.findall(r"\w+", txt)
print("Palabras:", len(w))
for h in re.findall(r"<h[23][^>]*>(.*?)</h[23]>", t):
    if ":" in h:
        print("DOS PUNTOS EN ENCABEZADO:", h)
for p in re.findall(r"<p>(.*?)</p>", t, re.S):
    plano = re.sub(r"<[^>]+>", "", p)
    if "<strong>" not in p:
        print("SIN NEGRITA:", plano[:90])
    if len(plano.split()) > 60:
        print("LARGO", len(plano.split()), ":", plano[:70])
low = txt.lower()
if kw:
    print(f"«{kw}»:", low.count(kw))
VIGILAR = ["siempre", "nunca", "todos", "todas", "jamás", "conviene", "suele", "casi siempre", "más fácil", "increíble",
           "maravillos", "por eso", "además", "así que", "sin dolor", "garantiz", "cabe destacar", "en resumen", "sin duda"]
print("Vigilar:", " · ".join(f"{k} {low.count(k)}" for k in VIGILAR if low.count(k)))
c = collections.Counter(x.lower() for x in w if len(x) > 5)
print("Más repetidas:", ", ".join(f"{a} {b}" for a, b in c.most_common(40)))
