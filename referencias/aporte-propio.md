# Aporte propio: cómo no escribir texto gris

**Texto gris** es el que podría estar en cualquier web del top cambiando el logo: correcto, completo y sin nada que no tenga ya el lector en el primer resultado. Google no tiene motivo para posicionarlo por encima, y las IA no lo citan porque no añade nada.

El TF-IDF y la cobertura del top te dicen **qué hay que tratar** (lo mínimo para competir). El aporte propio es **lo que ningún resultado del top dice** y hace que el tuyo sea el mejor. Las dos cosas hacen falta.

## Mínimo por artículo: 3 aportes, apuntados en el briefing con su origen

## Tipos de aporte (de más a menos valor)

| Tipo | Qué es | Ejemplo | De dónde sale |
|---|---|---|---|
| **Experiencia de la marca** | Lo que el profesional ve en su día a día y no está en los libros | «En consulta, la mayoría llega cuando ya hay sensibilidad al frío, no con la mancha» | Memoria del cliente, preguntas al cliente, reseñas |
| **Dato propio** | Precio, plazo, número de casos, protocolo propio | «La primera visita y la radiografía no tienen coste» | Memoria del cliente (solo confirmados) |
| **Pregunta escondida** (hidden gem) | Una duda real que el top no responde o responde mal | «¿Y si la mancha está entre dos muelas?» | PAA, búsquedas relacionadas, foros, GSC del cliente (queries con impresiones y sin respuesta), reseñas |
| **Comparación o tabla propia** | Ordena lo que el top cuenta disperso | Tabla «fase, hasta dónde llega, qué se nota, tratamiento» | Cruzar la cobertura del top |
| **Criterio de decisión** | Ayuda a decidir, no solo a saber: «si X, haz A; si Y, haz B» | «Si solo hay mancha, flúor; si hay hueco, empaste» | Lógica del tema + profesional |
| **Desmentido** | Corrige un error que repite el top o la gente | «No existe ningún remedio casero que elimine una caries» | Leer el top con ojo crítico |
| **Caso o ejemplo concreto** | Una situación real (anonimizada) que aterriza la explicación | «Un paciente con…» | Solo si el cliente lo facilita |

## Cómo encontrar las preguntas escondidas

1. `serp.py` imprime las **PAA** («Más preguntas») de cada búsqueda. Las que no estén respondidas en ningún H2 del top son candidatas.
2. En `encabezados.txt`, busca lo que **solo trata 1 o 2 páginas**: si es una duda real con la misma intención, es un hueco.
3. **Search Console** del cliente: consultas de la temática con impresiones, posición > 10 y que no tengan respuesta en el sitio.
4. **Búsquedas relacionadas** y autocompletado con «y si», «puedo», «es normal», «cuánto tarda», «qué pasa si».
5. Reseñas y preguntas reales al negocio.

Antes de meter una pregunta escondida como H2, compruébala con `h2_check.py`. Si no tiene volumen ni SERP propia, va como H3, párrafo o fila de tabla.

## Lo que NO es aporte

- Reformular lo que dice el top con otras palabras.
- Frases genéricas de marca («nuestro equipo de profesionales altamente cualificados»).
- Inventar casos, cifras, estudios o porcentajes. **Un dato sin fuente no se escribe.**
- Opiniones sin criterio («es la mejor opción»).

## Comprobación antes de redactar

- [ ] Hay al menos 3 aportes en el briefing, cada uno con su origen.
- [ ] Al menos uno es experiencia o dato propio de la marca.
- [ ] Cada aporte tiene asignado su H2.
- [ ] Ninguno es una cifra sin confirmar.

Después de redactar, `revisar.py --corpus` marca los párrafos que se parecen demasiado al top (frases casi copiadas): reescríbelos con el aporte propio o recórtalos.
