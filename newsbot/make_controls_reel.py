"""Render a controller-tips Reel (MP4, 1080x1920) from a JSON file.

  python -m newsbot.make_controls_reel tips.json out.mp4

tips.json: {"tag", "title_top", "title_hl", "title_bottom", "subtitle", "sources": [..],
  "items": [{"title", "ps", "xbox", "chip", "note", "press": [{"btn": "tri", "mode": "tap|double|hold", "at": 0.45}]}]}
Button ids: dup ddown dleft dright tri cir crs sqr l1 l2 r1 r2 l3 r3 (use "dleft|dright" to light two at once).
Items without "press" are shown in list mode: a card with "icon" (one emoji) and "detail" (one or two short sentences)
instead of the controller. Use that for tips that aren't button presses (money, secrets, settings, locations).
Optional "title_top"/"title_hl"/"title_bottom" set the intro, "music" picks drive|tense|chill.
Only use facts confirmed by at least two reliable sources.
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


def main():
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".music.wav")
    n_items = len(data["items"])
    music.write_wav(wav, music.make(2.4 + 2.9 * n_items + 3.0 + 0.5, int(hashlib.sha1(data["title_hl"].encode()).hexdigest()[:8], 16), data.get("music", "drive")))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
           "-i", str(wav), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-shortest",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
           "-r", str(FPS), "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1920})
        page.goto((ROOT / "templates" / "controls.html").as_uri())
        duration = page.evaluate("d => window.setup(d)", data)
        page.evaluate("document.getAnimations().forEach(a => a.pause())")
        for i in range(int(duration * FPS)):
            page.evaluate("t => window.frame(t)", i / FPS)
            ff.stdin.write(page.screenshot(type="jpeg", quality=90))
        browser.close()
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")
    wav.unlink(missing_ok=True)
    print(out, f"{duration:.1f}s")


if __name__ == "__main__":
    main()
