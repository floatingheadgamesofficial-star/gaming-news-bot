"""Render an Instagram carousel (1080x1350 JPEG slides) in the "N things you should do" style.

  python -m newsbot.make_carousel carousel.json OUT_DIR

carousel.json:
  label        short top label, e.g. "GTA 6 Intel" style but your own words: "GTA 6 Tips", "Free This Week"
  hook_top, hook_hl, hook_bottom   cover headline, e.g. "8", "permanent unlocks", "in GTA 6 you should do"
  subtitle     optional one line on the cover
  items        2 to 8 of {"kicker": 1-3 words (e.g. "Max focus", "$250"), "title": max ~28 chars, "detail": max ~170 chars,
               optional "bg_image": a data/screens/ file for this slide only (+ "bg_focus")}
  sources      outlet names, shown on the last slide
  art          optional path to an original SVG (viewBox 0 0 1080 860, AUTOPOST.md 4b rules); each slide shows a different crop
  scene        preset scene used if there is no art (city, space, retro, stage, fantasy, racing, hardware, arena)
  theme        neon | vapor | ice | inferno | toxic | gold | military | royal (colours and headline font)
  accent, accent2   optional hex colours
Writes 01.jpg (cover), 02.jpg ... and the last slide (save + follow + sources). At most 10 slides.
Fails if any slide's text doesn't fit: shorten it.
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from .core import ROOT
from .make_post import load_custom_art


def main():
    src = Path(sys.argv[1])
    data = json.loads(src.read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    load_custom_art(data, src.resolve().parent)
    data.setdefault("handle", "@daily_gaming_news_fgh")
    items = data.get("items") or []
    if not 2 <= len(items) <= 8:
        raise SystemExit("carousel needs 2 to 8 items")
    total = len(items) + 2
    kinds = ["cover"] + ["item"] * len(items) + ["end"]
    bad = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1350})
        for i, kind in enumerate(kinds):
            page.goto((ROOT / "templates" / "carousel.html").as_uri())
            d = data
            it = items[i - 1] if kind == "item" else None
            if it and it.get("bg_image"):  # this slide gets its own screenshot (AUTOPOST.md section V), shown uncropped
                one = {"bg_image": it["bg_image"], "bg_focus": it.get("bg_focus", 50)}
                load_custom_art(one, src.resolve().parent)
                d = dict(data, svg=one["svg"], own_bg=True)
            fits = page.evaluate("([d, k, i, n]) => window.renderSlide(d, k, i, n)", [d, kind, i, total])
            if not fits:
                bad.append(i + 1)
            page.screenshot(path=str(out / f"{i + 1:02d}.jpg"), type="jpeg", quality=90)
        browser.close()
    if bad:
        raise SystemExit(f"text doesn't fit on slide(s) {bad}: shorten title/detail")
    print(f"{total} slides in {out}")


if __name__ == "__main__":
    main()
