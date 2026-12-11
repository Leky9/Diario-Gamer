import os
from PIL import Image

ASSETS_DIR = "assets"
KEEP_ORIGINAL = {"favicon.png"}

for root, _, files in os.walk(ASSETS_DIR):
    for name in files:
        if name in KEEP_ORIGINAL:
            continue
        ext = os.path.splitext(name)[1].lower()
        if ext in {".jpg", ".jpeg", ".png"}:
            src = os.path.join(root, name)
            dst = os.path.splitext(src)[0] + ".webp"
            with Image.open(src) as im:
                im.save(dst, "WEBP", quality=82, method=6)
            os.remove(src)
            print(f"Converted {src} -> {dst}")
