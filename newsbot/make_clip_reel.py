"""Turn the user's own GTA 6 gameplay clip into a Reel (MP4, 1080x1920): hook text on top, the gameplay in the middle
(cropped to fill the width), an optional punchline that appears at punch_at, the game's own sound.

  python -m newsbot.make_clip_reel clip.json out.mp4

clip.json:
  {"video": "data/clips/2026-12-20-chase.mp4",   # the user's own recording (never anyone else's)
   "start": 3.0, "end": 14.5,                     # the part to keep (best 6-15 s; cut dead time at the start)
   "hook": "GTA 6 cops when you steal ONE scooter", # shown from frame 1, max ~110 characters
   "punch": "6 stars. For a scooter. 💀",            # optional, appears at punch_at seconds
   "punch_at": 4.0,
   "focus_x": 0.5,                                # 0-1: where to centre the crop horizontally
   "video_h": 1080,                               # height of the gameplay window (default 1080; shrinks to fit)
   "credit": "Gameplay: our own capture"}
Story image = a frame from the middle (ffmpeg -ss <mid> -i out.mp4 -frames:v 1 -q:v 2 story.jpg).
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

from .core import ROOT


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True).stdout.strip()
    w, h = (int(x) for x in out.split(",")[:2])
    has_audio = bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                     "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout.strip())
    return w, h, has_audio


def main():
    src = Path(sys.argv[1])
    d = json.loads(src.read_text(encoding="utf-8"))
    video = Path(d["video"])
    if not video.is_absolute():
        video = (ROOT / video) if (ROOT / video).exists() else (src.resolve().parent / video)
    if not video.exists():
        raise SystemExit(f"video not found: {d['video']}")
    out = Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    start, end = float(d.get("start", 0)), float(d["end"])
    dur = end - start
    if not 3 <= dur <= 60:
        raise SystemExit("keep 3-60 seconds (best 6-15)")
    H = int(d.get("video_h", 1080))
    w, h, has_audio = probe(video)
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto((ROOT / "templates" / "clip.html").as_uri())
        while True:  # shrink the gameplay window until hook + video + punch fit above the caption area
            d["video_h"] = H
            vy = int(pg.evaluate("d => window.setup(d)", d))
            bottom = pg.evaluate("window.BOTTOM")
            if bottom <= 1630 or H <= 760:
                break
            H -= 40
        if bottom > 1630:
            b.close()
            raise SystemExit(f"layout too tall ({bottom}px > 1630): shorten the hook or punch, or lower video_h")
        pg.evaluate("window.showPunch(false)")
        o1 = Path(tmp) / "o1.png"
        pg.screenshot(path=str(o1), omit_background=True)
        o2 = Path(tmp) / "o2.png"
        if d.get("punch"):
            pg.evaluate("window.showPunch(true)")
            pg.screenshot(path=str(o2), omit_background=True)
        b.close()
        # crop the source to 1080:H around focus_x, scale to 1080xH
        cw = min(w, round(h * 1080 / H)) // 2 * 2
        ch = min(h, round(cw * H / 1080)) // 2 * 2
        fx = float(d.get("focus_x", 0.5))
        cx = max(0, min(w - cw, round(fx * w - cw / 2)))
        cy = (h - ch) // 2
        pa = float(d.get("punch_at", 2.0))
        fc = (f"[0:v]trim={start}:{end},setpts=PTS-STARTPTS,crop={cw}:{ch}:{cx}:{cy},scale=1080:{H},setsar=1,fps=30[v];"
              f"color=black:s=1080x1920:r=30:d={dur}[bg];[bg][v]overlay=0:{vy}:shortest=1[b1];[b1][1:v]overlay=0:0[b2]")
        inputs = ["-i", str(video), "-i", str(o1)]
        last = "b2"
        if d.get("punch"):
            inputs += ["-i", str(o2)]
            fc += f";[b2][2:v]overlay=0:0:enable='gte(t,{pa})'[b3]"
            last = "b3"
        if has_audio:
            fc += f";[0:a]atrim={start}:{end},asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5:LRA=11[a]"
            amap = ["-map", "[a]", "-c:a", "aac", "-b:a", "128k"]
        else:
            amap = []
        cmd = (["ffmpeg", "-y", "-loglevel", "error"] + inputs + ["-filter_complex", fc, "-map", f"[{last}]"] + amap +
               ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
                "-r", "30", "-t", str(dur), "-movflags", "+faststart", str(out)])
        subprocess.run(cmd, check=True)
    print(out, f"{dur:.1f}s", f"video window y={vy} h={H}", f"layout bottom {bottom}px", "audio" if has_audio else "no audio")


if __name__ == "__main__":
    main()
