# Imágenes

## Cuántas y dónde

| Extensión | Imágenes |
|---|---|
| Hasta 1.000 palabras | Destacada + 1 |
| 1.000-2.000 | Destacada + 2 o 3 |
| Más de 2.000 | Destacada + ~1 cada 2 H2 |

Cada imagen **explica algo** del H2 donde va (un corte, un paso, una comparación, una escena real del problema). Nada de imágenes decorativas de stock genéricas.

La destacada tiene que ser **distinta de las de los hermanos** del clúster: otra escena, otro encuadre.

## Prompts (Gemini, otra IA o banco de fotos)

Plantilla, en el idioma de la herramienta:

> Genera una imagen [formato 16:9] de [sujeto concreto] en [escena], [luz], [encuadre u objetivo]. Estilo [fotográfico realista / ilustración limpia]. Paleta: [colores de la marca]. Sin texto, sin logotipos, sin marcas de agua visibles. [Restricciones de proporción.]

Reglas:
- **Todas las imágenes del artículo en la misma conversación**, para que mantengan el estilo.
- **Empieza cada prompt por «Genera una imagen…».** Un «ahora otra» a secas puede dar un rechazo.
- **Paleta de la marca** (de su memoria) en cada prompt.
- **Sin texto.** Las IA lo deforman.
- **Proporciones reales en objetos técnicos o clínicos.** Las IA exageran (un implante con tornillo de ferretería, una caries como un cráter). Pide el tamaño real y un elemento que dé escala: «pieza de unos 2 cm, rosca muy fina, ocupa un tercio de la imagen». Revisa la escala antes de descargar.
- **Personas:** genéricas, nunca caras reales ni nada que parezca una foto real de un paciente o del negocio sin decirlo.
- YMYL: nada de imágenes que muestren lesiones de forma alarmante o resultados que no se pueden prometer.

Revisa cada imagen antes de descargarla: texto deformado, manos raras, proporciones falsas o algo que no cuadra. Pide el ajuste en el mismo chat («mantén todo igual pero…»). Máximo 3 o 4 ajustes; si no sale, prompt nuevo.

## Optimizar

```
python3 imagenes.py CARPETA_DESTINO origen.jpeg nombre-seo [otro.jpeg otro-nombre …]
```

- `origen` puede ser una ruta absoluta o un nombre de fichero de `~/Downloads`.
- Deja el original en `CARPETA_DESTINO/original/` y el WebP de 1.200 px de ancho en `CARPETA_DESTINO/`.
- Avisa si un WebP pasa de 150 KB.
- **Nombre SEO** en kebab-case, sin tildes, describiendo la imagen: `caries-leve-mancha-blanca-esmalte`.

Trampa de Chrome: la descarga puede quedarse un rato como `~/Downloads/.com.google.Chrome.XXXX` antes de renombrarse. Si `file` dice JPEG y el fichero termina en `ffd9`, ya está completo. Después limpia los duplicados.

## Alt

- Describe lo que se ve y su relación con el tema, en una frase de 8 a 15 palabras.
- La keyword solo si encaja de forma natural, y no en todas.
- Sin «imagen de», «foto de».

Bien: «Muela con una mancha blanca en el esmalte, primera señal de una caries leve».
Mal: «caries leve caries pequeña tratamiento caries».

## Subir

Lo que use el cliente (subidor de medios del CMS, API, MCP). Después:
- Alt en cada adjunto.
- Destacada asignada en la entrada y como `og:image` en el plugin SEO.
- **Si cambias la destacada de un artículo publicado**, el plugin SEO puede seguir sirviendo la anterior en `og:image` desde su caché: fíjala a mano.
- No borres imágenes viejas de la biblioteca sin permiso: es un borrado permanente.
