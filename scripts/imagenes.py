"""Mueve imágenes de Gemini desde ~/Downloads a la carpeta del artículo y las pasa a WebP de 1200 px (cwebp -q 80).

Uso: python3 imagenes.py CARPETA_ARTICULO Gemini_Generated_Image_xxx.jpeg nombre-seo [otro.jpeg otro-nombre ...]
Deja los originales en CARPETA_ARTICULO/original/ con el nombre SEO.
"""
import os, shutil, subprocess, sys

dst = sys.argv[1]
orig = os.path.join(dst, "original")
os.makedirs(orig, exist_ok=True)
dl = os.path.expanduser("~/Downloads")
pares = sys.argv[2:]
for src, nombre in zip(pares[::2], pares[1::2]):
    s = os.path.join(dl, src)
    o = os.path.join(orig, nombre + ".jpeg")
    if os.path.exists(s):
        shutil.move(s, o)
    w = os.path.join(dst, nombre + ".webp")
    subprocess.run(["cwebp", "-quiet", "-q", "80", "-m", "6", "-metadata", "none", "-resize", "1200", "0", o, "-o", w], check=True)
    print(nombre, os.path.getsize(w) // 1024, "KB")
