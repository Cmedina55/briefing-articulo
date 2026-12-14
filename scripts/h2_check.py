"""Paso 4 del briefing: comprueba la intención de cada H2 en su propia SERP (Google del país de SERPER_GL, por defecto España, vía Serper).

Para cada búsqueda que representa la duda de un H2 mide:
- URLs del top 10 en común con la principal (y las secundarias que comparten su SERP),
- URLs en común con cada artículo hermano (publicado o pendiente del mismo clúster),
- cuántos títulos del top hablan del tema de la principal y cuántos del de cada hermano.

Uso:
  python3 h2_check.py config.json

config.json:
{
  "serps_dirs": ["ruta/a/serps guardadas"],          (opcional)
  "cache": "CARPETA_DATOS/serps.json",               (opcional; por defecto junto al config)
  "principal": ["caries", "caries muela"],
  "tema": "caries?\\b",
  "hermanos": {"infección de muela": {"kws": ["infeccion de muela"], "tema": "infecci|absceso"}},
  "h2": {"H2 1 qué es": ["que es la caries"], "H2 2 causas": ["por que salen caries", "causas de la caries"]}
}

Veredicto (se decide leyendo, no lo da el script):
- 4 o más URLs en común con la principal y títulos del tema: misma intención.
- Pocas URLs en común pero el top son páginas del mismo tipo que responden a esa duda sobre el mismo tema: misma
  intención (SERP fragmentada). Mirar los títulos con --titulos.
- Más URLs en común con un hermano que con la principal, o títulos del tema de un hermano: es del hermano.
- Otro tipo de página (fichas, servicios, medicamentos, vídeos): otra intención, no va en encabezados.
"""
import json, os, re, sys
from urllib.parse import urlparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import Serps, urls, SOCIALES

cfgp = sys.argv[1]
ver_titulos = "--titulos" in sys.argv
cfg = json.load(open(cfgp, encoding="utf-8"))
dirs = cfg.get("serps_dirs") or ([cfg["serps_dir"]] if cfg.get("serps_dir") else [])
S = Serps(cfg.get("cache") or os.path.join(os.path.dirname(os.path.abspath(cfgp)), "serps.json"), dirs)
main = set().union(*[urls(S.get(k)) for k in cfg["principal"]])
tema = re.compile(cfg["tema"], re.I)
herm = {n: {"u": set().union(*[urls(S.get(k)) for k in h["kws"]]), "t": re.compile(h["tema"], re.I)} for n, h in cfg.get("hermanos", {}).items()}
print("búsqueda".ljust(46), "URLs princ.", "títulos tema", " | ".join(f"{n}: URLs / títulos" for n in herm))
for h, qs in cfg["h2"].items():
    print("—", h)
    for q in qs:
        s = S.get(q)
        org = [o for o in s["organic"][:10] if not any(x in o["link"] for x in SOCIALES)]
        u = urls(s)
        t_main = sum(1 for o in org if tema.search(o.get("title") or ""))
        extra = " | ".join(f"{len(u & v['u'])}/10 / {sum(1 for o in org if v['t'].search(o.get('title') or ''))}/{len(org)}" for v in herm.values())
        print(f"  {q[:44]:44} {len(u & main):>5}/10 {t_main:>7}/{len(org)}   {extra}")
        if ver_titulos:
            for o in s["organic"][:10]:
                print("        ", urlparse(o["link"]).netloc.replace("www.", "")[:24].ljust(24), (o.get("title") or "")[:80])
S.guardar()
