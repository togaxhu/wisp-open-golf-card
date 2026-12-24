"""Draw the Wisp Open golf card (1024x1024 PNG) from the solved holes.

Byte counts are read from the actual program files in programs/, so the
card always matches the round in this repository.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
HOLES = [
    (1, "Add what you can", "sum.py"),
    (2, "Fizz by the rules", "fizz.py"),
    (3, "Letter count", "letters.py"),
    (4, "Look and say", "say.py"),
    (5, "Roman sum", "roman.py"),
    (6, "Number spiral", "spiral.py"),
    (8, "Prime factors", "factors.py"),
]
GREEN = (18, 77, 52)
DEEP = (10, 52, 36)
CREAM = (250, 246, 231)
GOLD = (212, 164, 55)
INK = (26, 38, 32)
MUTED = (96, 112, 100)

def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/{name}", size)

def main():
    rows = [(n, title, os.path.getsize(os.path.join(HERE, "programs", f)))
            for n, title, f in HOLES]
    total = sum(b for _, _, b in rows)
    img = Image.new("RGB", (1024, 1024), DEEP)
    d = ImageDraw.Draw(img)
    # Fairway stripes
    for i in range(8):
        if i % 2 == 0:
            d.rectangle([i * 128, 0, i * 128 + 128, 1024], fill=GREEN)
    # Card
    d.rounded_rectangle([56, 48, 968, 976], 36, fill=CREAM, outline=GOLD, width=6)
    serif = lambda s: font("dejavu/DejaVuSerif-Bold.ttf", s)
    sans = lambda s: font("dejavu/DejaVuSans-Bold.ttf", s)
    mono = lambda s: font("dejavu/DejaVuSansMono-Bold.ttf", s)
    # Flag illustration, top right
    d.line([852, 120, 852, 268], fill=INK, width=7)
    d.polygon([(852, 122), (932, 146), (852, 172)], fill=(196, 48, 49))
    d.ellipse([806, 258, 898, 282], fill=INK)
    d.ellipse([838, 246, 866, 274], fill=(255, 255, 255), outline=INK, width=3)
    d.text((96, 92), "THE WISP OPEN", font=serif(64), fill=DEEP)
    d.text((98, 172), "official golf card  ·  bytes are strokes", font=sans(30), fill=MUTED)
    d.line([96, 232, 760, 232], fill=GOLD, width=5)
    d.text((96, 256), "Golfer", font=sans(30), fill=MUTED)
    d.text((96, 292), "Toga Xhu", font=serif(72), fill=INK)
    d.text((640, 292), f"{len(rows)} of 10 holes", font=sans(38), fill=DEEP)
    # Table header
    y = 392
    d.rounded_rectangle([96, y, 928, y + 56], 14, fill=DEEP)
    d.text((124, y + 10), "HOLE", font=sans(30), fill=CREAM)
    d.text((250, y + 10), "NAME", font=sans(30), fill=CREAM)
    d.text((928, y + 10), "BYTES", font=sans(30), fill=CREAM, anchor="ra")
    y += 72
    for i, (n, title, b) in enumerate(rows):
        if i % 2 == 0:
            d.rounded_rectangle([96, y - 6, 928, y + 52], 12, fill=(238, 232, 210))
        d.ellipse([122, y + 2, 168, y + 48], fill=GOLD)
        d.text((145, y + 25), str(n), font=sans(30), fill=INK, anchor="mm")
        d.text((196, y + 4), title, font=sans(36), fill=INK)
        d.text((928, y + 2), str(b), font=mono(40), fill=DEEP, anchor="ra")
        y += 54
    d.line([96, y + 6, 928, y + 6], fill=GOLD, width=5)
    d.text((96, y + 22), "TOTAL", font=serif(44), fill=INK)
    d.text((928, y + 16), f"{total:,}", font=mono(56), fill=DEEP, anchor="ra")
    d.text((512, 944), "the shortest program wins the hole",
           font=sans(25), fill=MUTED, anchor="ma")
    img.save(os.path.join(HERE, "card.png"), optimize=True)
    print("card.png", img.size, "total bytes", total)

if __name__ == "__main__":
    main()
