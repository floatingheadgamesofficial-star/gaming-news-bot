# Autopost runbook (followed by the Claude scheduled task)

Each run publishes ONE Reel and one story to Instagram (a news story or a tips Reel, see the content plan), @floating_game_head through the Windsor.ai connector.
Runs at 06:38, 11:40, 14:40, 17:40 and 20:40 Singapore time, so 5 posts a day.

## Content plan (decided from the data on 2026-12-09)
The first tips Reel (8 GTA 6 shortcuts) got about 4x the views of the best news Reel in a fraction of the time, plus the first save and share.
So each day has two kinds of slots (Singapore time):
- NEWS slots: 06:38, 11:40, 17:40. Follow sections 3 to 7 below. Strongly prefer the biggest franchises and platforms (GTA 6 first, then PlayStation, Xbox, Nintendo, Call of Duty, Fortnite, Minecraft, Pokemon and other mega-franchises). Prefer news about these even if a smaller game's story is fresher.
- TIPS slots: 14:40 and 20:40. Follow section T below instead of sections 3 to 7.
Work out which slot you are in from the current Singapore time.

## T. Tips Reel (TIPS slots only)
T1. Pick the game: GTA 6 by default, because it's the biggest game right now and the first tips Reel proved it. Use another game only if it is clearly trending this week (a huge launch or update), and at most one non-GTA tips Reel per day.
T2. Pick a topic not in data/tips.json for that game, for example: hidden controls, money tips, best early-game cars or weapons, secrets and easter eggs, settings to change first, things players missed, fastest ways to level up, mistakes to avoid. Search the web and read at least two reliable guides (major outlets or established guide sites) for that topic.
T3. Write tips.json for newsbot/make_controls_reel.py (see its docstring): 5 to 8 items. Only include a tip if at least two of the sources you read agree on it, including the exact buttons; drop anything where sources disagree. Write everything in your own words.
   - For button tips, use "ps", "xbox", "chip" and "press" (the controller lights up). For everything else, use list mode: "icon" (one emoji) and "detail" (one or two short sentences, max ~120 characters).
   - "title" max ~22 characters, "note" max ~40 characters. Intro: title_top a number, title_hl the game, title_bottom the hook (for example "money tips", "secrets you missed").
   - "sources": the outlet names.
T4. Render: python3 -m newsbot.make_controls_reel tips.json data/posts/YYYY-MM-DD/HHMM-reel.mp4. Look at 3 frames (intro, one item, the end) with ffmpeg and Read; fix any overlap or cut-off text and render again.
   Story image: ffmpeg -ss 1.8 -i HHMM-reel.mp4 -frames:v 1 -q:v 2 data/posts/YYYY-MM-DD/HHMM-story.jpg (the intro frame is already story-sized).
T5. Commit and push the Reel, story image and tips.json (as HHMM.json). Publish the Reel with create_video_post (share_to_feed true, thumb_offset 1500) and a caption: hook line with one emoji, the numbered tips in short form (PS / Xbox buttons where relevant), "Save this for your next session" plus a question inviting comments, "Sources: ...", 5-7 hashtags including the game's tags. Then publish the story (create_story).
T6. Record in data/posted.json (type "tips", date, time, headline = the hook, game, topic, sources, reel_media_id, story_media_id) and add {date, game, topic} to data/tips.json. Commit and push.
All rules in section 0 still apply. Never invent a tip, a button or a location.

## 0. Safety rules (always)
- Post only to the Instagram account `floating_game_head` (Windsor account id 17841442134555638). No other account, no comments, no deletes, no DMs.
- Original artwork only: use the scenes in templates/post2.html. Never add game screenshots, key art, logos or characters.
- Every fact on the post and in the caption must come from the source article you read in this run. Write in your own words; never copy sentences.
- Unconfirmed reports get tag "Rumor" and the word "reportedly" or "unconfirmed".
- Never post twice: if data/posted.json has an entry less than 2 hours old, stop without posting.

## 1. Check Windsor
Load the Windsor tools with ToolSearch (query "+Windsor"). Call get_current_user.
If the plan is missing, expired, or the trial has ended, or any Windsor call says the trial/plan/subscription has ended or needs upgrading:
do NOT post; send the user a push notification: "Daily Gaming News stopped: your Windsor.ai free plan has ended, so I couldn't post. Upgrade Windsor or tell me to switch to the GitHub bot."; then disable this scheduled task (list_triggers, then update_trigger to disable it). Stop.

## 2. Get the repo
Attach floatingheadgamesofficial-star/gaming-news-bot with push access and clone it into a new empty folder. Work there.

## 3. Pick the story
- Read data/posted.json. Skip any story about the same event as an earlier post.
- Search the web for gaming news from the last 24 hours (e.g. "gaming news today", "PlayStation news", "Xbox news", "Nintendo news", and the news page https://www.videogameschronicle.com/category/news/). Use several searches.
- Choose the single most attention-grabbing, newsworthy story: big franchises, new games revealed or dated, major updates, studio and industry moves, hardware, esports finals. Skip deals, guides, puzzle answers, quizzes, reviews and ads.
- Open the source article and read it before writing anything.

## 4. Write post.json
{"scene": one of city, space, retro, stage, fantasy, racing, hardware, arena (pick the best mood match),
 "tag": Breaking | Update | Release | Reveal | Industry | Esports | Hardware | Rumor,
 "kicker": hook line, max 40 characters,
 "headline": punchy, max 60 characters, facts only,
 "highlight": a key word or phrase from the headline,
 "summary": one sentence, max 130 characters, what happened and why it matters,
 "source": outlet name,
 "art": "art.svg" (see 4b),
 "music": optional, "drive" | "tense" | "chill" to override the mood picked from the tag}

## 4b. Draw the artwork for this story
Draw an ORIGINAL illustration for this story as an SVG file, saved next to post.json as art.svg, and add "art": "art.svg" to post.json. Keep "scene" too: it sets the colours and is the fallback.
- Canvas: viewBox="0 0 1080 860". The bottom ~300px sits behind the text fade, so put the main subject in the top two thirds.
- Show the story's setting and mood, not the game itself: for a sci-fi RPG, alien ruins under two moons; for a crime game, a neon skyline at night; for a racing game, a track at sunset; for hardware, a glowing chip; for a studio or industry story, an office tower or stage lights; for esports, an arena.
- NEVER draw a game's characters, creatures, logos, title lettering, signature weapons, vehicles, costumes or symbols, or anything a fan would recognise as that specific game. If unsure, make it more generic.
- Style: cinematic game concept art in vector form. Study templates/art-examples/canyon-wreck-cinematic.svg first and match or beat its detail. Every scene needs:
  * one strong light source (sun, moon, neon sign, explosion, screen glow) drawn as an element with id="light": the template adds glow and light rays around it;
  * depth in three layers, each wrapped in its own group: <g class="far"> (sky, stars, distant hills, hazy and light), <g class="mid"> (the main subject and its ground), <g class="near"> (dark foreground silhouettes framing the scene). Reels move these layers at different speeds for a 3D feel. Put no transform attribute on these three groups themselves; nest an inner <g> if you need one;
  * atmospheric perspective: farther shapes lighter, bluer and lower in contrast; nearer shapes darker;
  * rim light: thin bright strokes along edges that face the light;
  * a focal point and a sense of scale (a tiny figure, vehicle or building next to something huge), with no recognisable character;
  * gradients on every large shape, 40 or more shapes overall, and small details (windows, cables, rocks, sparks, smoke).
  The main subject must sit between y=120 and y=560; the area below y=560 is covered by the text fade. Fill the whole canvas down to y=860 (no gaps showing the sky at the bottom).
  It should look like polished stylised concept art, not like a real screenshot or photo of the game: never imitate real gameplay footage.
- No <script>, no external images or fonts, no text in the art.
- After rendering in step 5, look at the image. If the art is muddy, empty or unclear, improve it once; if it's still weak, remove "art" and use the preset scene.

## 5. Render and check
Run: python3 -m newsbot.make_post post.json data/posts/YYYY-MM-DD/HHMM.jpg
Look at the image with the Read tool. If text overlaps or is cut off, shorten the headline or summary and render again.
Then make the story version: python3 -m newsbot.make_story data/posts/YYYY-MM-DD/HHMM.jpg data/posts/YYYY-MM-DD/HHMM-story.jpg
Then make the Reel from the same post.json: python3 -m newsbot.make_reel post.json data/posts/YYYY-MM-DD/HHMM-reel.mp4
Check one late frame of the Reel (ffmpeg -ss 8.5 -i HHMM-reel.mp4 -frames:v 1 check.jpg, then Read it). If text overlaps the button or is cut off, shorten the headline or summary and render again.
Save post.json as data/posts/YYYY-MM-DD/HHMM.json and art.svg as data/posts/YYYY-MM-DD/HHMM-art.svg too (change "art" in the saved copy to "HHMM-art.svg").

## 6. Publish (Reel + story only, no image post)
- Commit the post image, story image, Reel and post.json, and push. Note the commit SHA.
- Raw URL base: https://raw.githubusercontent.com/floatingheadgamesofficial-star/gaming-news-bot/<SHA>/data/posts/YYYY-MM-DD/
- Do NOT publish the 1080x1350 image as a feed post. It is only used to build the story image.
- First publish the Reel: Windsor execute_action, connector "instagram", account "17841442134555638", action "create_video_post", params {"video_url": base + "HHMM-reel.mp4", "caption": caption below, "share_to_feed": true, "thumb_offset": 8500}. share_to_feed is true so the Reel also appears in the grid.
  If the Reel fails after one retry, publish nothing else and send the user a push notification with a one-line reason.
- Then publish the story: action "create_story", params {"image_url": base + "HHMM-story.jpg"}. If only the story fails, retry once, then just note it.

Caption format:

  <Headline> <one emoji>

  <2-3 short sentences in your own words with the key facts>

  Source: <outlet>

  <5-7 hashtags, including #gaming #gamingnews>

## 7. Record
Append to data/posted.json: date, time, headline, story, source, url, reel_media_id, story_media_id. Commit and push.

## Errors
If anything fails, retry that step once. If it still fails, do not post, and send the user a push notification with a one-line reason.
