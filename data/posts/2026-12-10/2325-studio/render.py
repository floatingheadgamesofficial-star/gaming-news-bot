import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path('/home/claude/repo'); OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
I = lambda k: f"../data/screens/{k}.jpg"
WAVE_HI = '<div class="win" style="margin-top:30px"><div class="bar"><span class="t" style="margin-left:0">Highlights found</span><span class="r">long stream → best moments</span></div><div style="padding:18px 20px" id="wv"></div></div>'
CUTS = ('<div class="win" style="margin-top:30px"><div class="bar"><span class="t" style="margin-left:0">Auto cut</span><span class="r">silence + dead air removed</span></div>'
        '<div class="tl" style="margin-top:20px"><div class="track"><div style="background:#1C1C22"></div><div style="background:#2A0F1C;border-color:#FF3E8A;display:grid;place-items:center;font-family:Anton;font-size:40px;color:#FF3E8A">✕</div>'
        f'<div style="background-image:url({I("jason-and-lucia-09")})"></div><div style="background-image:url({I("vice-city-17")})"></div><div style="background:#2A0F1C;border-color:#FF3E8A;display:grid;place-items:center;font-family:Anton;font-size:40px;color:#FF3E8A">✕</div>'
        f'<div style="background-image:url({I("jason-and-lucia-19")})"></div></div></div></div>')
VERT = (f'<div class="split"><div class="wide"><img src="{I("lucia-caminos-12")}"><div class="tag">16:9</div><div class="box" style="left:38%;top:12%;width:26%;height:46%"></div></div>'
        f'<div class="arrow">→</div><div class="tall"><img src="{I("lucia-caminos-12")}" style="object-position:52% 50%"><div class="tag pk">9:16</div></div></div>')
CAPT = (f'<div class="split" style="justify-content:center"><div class="tall" style="width:300px;height:430px"><img src="{I("jason-and-lucia-19")}" style="object-position:45% 50%">'
        '<div class="tag pk">9:16</div><div class="capover">NO <span>WAY</span>!</div></div>'
        '<div style="flex:1;display:flex;flex-direction:column;gap:14px;font-weight:600;font-size:30px"><div>✓ Captions timed to every word</div><div>✓ Auto zoom on the big moment</div><div>✓ Cuts, shakes and transitions</div><div>✓ Thumbnail from the best frame</div></div></div>')
slides = [
 {"kind":"cover","img":[I("vice-city-24"),I("jason-duval-19"),I("vice-city-17"),I("jason-and-lucia-09"),I("vice-city-11")]},
 {"kind":"step","lab":"Step 1","h":'Grab the<br><span class="pk">footage.</span>',"cls":"c2","cards":[
   ["yt-dlp","Downloads videos and past streams (VODs)"],["Streamlink","Records live streams as they happen"],
   ["TwitchDownloader","Saves Twitch VODs, clips and even the chat"],["OBS Studio","Records your own GTA 6 gameplay"]],
  "note":"Only clip footage you own or have the creator's permission for. Many streamers run official clipping programs.",
  "visual":'<div class="win" style="margin-top:30px"><div class="bar"><span class="dot" style="background:#FF3E8A"></span><span class="t" style="margin-left:6px">REC • 4:12:08</span><span class="r">long stream / VOD</span></div><div class="player" style="height:300px"><img src="../data/screens/jason-duval-19.jpg"><div class="tag">source footage</div></div></div>'},
 {"kind":"step","lab":"Step 2","h":'Find the<br><span class="pk">best moments.</span>',"visual":WAVE_HI,"cls":"c2","cards":[
   ["PySceneDetect","Spots every scene cut, so you see where the action changes"],["Silero VAD","Finds the parts where someone is talking (or screaming)"],
   ["faster-whisper","Fast speech-to-text, so you can search for hype words"],["pyannote-audio","Tells who is speaking: streamer, friend or game"]]},
 {"kind":"step","lab":"Step 3","h":'Cut the<br><span class="pk">dead space.</span>',"visual":CUTS,"cards":[
   ["Auto-Editor","Cuts silence and boring stretches automatically"],["FFmpeg","The engine under almost every video tool: cut, join, convert"],
   ["LosslessCut","Trims clips fast without losing quality"]]},
 {"kind":"step","lab":"Step 4","h":'Make it<br><span class="pk">vertical.</span>',"visual":VERT,"cls":"c2","cards":[
   ["OpenCV","Crops, tracks and adds effects to every frame"],["MediaPipe","Finds faces and bodies so the crop follows the action"]]},
 {"kind":"step","lab":"Step 5","h":'Captions, zooms<br>&amp; <span class="pk">effects.</span>',"visual":CAPT,"cls":"c2","cards":[
   ["WhisperX","Captions timed word by word"],["Subtitle Edit","Fix and style your captions"],
   ["MoviePy","Zooms and edits with a few lines of Python"],["Remotion","Animated captions and effects, made with code"]]},
 {"kind":"list","lab":"Save this list","h":'The 20 <span class="pk">repos.</span>',"rows":[
   ["yt-dlp","download videos"],["Streamlink","record live"],["TwitchDownloader","VODs + chat"],["OBS Studio","record gameplay"],
   ["FFmpeg","video engine"],["PySceneDetect","scene cuts"],["Silero VAD","find speech"],["faster-whisper","speech to text"],
   ["WhisperX","timed captions"],["pyannote-audio","who's talking"],["Auto-Editor","cut silence"],["LosslessCut","fast trims"],
   ["OpenCV","crop + track"],["MediaPipe","find faces"],["MoviePy","Python editing"],["Remotion","code effects"],
   ["Subtitle Edit","caption editor"],["ImageMagick","thumbnails"],["HandBrake","compress + export"],["Kdenlive","manual polish"]]},
 {"kind":"end","lab":"The workflow","h":'Your clips on<br><span class="pk">autopilot.</span>',"flow":[
   ["1. Grab","yt-dlp / OBS"],["2. Find","PySceneDetect + Whisper"],["3. Cut","Auto-Editor + FFmpeg"],
   ["4. Reframe","OpenCV + MediaPipe"],["5. Caption","WhisperX + Remotion"],["6. Export","9:16, ready to post"]],
  "note":"Tip: ask Claude to write the Python script that chains these steps, so one command turns a long video into clips.",
  "cta":"Save this","q":"Which step should we break down next? 👇"},
]
n = len(slides)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
    for k, d in enumerate(slides, 1):
        d["i"], d["n"] = k, n; d.setdefault("img", [])
        pg.goto((ROOT/"templates"/"explainer.html").as_uri())
        hgt = pg.evaluate("d => window.render(d)", d)
        if d["kind"] == "step" and "wv" in (d.get("visual") or ""):
            pg.evaluate("() => document.getElementById('wv').innerHTML = window.WAVE(130, [[14,24],[48,56],[80,92],[110,118]])")
        over = pg.evaluate("() => { const f = document.querySelector('.foot'), s = document.getElementById('s'); return [s.scrollHeight, f.getBoundingClientRect().bottom]; }")
        pg.screenshot(path=str(OUT/f"{k:02d}.jpg"), type="jpeg", quality=92)
        print(k, d["kind"], "scrollHeight", over)
    b.close()
