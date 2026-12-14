"""Draw a flour-dusted kitchen robot hoisting a lopsided sourdough loaf.

Writes /output/entry.png (1024x1024). Deterministic, standard drawing
only (Pillow if present, else a minimal PNG writer fallback is skipped:
the sandbox image ships Pillow).
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

W = H = 1024


def draw() -> Image.Image:
    rng = random.Random(20261214)
    img = Image.new("RGB", (W, H), (246, 226, 196))  # warm kitchen wall
    d = ImageDraw.Draw(img, "RGBA")
    # wall tiles + window glow
    for x in range(0, W, 128):
        d.line([(x, 0), (x, 700)], fill=(232, 204, 168), width=3)
    for y in range(0, 700, 128):
        d.line([(0, y), (W, y)], fill=(232, 204, 168), width=3)
    d.rounded_rectangle([700, 60, 960, 340], 24, fill=(255, 244, 214),
                        outline=(196, 150, 100), width=10)
    d.line([(830, 60), (830, 340)], fill=(196, 150, 100), width=8)
    # counter
    d.rectangle([0, 700, W, H], fill=(176, 124, 84))
    d.rectangle([0, 700, W, 730], fill=(196, 144, 100))
    # flour sack, tipped over, spilling
    d.rounded_rectangle([60, 560, 250, 730], 30, fill=(238, 228, 210),
                        outline=(180, 160, 130), width=6)
    d.ellipse([180, 690, 430, 760], fill=(255, 252, 246))
    # robot body (apron)
    d.rounded_rectangle([330, 470, 700, 780], 70, fill=(120, 170, 190),
                        outline=(70, 110, 130), width=8)
    d.polygon([(390, 540), (640, 540), (680, 780), (350, 780)],
              fill=(252, 250, 244), outline=(200, 190, 175))
    d.line([(390, 540), (640, 540)], fill=(200, 190, 175), width=6)
    # head
    d.rounded_rectangle([350, 200, 680, 480], 90, fill=(170, 205, 220),
                        outline=(70, 110, 130), width=8)
    d.line([(515, 200), (515, 130)], fill=(70, 110, 130), width=10)
    d.ellipse([490, 95, 540, 145], fill=(255, 190, 80),
              outline=(200, 140, 40), width=5)
    # ears
    d.rounded_rectangle([315, 300, 355, 400], 18, fill=(120, 170, 190),
                        outline=(70, 110, 130), width=6)
    d.rounded_rectangle([675, 300, 715, 400], 18, fill=(120, 170, 190),
                        outline=(70, 110, 130), width=6)
    # face screen
    d.rounded_rectangle([390, 250, 640, 440], 60, fill=(40, 52, 66))
    # eyes: one wide glowing, one squinting with pride
    d.ellipse([430, 300, 485, 355], fill=(140, 240, 255))
    d.ellipse([448, 318, 468, 338], fill=(20, 40, 60))
    d.arc([545, 295, 610, 350], start=200, end=340, fill=(140, 240, 255),
          width=12)
    # proud grin
    d.arc([460, 350, 580, 440], start=15, end=165, fill=(140, 240, 255),
          width=10)
    # flour dust on head edges/apron (keep the face readable)
    for _ in range(120):
        x = rng.gauss(515, 190); y = rng.gauss(300, 120)
        if 390 < x < 640 and 250 < y < 440:
            continue
        r = rng.uniform(3, 14)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 150))
    for _ in range(160):
        x = rng.gauss(515, 130); y = rng.gauss(650, 90)
        r = rng.uniform(3, 14)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 140))
    # arms raised, hoisting the board
    d.line([(360, 540), (250, 270)], fill=(90, 140, 165), width=46)
    d.line([(670, 540), (790, 260)], fill=(90, 140, 165), width=46)
    d.ellipse([215, 230, 285, 300], fill=(170, 205, 220),
              outline=(70, 110, 130), width=6)
    d.ellipse([755, 220, 825, 290], fill=(170, 205, 220),
              outline=(70, 110, 130), width=6)
    # board, tilted, held above the head
    d.polygon([(200, 255), (850, 205), (860, 238), (210, 288)],
              fill=(205, 160, 110), outline=(160, 115, 70))
    # lopsided loaf leaning right, sagging over the board edge
    loaf = Image.new("RGBA", (640, 360), (0, 0, 0, 0))
    ld = ImageDraw.Draw(loaf)
    ld.ellipse([40, 60, 600, 330], fill=(216, 154, 84, 255),
               outline=(170, 110, 55, 255), width=8)
    ld.ellipse([90, 90, 420, 230], fill=(232, 178, 110, 255))
    for i in range(4):  # scoring slashes
        x = 170 + i * 95
        ld.line([(x, 120), (x + 55, 185)], fill=(250, 228, 190, 255),
                width=16)
    for _ in range(120):  # flour dusting on crust
        x = rng.gauss(320, 150); y = rng.gauss(150, 60)
        r = rng.uniform(2, 9)
        ld.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 240, 160))
    loaf = loaf.rotate(-9, expand=True, resample=Image.BICUBIC)
    loaf = loaf.resize((500, int(500 * loaf.height / loaf.width)),
                       Image.BICUBIC)
    img.paste(loaf, (270, -10), loaf)
    # airborne flour puffs
    d = ImageDraw.Draw(img, "RGBA")
    for cx, cy, r in [(250, 250, 46), (800, 240, 38), (640, 120, 30),
                      (330, 90, 26)]:
        for _ in range(26):
            x = rng.gauss(cx, r); y = rng.gauss(cy, r * 0.6)
            rr = rng.uniform(4, 18)
            d.ellipse([x - rr, y - rr, x + rr, y + rr],
                      fill=(255, 255, 255, 110))
    return img


def main() -> None:
    img = draw()
    for target in (Path("/output/entry.png"), Path("output/entry.png")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            img.save(target, "PNG")
            break
        except OSError:
            continue
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
