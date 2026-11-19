---
name: briefing-articulo
description: Briefing, redacción y publicación de un artículo de blog (informacional) para cualquier cliente o web, con la intención de cada H2 comprobada en su propia SERP, cobertura del top, TF-IDF, reparto con los artículos hermanos del clúster y cierre de publicación (imágenes, SEO, enlaces entrantes, indexación y calendario). Úsalo cuando pidan un briefing, «el siguiente artículo del calendario», redactar o publicar un artículo, seguir con un clúster, o usen /briefing-articulo. Argumentos: cliente (carpeta), keyword principal o fila del calendario editorial.
---

# Briefing y artículo SEO (cualquier cliente)

Esta skill es el **proceso**: qué comprobar antes de escribir, cómo armar el briefing, cómo redactar y cómo cerrar la publicación. El **estilo de redacción** está en `estilo-redaccion.md` (leerlo antes de redactar). Solo para contenido informacional; las landings y páginas de servicio van por otro camino.

Lo propio de cada cliente (tono, diccionario, YMYL, autor, CMS, colores, cajas de CTA, landings a las que apoya, datos y precios) va en **la memoria o el CLAUDE.md del proyecto del cliente**. Leerlo antes de empezar. Si falta algo, preguntarlo; nunca inventar precios ni servicios.

## Reglas que no se saltan

1. **Un clúster entero antes del siguiente.** Se escriben todos los artículos de un subclúster en orden del calendario, se enlazan entre sí y luego se pasa al siguiente.
2. **Antes de cada artículo, ¿es de verdad otra intención?** Comparar su SERP con la de los artículos ya publicados y pendientes del mismo subclúster, mirando **qué tipo de página posiciona**, no solo las URLs en común. Si son las mismas guías, se fusiona (H2 o secundaria del otro) y se quita del calendario.
3. **Cada H2 con la misma intención que la principal, comprobado SIEMPRE en su propia SERP** (`h2_check.py`). Si la duda de un H2 tiene otra intención, no va en encabezados; si es otro tema con volumen, va a otro artículo.
4. **Cada H2 lleva una keyword o un término del TF-IDF y está respaldado por el top** (un H2 propio pide que lo trate como encabezado ~la mitad del top; si lo tratan en texto pero no en encabezado, va de H3 o párrafo).
5. **Enlazado solo sobre texto que ya existe.** Nunca se añaden frases para meter un enlace. Los anchors que encajan mejor con un artículo futuro se reservan para él.
6. **YMYL** (salud, legal, finanzas): firma de un profesional colegiado, sin dosis ni medicamentos con nombre, sin remedios caseros, sin promesas («sin dolor», «garantizado»), signos de alarma con derivación cuando toque.
7. **Nada se redacta ni se publica sin el OK del responsable** al briefing.

## Requisitos

- Python 3 (solo librería estándar).
- Clave de [Serper](https://serper.dev) en `SERPER_API_KEY` (o en la configuración de Claude Desktop, servidor `serper-search`). Nunca se escribe en ficheros.
- País e idioma de las SERPs: `SERPER_GL` y `SERPER_HL` (por defecto `es` / `es`, Google España). Ej.: México `mx`/`es`, Argentina `ar`/`es`.
- Opcional: `cwebp` para convertir imágenes, Google Keyword Planner para volúmenes y Google Search Console del cliente.

## Carpeta de datos

`{ruta-cliente}/Artículos/Briefings/datos/{slug}/`: aquí van `serps.json`, `corpus.json`, `encabezados.txt`, `subtemas.json` y `h2_config.json`. Los scripts están en `scripts/` dentro de esta skill y se llaman con ruta absoluta (normalmente `~/.claude/skills/briefing-articulo/scripts/`). Si el cliente ya tiene SERPs guardadas (por ejemplo `{cliente}/serps/`), pasarlas con `--serps` para no gastar búsquedas.

## Proceso

### 1. Contexto
- Fila del calendario: keyword, volumen, secundarias, observaciones (landing a la que enlaza, autor, notas de SERP).
- Artículos hermanos del subclúster (publicados y pendientes) y qué cubre cada uno.
- GSC del cliente, si está disponible: queries que ya atrae con esa temática (filtro `contains`).

### 2. ¿Otra intención? (regla 2)
`python3 serp.py DATOS [--serps DIR] "principal" "secundaria" "hermano 1" "hermano 2" …`
Lee títulos y la matriz de URLs en común. Propón las fusiones al responsable antes de seguir.

### 3. Corpus, cobertura y TF-IDF
- `python3 corpus.py DATOS --kw "principal" [--kw "secundaria con la misma SERP"] --fondo "6-10 temas del mismo sector"`
- Leer `encabezados.txt` y escribir `subtemas.json` con los subtemas que salen (regex por subtema).
- `python3 analisis.py DATOS/corpus.json DATOS/subtemas.json --palabras N`
- La extensión objetivo sale de la mediana del top, sin pasarse del doble.

### 4. Estructura y comprobación de H2
- Estructura inductiva de menos a más, una micro-intención por H2, que no se pisen.
- Escribir `h2_config.json` (principal, tema, hermanos, y 1-2 búsquedas reales por H2) y lanzar `python3 h2_check.py DATOS/h2_config.json --titulos`.
- Veredicto por H2 en una tabla del briefing. Las dudas sin volumen ni artículo propio, aunque su SERP esté fragmentada, van como H2 si el top son páginas del mismo tipo sobre el mismo tema.

### 5. Briefing
Con `plantilla-briefing.md`, en `{ruta-cliente}/Artículos/Briefings/Briefing - {Keyword}.md`. Presentarlo y **esperar el OK**.

### 6. Redacción
- Borrador en el formato del CMS del cliente (Gutenberg, Webflow, Shopify…) en `{ruta-cliente}/Artículos/Borradores/{slug}.html`, siguiendo `estilo-redaccion.md` y la estructura aprobada.
- `python3 revisar.py borrador.html --kw "principal"` y después **leerlo entero frase a frase**: repeticiones, frases de IA, absolutos, frases copiadas de otros artículos del cliente, datos que no estén confirmados.

### 7. Imágenes
Generar las imágenes con la herramienta que use el equipo (Gemini, otra IA o banco de fotos), todas con el mismo estilo y la paleta del cliente, proporciones reales en objetos clínicos o técnicos, sin texto. Si vienen de `~/Downloads`: `python3 imagenes.py {ruta-cliente}/Artículos/Imagenes/{slug} fichero.jpeg nombre-seo …` (WebP a 1200 px). Alt descriptivo en cada una.

### 8. Publicación
- Comprobar antes que el slug no existe.
- Publicar con autor, categoría, destacada y comentarios según la memoria del cliente. Meta title (≤ 60), metadescripción (≤ 155), frase clave y og:image.
- Comprobar en vivo: 200, un H1, todos los H2, sin shortcodes sin procesar, imágenes, title y description.

### 9. Después de publicar
- **Enlaces entrantes** desde los hermanos publicados y la landing, sobre texto que ya existe (regla 5). Comprobarlos en vivo y actualizar los borradores locales.
- **Indexación:** solicitar la indexación en Google Search Console; a Bing (y a IndexNow si hay clave) también las páginas que ahora lo enlazan.
- **Calendario:** marcar hecho con fecha y URL, las filas fusionadas con su URL, y reprogramar los pendientes si toca.
- **Registro de acciones**, si el equipo lleva uno: una fila por acción real (artículo publicado, enlaces añadidos, indexación, calendario), con la hora sacada del sistema.
- Memoria del proyecto: qué se publicó, qué anchors quedan reservados y qué es lo siguiente.
