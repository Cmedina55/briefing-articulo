# Ejemplos

Un artículo real del proceso, con la marca, la dirección y los enlaces cambiados por datos ficticios.

| Fichero | Qué muestra |
|---|---|
| `articulo-ejemplo.html` | Borrador en Gutenberg que pasa `revisar.py` con 0 FALLO: intro de 2 párrafos, H2 en forma de pregunta, caja de definición, tabla, lista, H3 coherentes, caja de CTA intermedia, H2 final de 3 párrafos con mapa y caja final |
| `subtemas.json` | Subtemas del top con su regex (fase 3) |
| `h2_config.json` | Comprobación de intención de cada H2 (fase 4) |

Prueba:

```
python3 ../scripts/revisar.py articulo-ejemplo.html --kw "caries leve" --marca "Clínica Ejemplo" --boton-forzado
```
