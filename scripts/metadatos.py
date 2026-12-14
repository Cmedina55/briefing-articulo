"""Fase 5: comprueba los metadatos propuestos.

Uso:
  python3 metadatos.py --kw "principal" --title "…" --meta "…" [--h1 "…"] [--slug "…"]

Reglas: title ≤ 60 caracteres con la keyword al principio (primeras 4 palabras); meta entre 120 y 155 con la
keyword; H1 distinto del title y con la keyword; slug en kebab-case sin tildes, sin palabras vacías y sin fechas;
sin «·» en ningún campo; sin promesas YMYL.
"""
import re, sys, unicodedata

args = sys.argv[1:]
v = {}
i = 0
while i < len(args):
    if args[i].startswith("--"):
        v[args[i][2:]] = args[i + 1]
        i += 2
    else:
        i += 1
if "kw" not in v:
    sys.exit(__doc__)


def nk(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


kw = nk(v["kw"])
out = []
F = lambda m: out.append("FALLO " + m)
A = lambda m: out.append("AVISO " + m)
for campo in ("title", "meta", "h1", "slug"):
    if campo in v and "·" in v[campo]:
        F(f"Punto medio «·» en {campo}")
    if campo in v and re.search(r"garantiz|sin dolor|100 ?%|para siempre", v[campo], re.I):
        F(f"Promesa en {campo}")
if "title" in v:
    t = v["title"]
    print(f"Title ({len(t)}): {t}")
    if len(t) > 60:
        F(f"Title de {len(t)} caracteres (máx. 60)")
    if kw not in nk(t):
        F("La keyword no está en el title")
    elif kw.split()[0] not in " ".join(nk(t).split()[:4]):
        A("La keyword no está al principio del title")
if "meta" in v:
    m = v["meta"]
    print(f"Meta ({len(m)}): {m}")
    if len(m) > 155:
        F(f"Meta de {len(m)} caracteres (máx. 155)")
    elif len(m) < 120:
        A(f"Meta de {len(m)} caracteres (mejor 120-155)")
    if kw not in nk(m):
        A("La keyword no está en la meta")
if "h1" in v:
    h = v["h1"]
    print(f"H1 ({len(h)}): {h}")
    if kw not in nk(h):
        F("La keyword no está en el H1")
    if "title" in v and nk(h) == nk(v["title"]):
        A("H1 idéntico al title: aprovecha para variar")
if "slug" in v:
    s = v["slug"].strip("/")
    print(f"Slug: /{s}/")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s):
        F("Slug con caracteres no válidos (solo minúsculas, números y guiones)")
    if re.search(r"\b20\d\d\b", s.replace("-", " ")):
        F("Slug con año o fecha")
    vacias = {"de", "la", "el", "los", "las", "en", "y", "para", "con", "un", "una", "que", "como"}
    sobran = [w for w in s.split("-") if w in vacias and w not in nk(v["kw"]).split()]
    if sobran:
        A("Palabras vacías en el slug: " + ", ".join(sobran))
print()
print("\n".join(out) if out else "Sin incidencias")
fallos = sum(1 for o in out if o.startswith("FALLO"))
print(f"\n{fallos} FALLO")
sys.exit(1 if fallos else 0)
