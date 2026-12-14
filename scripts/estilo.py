"""Comprobaciones de estilo compartidas por revisar.py (borrador) y auditar.py (artículo publicado).

Cada comprobación devuelve una lista de (nivel, mensaje) con nivel «FALLO» o «AVISO».
Un FALLO incumple una regla fija del estilo; un AVISO pide mirarlo y decidir.
"""
import collections, html, re, unicodedata

PROHIBIDAS = [
    "en el mundo de", "en el ámbito de", "hoy en día", "en la actualidad", "todo lo que necesitas saber",
    "guía definitiva", "en este artículo te contamos todo", "cabe destacar", "es importante destacar",
    "vale la pena mencionar", "sin lugar a dudas", "indudablemente", "en conclusión", "para concluir",
    "juega un papel", "adentrémonos", "exploremos", "sumérgete", "un sinfín de", "una amplia gama de",
    "bluf", "e-e-a-t", "information gain", "gray copy", "bucket brigade", "tf-idf",
]
PROHIBIDAS_YMYL = ["garantizado", "garantizamos", "sin dolor", "100 %", "100%", "para siempre", "resultados definitivos"]
VIGILAR = ["además", "por eso", "así que", "suele", "conviene", "siempre", "nunca", "todos", "todas", "muy ",
           "realmente", "básicamente", "simplemente", "fundamental", "importante", "clave", "eficaz", "óptimo",
           "garantiza", "asegura", "sin duda", "en resumen"]
ARRANQUES_VACIOS = ("en el mundo", "hoy en día", "en la actualidad", "en este artículo", "en el ámbito")


def plano(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>|\[/?su_[^\]]*\]", " ", s))).strip()


def nk(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def estructura(t):
    """Devuelve la secuencia de piezas del cuerpo: ('h1'|'h2'|'h3'|'p'|'lista'|'tabla'|'img'|'caja', html)."""
    t = re.sub(r"<!--(?!\s*IMAGEN).*?-->", "", t, flags=re.S)
    piezas = []
    patron = re.compile(
        r"<(h[1-4])[^>]*>(.*?)</\1>|<p[^>]*>(.*?)</p>|<(ul|ol)[^>]*>.*?</\4>|<table.*?</table>|<img[^>]*>|<!--\s*IMAGEN.*?-->"
        r"|\[su_(?:box|note)[^\]]*\].*?\[/su_(?:box|note)\]|\[su_gmap[^\]]*\]",
        re.S | re.I)
    for m in patron.finditer(t):
        s = m.group(0)
        if m.group(1):
            piezas.append((m.group(1).lower(), m.group(2)))
        elif m.group(3) is not None:
            piezas.append(("p", m.group(3)))
        elif m.group(4):
            piezas.append(("lista", s))
        elif s.lower().startswith("<table"):
            piezas.append(("tabla", s))
        elif s.lower().startswith("<img") or "IMAGEN" in s[:20]:
            piezas.append(("img", s))
        else:
            piezas.append(("caja", s))
    return piezas


def comprobar(t, kw=None, marca=None, ymyl=True, boton_forzado=False):
    out = []
    F = lambda m: out.append(("FALLO", m))
    A = lambda m: out.append(("AVISO", m))
    sin_cajas = re.sub(r"\[su_(box|note)[^\]]*\].*?\[/su_\1\]", " ", t, flags=re.S)
    piezas = estructura(sin_cajas)
    todas = estructura(t)
    texto = plano(sin_cajas)
    low = texto.lower()
    palabras = len(texto.split())

    # Encabezados
    h1 = [p for tp, p in todas if tp == "h1"]
    h2 = [plano(p) for tp, p in todas if tp == "h2"]
    if len(h1) != 1:
        F(f"Hay {len(h1)} H1 (tiene que haber uno)")
    for tp, p in todas:
        if tp in ("h2", "h3", "h4") and ":" in plano(p):
            F(f"Dos puntos en {tp.upper()}: «{plano(p)}»")
    if "·" in plano(t) or "·" in t:
        F("Punto medio «·» en el texto")
    if len(h2) < 3:
        A(f"Solo {len(h2)} H2")

    # H3 coherentes: un H2 con un único H3 no tiene sentido
    actual, cuenta = None, collections.Counter()
    for tp, p in todas:
        if tp == "h2":
            actual = plano(p)
        elif tp == "h3" and actual:
            cuenta[actual] += 1
    for h, n in cuenta.items():
        if n == 1:
            A(f"El H2 «{h[:60]}» tiene un solo H3 (o ninguno o al menos dos)")

    # Introducción: párrafos entre el H1 y el primer H2
    intro, empezado = [], False
    for tp, p in piezas:
        if tp == "h1":
            empezado = True
            continue
        if tp == "h2":
            break
        if empezado and tp == "p" and plano(p):
            intro.append(p)
    if len(intro) != 2:
        F(f"La introducción tiene {len(intro)} párrafos (tienen que ser 2)")
    if intro:
        primera = re.split(r"(?<=[.?!])\s", plano(intro[0]))[0].lower()
        if kw and nk(kw) not in nk(plano(intro[0])):
            F(f"La keyword «{kw}» no está en el primer párrafo de la intro")
        elif kw and nk(kw) not in nk(primera) and nk(kw) not in nk(plano(intro[0])[:200]):
            A("La keyword no está en la primera frase de la intro")
        if plano(intro[0]).lower().startswith(ARRANQUES_VACIOS):
            F("La intro arranca con una fórmula vacía")
    for p in intro:
        if len(plano(p).split()) > 60:
            A(f"Párrafo de intro de {len(plano(p).split())} palabras (máx. 60)")

    # Último H2: párrafos tras el último H2 (las cajas y shortcodes no cuentan)
    idx = [i for i, (tp, _) in enumerate(piezas) if tp == "h2"]
    if idx:
        ult = piezas[idx[-1] + 1:]
        ps = [p for tp, p in ult if tp == "p" and plano(p)]
        if len(ps) != 3:
            F(f"El último H2 tiene {len(ps)} párrafos (tienen que ser 3)")
        tit = h2[-1] if h2 else ""
        if marca and nk(marca) not in nk(tit):
            F(f"El último H2 no lleva la marca «{marca}»: «{tit}»")
        if kw and not any(w in nk(tit) for w in nk(kw).split() if len(w) > 3):
            A(f"El último H2 no lleva la keyword: «{tit}»")
        if "su_button" not in t[t.rfind("<h2"):] and "button" not in t[t.rfind("<h2"):].lower():
            F("El cierre no termina en un botón real")

    # Párrafos: negrita, longitud, monotonía
    seguidos, max_seguidos = 0, 0
    for tp, p in piezas:
        if tp == "p":
            pl = plano(p)
            if not pl:
                continue
            if "<strong>" not in p and "<b>" not in p:
                F(f"Párrafo sin negrita: «{pl[:80]}»")
            n = len(pl.split())
            if n > 70:
                F(f"Párrafo de {n} palabras: «{pl[:60]}»")
            elif n > 60:
                A(f"Párrafo de {n} palabras: «{pl[:60]}»")
            seguidos += 1
            max_seguidos = max(max_seguidos, seguidos)
        else:
            seguidos = 0
    if max_seguidos > 4:
        A(f"Hay {max_seguidos} párrafos seguidos sin lista, tabla, caja, imagen ni encabezado")
    if palabras > 1000:
        if not any(tp == "tabla" for tp, _ in todas):
            A("Más de 1.000 palabras y ninguna tabla")
        if not any(tp == "lista" for tp, _ in todas):
            A("Más de 1.000 palabras y ninguna lista")
    imgs = sum(1 for tp, _ in todas if tp == "img") + t.count("wp:post-featured-image")
    if palabras > 1000 and imgs < 2:
        A(f"Solo {imgs} imagen(es) para {palabras} palabras")

    # Botones
    blanco = r'="#f{3}(?:f{3})?"'
    for b in re.findall(r"\[su_button[^\]]*\]", t):
        if 'url="' not in b:
            F("Botón sin url")
        if boton_forzado:
            if not re.search(r'\bcolor' + blanco, b, re.I):
                F(f"Botón sin color blanco (el tema fuerza el fondo): {b[:90]}")
            if "icon=" in b and not re.search(r'icon_color' + blanco, b, re.I):
                F(f"Botón con icono sin icon_color blanco: {b[:90]}")
    if re.search(r"[“”]", "".join(re.findall(r"\[su_[^\]]*\]", t))):
        F("Comillas tipográficas dentro de un shortcode")

    # Enlaces
    for a in re.findall(r"<a [^>]*>(.*?)</a>", t, re.S):
        if nk(plano(a)) in ("aqui", "pincha aqui", "haz clic aqui", "leer mas", "mas informacion"):
            F(f"Anchor vacío: «{plano(a)}»")
    if len(re.findall(r"<a [^>]*href=", sin_cajas)) == 0:
        A("Ningún enlace interno en el texto")

    # Vocabulario
    for f in PROHIBIDAS:
        if f in low:
            F(f"Frase prohibida: «{f}»")
    if ymyl:
        for f in PROHIBIDAS_YMYL:
            if f in low:
                F(f"Promesa YMYL: «{f}»")
    vig = [(k.strip(), low.count(k)) for k in VIGILAR if low.count(k) > 2]
    if vig:
        A("Palabras repetidas más de 2 veces: " + ", ".join(f"{k} {n}" for k, n in vig))
    return out, {"palabras": palabras, "h2": h2, "intro": len(intro), "imagenes": imgs}


def frases(texto, minimo=8):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+", texto) if len(s.split()) >= minimo]


def shingles(s, n=6):
    w = re.findall(r"\w+", nk(s))
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def parecidas(texto, otros, umbral=0.5):
    """Frases del texto que comparten más del umbral de sus 6-gramas con algún texto de «otros» {nombre: texto}."""
    idx = {nombre: shingles(o) for nombre, o in otros.items()}
    res = []
    for f in frases(texto):
        sh = shingles(f)
        if len(sh) < 3:
            continue
        for nombre, o in idx.items():
            r = len(sh & o) / len(sh)
            if r >= umbral:
                res.append((round(r, 2), nombre, f))
                break
    return res
