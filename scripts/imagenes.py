"""Fase 7: mueve las imágenes a la carpeta del artículo y las pasa a WebP de 1.200 px (cwebp -q 80).

Uso:
  python3 imagenes.py CARPETA_ARTICULO origen.jpeg nombre-seo [otro.png otro-nombre ...]

origen: ruta absoluta o nombre de un fichero de ~/Downloads (p. ej. Gemini_Generated_Image_xxx.jpeg).
nombre-seo: kebab-case, sin tildes ni extensión.
Deja el original en CARPETA_ARTICULO/original/ con el nombre SEO. Avisa si un WebP pasa de 150 KB.
Sin cwebp, usa sips (macOS) para redimensionar y avisa de que falta la conversión a WebP.
"""
import os, re, shutil, subprocess, sys

if len(sys.argv) < 4 or len(sys.argv) % 2:
    sys.exit(__doc__)
dst = sys.argv[1]
orig = os.path.join(dst, "original")
os.makedirs(orig, exist_ok=True)
dl = os.path.expanduser("~/Downloads")
cwebp = shutil.which("cwebp")
pares = sys.argv[2:]
for src, nombre in zip(pares[::2], pares[1::2]):
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nombre):
        sys.exit(f"Nombre SEO no válido: {nombre} (kebab-case, sin tildes)")
    s = src if os.path.isabs(src) else os.path.join(dl, src)
    ext = os.path.splitext(s)[1].lower() or ".jpeg"
    o = os.path.join(orig, nombre + ext)
    if os.path.exists(s):
        shutil.move(s, o)
    elif not os.path.exists(o):
        sys.exit(f"No encuentro {s}")
    if cwebp:
        w = os.path.join(dst, nombre + ".webp")
        subprocess.run([cwebp, "-quiet", "-q", "80", "-m", "6", "-metadata", "none", "-resize", "1200", "0", o, "-o", w], check=True)
    else:
        w = os.path.join(dst, nombre + ext)
        shutil.copy(o, w)
        subprocess.run(["sips", "--resampleWidth", "1200", w], check=True, capture_output=True)
        print("AVISO sin cwebp: queda en", ext, "(instala webp para convertir)")
    kb = os.path.getsize(w) // 1024
    print(nombre, kb, "KB" + ("  AVISO más de 150 KB" if kb > 150 else ""))
