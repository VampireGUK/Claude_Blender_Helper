"""A numbered contact sheet of a batch's reference images (the blender-work plugin's skill, step 2).

Part of Claude Blender Helper by Low-Key Lemon Games™ (MIT licence).

    python -I <skill folder>/contact_sheet.py [--cols N] <out.png> <image> [<image> ...]

--cols 2 with images given as reference, render, reference, render ... makes the round's compare sheet (reference
left, ours right, one pair a row; blender-work step 3).

Each image is fitted into a tile with its number (1, 2, 3 ... in the order given) and file name under it, four tiles
a row by default. The numbers are the ones in the brief's References table. Run it with -I, from the project folder: the images
are downloads, so nothing is run from their folder.
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont

TILE, LABEL, PAD, COLS = 360, 34, 12, 4


def main(out, paths, cols_max=COLS):
    paths = [p for p in paths if os.path.abspath(p) != os.path.abspath(out)]
    if not paths:
        sys.exit("no images given")
    cols = min(cols_max, len(paths))
    rows = math.ceil(len(paths) / cols)
    sheet = Image.new("RGB", (cols * (TILE + PAD) + PAD, rows * (TILE + LABEL + PAD) + PAD), (24, 24, 26))
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except OSError:
        font = ImageFont.load_default()
    for i, p in enumerate(paths):
        x = PAD + (i % cols) * (TILE + PAD)
        y = PAD + (i // cols) * (TILE + LABEL + PAD)
        try:
            img = Image.open(p).convert("RGB")
            img.thumbnail((TILE, TILE))
            sheet.paste(img, (x + (TILE - img.width) // 2, y + (TILE - img.height) // 2))
        except Exception as e:
            draw.text((x + 8, y + 8), f"can't open: {e}"[:40], fill=(220, 80, 80), font=font)
        name = os.path.basename(p)
        name = name if len(name) <= 30 else name[:27] + "..."
        draw.text((x + 4, y + TILE + 6), f"{i + 1}. {name}", fill=(235, 235, 235), font=font)
    sheet.save(out)
    print(f"{out}: {len(paths)} images, {sheet.width} x {sheet.height}")


if __name__ == "__main__":
    args = sys.argv[1:]
    cols = COLS
    if args[:1] == ["--cols"] and len(args) > 1:
        cols = max(1, int(args[1]))
        args = args[2:]
    if len(args) < 2:
        sys.exit(__doc__)
    main(args[0], args[1:], cols)
