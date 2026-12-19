# Readable native text (Lori, 2026-12-19: "needs to be easier to read").
# Big bold white TikTok Sans, sentence case, no box. A tight soft dark edge plus a soft shadow
# so it reads on bright clips. Spec: {"blocks":[{"lines":[...],"top":0.5,"size":58,"weight":700,"gap":1.2}]}
import json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
font_dir, spec_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
spec = json.load(open(spec_path)); W, H = 1080, 1920
text_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(text_layer)
for blk in spec["blocks"]:
    size = blk.get("size", 58); wt = blk.get("weight", 700)
    f = ImageFont.truetype(f"{font_dir}/tiktok-sans-latin-{wt}-normal.woff", size)
    y = round(blk["top"] * H); pitch = round(size * blk.get("gap", 1.2))
    for line in blk["lines"]:
        if line:
            d.text((W / 2, y), line, font=f, fill=(255, 255, 255, 255), anchor="ma")
            print(f"{d.textlength(line, font=f)/W:.2f} {y/H:.3f} {line}")
        y += pitch
    print(f"  block ends at {(y - pitch + size*1.15)/H:.3f}")
a = text_layer.split()[3]
under = Image.new("RGBA", (W, H), (0, 0, 0, 0))
# (dilate px, blur px, strength, dy): tight edge first, then soft shadow, then wide glow
for dil, blur, strength, dy in spec.get("edge", [[7, 2.2, 0.92, 1], [9, 7, 0.75, 3], [9, 18, 0.55, 4]]):
    m = a.filter(ImageFilter.MaxFilter(dil)).filter(ImageFilter.GaussianBlur(blur)).point(lambda v, s=strength: int(min(255, v * s * 1.6)))
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g.putalpha(m)
    under.alpha_composite(g, (0, dy))
canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0)); canvas.alpha_composite(under); canvas.alpha_composite(text_layer); canvas.save(out)
