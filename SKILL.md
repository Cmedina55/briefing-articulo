---
name: briefing-articulo
description: Briefing, redacción, revisión y publicación de artículos de blog (informacionales) para cualquier cliente o web, con datos reales de Google. Comprueba la intención de cada H2 en su propia SERP, mide la cobertura del top y el TF-IDF, exige aporte propio (nada de texto gris intercambiable), escribe la introducción y el cierre con fórmula fija, genera el HTML del CMS con sus bloques y shortcodes, planifica las imágenes y cierra la publicación (SEO, enlaces entrantes, indexación y calendario). También audita y adapta artículos ya publicados. Úsalo cuando pidan un briefing, «el siguiente artículo del calendario», redactar, revisar, mejorar, actualizar o publicar un artículo, seguir con un clúster, o usen /briefing-articulo. Argumentos: cliente (carpeta), keyword principal, fila del calendario o URL del artículo a revisar.
---

# Briefing, redacción y revisión de artículos SEO

Proceso para artículos **informacionales** de blog. Las landings y páginas de servicio no van por aquí.

**Cómo usar esta skill (léelo entero antes de empezar):**
- Sigue las fases en orden. Cada fase termina en una **puerta**: un comando o una comprobación que tiene que dar el resultado indicado. No pases a la siguiente fase sin pasar la puerta.
- Lee la referencia que indica cada fase **en ese momento**, no de memoria. Están en `referencias/`.
- Lo propio de cada cliente (tono, diccionario, autor, CMS, colores, cajas de CTA, landing a la que apoya, datos y precios) está en **la memoria o el CLAUDE.md del proyecto del cliente**. Léelo antes de la fase 1. Si falta un dato, pregúntalo. **Nunca inventes precios, servicios, plazos ni datos clínicos.**
- Los scripts están en `scripts/` dentro de esta skill. Llámalos con ruta absoluta (normalmente `~/.claude/skills/briefing-articulo/scripts/`). Solo usan Python 3 estándar.

## Qué modo toca

| Petición | Modo | Fases |
|---|---|---|
| Artículo nuevo («el siguiente del calendario», «briefing de X») | **A. Nuevo** | 1 a 9 |
| Redactar con un briefing ya aprobado | **A. Nuevo** | 6 a 9 |
| Revisar, mejorar, actualizar o adaptar un artículo publicado | **B. Revisión** | `referencias/revision-articulos.md` y luego 6 a 9 |
| Repasar un borrador escrito por otra persona o por otra IA | **C. Repaso** | Solo la fase 6, puertas incluidas |

## Reglas que no se saltan

1. **Un clúster entero antes del siguiente.** Todos los artículos de un subclúster, en el orden del calendario, enlazados entre sí, antes de pasar al siguiente.
2. **¿Es otra intención?** Antes de cada artículo, compara su SERP con la de los hermanos publicados y pendientes. Mira **qué tipo de página posiciona**, no solo las URLs en común. Si son las mismas guías, se fusiona y sale del calendario.
3. **Cada H2 tiene la misma intención que la principal, comprobado SIEMPRE en su propia SERP** (`h2_check.py`), sin esperar a que te lo pidan.
4. **Cada H2 lleva una keyword o un término TF-IDF y está respaldado por el top.** Un H2 propio pide que lo trate como encabezado cerca de la mitad del top. Si solo lo tratan dentro del texto, va de H3 o de párrafo.
5. **Aporte propio obligatorio.** Cada artículo tiene al menos 3 aportes que el top no tiene (`referencias/aporte-propio.md`). Sin aportes, el artículo es texto gris y no se redacta.
6. **Enlaces internos solo sobre texto que ya existe.** Nunca se añade ni se reformula una frase para meter un enlace. Los anchors que encajan mejor con un artículo futuro se reservan para él.
7. **YMYL** (salud, legal, finanzas): firma de un profesional colegiado, sin dosis ni fármacos con nombre, sin remedios caseros, sin promesas («sin dolor», «garantizado», «100 %»), con signos de alarma y derivación cuando toque.
8. **Prohibido el punto medio «·» como separador** en cualquier texto (títulos, metas, tablas, briefings, mensajes). Usa guion «-», «|» o «:» en el title.
9. **Nada se redacta sin el OK del responsable al briefing, y nada se publica sin su OK al borrador.**

## Requisitos

- Python 3 (solo librería estándar).
- Clave de [Serper](https://serper.dev) en `SERPER_API_KEY` (o en la configuración de Claude Desktop, servidor `serper-search`). **Nunca se escribe en ficheros.**
- País e idioma de Google: `SERPER_GL` y `SERPER_HL` (por defecto `es`/`es`). México `mx`/`es`, Argentina `ar`/`es`.
- Opcional: `cwebp` (imágenes WebP), Google Keyword Planner (volúmenes) y Google Search Console del cliente.

## Carpeta de datos

`{ruta-cliente}/Artículos/Briefings/datos/{slug}/` guarda `serps.json`, `corpus.json`, `encabezados.txt`, `subtemas.json`, `tfidf.json`, `h2_config.json` y `h2_check.txt`. Si el cliente ya tiene SERPs guardadas, pásalas con `--serps DIR` para no gastar búsquedas. Los temporales van a la carpeta temporal de la sesión, nunca al proyecto.

---

## Fase 1. Contexto

1. Lee la memoria del cliente: tono, autor, CMS, landing que apoya el clúster, datos y precios confirmados.
2. Fila del calendario: keyword, volumen, secundarias y observaciones (URL de destino de los CTA, autor, notas).
3. Lista de hermanos del subclúster, publicados y pendientes, y qué cubre cada uno.
4. Si hay Search Console: consultas que ya atrae el sitio con esa temática (filtro `contains`), con impresiones y posición.

**Puerta 1:** tienes por escrito la keyword, la landing y la URL de los CTA, el autor, los hermanos y los datos confirmados del cliente. Si falta alguno, pregunta antes de seguir.

## Fase 2. ¿Es otra intención?

```
python3 serp.py DATOS [--serps DIR] "principal" "secundaria 1" "hermano 1" "hermano 2" …
```

Lee los títulos y la matriz de URLs en común. Con 4 o más URLs en común, o con las mismas guías en el top aunque compartan pocas URLs, es la misma intención: propón la fusión al responsable y espera respuesta. Elige como principal **la formulación cuyo top mejor encaja con el artículo**, no la de más volumen sin más.

**Puerta 2:** veredicto escrito (artículo propio o fusión) para cada hermano y cada secundaria.

## Fase 3. Corpus, cobertura y TF-IDF

```
python3 corpus.py DATOS --kw "principal" [--kw "secundaria con la misma SERP"] --fondo "6 a 10 temas del mismo sector"
```

1. Lee `DATOS/encabezados.txt` entero.
2. Escribe `DATOS/subtemas.json` con los subtemas que aparecen, uno por línea de regex: `{"Qué es": "qu[eé] es (una? )?caries", …}`. Entre 12 y 25 subtemas.
3. Lanza:
```
python3 analisis.py DATOS/corpus.json DATOS/subtemas.json --palabras N --json DATOS/tfidf.json
```
4. La extensión objetivo sale de la mediana del top, entre 0,9 y 1,3 veces la mediana. Nunca más del doble.
5. Del TF-IDF quita lo que sea navegación, marca o ciudad de la competencia.

**Puerta 3:** `tfidf.json` existe y tienes la tabla de cobertura con cada subtema asignado a H2, H3, párrafo o «fuera».

## Fase 4. Estructura, intención de cada H2 y aporte propio

Lee `referencias/estilo-redaccion.md` (sección Encabezados) y `referencias/aporte-propio.md`.

1. Estructura inductiva, de lo básico a lo que resuelve el dolor principal. Entre 4 y 7 H2 más el final. Cada H2 es **una pregunta del lector, en sus palabras**, con una keyword o término TF-IDF.
2. Escribe `DATOS/h2_config.json` (formato en la cabecera de `h2_check.py`) con 1 o 2 búsquedas reales por H2 y lanza:
```
python3 h2_check.py DATOS/h2_config.json --titulos > DATOS/h2_check.txt
```
3. Decide cada H2 leyendo `h2_check.txt`:
   - 4 o más URLs en común con la principal y títulos del tema: **misma intención**.
   - Pocas URLs en común, pero el top son guías del mismo tema que responden a esa duda: **misma intención** (SERP fragmentada).
   - Más URLs en común con un hermano, o títulos de su tema: **es del hermano**, aquí va una frase y un enlace.
   - El top es otro tipo de página (fichas, servicios, fármacos, vídeos, foros): **otra intención**, no va en encabezados.
4. Apunta los aportes propios (mínimo 3) y en qué H2 va cada uno.

**Puerta 4:** cada H2 tiene veredicto «misma intención» en la tabla y hay 3 o más aportes propios con su origen (dato del cliente, experiencia, comparación propia…).

## Fase 5. Briefing

Rellena `plantillas/plantilla-briefing.md` en `{ruta-cliente}/Artículos/Briefings/Briefing - {Keyword}.md`. Incluye los metadatos (H1, title ≤ 60, meta ≤ 155, slug, frase clave), el enlazado previsto y el plan de imágenes (`referencias/imagenes.md`).

```
python3 metadatos.py --kw "principal" --title "…" --meta "…" --h1 "…" --slug "…"
```

**Puerta 5:** `metadatos.py` sin FALLO, el briefing presentado y **el OK del responsable**. Sin OK no se redacta.

## Fase 6. Redacción y repaso

Antes de escribir una sola línea, lee en este orden:
1. `referencias/estilo-redaccion.md` (entero).
2. `referencias/introduccion.md` (la intro y el cierre tienen fórmula fija).
3. `referencias/formatos-cms.md` (bloques y shortcodes del CMS del cliente).
4. `referencias/frases-ia.md` (lo que no se escribe).

Escribe el borrador en `{ruta-cliente}/Artículos/Borradores/{slug}.html` en el formato del CMS, **sección a sección**, siguiendo la estructura aprobada. Al terminar cada H2, relee su primer párrafo: ¿responde a la pregunta del encabezado en la primera frase?

Después, la puerta automática:

```
python3 revisar.py BORRADOR.html --kw "principal" --marca "Marca" --tfidf DATOS/tfidf.json \
    --corpus DATOS/corpus.json [--hermanos otro1.html otro2.html …] [--boton-forzado]
```

- Corrige **todos los FALLO** y vuelve a lanzarlo hasta que no quede ninguno.
- Revisa cada AVISO: corrígelo o justifica por qué se queda.
- Después **léelo entero frase a frase** con la lista de `referencias/frases-ia.md` delante. El script no sustituye a la lectura: caza lo mecánico, no lo que suena raro.

**Puerta 6:** `revisar.py` termina con «0 FALLO», has leído el texto entero y has comprobado que cada dato del cliente está confirmado en su memoria.

## Fase 7. Imágenes

Sigue `referencias/imagenes.md`: una destacada más 1 imagen cada 2 o 3 H2, misma conversación y estilo, paleta del cliente, proporciones reales, sin texto. Si existe una skill de generación de imágenes en el entorno (p. ej. `generar-imagen`), úsala. Después:

```
python3 imagenes.py CARPETA_IMAGENES/{slug} ruta/origen.jpeg nombre-seo [otra.jpeg otro-nombre …]
```

**Puerta 7:** cada imagen en WebP de 1.200 px y menos de 150 KB, con nombre en kebab-case y alt descriptivo escrito.

## Fase 8. Publicación

Sigue `referencias/publicacion.md`: comprobar que el slug no existe, publicar con autor, categoría, destacada y SEO, y verificar en vivo.

```
python3 verificar_live.py URL --kw "principal" --h2 N --title "…" --meta "…"
```

**Puerta 8:** `verificar_live.py` sin FALLO (200, un H1, los N H2, sin shortcodes sin procesar, imágenes con alt, title y meta correctos).

## Fase 9. Después de publicar

1. **Enlaces entrantes** desde los hermanos publicados y la landing, sobre frases que ya existen. Busca candidatas con `python3 anchors.py URL_ORIGEN "patrón|otro patrón"` y compruébalas en vivo.
2. **Indexación:** Search Console (inspección de URL) para el artículo; Bing e IndexNow también para las páginas que ahora lo enlazan.
3. **Calendario:** fila hecha con fecha y URL, fusionadas con su URL y pendientes reprogramados si toca.
4. **Registro de acciones**, si el equipo lo lleva: una fila por acción real, con la hora del sistema.
5. **Memoria del proyecto:** qué se publicó, anchors reservados para artículos futuros y siguiente artículo.

**Puerta 9:** enlaces entrantes comprobados en vivo y borradores locales actualizados con ellos.
