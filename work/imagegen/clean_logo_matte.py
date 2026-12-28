from pathlib import Path

from PIL import Image


source = Path("public/perennia-logo-transparent.png")
image = Image.open(source).convert("RGBA")
pixels = []

for red, green, blue, alpha in image.getdata():
    brightness = max(red, green, blue)
    # Remove the generated navy plate while preserving luminous heart lines,
    # stars and their soft blue/violet bloom.
    matte = max(0.0, min(1.0, (brightness - 152) / 56))
    pixels.append((red, green, blue, round(alpha * matte)))

image.putdata(pixels)
image.save(source, optimize=True)
