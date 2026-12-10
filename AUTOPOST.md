# Autopost runbook (followed by the Claude scheduled task)

Each run publishes ONE Reel and one story to Instagram (a news story or a tips Reel, see the content plan), @daily_gaming_news_fgh through the Windsor.ai connector.
Runs 7 times a day, see the content plan.

## Content plan (user, 2026-12-10 12:21: "5 hot news and 2 hot topic daily"; Singapore time)
- 06:38 HOT NEWS (news Reel)
- 10:40 HOT NEWS (news Reel)
- 13:40 HOT NEWS (news Reel)
- 15:40 HOT NEWS (news Reel)
- 17:50 HOT TOPIC (carousel, section H / H4c)
- 19:40 HOT NEWS (news Reel)
- 21:50 HOT TOPIC (checklist Reel, section H)
Work out your slot from the current Singapore time and record it as "slot" in data/posted.json.

### Picking HOT news (every news slot)
"Hot" means proven interest, not just "a site published it" (user: "is Astro Bot a hot topic?"). Choose the story from the last 24 hours with the strongest evidence, and record it in data/posted.json as "evidence":
1. data/trends.md: what gamers are watching right now (currently GTA 6 by far). A news story about a game or platform that is trending there wins.
2. Coverage: how many major outlets (IGN, GameSpot, Eurogamer, PC Gamer, VGC, Polygon, Kotaku, The Verge...) reported it in the last 24 hours. Prefer stories covered by 3 or more.
3. This page's own numbers: which news topics got views here (data/metrics.json).
4. Size: mega franchises and platforms (GTA 6, PlayStation, Xbox, Nintendo, Call of Duty, Fortnite, Minecraft, Pokemon) over small games.
Skip small or niche stories (a minor PS Plus catalog, a small indie update) unless the evidence above says otherwise. Never repeat a story already in data/posted.json.
Pick a "theme" for each news post (neon, vapor, ice, inferno, toxic, gold, military, royal) different from the last 3 posts, and set it in post.json; the news Reel shows a scrolling LIVE news ticker.

## N. News format (user, 2026-12-10: "why are you posting checklist as news, it's hot topic")
News slots are NEWS and must look like news: post.json + art.svg, then newsbot.make_post, newsbot.make_story and newsbot.make_reel (sections 4 to 6), headline as the hook.
NEVER turn a news story into a checklist, a "Don't buy X yet" list or any hot topic format. Checklists, carousels and lists are only for the hot topic / utility slots (section H).

## HE. Engagement proof for hot topics (user, 2026-12-10: "is Astro Bot a hot topic? how many engagements on Reddit, Insta, Facebook did you check?")
A topic is only "hot" if you can show numbers. Connectors: Windsor (this page's own numbers) and, if it is available in the run, vidIQ on its FREE plan only (user, 2026-12-10: "use until 150 AI credits"). vidIQ rules (150 credits a month, 5 per lookup): read data/trends.md first; only the 21:50 run makes ONE vidIQ lookup a day (vidiq_instagram_tiktok_outlier_search for gaming, last 7 days), then appends a dated block to data/trends.md; all other runs use data/trends.md and make no vidIQ calls, never upgrade, buy or start a trial; if vidIQ says the credits are used up or need a paid plan, write "vidIQ credits used up <date>" in data/changelog.md and stop using it. Before calling vidIQ, check data/changelog.md for that line. No other connectors. Before choosing, collect evidence and write it into data/posted.json as "evidence" (source + number):
1. Our own numbers first (Windsor get_data, last 7 days): which topics and formats got the most views, saves and lowest skip rate on THIS page. So far: GTA 6 checklists with stakes win by far (best ending 1,886 views; others 7-118).
2. FORMULAS.md: viral posts the user collected, with their likes and shares.
3. data/trends.md (vidIQ Instagram + TikTok outlier data) and, in the 21:50 run only, one fresh vidIQ lookup.
4. Public player and viewer numbers found through WebSearch (for example SteamDB charts for current players). Check the page's date; ignore stale copies.
What is NOT available: Reddit is blocked for these runs, and other accounts' Instagram/Facebook engagement can't be read. Never claim numbers you didn't see.
If nothing beats the GTA 6 checklist evidence from step 1, the topic is GTA 6. Never call a story "hot" just because news sites wrote about it.

## H. Hot topic Reel (HOT TOPIC slots only)
Always about video games (games, consoles, gaming platforms, gaming events, gaming charts); never a non-gaming topic, as the user asked. Not breaking news: the gaming topic people are talking about and searching for right now, turned into a list Reel people want to save and share. Any game or platform, not only GTA 6.
H00. Read data/trends.md (real Instagram + TikTok breakout numbers) and FORMULAS.md first: viral posts the user collected, with numbers. Pick a topic and format that fit one of those formulas.
H0. Goal is VIEWS (the user, 2026-12-09: "I just need views"). Before picking a topic, pull the last 14 days of the account's Reels with Windsor get_data (connector instagram, account 17841442134555638, fields timestamp, media_caption, media_product_type, media_views, media_reach, media_saved, media_shares, media_reel_skip_rate). Ignore Reels under 24 hours old. Note which topics and formats got the most views and the lowest skip rate, and prefer the same kind of topic and format this run (still a different topic from the last 7 days). Early data (2026-12-09): a GTA 6 controls/tips list Reel got ~3x the views of the best news Reel; skip rates were 70-79%, so the first 2 seconds of the intro need a strong, clear hook. Update (2026-12-09 review): the GTA 6 best-ending one-screen checklist (stakes: "Don't start the finale yet") got 1,886 views and 23 saves with a 54.7% skip rate, about 16x the shortcuts Reel and 60x+ the average news Reel; a no-stakes one-item-at-a-time list (TGA nominees) got only 21 views. Stakes + everything visible on the first frame is the pattern to repeat.
H0b. Planned topic: if data/next-hot.json exists and its for_date and for_slot match this run, skip H1-H4: use its "checklist" as checklist.json (already verified with the user's approval; source_urls lists the pages), render it (H5) and publish (H6). In H7 record its topic and source_urls, then delete data/next-hot.json in the same commit. If for_date is in the past, delete the file and continue normally.
H1. Find what's hot: search the web for this week's trending gaming topics (big launches, viral moments, charts, sales, free games, updates people are discussing). Pick the topic with the widest appeal that isn't in data/tips.json from the last 7 days.
H2. Good formats (pick the best fit): "X hidden tips/controls for <hot game>", "X things you missed in <trailer/update>", "Top X best-selling / most-played games this week" (from published charts or Steam player counts), "Free games you can claim this week" (Epic, PS Plus, Game Pass, Prime Gaming), "X biggest games releasing this month", "<game> vs <game>: the numbers", "X settings to change first in <game>", "X mistakes to avoid in <game>".
H3. Facts only: read at least two reliable sources and include an item only if they agree (exact buttons, dates, prices, numbers). Rankings must come from published data (sales charts, player counts, review scores), never from opinion. If a list can't reach 5 solid items, pick a different topic.
H4. Default format is the ONE-SCREEN CHECKLIST (the user, 2026-12-09: copy the style of viral "save this checklist" posts, e.g. @sector7gaming.official "Don't leave Chapter 3 yet - 12 things to do before moving on", 14.3K likes / 6.4K shares). Write checklist.json for newsbot/make_checklist_reel.py (see its docstring): 6 to 12 items, all visible at once. Hook = 2-3 short lines that trigger fear of missing out or curiosity ("Don't miss these", "Do this before Chapter 3", "Claim before Friday"); strip = "N things to ..."; optional warning line; cta "Save this checklist!". Items: "icon" one emoji, "title" max ~22 chars, "detail" max ~45 chars with the exact button, place, price or date. Topic must have STAKES (the user, 2026-12-09: "shortcut is not must do"; a viral post works because missing an item costs you something). Ranked: (1) missables before a point of no return (e.g. GTA 6 chapter cutoffs: Tourist Trap, Checking Out, The Cartel Heist, Sunset, Protective Custody) - say what is lost forever; (2) what decides the best ending / what to do before the finale; (3) free games or rewards with a deadline (claim before <date>); (4) things to do first that save money/time. Plain tips or shortcuts with nothing to lose are the last choice. Each item should say the payoff or the loss ($ amount, unique car/weapon, mission lost, ending affected). Pick the chapter/stage most players are at right now (recent release = early/mid chapters). Spoilers: name missions and rewards, never plot twists; add "(spoiler-light)" to the caption for ending topics. Copy the format only: no game logos, characters, key art or anyone else's images. Own words only. (The old one-item-at-a-time make_controls_reel.py is only a fallback.)
H4c. FORMAT BY SLOT (the user, 2026-12-09: wants the style of viral "8 permanent unlocks in GTA 6" carousels, fully automatic):
    - 17:50 slot = CAROUSEL. Same topic rules as H0-H3 (stakes, facts from 2+ sources). Write carousel.json for newsbot/make_carousel.py (see its docstring): cover hook with a number and stakes ("8 permanent unlocks in GTA 6 you should do"), 5 to 8 items, each with a short kicker (the reward or stake, e.g. "Max focus", "$250", "Lost forever"), a title and one or two sentences of detail with the exact place, action and payoff. Draw one original art.svg for the topic (section 4b rules); every slide shows a different crop of it. Render: python3 -m newsbot.make_carousel carousel.json data/posts/YYYY-MM-DD/HHMM-carousel/ and look at the cover, one item slide and the last slide. Story image: python3 -m newsbot.make_story data/posts/YYYY-MM-DD/HHMM-carousel/01.jpg data/posts/YYYY-MM-DD/HHMM-story.jpg.
      Publish with Windsor create_carousel_post: image_urls = the raw GitHub URLs of all slides in order, caption as in H6 (hook, items in short form, "Save this", a question, sources, hashtags). Then the story. Record "carousel_media_id" (and story_media_id) in data/posted.json.
    - 21:50 slot = the one-screen checklist Reel (H4 to H6). For controls or how-to topics use the viral grid style from FORMULAS.md #1: "hook_style": "slant" with "hook_sub", 10 to 14 items with "buttons" glyphs, and a "bonus" row.
H4d. LOOK: VARY THE THEME AND ANIMATION (user feedback 2026-12-09: followers said every hot topic post had the same colours and animation).
    Set "theme" (checklist Reel and carousel) and "anim" (checklist Reel) in the json. Read the last 3 hot topic entries in data/posted.json and data/manual-posts.json ("theme", "anim") and never repeat a theme used in them; don't repeat the previous animation either.
    Match the mood: crime / open world / GTA = neon or vapor; horror or war drama = inferno; sci-fi / space = ice; shooters / military = military; awards, charts, rankings, sales = gold or royal; free games, deals, deadlines = toxic; Nintendo / family / cozy = vapor or royal.
    Themes: neon, vapor, ice, inferno, toxic, gold, military, royal. Animations: tick, cascade, scan, stamp, fill, zoom.
    A custom "art" SVG (section 4b rules) as the background also helps each post look different. Record "theme" and "anim" in data/posted.json.
H5. Render: python3 -m newsbot.make_checklist_reel checklist.json data/posts/YYYY-MM-DD/HHMM-reel.mp4 (it refuses layouts that are too tall: shorten text). Check 2 frames (0.1s and the last second) with ffmpeg and Read; every item must be readable on the first frame; fix cut-off text and render again.
    Story image: ffmpeg -sseof -0.5 -i HHMM-reel.mp4 -frames:v 1 -q:v 2 data/posts/YYYY-MM-DD/HHMM-story.jpg (all boxes ticked)
H6. Commit and push the Reel, story image and checklist.json (as HHMM.json). Publish the Reel (create_video_post, share_to_feed true, thumb_offset 500) with a caption: hook line with one emoji, the items in short form, "Save this checklist" plus a question inviting comments, "Sources: ...", 5-7 relevant hashtags. Then publish the story (create_story).
H7. Record in data/posted.json (type "hot", slot, date, time, headline = the hook, topic, sources, reel_media_id, story_media_id) and add {date, game, topic} to data/tips.json. Commit and push.
All rules in section 0 still apply.

## 0. Safety rules (always)
- Post only to the Instagram account `daily_gaming_news_fgh` (renamed from floating_game_head on 2026-12-09; Windsor account id 17841442134555638, the id is what matters). No other account, no comments, no deletes, no DMs.
- Original artwork only: use the scenes in templates/post2.html. Never add game screenshots, key art, logos or characters.
- Every fact on the post and in the caption must come from the source article you read in this run. Write in your own words; never copy sentences.
- Unconfirmed reports get tag "Rumor" and the word "reportedly" or "unconfirmed".
- Never post twice for the same slot: if data/posted.json already has an entry with today's date and this slot, stop without posting.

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
