"""Render a MEME Reel (MP4, 1080x1920, ~7 s loop): a relatable joke on top, one big Rockstar screenshot, a punchline that pops in.

  python -m newsbot.make_meme_reel meme.json out.mp4

meme.json:
  {"setup": "Me after getting Busted with $40K in my wallet",   # shown from frame 1 (the hook), max ~110 characters
   "punch": "the ATM was RIGHT there 💀",                         # appears at punch_at seconds, max ~60 characters
   "img": "data/screens/jason-duval-07.jpg",                     # a screenshot that SHOWS the joke (AUTOPOST section V)
   "focus": "50% 40%",                                           # optional object-position of the picture
   "credit": "Screenshot: Rockstar Games", "duration": 7, "punch_at": 1.8, "music": "chill"}
Story image = last frame (ffmpeg -sseof -0.3 ...). Grid cover: thumb_offset 6000 (shows setup + punch).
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
    d["img"] = uri(d["img"], src.resolve().parent)
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--allow-file-access-from-files"])
        page = browser.new_page(viewport={"width": 1080, "height": 1920})
        page.goto((ROOT / "templates" / "meme.html").as_uri())
        duration = page.evaluate("d => window.setup(d)", d)
        bottom = page.evaluate("window.BOTTOM")
        if bottom > 1630:
            browser.close()
            raise SystemExit(f"layout too tall ({bottom}px > 1630): shorten the setup or punch")
        wav = out.with_suffix(".music.wav")
        seed = int(hashlib.sha1(d["setup"].encode()).hexdigest()[:8], 16)
        music.write_wav(wav, music.make(duration + 0.5, seed, d.get("music", "chill")))
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
               "-i", str(wav), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-shortest",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
               "-r", str(FPS), "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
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
