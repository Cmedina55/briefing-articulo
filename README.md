# briefing-articulo: skill de Claude Code para artículos SEO

Skill para [Claude Code](https://claude.com/claude-code) que lleva un artículo de blog informacional **del briefing a la publicación**, y que también **audita y adapta artículos ya publicados**. Todo con datos reales de Google y con puertas de control en cada fase, para que el resultado sea el mismo con cualquier modelo (Opus, Sonnet o Haiku).

## Qué hace

- **Intención antes que texto.** Comprueba si el artículo es otra intención que sus hermanos del clúster y si **cada H2** tiene la misma intención que la keyword principal, en su propia SERP.
- **Cobertura del top y TF-IDF.** Descarga el top 10, mide qué subtemas trata (en texto y en encabezado) y calcula los términos propios del tema frente a un fondo del mismo sector.
- **Aporte propio.** Exige al menos 3 aportes que el top no tiene (experiencia, dato propio, preguntas escondidas, tablas de decisión) para no escribir texto gris, y detecta las frases casi copiadas del top.
- **Redacción con fórmula.** Intro de 2 párrafos (dolor + keyword, respuesta corta), H2 en forma de pregunta del lector, negrita en cada párrafo, cajas de CTA y cierre de 3 párrafos con botón real.
- **HTML listo para el CMS.** Bloques de Gutenberg y shortcodes (`su_note`, `su_box`, `su_button`, `su_gmap`), con las trampas conocidas (contraste del botón, comillas tipográficas).
- **Imágenes.** Plan por artículo, prompts con la paleta de la marca y proporciones reales, conversión a WebP y alt.
- **Repaso automático.** `revisar.py` da FALLO y AVISO concretos (intro, cierre, negritas, párrafos largos, dos puntos en H2, frases de IA, promesas YMYL, términos que faltan, frases repetidas entre artículos).
- **Publicación y después.** Metadatos, verificación en vivo, enlaces entrantes sobre texto que ya existe, indexación y calendario.
- **Modo revisión.** Audita un artículo publicado frente al top y a sus consultas de Search Console y propone optimizar, ampliar, separar, fusionar o redirigir.

Vale para cualquier cliente, sector o agencia. Lo propio de cada marca (tono, CMS, autor, colores, precios) va en la memoria o el `CLAUDE.md` de su proyecto.

## Instalación

```bash
git clone https://github.com/Cmedina55/briefing-articulo ~/.claude/skills/briefing-articulo
```

Después, en Claude Code:
- «Hazme el briefing de [keyword] para [cliente]» o `/briefing-articulo`.
- «Revisa este artículo: [URL]» para el modo revisión.

## Requisitos

- Python 3 (solo librería estándar).
- Clave de [Serper](https://serper.dev) en la variable `SERPER_API_KEY` (nunca en ficheros).
- `SERPER_GL` y `SERPER_HL` para el país e idioma de Google (por defecto `es`).
- Opcional: `cwebp` (imágenes a WebP), Google Keyword Planner y Google Search Console.

## Contenido

| Fichero | Para qué |
|---|---|
| `SKILL.md` | Proceso por fases, con la puerta que cierra cada una |
| `referencias/estilo-redaccion.md` | Estilo estructural de los artículos |
| `referencias/introduccion.md` | Fórmula de la intro y del cierre, con ejemplos y comprobación |
| `referencias/aporte-propio.md` | Cómo evitar el texto gris y encontrar preguntas escondidas |
| `referencias/frases-ia.md` | Frases y vicios de IA que no se escriben |
| `referencias/formatos-cms.md` | Bloques de Gutenberg, shortcodes, cajas y trampas |
| `referencias/imagenes.md` | Plan, prompts, optimización y alt |
| `referencias/publicacion.md` | Metadatos, verificación, enlazado, indexación |
| `referencias/revision-articulos.md` | Modo revisión de artículos publicados |
| `plantillas/plantilla-briefing.md` | Briefing de un artículo nuevo |
| `plantillas/plantilla-revision.md` | Plan de cambios de un artículo publicado |
| `scripts/serp.py` | SERPs y URLs en común entre keywords |
| `scripts/corpus.py` | Texto y encabezados del top + fondo para TF-IDF |
| `scripts/analisis.py` | Cobertura de subtemas, TF-IDF y extensión objetivo |
| `scripts/h2_check.py` | Intención de cada H2 en su propia SERP |
| `scripts/revisar.py` | Puerta automática del borrador (FALLO / AVISO) |
| `scripts/metadatos.py` | Title, meta, H1 y slug |
| `scripts/imagenes.py` | Imágenes a WebP de 1.200 px |
| `scripts/verificar_live.py` | Comprobación del artículo publicado |
| `scripts/anchors.py` | Frases existentes donde enlazar el artículo nuevo |
| `scripts/auditar.py` | Auditoría de un artículo publicado (modo revisión) |
| `scripts/estilo.py`, `scripts/comun.py` | Funciones compartidas |
| `ejemplos/` | Un artículo completo que pasa `revisar.py` y sus configuraciones |

## Licencia

MIT
