"""Render a "QUESTION" Reel (MP4, 1080x1920) that asks followers to comment an answer, like big gaming pages do.

  python -m newsbot.make_question_reel question.json out.mp4

question.json:
  {"question": "Who's the better driver: Jason or Lucia?",   # max ~60 characters, ends with "?"
   "highlight": "Jason or Lucia",                            # optional phrase drawn in the accent colour
   "options": ["Jason", "Lucia"],                            # 2 to 4 short answers (max ~18 characters each), real names only
   "theme": "night",                                         # flat themes: night | crimson | ocean | sunset | violet | mint
   "bg_image": "data/screens/art-...-phone.jpg",             # AUTOPOST.md section V (9:16 "-phone" artwork fits best), + "bg_focus"
   "cta": "Which would you pick?",                           # optional; default "Which would you pick?" (no "comment A/B" bait, 2026-12-14)
   "label": "Question", "sub": "Daily question", "music": "chill", "duration": 10}
Writes the MP4; the story image is its last frame (ffmpeg -sseof -0.3 ...).
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from . import music
from .core import ROOT
from .make_post import load_custom_art

FPS = 30


def main():
    src = Path(sys.argv[1])
    data = json.loads(src.read_text(encoding="utf-8"))
    if not 2 <= len(data.get("options") or []) <= 4:
        raise SystemExit("a question needs 2 to 4 options")
    load_custom_art(data, src.resolve().parent)
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1920})
        page.goto((ROOT / "templates" / "question.html").as_uri())
        duration = page.evaluate("d => window.setup(d)", data)
        bottom = page.evaluate("window.BOTTOM")
        if bottom > 1780:
            browser.close()
            raise SystemExit(f"layout too tall ({bottom}px > 1780): shorten the question or options")
        wav = out.with_suffix(".music.wav")
        seed = int(hashlib.sha1(data["question"].encode()).hexdigest()[:8], 16)
        music.write_wav(wav, music.make(duration + 0.5, seed, data.get("music", "chill")))
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
               "-i", str(wav), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-shortest",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
               "-r", str(FPS), "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        page.evaluate("document.getAnimations().forEach(a => a.pause())")
        for i in range(int(duration * FPS)):
            page.evaluate("t => window.frame(t)", i / FPS)
            ff.stdin.write(page.screenshot(type="jpeg", quality=90))
        browser.close()
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")
    wav.unlink(missing_ok=True)
    print(out, f"{duration:.1f}s", f"layout bottom {bottom}px")


if __name__ == "__main__":
    main()
