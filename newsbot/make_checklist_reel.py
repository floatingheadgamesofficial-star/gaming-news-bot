"""Render a one-screen checklist Reel (MP4, 1080x1920) from a JSON file.

  python -m newsbot.make_checklist_reel checklist.json out.mp4

Every item is on screen from the first frame (people pause, screenshot and save it); the
boxes then tick one by one and the CTA pulses. Modelled on viral "save this checklist" posts.

checklist.json:
  {"tag": "GTA 6 Guide", "scene": "city", "music": "drive|tense|chill",
   "hook": ["Don't miss", "these 10", "in GTA 6"],   # 2-3 short lines, max ~12 characters each
   "hook_hl": 1,                                     # index of the line drawn in the accent colour
   "strip": "10 things to do first",                 # max ~26 characters
   "strip_side": "Some can't be redone!",            # optional, max ~40 characters
   "warning": "Optional punch line on a hazard stripe",  # optional, max ~45 characters
   "cta": "Save this checklist!",
   "sources": ["Outlet", "Outlet"],
   "items": [{"icon": "one emoji", "title": "max ~22 chars", "detail": "max ~45 chars"}]}
4 to 14 items: up to 6 are shown in one big column, 7 to 14 in two columns.
Optional per item: "buttons": controller glyphs instead of a tick box, tokens separated by spaces:
  L1 L2 R1 R2 L3 R3 TRI CIR CRS SQR DPAD DUP DDOWN DLEFT DRIGHT OPTIONS + / x2   e.g. "L2 + R1", "TRI x2", "DLEFT / DRIGHT"
Optional "bonus": {"text": "max ~90 chars", "buttons": "..."} shown as a full-width gold row under the grid.
Optional "theme": neon | vapor | ice | inferno | toxic | gold | military | royal (colours, headline font, default background).
Optional "anim": tick (boxes tick one by one) | cascade (rows fly in from both sides) | scan (a light bar sweeps down)
  | stamp (a big tick is stamped on each row) | fill (each row fills with colour) | zoom (slow push-in with fills).
Optional "art": path to an original SVG used as the background instead of a preset scene.
Optional "hook_style": "slant" (viral-style slanted headline) with "hook_sub": a smaller line under it, e.g. "You probably didn't know existed".
Only use facts confirmed by at least two reliable sources. Original art only (no game logos, characters or key art).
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
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    load_custom_art(data, Path(sys.argv[1]).resolve().parent)
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1920})
        page.goto((ROOT / "templates" / "checklist.html").as_uri())
        duration = page.evaluate("d => window.setup(d)", data)
        bottom = page.evaluate("window.BOTTOM")
        if bottom > 1900:
            browser.close()
            raise SystemExit(f"layout too tall ({bottom}px > 1900): shorten the hook, items or warning")
        wav = out.with_suffix(".music.wav")
        seed = int(hashlib.sha1("".join(data["hook"]).encode()).hexdigest()[:8], 16)
        music.write_wav(wav, music.make(duration + 0.5, seed, data.get("music", "drive")))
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
