"""Render a fast "slideshow" Reel (MP4, 1080x1920): a big hook over a Rockstar image, then one full-screen
image per item with a big number, title and one line, quick cuts with a light flash, then "Save this /
Follow for Part N+1". Viral GTA Reels move every ~2 seconds; this keeps people watching past second 3.

  python -m newsbot.make_slideshow_reel slideshow.json out.mp4

slideshow.json:
  {"label": "GTA 6 • Part 2",                       # pill top-left
   "hook_top": "DON'T SELL", "hook_hl": "THESE CARS",  # 2 short hook lines (max ~12 characters each)
   "hook_sub": "8 rides worth keeping in GTA 6",      # optional, one line
   "cover": "data/screens/vice-city-24.jpg",         # image behind the hook (+ "cover_focus" 0-100)
   "cover_poster": false,                             # true when the cover is an AI poster that already has the hook text (data/ai/)
   "items": [{"title": "Max 3 short words", "detail": "One line, max ~70 characters", "img": "data/screens/....jpg", "focus": 50}, ...],  # 5 to 10
   "cta": "Follow for Part 3", "end_title": "Save this", "end_img": "...optional...",
   "theme": "night",                                  # flat themes: night | crimson | ocean | sunset | violet | mint
   "credit": "Screenshots: Rockstar Games", "music": "drive"}
Each item's image must SHOW what the item is about (AUTOPOST.md section V). Story image: the first frame.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from . import music
from .core import ROOT

FPS = 30


def uri(p, base):
    path = Path(p)
    if not path.is_absolute():
        path = (ROOT / p) if (ROOT / p).exists() else (base / p)
    if not path.exists():
        raise SystemExit(f"image not found: {p}")
    return path.resolve().as_uri()


def main():
    src = Path(sys.argv[1])
    d = json.loads(src.read_text(encoding="utf-8"))
    base = src.resolve().parent
    if not 5 <= len(d.get("items") or []) <= 10:
        raise SystemExit("a slideshow needs 5 to 10 items")
    d["cover"] = uri(d["cover"], base)
    if d.get("end_img"):
        d["end_img"] = uri(d["end_img"], base)
    for it in d["items"]:
        it["img"] = uri(it["img"], base)
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--allow-file-access-from-files"])
        page = browser.new_page(viewport={"width": 1080, "height": 1920})
        page.goto((ROOT / "templates" / "slideshow.html").as_uri())
        duration = page.evaluate("d => window.setup(d)", d)
        bottom = page.evaluate("window.BOTTOM")
        if bottom > 1720:
            browser.close()
            raise SystemExit(f"item text too long ({bottom:.0f}px > 1720): shorten titles/details")
        wav = out.with_suffix(".music.wav")
        seed = int(hashlib.sha1((d["hook_top"] + d["hook_hl"]).encode()).hexdigest()[:8], 16)
        music.write_wav(wav, music.make(duration + 0.5, seed, d.get("music", "drive")))
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
               "-i", str(wav), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-shortest",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
               "-r", str(FPS), "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(int(duration * FPS)):
            page.evaluate("t => window.frame(t)", i / FPS)
            ff.stdin.write(page.screenshot(type="jpeg", quality=88))
        browser.close()
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")
    wav.unlink(missing_ok=True)
    print(out, f"{duration:.1f}s", f"text bottom {bottom:.0f}px")


if __name__ == "__main__":
    main()
