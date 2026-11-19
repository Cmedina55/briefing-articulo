"""Funciones comunes de los scripts del briefing: normalizar keywords, URLs del top y SERPs de Serper con caché.

La clave de Serper se lee de la variable de entorno SERPER_API_KEY o, si no está, de la configuración
de Claude Desktop (servidor «serper-search»). Nunca se guarda en ningún fichero.
País e idioma: SERPER_GL y SERPER_HL (por defecto «es»).
"""
import glob, json, os, unicodedata, urllib.error, urllib.request
from urllib.parse import urlparse

SOCIALES = ("youtube.", "tiktok.", "instagram.", "facebook.", "amazon.", "pinterest.")


def nk(s):
    s = unicodedata.normalize("NFKD", str(s).lower().strip())
    return "".join(c for c in s if not unicodedata.combining(c))


def urls(serp, n=10):
    out = set()
    for o in (serp or {}).get("organic", [])[:n]:
        p = urlparse(o["link"])
        out.add((p.netloc.lower().replace("www.", "") + p.path.rstrip("/")).lower())
    return out


def clave():
    k = os.environ.get("SERPER_API_KEY")
    if k:
        return k
    try:
        cfg = json.load(open(os.path.expanduser("~/Library/Application Support/Claude/claude_desktop_config.json")))
        return cfg["mcpServers"]["serper-search"]["env"]["SERPER_API_KEY"]
    except Exception:
        return None


class Serps:
    """SERPs ya guardadas (carpetas con JSON de listas {keyword, organic…}) más una caché propia en disco."""

    def __init__(self, cache, dirs=()):
        self.cache = cache
        self.guardadas = {}
        for d in dirs or ():
            for f in glob.glob(os.path.join(d, "*.json")):
                try:
                    data = json.load(open(f, encoding="utf-8"))
                except Exception:
                    continue
                if isinstance(data, list):
                    for s in data:
                        if isinstance(s, dict) and "keyword" in s:
                            self.guardadas[nk(s["keyword"])] = s
        self.nuevas = json.load(open(cache, encoding="utf-8")) if os.path.exists(cache) else {}
        self.cambios = False

    def get(self, q):
        if nk(q) in self.guardadas:
            return self.guardadas[nk(q)]
        if nk(q) in self.nuevas:
            return self.nuevas[nk(q)]
        key = clave()
        if not key:
            raise SystemExit("Falta la clave de Serper (SERPER_API_KEY) para buscar: " + q)
        body = json.dumps({"q": q, "gl": os.environ.get("SERPER_GL", "es"), "hl": os.environ.get("SERPER_HL", "es"), "num": 10}).encode()
        req = urllib.request.Request("https://google.serper.dev/search", data=body,
                                     headers={"X-API-KEY": key, "Content-Type": "application/json"})
        try:
            d = json.load(urllib.request.urlopen(req, timeout=30))
        except urllib.error.HTTPError as e:
            self.guardar()
            msg = e.read().decode("utf-8", "ignore")[:200]
            raise SystemExit(f"Serper respondió {e.code} al buscar «{q}»: {msg}\n"
                             "Si es «Not enough credits» o la clave no vale, lanzar con SERPER_API_KEY=<clave con créditos>.")
        self.nuevas[nk(q)] = {
            "keyword": q,
            "organic": [{"link": o.get("link"), "title": o.get("title"), "snippet": o.get("snippet")} for o in d.get("organic", [])][:10],
            "peopleAlsoAsk": [p.get("question") for p in d.get("peopleAlsoAsk", [])],
            "relatedSearches": [r.get("query") for r in d.get("relatedSearches", [])],
        }
        self.cambios = True
        return self.nuevas[nk(q)]

    def guardar(self):
        if self.cambios:
            os.makedirs(os.path.dirname(os.path.abspath(self.cache)), exist_ok=True)
            json.dump(self.nuevas, open(self.cache, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
