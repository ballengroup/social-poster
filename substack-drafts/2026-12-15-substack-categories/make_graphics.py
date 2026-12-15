"""Branded graphics for the Substack categories article. Run: python3 make_graphics.py"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont

F = "/usr/share/fonts/opentype/inter/"
WHITE, TINT, PURPLE, PLIGHT, GOLD = "#FFFFFF", "#F1EBFB", "#6C3FC5", "#8B5CF6", "#F5A524"
INK, MUTED = "#17153B", "#6E6A8C"
S = 2  # draw at 2x
W, H = 1600 * S, 1000 * S


def font(name, size):
    return ImageFont.truetype(F + name, size * S)


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def base(kicker, headline):
    img = Image.new("RGB", (W, H), WHITE)
    top, bot = hexrgb(WHITE), hexrgb(TINT)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    d.rounded_rectangle([28 * S, 28 * S, W - 28 * S, H - 28 * S], radius=30 * S, outline=PURPLE, width=3 * S)
    m = 110 * S
    d.text((m, 100 * S), kicker, font=font("Inter-SemiBold.otf", 24), fill=PURPLE)
    d.text((m, 140 * S), headline, font=font("InterDisplay-Black.otf", 64), fill=INK)
    d.line([(m, 245 * S), (m + 140 * S, 245 * S)], fill=GOLD, width=5 * S)
    d.text((m, H - 95 * S), "The Real Time Creator · loriballen.substack.com", font=font("Inter-Medium.otf", 22), fill=MUTED)
    return img


def card(img, box, fill, radius=26):
    x0, y0, x1, y1 = [v * S for v in box]
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 14 * S, x1, y1 + 14 * S], radius=radius * S, fill=(108, 63, 197, 45))
    sh = sh.filter(ImageFilter.GaussianBlur(18 * S))
    img.paste(sh, (0, 0), sh)
    ImageDraw.Draw(img).rounded_rectangle([x0, y0, x1, y1], radius=radius * S, fill=fill)


def center(d, cx, y, text, f, fill):
    w = d.textlength(text, font=f)
    d.text((cx - w / 2, y), text, font=f, fill=fill)


def save(img, path):
    img.resize((1600, 1000), Image.LANCZOS).save(path, quality=94)


# 1. The receipt: 35 and 213
img = base("STRAIGHT FROM SUBSTACK'S OWN LIST · DECEMBER 2026", "Where Substack files your newsletter.")
card(img, (110, 320, 770, 820), PURPLE)
card(img, (830, 320, 1490, 820), WHITE)
d = ImageDraw.Draw(img)
center(d, 440 * S, 380 * S, "35", font("InterDisplay-Black.otf", 190), WHITE)
center(d, 440 * S, 640 * S, "CATEGORIES", font("Inter-SemiBold.otf", 34), GOLD)
center(d, 440 * S, 700 * S, "Each one has its own bestseller list", font("Inter-Medium.otf", 24), "#E9E1FA")
center(d, 1160 * S, 380 * S, "213", font("InterDisplay-Black.otf", 190), PURPLE)
center(d, 1160 * S, 640 * S, "SUBCATEGORIES", font("Inter-SemiBold.otf", 34), INK)
center(d, 1160 * S, 700 * S, "The smaller groups inside them", font("Inter-Medium.otf", 24), MUTED)
save(img, "graphic-35-categories-213-subcategories.jpg")

# 2. The order: who, category, proof
img = base("HOW I'D PICK A CATEGORY TODAY", "Who first. Then the category. Then the proof.")
steps = [("1", "WHO", "Who are you", "writing for?"),
         ("2", "CATEGORY", "Where do they", "browse Substack?"),
         ("3", "PROOF", "Is anyone there", "already earning?")]
for i, (n, label, l1, l2) in enumerate(steps):
    x0 = 110 + i * 470
    hero = i == 0
    card(img, (x0, 320, x0 + 430, 820), PURPLE if hero else WHITE)
    d = ImageDraw.Draw(img)
    cx = (x0 + 215) * S
    center(d, cx, 360 * S, n, font("InterDisplay-Black.otf", 170), WHITE if hero else PURPLE)
    center(d, cx, 590 * S, label, font("Inter-SemiBold.otf", 34), GOLD if hero else INK)
    center(d, cx, 660 * S, l1, font("Inter-Medium.otf", 28), "#E9E1FA" if hero else MUTED)
    center(d, cx, 700 * S, l2, font("Inter-Medium.otf", 28), "#E9E1FA" if hero else MUTED)
save(img, "graphic-who-category-proof.jpg")
print("done")
