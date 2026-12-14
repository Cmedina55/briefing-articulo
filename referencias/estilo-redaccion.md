# Estilo de redacción de artículos (blog / informacional)

> Solo para artículos. **No vale para landings** ni páginas de servicio, que tienen otra estructura.
> El **tono y el diccionario** concretos (qué palabras usar o evitar) son de cada marca y están en la memoria de su proyecto. Esto es el estilo estructural común.

## Regla 0. Despacio, y revisa lo que genera la IA

- **Lee el texto entero, frase a frase**, y cambia lo que no suene natural. No entregues nada sin esa lectura.
- Caza **artefactos de IA**: frases raras o sin sentido, redundancias, relleno, fórmulas de `frases-ia.md`.
- **Nunca nombres conceptos ni métodos dentro del artículo** («BLUF», «information gain», «bucket brigade», «gray copy», «E-E-A-T»…). Son guía interna y nunca aparecen en el texto.
- Mejor lento y bien que rápido y corrigiendo.

## Densidad y formato

| Regla | Cómo se cumple | Lo comprueba |
|---|---|---|
| Párrafos cortos | Máximo 3-4 líneas, unas 60 palabras | `revisar.py` |
| Negrita en cada párrafo | Al menos una palabra o frase clave en `<strong>`, la que da la respuesta | `revisar.py` |
| Romper la monotonía | Al menos 1 tabla y 1 lista en artículos de más de 1.000 palabras; nunca más de 4 párrafos seguidos sin lista, tabla, caja, imagen o encabezado | `revisar.py` |
| Imágenes | Destacada más ~1 imagen cada 2 o 3 H2 en artículos largos | `revisar.py` |
| Keyword | Natural. En H1, primera frase de la intro, algún H2, el H2 final y la meta. Sin keyword stuffing | `revisar.py` |

**La negrita marca la respuesta, no adorna.** Si alguien lee solo las negritas, tiene que entender el artículo.

**Tono:** el del profesional del sector hablando a un cliente. Segunda persona («si notas…») o primera del plural («te lo revisamos»). Sin adjetivos vacíos («increíble», «maravilloso») ni absolutos («todos», «siempre», «jamás», «nunca»), salvo que el dato lo sostenga.

**Frases:** cortas, sujeto y verbo pronto. Una idea por frase. Datos concretos (cifras, plazos, rangos) mejor que vaguedades, solo si están confirmados.

## Introducción (exactamente 2 párrafos)

Fórmula y ejemplos en `introduccion.md`. Resumen:
1. **Punto de dolor + keyword natural** en la primera frase.
2. **Qué va a encontrar y la respuesta corta**, ya resuelta, sin anunciar el método.

## Encabezados

- **H1:** keyword al principio y una promesa. Puede llevar «:» si ayuda («Caries leve: cómo reconocerla y tratarla antes de que avance»).
- **Estructura inductiva, de menos a más:** de lo básico (qué es, cómo se reconoce) al encabezado que resuelve el dolor principal (cómo se trata, qué hacer).
- **Los justos.** Cada H2 resuelve **una micro-intención** y no se pisan entre sí. Si un tema es amplio, va a otro artículo.
- **Cada H2 es una duda del lector, dicha como él la diría:** «¿Cómo saber si tienes una caries pequeña?», no «Diagnóstico de la caries incipiente». Nada de títulos de informe o de índice.
- **Cada H2 con la misma intención que la principal, comprobado en su SERP** (fase 4).
- **Keywords naturales:** dale la vuelta a la keyword para que suene a pregunta real; no la cortes y la pegues.
- **Prohibidos los dos puntos en H2 y H3.** Mal: «Tratamiento: opciones según la fase». Bien: «¿Cómo se trata una caries leve?».
- **Prohibido el punto medio «·»** en cualquier texto.
- **H3 y H4 solo si hay profundidad** (al menos 2 H3 por H2). **Coherencia total:** los H3 de un H2 siguen el mismo criterio (todos pasos, todos tipos o todas opciones), nunca mezclados.
- Los H3 también se dicen al lector y pueden llevar la condición: «Flúor y control, si todavía es una mancha».

## Cuerpo de cada encabezado

- **Si el H2 tiene H3:** el primer párrafo introduce los H3 («Estas son las tres opciones habituales:»).
- **Si no tiene H3:** **la primera frase responde a la pregunta del H2**, en 40-60 palabras que se entiendan solas (es lo que extraen Google y las IA). Después se amplía: por qué, matices, ejemplo, cuándo no.
- Definiciones («¿Qué es…?») en una caja de nota destacada (ver `formatos-cms.md`), una frase que se pueda citar sola.
- Comparaciones (fases, tipos, opciones, precios) en **tabla**. Pasos, síntomas, hábitos en **lista**.

## Caja de CTA intermedia

Una caja a mitad del artículo, después del H2 que resuelve el dolor principal (normalmente «cómo se trata»):
- Título corto en forma de pregunta que retome el dolor.
- Una frase con lo que hace la marca en ese caso concreto.
- **Botón real** con copy corto («Pedir cita», «Solicitar presupuesto») hacia la URL que indica el cliente.

## Último H2 (SEO local + conversión), exactamente 3 párrafos

- Título = **keyword + marca + localidad**, natural: «Si tienes una caries leve, en [Marca] te la revisamos en [Barrio]».
1. **Conclusión:** el resumen del artículo en 2-3 frases, con la idea que se tiene que llevar el lector.
2. **Cierre de marca:** qué hace la marca en este caso (primera visita, diagnóstico, financiación, ubicación). Solo datos confirmados.
3. **CTA:** frase corta que invita a actuar y termina en el **botón real** (caja final). Mapa o «cómo llegar» si el cliente lo usa, entre el párrafo 2 y el 3.

Las cajas y shortcodes no cuentan como párrafo.

## CTAs y enlaces

- El CTA destacado va en una **caja** que resalte del texto.
- El botón es **un botón**, no un texto enlazado, con copy **corto**. Comprueba el contraste del texto del botón (ver `formatos-cms.md`).
- **URL de destino: la que indica el cliente** (calendario u observaciones). Nunca inventada.
- **Enlaces internos sobre texto que ya existe.** Al redactar, enlaza a los hermanos publicados y a la landing donde la frase ya hable de ellos. No anuncies los enlaces («lee más aquí», «te lo contamos en…»): el anchor es la propia frase. Si la frase está en negrita, el enlace envuelve la negrita.
- Un enlace a la landing del clúster como mínimo; uno a cada hermano publicado cuando el texto lo pida; ninguno a la competencia.

## YMYL (salud, legal, finanzas)

- Firma de un profesional colegiado y fecha de actualización.
- Sin dosis, sin fármacos con nombre comercial, sin remedios caseros (si la intención es esa, el artículo los desaconseja y lleva a la consulta).
- Sin promesas: «sin dolor», «garantizado», «100 %», «definitivo», «para siempre».
- Signos de alarma con derivación («si hay fiebre o hinchazón que avanza, acude a urgencias»).
- Precios y plazos que coincidan con la landing.
