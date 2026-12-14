# Modo B: revisar y adaptar un artículo publicado

Para artículos que ya existen: los que no posicionan, los que bajaron, los escritos antes de este proceso o los que hay que adaptar al estilo. **La URL no cambia** salvo que se decida fusionar o redirigir.

## Paso 1. Datos antes de tocar nada

1. **Search Console** (últimos 3 meses frente a los 3 anteriores, filtro por la URL):
   - Clics, impresiones, CTR y posición media.
   - **Consultas que atrae**, con impresiones y posición. Guárdalas en `DATOS/gsc.csv` (columnas `query,clicks,impressions,position`).
2. **¿Para qué keyword debería posicionar?** La de la estrategia o el calendario. Si las consultas de GSC apuntan a otra intención, apúntalo.
3. **Copia de seguridad** del contenido actual (HTML del editor) en la carpeta temporal antes de cambiar nada.

## Paso 2. Auditoría automática

```
python3 auditar.py URL --kw "principal" DATOS [--gsc DATOS/gsc.csv] [--tfidf DATOS/tfidf.json] [--subtemas DATOS/subtemas.json]
```

Si aún no hay `tfidf.json` ni `subtemas.json`, haz antes las fases 2 y 3 del modo nuevo con la keyword principal (`serp.py`, `corpus.py`, `analisis.py`). `auditar.py`:
- Descarga el artículo en vivo y lo pasa por las mismas comprobaciones que `revisar.py`.
- Compara su extensión con la mediana del top.
- Lista los **subtemas que el top trata y el artículo no** (con `--subtemas`).
- Lista los **términos TF-IDF ausentes o escasos** (con `--tfidf`).
- Cruza las **consultas de GSC** con el texto: las que tienen impresiones y no aparecen en el artículo son huecos.
- Saca la estructura actual de H1-H3.

## Paso 3. Diagnóstico y decisión

Con la auditoría, decide **una** de estas acciones y preséntala al responsable con los datos:

| Situación | Acción |
|---|---|
| Intención correcta, buena cobertura, solo fallos de estilo | **Optimizar estilo**: intro, negritas, párrafos, frases de IA, cierre |
| Intención correcta, faltan subtemas o términos del top | **Ampliar**: H2 o H3 nuevos (comprobados con `h2_check.py`), tablas, aporte propio |
| Atrae consultas de otra intención con impresiones | **Separar**: esa intención va a un artículo nuevo (calendario) o al hermano que la cubre |
| Misma intención que otro artículo del sitio (canibalización: las dos URLs alternan para las mismas consultas) | **Fusionar**: el contenido útil al de más clics y 301 del otro |
| Tema sin búsquedas, sin tráfico ni enlaces, o contenido peligroso (YMYL) | **Redirigir** (301 al más cercano) o **eliminar** (410) |
| Posición 4-15 y CTR bajo para su posición | **Title y meta**: probar primero solo esto y medir 3-4 semanas |

Nunca toques las keywords de las landings ni les quites el foco: el artículo apoya a la landing, no compite con ella.

## Paso 4. Plan de cambios (el briefing de la revisión)

Usa `plantillas/plantilla-revision.md`. Incluye:
- Los datos de GSC y la decisión.
- La estructura actual frente a la propuesta, H2 a H2: **se queda / se reescribe / se añade / se quita**, con el motivo.
- La tabla de intención de los H2 nuevos o cambiados (`h2_check.py`).
- Intro y cierre nuevos si no cumplen la fórmula.
- Aportes propios que se añaden.
- Enlaces internos: los que se mantienen, los nuevos (sobre texto existente) y los rotos.

**Espera el OK** antes de reescribir.

## Paso 5. Reescritura

Reglas de la revisión:
- **Conserva lo que funciona.** Los párrafos que ya responden bien y las frases que llevan enlaces entrantes se mantienen (los anchors de otros artículos apuntan a esta URL; no rompas el contexto).
- **Cambia la URL solo si es imprescindible**, y entonces con 301.
- **Las secciones que posicionan** (las que contienen las consultas de GSC con clics) se mejoran, no se quitan.
- Aplica toda la fase 6 del modo nuevo: `estilo-redaccion.md`, `introduccion.md`, `frases-ia.md` y `revisar.py` hasta 0 FALLO.
- Actualiza la **fecha de modificación** y, en YMYL, la línea de revisión del profesional.

## Paso 6. Publicar y medir

- Sustituye el contenido (sin cambiar slug, autor ni fecha de publicación original).
- `verificar_live.py`, solicitud de indexación en Search Console y Bing.
- Apunta en la memoria del proyecto la fecha del cambio y qué se cambió, para medir a las 4-6 semanas frente al mismo periodo anterior.
- Si solo se cambió title y meta, no toques el contenido hasta medir.
