"""Render one post from a JSON file with the bold template.

  python -m newsbot.make_post post.json out.jpg

post.json fields:
  scene      one of: city, space, retro, stage, fantasy, racing, hardware, arena
  tag        short label, e.g. Breaking, Update, Release, Reveal, Industry, Esports, Hardware, Rumor
  kicker     short hook line above the headline (max ~40 characters)
  headline   max ~60 characters, plain facts
  highlight  a word or phrase from the headline to colour (optional)
  summary    one sentence, max ~130 characters
  source     outlet name
  accent, accent2  hex colours (optional)
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from .core import ROOT

SCENES = {"city", "space", "retro", "stage", "fantasy", "racing", "hardware", "arena"}
DEFAULT_ACCENTS = {
    "city": ("#FF3D7F", "#FFB13D"), "space": ("#3DF5FF", "#7FE0FF"), "retro": ("#39FF88", "#39FF88"),
    "stage": ("#FFB13D", "#FF3D7F"), "fantasy": ("#FFD66B", "#C9A2FF"), "racing": ("#FF3DF5", "#FFE45C"),
    "hardware": ("#3DF5FF", "#9BFFDF"), "arena": ("#FFB13D", "#FF3D7F"),
}


def main():
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    for key in ("scene", "tag", "headline", "summary", "source"):
        if not str(data.get(key, "")).strip():
            raise SystemExit(f"post.json is missing '{key}'")
    if data["scene"] not in SCENES:
        raise SystemExit(f"scene must be one of {sorted(SCENES)}")
    a, b = DEFAULT_ACCENTS[data["scene"]]
    data.setdefault("accent", a)
    data.setdefault("accent2", b)
    data.setdefault("brand", "Daily Gaming News")
    data.setdefault("handle", "@floating_game_head")
    out.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1350})
        page.goto((ROOT / "templates" / "post2.html").as_uri())
        page.evaluate("d => window.renderPost(d)", data)
        page.screenshot(path=str(out), type="jpeg", quality=90)
        browser.close()
    print(out)


if __name__ == "__main__":
    main()
