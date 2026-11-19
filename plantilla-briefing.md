# Briefing · {Keyword} (artículo nuevo)

**Cliente:** {Cliente}
**Fecha:** {DD/MM/AAAA}
**Clúster:** {Tratamiento o categoría}, subclúster «{subclúster}». {Posición en el calendario y fusiones ya hechas.}

| Campo | Valor |
|---|---|
| URL propuesta | {https://…/slug/} |
| Autor propuesto | {nombre y colegiación si es YMYL} |
| Categoría | {categoría del CMS} |
| Landing a la que apoya | {URL} |
| Intención | Informacional: {qué quiere resolver quien busca} |
| YMYL | {nivel y reglas que aplican} |
| Extensión objetivo | {rango}. El top va de {mín} a {máx} y la mediana está en {mediana}. |
| Dificultad | {quién domina el top y qué tiene ya el cliente en GSC} |

## 1. Primero: ¿es otra intención que lo publicado y que los hermanos?

- **Con {hermano publicado}:** {URLs en común y tipo de página}. **{Veredicto}.**
- **Con {hermano pendiente}:** … **Propuesta: {fusionar / artículo propio}.**

## 2. Keywords

Fuente: GKP ({país, idioma}). SERPs de Serper del {fechas}.

| Keyword | Vol. | Dónde va |
|---|---|---|
| **{principal}** | {vol} | H1, introducción y … |
| {secundaria} | {vol} | {H2 / texto} |

**Fuera:** {keywords descartadas y por qué (otra SERP, otra intención)}.

## 3. Canibalización y reparto con lo publicado y lo pendiente

| Subtema | Lo cubre a fondo | Aquí |
|---|---|---|
| {subtema} | {artículo hermano} | {una frase y enlace / nada / fila de tabla} |

## 4. Contraste con la SERP

**Corpus:** {N} páginas con texto del top de {kws}: {dominios}. {Las que no se pudieron leer.}

| Subtema | Páginas (texto / encabezado) | Dónde va |
|---|---|---|
| {subtema} | {t} / {h} | **H2 {n}** / H3 / párrafo / **Fuera (YMYL)** |

### Intención de cada H2 en su propia SERP

Comprobada con `h2_check.py`. Columnas: **URLs princ.** (en común con la principal), **Títulos** (resultados que hablan del tema), **Hermanos** (máximo de URLs en común con un artículo hermano).

| H2 | Búsqueda comprobada | URLs princ. | Títulos | Hermanos | Veredicto |
|---|---|---|---|---|---|
| 1 | {búsqueda} | {n}/10 | {n}/{n} | {n}/10 | Misma intención |
| — | {búsqueda con otra intención} | {n}/10 | {n}/{n} | {n}/10 | **Otra intención: no va en encabezados** |

### Términos TF-IDF

Calculados frente a {fondo}; repeticiones orientativas para {N} palabras.

| Término | Páginas (de {N}) | Repeticiones | Dónde |
|---|---|---|---|
| {término} | {n} | {n} | {H2} |

## 5. Datos del cliente

- {Datos confirmados: precios, servicios, horarios, ubicación.}
- **Sin dato:** {lo que falta y no se pondrá hasta que lo confirmen.}

## 6. Metadatos

| Campo | Propuesta |
|---|---|
| H1 | {puede llevar dos puntos} |
| SEO title | {≤ 60 caracteres} ({n} caracteres) |
| Metadescripción | {≤ 155} ({n} caracteres) |
| Frase clave | {kw} |
| Slug | {slug} |

## 7. Estructura ({n} H2 más el final)

### Introducción (2 párrafos)
1. **Dolor y keyword.**
2. **Qué vas a encontrar** y respuesta directa.

### H2 1 · {pregunta del lector, sin dos puntos}
- **Primer párrafo:** {responde directo / introduce los H3}.
- {contenido, H3 si hay profundidad, tabla o lista}

### H2 final · {keyword + marca + localidad}
**Exactamente 3 párrafos:** conclusión, cierre de marca y llamada a la acción con botón real, hacia {URL}.

## 8. Enlazado interno

**Salientes al publicar:** {landing, hermanos}.
**Pendientes, cuando se publique cada uno:** {artículo (dónde)}.
**Entrantes:** {página: frase exacta que ya existe y anchor}. **Reservados para otros artículos:** {anchor → artículo}.

## 9. Imágenes

1. **Destacada (16:9):** {escena}, distinta de las de los hermanos.
2. **H2 {n}:** {escena}.

## 10. Implementación

- {CMS, autor, categoría, SEO.}
- **Después de publicar:** enlaces entrantes, indexación (GSC, Bing, IndexNow), calendario y registro.

---

*Datos del análisis en `Artículos/Briefings/datos/{slug}/`.*
