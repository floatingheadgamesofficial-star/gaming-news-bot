"""Render one post from a JSON file with the bold template.

  python -m newsbot.make_post post.json out.jpg

post.json fields:
  scene      one of: city, space, retro, stage, fantasy, racing, hardware, arena
             (still required: it sets the colours, and is the fallback art)
  art        optional path to an original SVG (viewBox 0 0 1080 860) drawn for this story;
             relative paths are relative to post.json
  tag        short label, e.g. Breaking, Update, Release, Reveal, Industry, Esports, Hardware, Rumor
  kicker     short hook line above the headline (max ~40 characters)
  headline   max ~60 characters, plain facts
  highlight  a word or phrase from the headline to colour (optional)
  summary    one sentence, max ~130 characters
  source     outlet name
  accent, accent2  hex colours (optional)
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from .core import ROOT

SCENES = {"city", "space", "retro", "stage", "fantasy", "racing", "hardware", "arena"}


def load_custom_art(data, base):
    """If post.json names an "art" SVG file, inline it as the scene (scripts and outside links removed).
    If it names a "bg_image" (an official Rockstar GTA 6 screenshot from data/screens/, AUTOPOST.md section V),
    that photo becomes the scene instead, cropped to fill; "bg_focus" (0-100, default 50) moves the crop left/right."""
    img = data.get("bg_image")
    if img:
        import base64
        path = Path(img) if Path(img).is_absolute() else (base / img)
        if not path.exists():
            path = ROOT / img
        mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
        b64 = base64.b64encode(path.read_bytes()).decode()
        fx = max(0, min(100, int(data.get("bg_focus", 50))))
        align = "xMinYMid" if fx < 34 else "xMaxYMid" if fx > 66 else "xMidYMid"
        data["svg"] = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 860" preserveAspectRatio="xMidYMid slice">'
                       '<g class="far"></g><g class="mid">'
                       f'<image class="photo" href="data:{mime};base64,{b64}" x="0" y="0" width="1080" height="860" preserveAspectRatio="{align} slice"/>'
                       '</g><g class="near"></g></svg>')
        return
    art = data.get("art")
    if not art:
        return
    path = Path(art) if Path(art).is_absolute() else (base / art)
    svg = path.read_text(encoding="utf-8")
    svg = re.sub(r"(?is)<script.*?</script>", "", svg)
    svg = re.sub(r"(?i)\son\w+\s*=\s*(\"[^\"]*\"|'[^']*')", "", svg)
    svg = re.sub(r"(?i)(href\s*=\s*[\"'])(?!#)[^\"']*", r"\1#", svg)
    if "<svg" not in svg:
        raise SystemExit(f"{path} is not an SVG")
    if "preserveAspectRatio" not in svg:
        svg = svg.replace("<svg", '<svg preserveAspectRatio="xMidYMid slice"', 1)
    data["svg"] = svg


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
    load_custom_art(data, Path(sys.argv[1]).resolve().parent)
    if data["scene"] not in SCENES:
        raise SystemExit(f"scene must be one of {sorted(SCENES)}")
    a, b = DEFAULT_ACCENTS[data["scene"]]
    data.setdefault("accent", a)
    data.setdefault("accent2", b)
    data.setdefault("brand", "GTA 6 Secrets & Tips")
    data.setdefault("handle", "@daily_gaming_news_fgh")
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
