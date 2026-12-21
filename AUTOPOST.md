# Autopost runbook (followed by the Claude scheduled tasks)

Each run publishes ONE post (a Reel) to Instagram, @daily_gaming_news_fgh (account 17841442134555638), through the Windsor.ai connector.

STORIES (user, 2026-12-21: "stop sharing every story, only one story a day, pick the one with most views"): posting runs NEVER publish a story, whatever a section below says ("then the story", "publish the story"). They still make and push the story image file and record story_media_id null. Only the "Daily best story" task posts stories: one a day at 10:20, the Reel with the most views from the day before (section ST).

## Content plan: GTA 6 SECRETS & MEMES PAGE (updated 2026-12-15 10:50; Singapore time)
User, 2026-12-11: gave 100% freedom ("you decide on your own, automate or schedule anything") with a target of 20,000 followers by 2026-12-31. 2026-12-15: user said follows are still zero, views are falling and "all posts look the same".
Why this plan (2026-12-15, Windsor + vidIQ): since 2026-12-11 every Reel was shown to ~100-125 accounts and none was pushed further (the last post that broke out was the 2026-12-09 best-ending checklist, 1,512 reach). Shares were ~0 on every post, comments 0, net follows 0. The vidIQ outlier search (2026-12-15) found GTA 6 Reels from pages with 124-915 followers reaching 450K-5.7M views: all ENTERTAINMENT (funny or absurd moments, relatable jokes, "POV", reactions), none text lists. Guides get saved; jokes get SENT to friends, and sends are what push a Reel to new people. So the page becomes "GTA 6 secrets & memes": 2 checklists a day (our best format) + 3-4 memes, and the two formats look completely different.
- 08:40 GUIDE Reel, CHECKLIST format (section H) — US prime time (7:40 PM New York); best slot (avg ~175 views)
- 11:50 CLIP Reel if one is queued (section C), otherwise a MEME Reel (section M)
- 13:10 BIG GTA 6 NEWS (section BN) if there is huge news; otherwise a MEME Reel (section M). Question Reels are stopped (118, 16 views, 0 comments, one failed upload).
- 15:50 CLIP Reel if one is queued (section C), otherwise a MEME Reel (section M)
- 19:40 GUIDE Reel, CHECKLIST format (section H)
- 21:50 CLIP Reel if one is queued (section C), otherwise a MEME Reel (section M)
Slideshows are stopped (avg ~114 views, the lowest guide format). Carousels stay paused. The "GTA 6 slideshow Reels" task was renamed "GTA 6 meme Reels" (11:50, 15:50, 21:50); "GTA 6 guide Reels" runs 08:40 and 19:40 only.
GAMEPLAY CLIPS beat everything (every breakout in the vidIQ search used real gameplay). If the user sends a GTA 6 gameplay clip they recorded themselves (or a friend's, with permission), it is cut into a clip Reel in the chat session and queued with data/next-post.json for the next meme slot. Never use clips from other creators or accounts.
No other games. No general gaming news. Brand text on guide posts: "GTA 6 Secrets & Tips".
Work out your slot from the current Singapore time and record it as "slot" in data/posted.json, plus "format" (checklist / meme / news / clip).
No other games. No general gaming news. Brand text on posts: "GTA 6 Secrets & Tips".
Ready post: if data/next-post.json exists and its for_date and for_slot match this run, publish its ready video (create_video_post with video_url = https://raw.githubusercontent.com/floatingheadgamesofficial-star/gaming-news-bot/<commit>/<video>, share_to_feed true, its caption, and its cover_url if it has one, otherwise its thumb_offset (default 300); is_ai_generated true if the file says so) and its story (<story> at the same commit), record it like any post (series, part from the file), update data/series.json as the file says, delete data/next-post.json in the same commit, and stop. If for_date is in the past, delete it and continue normally.

### ST. Daily best story (task "Daily best story", 10:20 Singapore time; 2026-12-21)
- One story per day, never more. If data/stories.json already has an entry for today's date, stop.
- Candidates: every Reel in data/posted.json dated YESTERDAY (Singapore date) with a reel_media_id. Read media_views (and media_reach) for them with Windsor get_data (account 17841442134555638, date_from = date_to = yesterday). Pick the most views; tie: more reach, then the later post.
- Find its Reel file in the repo (data/posts/YYYY-MM-DD/HHMM-reel.mp4, or the clip's "video" in data/clip-queue.json). If it is 3-60 seconds long (ffprobe), publish it as a VIDEO story: create_story with video_url = https://raw.githubusercontent.com/floatingheadgamesofficial-star/gaming-news-bot/<HEAD commit>/<path>. If it is longer than 60 s or missing, use its story image (HHMM-story.jpg) with image_url instead. If neither file exists, use the next-best Reel.
- If publishing returns an error, follow section E (check the account's stories/media before any retry; retry at most once).
- Record in data/stories.json: {"date": today, "for_date": yesterday, "reel_media_id", "slot", "format", "views", "reach", "kind": "video"|"image", "story_media_id"} and push.

### C. CLIP Reels from the user's own gameplay (newsbot/make_clip_reel.py; 2026-12-16) — FIRST PRIORITY in meme slots
Why: Account Status (checked by the user 2026-12-16) shows NO reach limits, so the ~110-reach ceiling is the content: in 50+ posts the ~110 test viewers almost never liked, shared or followed. Every GTA 6 Reel that broke out for small pages used real gameplay. User, 2026-12-16: "I need results, do whatever you want."
- Source: ONLY clips the user recorded (or a friend's, with permission), sent in the chat. Never clips from other creators, streams or other accounts.
- In the chat session: save the file to data/clips/YYYY-MM-DD-<name>.mp4 (keep each under ~25 MB; re-encode with ffmpeg -crf 26 if bigger), watch frames every ~2 s with Read to find the funniest/craziest 6-15 s, write clip.json (hook = what the viewer is about to see, with a stake or a joke; punch = the reaction line, appears right as the moment lands; no spoilers; credit "Gameplay: our own capture"), render with python3 -m newsbot.make_clip_reel clip.json data/posts/clips/<name>-reel.mp4, check a frame before and after punch_at, make the story from the middle frame, commit, push, and add an entry to data/clip-queue.json: {"id", "commit", "video", "story", "caption", "queued"}.
- Meme slots (11:50, 15:50, 21:50) and the 13:10 fallback: if data/clip-queue.json has an entry without "posted", publish the OLDEST one instead of a meme (create_video_post with video_url = raw URL at its commit, share_to_feed true, thumb_offset 1000, its caption; then its story), set "posted" to the date and slot and the media ids, record it in data/posted.json (type "clip", format "clip", clip_id), and push. Otherwise make a meme (section M).
- Caption: the hook as the first line, one natural line, "Follow @daily_gaming_news_fgh for daily GTA 6 clips & secrets", "Gameplay: our own capture", then "#gta6 #gtavi #gta6clips #gta6funny #gaming #rockstargames #ps5".

### M. MEME Reel format (newsbot/make_meme_reel.py; 2026-12-15)
A 7-second loop that looks like the meme Reels gamers send each other: black background, a relatable joke in white at the top (visible from the first frame), one big Rockstar screenshot, and a punchline that pops in at 1.8 s. Goal: SHARES (people send it to the friend they play with), then follows from people who want more.
- Take the next unused meme from data/memes.json (used = null), preferring one whose image was not used in the last 3 posts.
- HABIT FIRST (2026-12-18 review): take memes with "style": "habit" before "fact" ones. A habit meme jokes about what the PLAYER does (the "one more mission" at 4 AM, reloading an old save, finding a feature 20 hours late, grinding 100%), using a checked game fact as the punch. Why: after 3 days and 14 memes, the only shares on the page (2, plus 4 likes) came from skunk-ape ("Just one more mission" / me at 4 AM), the most relatable player-habit joke; game-fact jokes got 0 shares. New memes you add should be habit style where the fact allows, and get "style" set. Every joke there rests on a fact already checked on 2+ sources for our guides. When fewer than 5 are left, add new ones in the same style: the joke must rest on a real GTA 6 fact checked on 2 reliable written guides (write it in "fact"), and the image must show the joke's subject (section V). No spoilers, no real people, nothing mean about players, no politics, never "tag a friend / comment X / share this" bait.
- MISSED FIRST (2026-12-20 night review; order now "missed", then "habit", then "fact"): the memes whose PUNCH reveals a real feature, shortcut or reward the player missed or lost (rydeme "RydeMe works as fast travel", nos-horn "hold the gas or it honks", gator-photo "just photo it", unregistered "it vanished, mods too") reached 118-126 (avg ~123) with 155-170 views (avg ~163); the other 15 memes since 2026-12-15 reached 104-120 (avg ~111) with 122-161 views (avg ~145). Same idea as the checklist hooks that get saves (H4b: the reward you drove past). So new memes are written as "me doing it the slow / costly / blind way" + punch = the real fix or reward I missed, set "style": "missed". The fact must come from one of our checked guide posts (name it in "fact"). Still no bait, spoilers or invented numbers.
- Write meme.json {"setup", "punch", "img", "focus"} (setup max ~110 characters, punch max ~60, 1 emoji at the end of the punch), render: python3 -m newsbot.make_meme_reel meme.json data/posts/YYYY-MM-DD/HHMM-reel.mp4. Check the last frame with Read (text readable, nothing cut off, the subject visible). Story = the last frame (ffmpeg -sseof -0.3 -i HHMM-reel.mp4 -frames:v 1 -q:v 2 HHMM-story.jpg).
- Publish with create_video_post, share_to_feed true, thumb_offset 6000 (the grid cover shows the setup and the punch). Caption: the setup and the punch as one line, a blank line, one natural line written for THIS joke (examples of the tone: "Who else learned this the hard way? 😂", "Rockstar really thought of everything"); it must NOT repeat the natural line of any of the last 3 meme posts (read their captions in data/posted.json "caption_line" or Windsor media_caption first; 2026-12-15: 13:10 and 15:50 both used "Be honest, how many times? 😅" and the 15:50 Reel got 2 views while the others got ~140), and record it as "caption_line" in data/posted.json, a blank line, "Follow @daily_gaming_news_fgh for daily GTA 6 memes & secrets", "Screenshot: Rockstar Games", then "#gta6 #gtavi #gta6memes #gamingmemes #gaming #rockstargames #ps5".
- No "Part N", no series, no brand pill: memes must not look like the checklists. Record in data/posted.json: type "meme", format "meme", meme_id, bg_image, reel_media_id, story_media_id; set the meme's "used" to today's date in data/memes.json.

### SL. SLIDESHOW Reel format (newsbot/make_slideshow_reel.py; 2026-12-11) — STOPPED 2026-12-15 (kept for reference)
Fast cuts like viral GTA Reels: a big 2-line hook over the strongest image (a 9:16 "-phone" artwork or a screenshot), then ONE full-screen image per item (5-10 items) with a big number, a title of max ~3 words and one line of detail (max ~70 characters), quick zoom and flash between items, then "Save this / Follow for Part N+1". ~2.3 s per item, 15-25 s total.
- Same research rules as section H (two agreeing written guides per item), same series rules (section S), flat themes only.
- Every item image must SHOW the item (section V): a gun shows that kind of gun, a car a car, a place that kind of place, a character that character. Use a different image for every item; never reuse one image twice in a Reel.
- Write slideshow.json (see the script's docstring), render with python3 -m newsbot.make_slideshow_reel slideshow.json data/posts/YYYY-MM-DD/HHMM-reel.mp4, look at frames at 0.4 s, one item and the end with Read, fix overlaps, then publish like a checklist Reel (thumb_offset 300). Story image = the frame at 0.4 s.

### AI. AI-made covers (2026-12-11 test)
Library: data/ai/index.json lists AI backgrounds made with vidIQ (no text on them, except entries with "poster": true, which belong to one post). Use them as the HOOK image of slideshow Reels ("cover" with our own hook text, cover_poster false) or a checklist background, matched by tags (money, cars, missables, secrets, controls, heist, guns, keys). Use each at most once every 7 days, at most one AI image per post, and mix with Rockstar images (items always use Rockstar images). Any post that uses one: is_ai_generated true and "Cover made with AI" in the caption.
A vidIQ AI image (12 credits each, free plan, 150 a month shared with the daily trend lookup) can be a Reel's opening frame (slideshow "cover" + "cover_poster": true, file saved in data/ai/) and its grid cover (create_video_post cover_url). Only make one in a chat with the user or when a run has vidIQ; never more than one every 2 days, and keep at least 40 credits for trend lookups. Prompts: original scenes in a neon Vice City style, the hook text, no logos, no real people, no copies of Rockstar characters, never fake numbers. Posts that use one set is_ai_generated true and say "Cover made with AI" in the caption.

### CR. Replying to comments (scheduled task "Comment replies", hourly)
The user allowed it (2026-12-11, 100% freedom). Comments boost reach; a page that answers gets more of them.
- Read comments on our posts from the last 3 days (Windsor get_data, comments fields: comment_id, comment_text, comment_username, comment_timestamp, media_id, comment_parent_id). Skip our own comments, ones already in data/replied.json, and spam, bots, links or abuse (don't reply, don't hide or delete; just note them).
- Reply once to each real comment with reply_to_comment: short, friendly, useful, in the commenter's language; answer the question using the post's sources; for location questions give the exact spot from the post. Max ~200 characters, at most 1 emoji, no links, no hashtags, never ask for follows in every reply (at most every 3rd reply may end with "Part N+1 drops soon, follow so you don't miss it").
- Never DM, never comment on other accounts' posts, never like or follow. Record each reply in data/replied.json (comment_id, time, text) and push.

### S. Series and the follow hook (every guide post)
Followers come from people who want the NEXT post. Every guide belongs to a series in data/series.json:
- Pick the series: never the same series as the previous guide post; prefer the series whose last part got the most views (data/metrics.json or Windsor); a series with nothing left to say is skipped.
- Topic inside the series: something not in its "covered" list and not in data/tips.json from the last 14 days.
- Part number = the series' "next_part". Show it: checklist "tag": "GTA 6 • Part N"; "cta": "Follow for Part N+1!"; carousel "label": "GTA 6 • Part N", "cta": "Follow for Part N+1"; caption first line ends with "(Part N)" and the caption has "Follow @daily_gaming_news_fgh for Part N+1 👆".
- After posting: add the topic to the series' "covered", increase "next_part", record "series" and "part" in data/posted.json.
- NAME THE NEXT PART (2026-12-13 morning review; this OVERRIDES the plain "Follow for Part N+1" wording above and in the task prompts). Why: ~3,000 guide views since 2026-12-11 with "Follow for Part N+1" brought 0 net follows (4 -> 3), so the follow line must promise something concrete.
  1. If the series has a non-empty "next_topic" in data/series.json, THIS post must deliver that topic (it was promised on the last part). Only if it fails the 2-source fact check, pick the closest verifiable topic and say "(swapped: <reason>)" in data/posted.json.
  2. Before rendering, pick the topic for Part N+1 of the same series: something real players search for (data/trends.md, FORMULAS.md, a quick web search), not in "covered". Write it as a short stake-driven label, max 16 characters ("Free hidden cars", "$50K safe codes", "Chapter 5 traps").
  3. On screen: checklist "cta" and slideshow "cta" = "Part N+1: <label> • Follow" (max ~29 characters; tested 2026-12-13, fits both templates). Keep slideshow "end_title" "Save this".
  4. Caption: replace "Follow @daily_gaming_news_fgh for Part N+1 👆" with "Part N+1: <label, a few words more if useful>. Follow @daily_gaming_news_fgh so it lands in your feed 👆".
  5. Save the label as the series' "next_topic" in data/series.json in the record commit (clear it when that part is posted and set the new one).
Series: missables (what you lose forever before a point of no return, by chapter or mission), hidden_controls (button grids, section H4c grid style), hidden_mechanics (systems the game never explains), money (legit ways to earn or save cash, no glitches), secrets (easter eggs, hidden places and items), unlocks (permanent unlocks and upgrades worth doing), first_things (settings and things to do first).

### First second
54-86% of viewers swipe away in the first 3 seconds. The hook is 2 lines of max ~12 characters with a stake or warning ("DON'T START", "YOU MISSED", "FREE $250K"); every item is on screen from the first frame; thumb_offset 500. Never open with a calm or vague line.

### BN. Big GTA 6 news (13:10 slot)
Post only if, in the last 24 hours, there is huge GTA 6 news reported by 3 or more major outlets: an award result (e.g. Game of the Year at The Game Awards, which ends around 12:00 SGT on 2026-12-11: post the result and GTA 6's award count), a Rockstar announcement (trailer, DLC, online mode, PC version, release date), a major patch with new content, or official sales records. Use section N (news Reel), theme by mood, record "evidence". Never repeat a story already in data/posted.json.
If there is no such news, post a MEME Reel instead (section M). Rumors only when 3+ major outlets report them, labelled as unconfirmed.
### Q. QUESTION Reel — STOPPED 2026-12-15, 13:10 uses section M instead (kept for reference) (was: 13:10 when there is no big GTA 6 news; user idea 2026-12-10, like IGN's "What's your favorite radio station in GTA 6?")
Goal: COMMENTS (comments push a post to more people). It's a Reel, not an image post, because Reels reach non-followers.
- One GTA 6 question every player has an opinion on, max ~60 characters, ending with "?". 2 to 4 short options (max ~18 characters) that are REAL names (characters, places, cars, radio stations, weapons, missions) checked on 2 reliable sources or Rockstar's own pages. No spoilers, no politics, nothing about real people, no "comment X and I'll DM you".
- Ideas: favorite radio station, Jason or Lucia, which place you'd explore first, best legendary gun (link to our carousel), best car, rate GTA 6 out of 10 ("Comment a number 1-10", then use options like "10/10", "8-9", "6-7", "Under 6"), Game of the Year pick, which series part people want next. Never repeat a question from data/tips.json in the last 14 days.
- Write question.json for newsbot/make_question_reel.py (see its docstring): "question", "highlight", "options", "theme" (rotate), "bg_image" (a 9:16 "-phone" artwork or a screenshot that shows the subject, section V), "bg_y" (pixels to move the picture down; default 440 suits character artwork; postcards need about -250). Check the last frame with Read: the faces or subject must be visible between the question and the answers, and nothing may overlap.
- Render: python3 -m newsbot.make_question_reel question.json data/posts/YYYY-MM-DD/HHMM-reel.mp4. Story image = last frame (ffmpeg -sseof -0.3 -i HHMM-reel.mp4 -frames:v 1 -q:v 2 HHMM-story.jpg).
- NO COMMENT-BAIT WORDING (2026-12-14 morning review; OVERRIDES any "Comment your letter / Comment A, B, C or D" wording here or in the task prompt). Why: 2 question Reels with "Comment A/B/C/D" got 0 comments, and the second reached only 14 accounts (16 views) while every guide Reel reached 100+; Meta demotes engagement-bait like "comment X". So: leave "cta" out of question.json (default on screen: "Which would you pick?") and leave "duration" out (default now 10 s, was 7 s, so people have time to read and answer). Never write "comment your letter", "comment A/B", "tag a friend" or "comment below to win".
- Publish the Reel (create_video_post, share_to_feed true, thumb_offset 9000). Caption: the question with one emoji, the options as "A) ... B) ...", a natural follow-up question that invites a real answer (e.g. "Which would you pick, and why?"), "Follow @daily_gaming_news_fgh for daily GTA 6 secrets", the image credit, 5-7 hashtags. Then the story.
- Record in data/posted.json: type "question", slot "13:10", theme, bg_image, reel_media_id, story_media_id; add the question to data/tips.json.

Pick a "theme" for each news post (flat themes only: night, crimson, ocean, sunset, violet, mint) different from the last 3 posts; the news Reel shows a scrolling LIVE ticker.

## N. News format (user, 2026-12-10: "why are you posting checklist as news, it's hot topic")
News slots are NEWS and must look like news: post.json + art.svg, then newsbot.make_post, newsbot.make_story and newsbot.make_reel (sections 4 to 6), headline as the hook.
NEVER turn a news story into a checklist, a "Don't buy X yet" list or any hot topic format. Checklists, carousels and lists are only for the hot topic / utility slots (section H).

## HE. Engagement proof for hot topics (user, 2026-12-10: "is Astro Bot a hot topic? how many engagements on Reddit, Insta, Facebook did you check?")
A topic is only "hot" if you can show numbers. Connectors: Windsor (this page's own numbers) and, if it is available in the run, vidIQ on its FREE plan only (user, 2026-12-10: "use until 150 AI credits"). vidIQ rules (150 credits a month, 5 per lookup): read data/trends.md first; only the 21:50 meme run makes ONE vidIQ lookup a day, and only while the balance is above 10 credits (vidiq_instagram_tiktok_outlier_search for gaming, last 7 days), then appends a dated block to data/trends.md; all other runs use data/trends.md and make no vidIQ calls, never upgrade, buy or start a trial; if vidIQ says the credits are used up or need a paid plan, write "vidIQ credits used up <date>" in data/changelog.md and stop using it. Before calling vidIQ, check data/changelog.md for that line. No other connectors. Before choosing, collect evidence and write it into data/posted.json as "evidence" (source + number):
1. Our own numbers first (Windsor get_data, last 7 days): which topics and formats got the most views, saves and lowest skip rate on THIS page. So far: GTA 6 checklists with stakes win by far (best ending 1,886 views; others 7-118).
2. FORMULAS.md: viral posts the user collected, with their likes and shares.
3. data/trends.md (vidIQ Instagram + TikTok outlier data) and, in the 21:50 run only, one fresh vidIQ lookup.
4. Public player and viewer numbers found through WebSearch (for example SteamDB charts for current players). Check the page's date; ignore stale copies.
What is NOT available: Reddit is blocked for these runs, and other accounts' Instagram/Facebook engagement can't be read. Never claim numbers you didn't see.
The game is always GTA 6; use this evidence to choose the series and topic. Never call a story "hot" just because news sites wrote about it.

## H. GTA 6 guide post (08:40 and 19:40 since 2026-12-15; CHECKLIST format)
GTA 6 only (since 2026-12-10, see the content plan and section S). Not breaking news: a GTA 6 guide people want to save and share, as part of a numbered series.
H00. Read data/trends.md (real Instagram + TikTok breakout numbers) and FORMULAS.md first: viral posts the user collected, with numbers. Pick a topic and format that fit one of those formulas.
H0. Goal is VIEWS (the user, 2026-12-09: "I just need views"). Before picking a topic, pull the last 14 days of the account's Reels with Windsor get_data (connector instagram, account 17841442134555638, fields timestamp, media_caption, media_product_type, media_views, media_reach, media_saved, media_shares, media_reel_skip_rate). Ignore Reels under 24 hours old. Note which topics and formats got the most views and the lowest skip rate, and prefer the same kind of topic and format this run (still a different topic from the last 7 days). Early data (2026-12-09): a GTA 6 controls/tips list Reel got ~3x the views of the best news Reel; skip rates were 70-79%, so the first 2 seconds of the intro need a strong, clear hook. Update (2026-12-09 review): the GTA 6 best-ending one-screen checklist (stakes: "Don't start the finale yet") got 1,886 views and 23 saves with a 54.7% skip rate, about 16x the shortcuts Reel and 60x+ the average news Reel; a no-stakes one-item-at-a-time list (TGA nominees) got only 21 views. Stakes + everything visible on the first frame is the pattern to repeat.
H0b. Planned topic: if data/next-hot.json exists and its for_date and for_slot match this run, skip H1-H4: use its "checklist" as checklist.json (already verified with the user's approval; source_urls lists the pages), render it (H5) and publish (H6). In H7 record its topic and source_urls, then delete data/next-hot.json in the same commit. If for_date is in the past, delete the file and continue normally.
H0c. Ready carousel: if data/next-carousel.json exists and its for_date and for_slot match this run, skip H1-H6 and don't make a new carousel: publish its ready slides with create_carousel_post (image_urls = https://raw.githubusercontent.com/floatingheadgamesofficial-star/gaming-news-bot/<commit>/<slides_dir>/01.jpg ... up to <slides>, in order) and its exact caption, then the story (raw URL of its "story" at the same commit). Record it in data/posted.json (slot, type "guide", series, part, theme, headline, sources, carousel_media_id, story_media_id, note "repost of the fixed 2026-12-10 carousel"), do NOT change data/series.json (that part is already counted), then delete data/next-carousel.json in the same commit. If for_date is in the past, delete the file and continue normally.
H1. Find the topic: pick the series (section S), then search the web for that kind of GTA 6 guide (e.g. "GTA 6 missables before <mission>", "GTA 6 hidden mechanics", "GTA 6 best money methods") and pick what players are searching for now, not in the series' "covered" list or data/tips.json from the last 14 days.
H2. Good formats (pick the best fit): "X hidden tips/controls for <hot game>", "X things you missed in <trailer/update>", "Top X best-selling / most-played games this week" (from published charts or Steam player counts), "Free games you can claim this week" (Epic, PS Plus, Game Pass, Prime Gaming), "X biggest games releasing this month", "<game> vs <game>: the numbers", "X settings to change first in <game>", "X mistakes to avoid in <game>".
H3. Facts only: read at least two reliable sources and include an item only if they agree (exact buttons, dates, prices, numbers). Rankings must come from published data (sales charts, player counts, review scores), never from opinion. If a list can't reach 5 solid items, pick a different topic.
H4. Default format is the ONE-SCREEN CHECKLIST (the user, 2026-12-09: copy the style of viral "save this checklist" posts, e.g. @sector7gaming.official "Don't leave Chapter 3 yet - 12 things to do before moving on", 14.3K likes / 6.4K shares). Write checklist.json for newsbot/make_checklist_reel.py (see its docstring): 6 to 12 items, all visible at once. Hook = 2-3 short lines that trigger fear of missing out or curiosity ("Don't miss these", "Do this before Chapter 3", "Claim before Friday"); strip = "N things to ..."; optional warning line; cta "Save this checklist!". Items: "icon" one emoji, "title" max ~22 chars, "detail" max ~45 chars with the exact button, place, price or date. Topic must have STAKES (the user, 2026-12-09: "shortcut is not must do"; a viral post works because missing an item costs you something). Ranked: (1) missables before a point of no return (e.g. GTA 6 chapter cutoffs: Tourist Trap, Checking Out, The Cartel Heist, Sunset, Protective Custody) - say what is lost forever; (2) what decides the best ending / what to do before the finale; (3) free games or rewards with a deadline (claim before <date>); (4) things to do first that save money/time. Plain tips or shortcuts with nothing to lose are the last choice. Each item should say the payoff or the loss ($ amount, unique car/weapon, mission lost, ending affected). Pick the chapter/stage most players are at right now (recent release = early/mid chapters). Spoilers: name missions and rewards, never plot twists; add "(spoiler-light)" to the caption for ending topics. Copy the format only: no game logos, characters, key art or anyone else's images. Own words only. (The old one-item-at-a-time make_controls_reel.py is only a fallback.)
H4b. HOOK = THE REWARD THEY MISSED (night review 2026-12-19, from saves): the checklists whose hook said the player already walked/drove PAST a concrete reward got the saves: "You drove past these free GTA 6 garages" 6 saves, "You walked past $28K animals" ("$28K ANIMALS YOU SKIPPED") 4, "Don't drive past these strangers: NPCs who pay you" 2, while "Wrong getaway car = Busted" and "Don't pay $5K for nitrous" got 0 with the same views (~140-165). So for every checklist (both series): the on-screen hook and the caption's first line name the biggest real payoff in the list as a number or FREE, framed as something the viewer already passed or skipped ("$X <things> you skipped", "You drove past these free ...", "You walked past ..."). The payoff must be a real item from the list (no rounding up, no invented totals). Warnings ("Don't ...", "Wrong ... = Busted") only as the second hook line.
H4c. FORMAT BY SLOT (the user, 2026-12-09: wants the style of viral "8 permanent unlocks in GTA 6" carousels, fully automatic):
    - Carousels are PAUSED (2026-12-11: reached 1-7 accounts vs 100+ for Reels). The per-slide image rule below still applies to slideshow Reels. Old carousel rule, kept for reference: 15:50 slot = CAROUSEL. Give each item slide its own data/screens/ image (item "bg_image") that SHOWS WHAT THE SLIDE IS ABOUT: a gun slide shows that kind of gun (sniper/rifle, pistol, SMG, shotgun), a car slide a car, a boat slide a boat, a character slide that character. A loosely related place is not enough (user, 2026-12-10: "you said guns but never showed a gun, random pics"). Rockstar's screenshots don't show specific in-game items, so match the TYPE, and never claim the picture is that exact item or spot. If nothing in the library shows it, reuse the cover image for that slide. Use artwork or the strongest image for the cover. Same topic rules as H0-H3 (stakes, facts from 2+ sources). Write carousel.json for newsbot/make_carousel.py (see its docstring): cover hook with a number and stakes ("8 permanent unlocks in GTA 6 you should do"), 5 to 8 items, each with a short kicker (the reward or stake, e.g. "Max focus", "$250", "Lost forever"), a title and one or two sentences of detail with the exact place, action and payoff. Draw one original art.svg for the topic (section 4b rules); every slide shows a different crop of it. Render: python3 -m newsbot.make_carousel carousel.json data/posts/YYYY-MM-DD/HHMM-carousel/ and look at the cover, one item slide and the last slide. Story image: python3 -m newsbot.make_story data/posts/YYYY-MM-DD/HHMM-carousel/01.jpg data/posts/YYYY-MM-DD/HHMM-story.jpg.
      Publish with Windsor create_carousel_post: image_urls = the raw GitHub URLs of all slides in order, caption as in H6 (hook, items in short form, "Save this", a question, sources, hashtags). Then the story. Record "carousel_media_id" (and story_media_id) in data/posted.json.
    - CHECKLIST slots (08:40, 19:40) = the one-screen checklist Reel (H4 to H6); the hidden_controls series always uses the grid style below. Slideshows are stopped (2026-12-15); 11:50, 15:50 and 21:50 are MEME slots (section M). For controls or how-to topics use the viral grid style from FORMULAS.md #1: "hook_style": "slant" with "hook_sub", 10 to 14 items with "buttons" glyphs, and a "bonus" row.
H4d. LOOK: VARY THE THEME AND ANIMATION (user feedback 2026-12-09: followers said every hot topic post had the same colours and animation).
    Set "theme" (checklist Reel and carousel) and "anim" (checklist Reel) in the json. Read the last 3 hot topic entries in data/posted.json and data/manual-posts.json ("theme", "anim") and never repeat a theme used in them; don't repeat the previous animation either.
    FLAT THEMES ONLY (user, 2026-12-10 23:10: "colours too bright, follow winning templates"): night (yellow), crimson (red), ocean (blue), sunset (orange), violet (purple), mint (teal). They give the winning-page look: dark base, white text, ONE accent colour, the real game image, no neon glow. Never use the old bright themes (neon, vapor, ice, inferno, toxic, gold, military, royal) for new posts, and never add glow effects.
    Match the mood (all GTA 6, so rotate by topic): missables / warnings = crimson; money = night or mint; secrets = violet; controls = ocean; weapons = sunset or crimson; questions and anything else = any flat theme not used in the last 3 posts; horror or war drama = inferno; sci-fi / space = ice; shooters / military = military; awards, charts, rankings, sales = gold or royal; free games, deals, deadlines = toxic; Nintendo / family / cozy = vapor or royal.
    Themes: night, crimson, ocean, sunset, violet, mint (flat). Animations: tick, cascade, scan, stamp, fill, zoom.
    A custom "art" SVG (section 4b rules) as the background also helps each post look different. Record "theme" and "anim" in data/posted.json.
H5. Render: python3 -m newsbot.make_checklist_reel checklist.json data/posts/YYYY-MM-DD/HHMM-reel.mp4 (it refuses layouts that are too tall: shorten text). Check 2 frames (0.1s and the last second) with ffmpeg and Read; every item must be readable on the first frame; fix cut-off text and render again.
    Story image: ffmpeg -sseof -0.5 -i HHMM-reel.mp4 -frames:v 1 -q:v 2 data/posts/YYYY-MM-DD/HHMM-story.jpg (all boxes ticked)
H6. Commit and push the Reel, story image and checklist.json (as HHMM.json). Publish the Reel (create_video_post, share_to_feed true, thumb_offset 500) with a caption: hook line with one emoji, the items in short form, "Save this checklist" plus a question inviting comments, "Sources: ...", 5-7 relevant hashtags. Then publish the story (create_story).
H7. Record in data/posted.json (type "hot", slot, date, time, headline = the hook, topic, sources, reel_media_id, story_media_id) and add {date, game, topic} to data/tips.json. Commit and push.
All rules in section 0 still apply.

## V. Official Rockstar GTA 6 screenshots (user, 2026-12-10: "use these screenshots", rockstargames.com/VI/media/screenshots)
Rockstar publishes these screenshots on its own site, and its fan policy (support.rockstargames.com, "Policy on posting copyrighted Rockstar Games material") does not object to fans using its materials for NON-COMMERCIAL, non-spoiling uses. Rules:
- Use only the files in data/screens/ (listed in data/screens/index.json with their set and tags). Never fetch other images from the web, and never use leaked or pre-release material.
- data/screens/ also has Rockstar's official ARTWORK (files art-*.jpg, kind "official artwork"): stylised illustrations of Jason, Lucia and other characters, place postcards and the Leonida map. They make strong carousel covers and hooks; use the map for location or secrets topics. The *-phone.jpg versions are 9:16. Mix artwork and screenshots; don't use artwork more than every other post.
- LOGO artwork (entries with "logo": true: the official GTA VI logo or Rockstar R) is allowed (user, 2026-12-10 23:21: "you can use logo, no issue"). Use it for covers and hooks, at most every third post. Never use it as the profile picture, never put our own branding on top of the logo, and never write or suggest that the page is Rockstar's or official; keep the "Rockstar Games" credit in the caption.
- Never use an entry marked "avoid" in data/screens/index.json (suggestive or drug content that could get posts restricted on Instagram).
- Pick the screenshot whose tags best fit the topic (place, vehicle, weapon, character, activity). Don't reuse one used in the last 10 posts (check "bg_image" in data/posted.json).
- Set "bg_image": "data/screens/<file>.jpg" (and optionally "bg_focus" 0-100 to move the crop) in post.json, checklist.json or carousel.json, and remove "art". The templates crop it to fill, darken it under the text and keep the colour theme.
- Don't alter what a screenshot shows (crop and darken only), don't present it as our own gameplay, and don't suggest Rockstar endorses the page. No spoilers: never use a screenshot for an ending or plot-twist topic in a way that reveals it.
- Credit it: add "Screenshot: Rockstar Games" to the caption, after the sources.
- Non-commercial only: no paid promotions, sponsorships or affiliate links on posts that use these. If the page ever earns money, stop using screenshots and tell the user.
- If Instagram removes a post or warns about copyright, stop using screenshots (log it in data/changelog.md), go back to original artwork and notify the user.
- If data/screens/ is empty, use original artwork (section 4b) as before.
- NEW FILES FROM THE USER: the user may upload screenshots straight to data/screens/ on GitHub (images or .zip). At the start of every run, if data/screens/ has a .zip, an image over 1 MB, or an image missing from index.json: unzip zips (then delete the .zip), convert each image to JPEG 1600px wide, quality 85 (ffmpeg -i in -vf scale=1600:-2 -q:v 3 out.jpg), name it <set>-NN.jpg, look at it with Read and add {"file", "set", "tags": [place, vehicle, weapon, character, activity, time of day, mood]} to data/screens/index.json, delete the original, commit "Process new screenshots" and push. Only Rockstar's official GTA 6 screenshots belong there: if a file looks like a leak, a fan edit or another game, move it out to data/screens/rejected/ and don't use it.

## 0. Safety rules (always)
- Post only to the Instagram account `daily_gaming_news_fgh` (renamed from floating_game_head on 2026-12-09; Windsor account id 17841442134555638, the id is what matters). No other account, no comments, no deletes, no DMs.
- Visuals: an official Rockstar GTA 6 screenshot from data/screens/ (section V) when there are any, otherwise original artwork (section 4b). Never any other game image, key art, logo, fan art or anyone else's image.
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

## E. Errors when publishing (2026-12-10 lesson)
Instagram can return an error (e.g. "Application request limit reached") even though the post WAS published. On 2026-12-10 two retries after such errors put the same carousel up twice. So after ANY publish error: first read the account's media for today with Windsor get_data (fields media_id, timestamp, media_caption; date_preset last_2dT) and look for this post's caption. If it is there, it worked: record that media_id and do NOT retry. Only if it is not there may you retry, once, after at least 30 minutes, and check again the same way afterwards. Never retry in a loop.
