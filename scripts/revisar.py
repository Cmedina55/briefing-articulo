"""Fase 6: puerta automática del borrador. Corrige todos los FALLO y relanza hasta «0 FALLO».
No sustituye a la lectura frase a frase: caza lo mecánico, no lo que suena raro.

Uso:
  python3 revisar.py BORRADOR.html --kw "principal" [--marca "Marca"] [--tfidf DATOS/tfidf.json]
                     [--corpus DATOS/corpus.json] [--hermanos a.html b.html ...] [--boton-forzado] [--no-ymyl]

--marca          comprueba que el último H2 lleva la marca.
--tfidf          términos del top (de analisis.py --json): avisa de los que faltan o se quedan cortos.
--corpus         marca las frases casi copiadas del top (texto gris).
--hermanos       otros artículos del cliente: marca las frases repetidas entre artículos.
--boton-forzado  el tema fuerza el fondo de los botones: exige color e icon_color blancos.
--no-ymyl        desactiva las promesas prohibidas de salud, legal y finanzas.

Comprueba: un H1; sin «:» en H2/H3; sin «·»; intro de 2 párrafos con la keyword; último H2 con 3 párrafos,
marca y botón; negrita en cada párrafo; párrafos de más de 60/70 palabras; monotonía (párrafos seguidos sin
lista, tabla o caja); tablas, listas e imágenes; botones; anchors vacíos; frases prohibidas y de IA;
cobertura TF-IDF; frases copiadas del top o de los hermanos.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import comprobar, plano, parecidas, nk

args = sys.argv[1:]


def opt(nombre, n=1):
    if nombre in args:
        i = args.index(nombre)
        if n == 0:
            del args[i]
            return True
        v = args[i + 1]
        del args[i:i + 2]
        return v
    return None if n else False


def lista(nombre):
    if nombre not in args:
        return []
    i = args.index(nombre)
    j = i + 1
    while j < len(args) and not args[j].startswith("--"):
        j += 1
    v = args[i + 1:j]
    del args[i:j]
    return v


kw = opt("--kw")
marca = opt("--marca")
tfidf = opt("--tfidf")
corpus = opt("--corpus")
hermanos = lista("--hermanos")
forzado = opt("--boton-forzado", 0)
no_ymyl = opt("--no-ymyl", 0)
if not args:
    sys.exit(__doc__)
t = open(args[0], encoding="utf-8").read()

res, info = comprobar(t, kw=kw, marca=marca, ymyl=not no_ymyl, boton_forzado=forzado)
sin_cajas = re.sub(r"\[su_(box|note)[^\]]*\].*?\[/su_\1\]", " ", t, flags=re.S)
texto = plano(sin_cajas)
low = nk(texto)
# Para buscar frases copiadas solo cuentan párrafos y elementos de lista (no encabezados ni botones)
parrafos = " ".join(plano(p) for p in re.findall(r"<(?:p|li)[^>]*>(.*?)</(?:p|li)>", sin_cajas, re.S))
print(f"Palabras: {info['palabras']} | H2: {len(info['h2'])} | imágenes: {info['imagenes']}")
for h in info["h2"]:
    print("   H2", h)
if kw:
    print(f"Keyword «{kw}»: {low.count(nk(kw))} veces")

if tfidf:
    d = json.load(open(tfidf, encoding="utf-8"))
    obj = d.get("palabras_objetivo") or info["palabras"]
    escala = info["palabras"] / obj if obj else 1
    faltan, cortos = [], []
    for term in d["terminos"][:40]:
        n = low.count(nk(term["termino"]))
        esperado = max(1, round(term["por_mil"] * info["palabras"] / 1000))
        if n == 0:
            faltan.append(term["termino"])
        elif n < esperado / 2:
            cortos.append(f"{term['termino']} {n}/{esperado}")
    if faltan:
        res.append(("AVISO", "Términos del top que no salen: " + ", ".join(faltan[:25])))
    if cortos:
        res.append(("AVISO", "Términos por debajo de la mitad de lo orientativo: " + ", ".join(cortos[:20])))
    if d.get("mediana") and not (0.8 * d["mediana"] <= info["palabras"] <= 2 * d["mediana"]):
        res.append(("AVISO", f"Extensión {info['palabras']} frente a la mediana del top {d['mediana']}"))

if corpus:
    c = json.load(open(corpus, encoding="utf-8"))
    otros = {r["dominio"]: r["texto"] for r in c["top"] if "texto" in r}
    for r, dom, f in parecidas(parrafos, otros, 0.5):
        res.append(("FALLO", f"Frase casi copiada de {dom} ({int(r * 100)} %): «{f[:90]}»"))

if hermanos:
    otros = {os.path.basename(h): plano(open(h, encoding="utf-8").read()) for h in hermanos if os.path.exists(h)}
    for r, nom, f in parecidas(parrafos, otros, 0.6):
        res.append(("AVISO", f"Frase repetida de {nom} ({int(r * 100)} %): «{f[:90]}»"))

fallos = [m for n, m in res if n == "FALLO"]
avisos = [m for n, m in res if n == "AVISO"]
print()
for m in fallos:
    print("FALLO ", m)
for m in avisos:
    print("AVISO ", m)
print(f"\n{len(fallos)} FALLO, {len(avisos)} AVISO")
print("Siguiente: " + ("corrige los FALLO y vuelve a lanzar." if fallos else
                       "revisa los AVISO y lee el texto entero frase a frase con referencias/frases-ia.md."))
sys.exit(1 if fallos else 0)
