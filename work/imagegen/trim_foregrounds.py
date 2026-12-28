from pathlib import Path

from PIL import Image


for source in Path("public/landing").glob("*-cutout.png"):
    image = Image.open(source).convert("RGBA")
    bounds = image.getchannel("A").getbbox()
    if not bounds:
        continue
    left, top, right, bottom = bounds
    padding = 24
    crop = (
        max(0, left - padding),
        max(0, top - padding),
        min(image.width, right + padding),
        min(image.height, bottom + padding),
    )
    image.crop(crop).save(source, optimize=True)
