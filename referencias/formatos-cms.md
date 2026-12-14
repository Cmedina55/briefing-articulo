# Formatos del CMS: bloques, shortcodes y cajas

Escribe el borrador directamente en el formato del CMS del cliente, para pegar o publicar sin retocar. **Los colores, iconos y URLs concretos de cada marca están en su memoria**; aquí van las piezas y las trampas.

Antes de escribir, abre un artículo ya publicado del mismo cliente y copia su estructura de cajas y botones. Si el cliente tiene un patrón, se sigue el suyo.

## WordPress con Gutenberg

Cada pieza es un bloque con su comentario. Sin el comentario, Gutenberg lo convierte en bloque clásico.

```html
<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">Keyword: promesa</h1>
<!-- /wp:heading -->

<!-- wp:post-featured-image /-->

<!-- wp:paragraph -->
<p>Texto con <strong>negrita</strong> y <a href="URL">enlace</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">¿Pregunta del lector?</h2>
<!-- /wp:heading -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Opción concreta, si se da tal caso</h3>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list"><!-- wp:list-item -->
<li>Elemento</li>
<!-- /wp:list-item --></ul>
<!-- /wp:list -->

<!-- wp:table -->
<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>Columna</th><th>Columna</th></tr></thead><tbody><tr><td><strong>Fila</strong></td><td>Dato</td></tr></tbody></table></figure>
<!-- /wp:table -->

<!-- wp:image {"id":123,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="URL.webp" alt="Alt descriptivo" class="wp-image-123"/></figure>
<!-- /wp:image -->

<!-- wp:shortcode -->
[shortcode]
<!-- /wp:shortcode -->
```

Notas:
- La destacada se muestra con `<!-- wp:post-featured-image /-->` justo después del H1, si el tema del cliente lo hace así en el resto de artículos.
- En el borrador, las imágenes que aún no están subidas van como comentario `<!-- IMAGEN: nombre-seo.webp | alt: … -->` en su sitio. Al subirlas se sustituyen por el bloque con su `id`.
- Las listas de Gutenberg llevan cada `<li>` envuelto en su `wp:list-item`.

## Shortcodes Ultimate (`su_*`)

Los más usados en artículos:

| Pieza | Shortcode | Para qué |
|---|---|---|
| Definición destacada | `[su_note note_color="#…" text_color="#…" radius="0"]…[/su_note]` | La respuesta del «¿Qué es…?» en una frase citable |
| Caja de CTA intermedia | `[su_box title="¿Pregunta?" style="flat" box_color="#…" radius="0"]…[/su_box]` | CTA a mitad del artículo |
| Botón | `[su_button url="…" style="flat" background="#…" color="#ffffff" size="7" center="yes" radius="0" icon="icon: …" icon_color="#ffffff"]Texto[/su_button]` | CTA real |
| Mapa | `[su_gmap width="100%" height="450" responsive="yes" address="Nombre del negocio"]` | Cierre local |
| Espacio | `[su_spacer size="20"]` | Separar mapa y botón |

**Caja de CTA intermedia (patrón):**
```
<!-- wp:shortcode -->
[su_box title="¿Pregunta que retoma el dolor?" style="flat" box_color="#COLOR_MARCA" radius="0"]
<p style="text-align: center; margin-bottom: 15px;">Qué hace la marca en este caso, en una frase.</p>
[su_button url="URL_DEL_CLIENTE" style="flat" background="#COLOR_MARCA" color="#ffffff" size="7" center="yes" radius="0" icon="icon: calendar-check-o" icon_color="#ffffff"]Pedir cita[/su_button]
[/su_box]
<!-- /wp:shortcode -->
```

**Caja final (patrón):**
```
<!-- wp:shortcode -->
[su_note note_color="#COLOR_OSCURO" text_color="#ffffff" radius="0"]
<p style="text-align: center; font-size: 1.2em; margin-bottom: 15px;"><strong>Keyword: oferta concreta</strong></p>
<p style="text-align: center; margin-bottom: 20px;">Qué harás y qué sabrá antes de empezar.</p>
[su_button url="URL_DEL_CLIENTE" style="flat" background="#COLOR_MARCA" color="#ffffff" size="8" center="yes" radius="0" icon="icon: calendar-check-o" icon_color="#ffffff"]Pedir cita[/su_button]
[/su_note]
<!-- /wp:shortcode -->
```

### Trampas comprobadas

1. **Contraste del botón.** Algunos temas fuerzan el fondo de todos los `.su-button` con CSS (`background: … !important`). Si el texto del botón es del mismo color que ese fondo, el botón sale vacío. **Pon siempre `color` e `icon_color` que contrasten con el fondo real** (normalmente `#ffffff`). Comprueba en vivo que el texto se ve. `revisar.py --boton-forzado` da FALLO si un botón no lleva `color` e `icon_color` claros.
2. **Shortcodes sin procesar.** Si el plugin no está activo o el shortcode está mal cerrado, sale el texto «[su_button…]» en la página. `verificar_live.py` lo detecta.
3. **Comillas tipográficas.** Los atributos tienen que ir con comillas rectas `"`. Un editor que las cambia a `“ ”` rompe el shortcode.
4. **`<p>` dentro de shortcodes.** WordPress añade `<p>` y `<br>` vacíos alrededor de los shortcodes si hay saltos de línea sueltos. Mantén el shortcode entero dentro de un único bloque `wp:shortcode`.
5. **Enlaces externos** en botones (mapas, reservas): `target="blank"` y `rel="nofollow"`.

## Otros CMS

| CMS | Formato del borrador | Notas |
|---|---|---|
| WordPress clásico / constructores (Elementor, Themify, Divi) | HTML limpio (`<h2>`, `<p>`, `<ul>`, `<table>`) | Las cajas se montan con los módulos del constructor; deja un comentario `<!-- CAJA CTA: … -->` en su sitio |
| Webflow | HTML limpio para el campo Rich Text | Sin shortcodes. Las cajas, como bloques embebidos o componentes del CMS |
| Shopify (blog) | HTML limpio | Botón como `<a class="button" href="…">` si el tema lo estiliza |
| Markdown (Astro, Next, Hugo) | Markdown con front-matter | Componentes del proyecto para cajas y botones |

En todos: **un solo H1**, los H2 y H3 como etiquetas reales (no párrafos en negrita), tablas como `<table>` y botones como enlaces con clase de botón, nunca texto enlazado sin más.
