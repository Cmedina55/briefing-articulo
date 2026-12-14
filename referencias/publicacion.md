# Publicación y después

## Antes de publicar

- [ ] OK del responsable al borrador.
- [ ] `revisar.py` con 0 FALLO.
- [ ] El slug no existe ya (ni como entrada, ni como página, ni como redirección).
- [ ] Imágenes subidas con alt; IDs puestos en los bloques.
- [ ] `metadatos.py` sin FALLO.

## Publicar

Según la memoria del cliente:
- Autor (en YMYL, el profesional colegiado), categoría, etiquetas si las usa.
- Destacada, comentarios abiertos o cerrados.
- Plugin SEO: title (≤ 60), metadescripción (≤ 155), frase clave, `og:image`.
- Fecha de publicación (y de actualización si el tema la muestra).

### Metadatos que funcionan

| Campo | Fórmula | Ejemplo |
|---|---|---|
| Title | Keyword al principio + promesa o matiz + marca si cabe | «Caries leve: cómo reconocerla y tratarla \| Marca» |
| Meta | Respuesta corta + qué encontrará + llamada suave, 140-155 caracteres | «Una caries leve solo afecta al esmalte y a veces se frena sin empaste. Te contamos cómo reconocerla y qué tratamiento necesita.» |
| Slug | Keyword en kebab-case, sin palabras vacías ni fechas | `/caries-leve/` |
| H1 | Distinto del title, puede llevar «:» | «Caries leve: cómo reconocerla y tratarla antes de que avance» |

En YMYL, nada de promesas ni precios que no coincidan con la landing.

## Verificar en vivo

```
python3 verificar_live.py URL --kw "principal" --h2 N --title "…" --meta "…"
```

Comprueba: código 200, un solo H1, el número de H2, que no hay shortcodes sin procesar (`[su_`, `[/`), imágenes con alt, title y description, canonical a sí misma y que no hay `noindex`. Si el sitio tiene caché, añade `?nocache=TIMESTAMP` a la URL para ver la versión nueva.

Además, abre la página y mira los botones: **que el texto se vea** (trampa del contraste en `formatos-cms.md`).

## Después de publicar

### 1. Enlaces entrantes (sobre texto que ya existe)

Para cada hermano publicado y la landing:
```
python3 anchors.py URL_ORIGEN "patrón 1|patrón 2"
```
Lista las frases del artículo de origen que ya hablan del tema nuevo, con su contexto. Elige la más cercana a la intención del destino y **envuelve solo esa frase** con el enlace, sin cambiar ni una palabra. Si la frase está en negrita, el enlace envuelve la negrita. Si no hay ninguna frase que encaje, no hay enlace desde ese artículo (no se inventa).

Comprueba un enlace por artículo en vivo y actualiza los borradores locales.

Los anchors que encajan mejor con un artículo futuro se apuntan como **reservados** en la memoria del proyecto.

### 2. Indexación

- **Google Search Console:** inspección de URL y «Solicitar indexación» para el artículo (no para las páginas que solo cambian un enlace, salvo la landing). La Indexing API de Google no vale para artículos.
- **Bing Webmaster Tools** (envío de URLs) e **IndexNow** si el sitio tiene clave: el artículo y las páginas que ahora lo enlazan.

### 3. Calendario

Fila hecha con fecha y URL; las filas fusionadas con la URL del artículo que las absorbe; los pendientes reprogramados si toca.

### 4. Registro y memoria

- Registro de acciones del equipo, si existe: una fila por acción real (publicado, enlaces, indexación), hora del sistema, sin consultas ni lecturas.
- Memoria del proyecto: qué se publicó, anchors reservados, enlaces que quedan pendientes cuando se publiquen otros hermanos y siguiente artículo.

### 5. Medir (a las 4-6 semanas)

En Search Console, filtro por la URL: impresiones, posición media y consultas que atrae. Si atrae consultas que el artículo no responde bien, es candidato al modo revisión (`revision-articulos.md`).
