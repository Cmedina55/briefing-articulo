# Frases y vicios de IA que no se escriben

`revisar.py` detecta la mayoría (lista `VIGILAR` y `PROHIBIDAS`). Esta lista es para la lectura frase a frase: el script no caza lo que suena raro.

## Prohibidas (FALLO en `revisar.py`)

| No | Por qué | En su lugar |
|---|---|---|
| «En el mundo de…», «En el ámbito de…», «Hoy en día…», «En la actualidad…» | Relleno de arranque | Empieza por el dolor o la respuesta |
| «En este artículo te contamos todo sobre…», «la guía definitiva», «todo lo que necesitas saber» | Promesa vacía | «Aquí te explicamos [A], [B] y [C]» |
| «Cabe destacar», «Es importante destacar», «Vale la pena mencionar» | Anuncia en vez de decir | Dilo |
| «Sin duda», «Sin lugar a dudas», «Indudablemente» | Absoluto vacío | Quítalo |
| «En resumen», «En conclusión», «Para concluir» (dentro del texto) | Muletilla | El H2 final ya es la conclusión |
| «Juega un papel crucial / fundamental», «es clave», «es esencial» | Cliché | Di qué hace exactamente |
| «Adentrémonos», «Exploremos», «Descubre», «Sumérgete» | Tono de IA traducida | Verbo concreto |
| «Un sinfín de», «Una amplia gama de», «Multitud de» | Vago | Cifra o ejemplos |
| «Ya sea… o…» encadenado, «No solo… sino también…» repetido | Estructura de IA | Frase directa |
| «Garantizado», «sin dolor», «100 %», «definitivo», «para siempre» (YMYL) | Promesa sanitaria o legal | Rango real y condición |
| Nombres de método: BLUF, E-E-A-T, information gain, gray copy, TF-IDF, bucket brigade | Guía interna | Nunca en el texto |
| Punto medio «·» como separador | Regla de estilo | Guion, «|» o coma |
| Dos puntos en H2 o H3 | Suena a IA | Reformula como pregunta |

## A vigilar (AVISO: máx. 2 por artículo cada una)

«además», «por eso», «así que», «suele», «conviene», «siempre», «nunca», «todos», «todas», «muy», «realmente», «básicamente», «simplemente», «fundamental», «importante», «clave», «eficaz», «óptimo», «garantiza», «asegura».

## Vicios de estructura (solo leyendo)

- **Tríadas automáticas:** tres adjetivos o tres ejemplos en cada frase («rápido, sencillo y eficaz»). Deja uno o dos.
- **Frase final que repite el párrafo** («Así, podrás disfrutar de una sonrisa sana»). Bórrala.
- **Pregunta retórica + respuesta en cada párrafo.** Una o dos por artículo, no en todos.
- **Mismo arranque en párrafos seguidos** («Es importante…», «Es recomendable…»). Varía.
- **Paralelismos perfectos** en todas las listas (todas las viñetas con la misma longitud y estructura). Que suenen a persona.
- **Conectores en cadena:** «Además… Por otro lado… Asimismo…». Quita la mitad.
- **Hedging en todo** («podría», «puede que», «en algunos casos») cuando el dato es claro. Afirma lo que se sabe.
- **Frases copiadas de otros artículos del cliente:** `revisar.py --hermanos` las marca. Reescríbelas: cada artículo dice lo suyo.
- **Datos sin confirmar:** cifras, porcentajes, estudios, plazos. Si no vienen de la memoria del cliente o de una fuente citable, fuera.

## Prueba final de cada párrafo

1. ¿Lo diría así un profesional del sector a un cliente en persona?
2. ¿Si lo quito, se pierde algo? Si no, fuera.
3. ¿Tiene una negrita que marque la respuesta?
4. ¿Hay alguna palabra de la lista de arriba?
