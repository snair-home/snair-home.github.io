"""Generate docs/og-image.png, the 1200x630 social preview card.

Uses the site's terracotta palette. Regenerate and commit after any
branding change: .venv/bin/python scripts/make_og_image.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = "#e0955c"       # pastel terracotta, same as the header
INK = "#3d2110"      # dark brown, same as header text
SUBTLE = "#6b4423"

def font(size, bold=True):
    path = "/System/Library/Fonts/Helvetica.ttc"
    return ImageFont.truetype(path, size, index=1 if bold else 0)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# thin darker band along the bottom for depth
d.rectangle([0, H - 14, W, H], fill="#c97a3f")

d.text((80, 180), "Shailesh Nair", font=font(96), fill=INK)
d.text((82, 310), "Lead Data Engineer", font=font(54), fill=INK)
d.text((82, 420), "Cloud platform migration · serverless data pipelines", font=font(34, bold=False), fill=SUBTLE)
d.text((82, 470), "end-to-end data ownership", font=font(34, bold=False), fill=SUBTLE)

out = Path(__file__).resolve().parent.parent / "docs" / "og-image.png"
img.save(out, "PNG")
print(f"wrote {out}")
