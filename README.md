# briefing-articulo · Skill de Claude Code para artículos SEO

Skill para [Claude Code](https://claude.com/claude-code) que guía el **briefing, la redacción y la publicación de artículos de blog informacionales** con un proceso basado en datos reales de Google:

- Comprueba si el artículo es **otra intención** que los ya publicados del clúster (URLs en común y tipo de página en la SERP).
- Descarga el **top 10**, mide la **cobertura de subtemas** (en texto y en encabezado) y calcula **TF-IDF** frente a un fondo del mismo sector.
- Comprueba la **intención de cada H2 en su propia SERP** antes de redactar.
- Genera un **briefing** con plantilla, revisa el borrador automáticamente y cierra la publicación (imágenes, SEO, enlaces entrantes, indexación, calendario).

Vale para cualquier cliente, sector o agencia. Lo propio de cada marca (tono, CMS, autor, precios) va en la memoria o el `CLAUDE.md` de su proyecto.

## Instalación

```bash
git clone https://github.com/Cmedina55/briefing-articulo ~/.claude/skills/briefing-articulo
```

Después, en Claude Code: «hazme el briefing de [keyword] para [cliente]» o `/briefing-articulo`.

## Requisitos

- Python 3 (solo librería estándar).
- Clave de [Serper](https://serper.dev) en la variable `SERPER_API_KEY`.
- `SERPER_GL` y `SERPER_HL` para el país e idioma de Google (por defecto `es`).
- Opcional: `cwebp` (imágenes a WebP), Google Keyword Planner y Google Search Console.

## Contenido

| Fichero | Para qué |
|---|---|
| `SKILL.md` | Proceso completo y reglas |
| `estilo-redaccion.md` | Estilo estructural de los artículos |
| `plantilla-briefing.md` | Plantilla del briefing |
| `scripts/serp.py` | SERPs y URLs en común entre keywords |
| `scripts/corpus.py` | Texto y encabezados del top + fondo para TF-IDF |
| `scripts/analisis.py` | Cobertura de subtemas, TF-IDF y extensión objetivo |
| `scripts/h2_check.py` | Intención de cada H2 en su propia SERP |
| `scripts/revisar.py` | Repaso automático del borrador |
| `scripts/imagenes.py` | Mueve y convierte imágenes a WebP 1200 px |

## Licencia

MIT
