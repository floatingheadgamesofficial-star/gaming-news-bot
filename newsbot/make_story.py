"""Turn a rendered 1080x1350 post into a 1080x1920 story image.

  python -m newsbot.make_story post.jpg story.jpg
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .core import ROOT

FONTS = ROOT / "templates" / "fonts"


def main():
    post = Image.open(sys.argv[1]).convert("RGB")
    out = Path(sys.argv[2])
    W, H = 1080, 1920
    # Background: the post itself, blown up, blurred and darkened
    bg = post.resize((int(1350 * W / 1080 * 1.45), int(1920 * 1.0)))
    bg = post.resize((1536, 1920)).crop((228, 0, 228 + W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.blend(bg, Image.new("RGB", (W, H), "#0E0A24"), 0.55)
    # The post as a card in the safe zone
    cw = 900
    card = post.resize((cw, int(1350 * cw / 1080)))
    mask = Image.new("L", card.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, *card.size), radius=36, fill=255)
    x, y = (W - cw) // 2, 360
    glow = Image.new("RGB", (W, H), "#000")
    ImageDraw.Draw(glow).rounded_rectangle((x - 6, y - 6, x + cw + 6, y + card.size[1] + 6), radius=42, fill="#FF3DF5")
    glow = glow.filter(ImageFilter.GaussianBlur(28))
    bg = Image.composite(glow, bg, glow.convert("L").point(lambda v: min(255, v * 2)))
    bg.paste(card, (x, y), mask)
    d = ImageDraw.Draw(bg)
    big = ImageFont.truetype(str(FONTS / "Anton-Regular.ttf"), 96)
    small = ImageFont.truetype(str(FONTS / "FiraSans-SemiBold.ttf"), 40)
    d.text((W // 2, 300), "NEW POST", font=big, fill="#FFFFFF", anchor="ms")
    d.text((W // 2, y + card.size[1] + 90), "See all of today's stories on our page", font=small, fill="#C9C2EE", anchor="ms")
    out.parent.mkdir(parents=True, exist_ok=True)
    bg.save(out, "JPEG", quality=90)
    print(out)


if __name__ == "__main__":
    main()
