"""Render a 9-second 1080x1920 Reel (MP4) from the same post.json used by make_post.

  python -m newsbot.make_reel post.json out.mp4

Frames are captured one by one at 30 fps, so the animation is smooth and identical every time.
The video has a silent audio track: Instagram's music library can't be added through the API.
"""
import json
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from .core import ROOT
from .make_post import DEFAULT_ACCENTS, SCENES, load_custom_art

FPS = 30


def main():
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    load_custom_art(data, Path(sys.argv[1]).resolve().parent)
    if data.get("scene") not in SCENES:
        raise SystemExit(f"scene must be one of {sorted(SCENES)}")
    a, b = DEFAULT_ACCENTS[data["scene"]]
    data.setdefault("accent", a)
    data.setdefault("accent2", b)
    data.setdefault("brand", "Daily Gaming News")
    data.setdefault("handle", "@floating_game_head")
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
        "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-profile:v", "high", "-r", str(FPS), "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart", str(out),
    ]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1920})
        page.goto((ROOT / "templates" / "reel.html").as_uri())
        page.evaluate("d => window.renderReel(d)", data)
        duration = page.evaluate("window.DURATION")
        for i in range(int(duration * FPS)):
            page.evaluate("t => window.seek(t)", i / FPS)
            ff.stdin.write(page.screenshot(type="jpeg", quality=92))
        browser.close()
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")
    print(out)


if __name__ == "__main__":
    main()
