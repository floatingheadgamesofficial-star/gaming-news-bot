# Page changelog

## 2026-12-09 (set up)
- Page started 2026-12-09: 2 image posts (GTA 6 patch, KOTOR leak), 1 Reel (KOTOR), 0 followers.
- From 11:40 today each news story goes out as a Reel (also in the grid) plus a story; no image posts.
- Posting times: 06:38, 11:40, 14:40, 17:40, 20:40 Singapore time.
- Daily review starts tonight.

## 2026-12-09 (10:30)
- Each run now draws original artwork for its story (setting and mood only, no characters or logos). Preset scenes stay as the fallback. The review should compare views before and after.

## 2026-12-09 (12:30)
- Cinematic finish added to all art: bloom, light rays, glow, haze, drifting dust, colour grade, vignette and film grain. Reels now move far, mid and near layers at different speeds (parallax).
- Art standard raised in AUTOPOST.md 4b (light source, three depth layers, rim light, scale, detail). Reference: templates/art-examples/canyon-wreck-cinematic.svg. Starts with the 14:40 post. The review should compare views with the earlier posts.

## 2026-12-09 (15:10)
- Manual post at the user's request: Reel '8 GTA 6 shortcuts' with an animated controller (newsbot/make_controls_reel.py). Logged in data/manual-posts.json, not posted.json. It's a tips post, a different format from news: the review should compare its saves, shares and views with the news Reels.

## 2026-12-09 (15:30)
- Reels now have original background music generated per Reel by newsbot/music.py (no samples, no copyrighted audio), about -16 LUFS. Mood follows the tag: Rumor/Breaking = tense, Industry = chill, others = drive. Starts with the 17:40 post. The review should compare views and watch-through with the silent Reels from earlier today.

## 2026-12-09 (17:50)
- Data: GTA 6 shortcuts tips Reel = 118 views / 102 reach / 1 save / 1 share in ~2.5 h; best news Reel = 31 views in ~17 h.
- Change: 14:40 and 20:40 become TIPS slots (tips Reels, GTA 6 by default); 06:38, 11:40, 17:40 stay NEWS but prefer mega-franchises. Tips list mode added to the controls Reel template. First automated tips Reel: tonight 20:40.
- The review should keep comparing tips vs news per slot; if tips keep winning, consider a third tips slot.

## 2026-12-09 (17:50)
- Correction from the user: the idea was hot topics in general, not GTA 6 only. New plan: 7 posts a day. NEWS at 06:38, 10:40, 13:40, 15:40, 19:40; HOT TOPIC Reels (any trending game or theme, list format) at 17:50 and 21:50 so they land around 18:00 and 22:00. The 14:40/20:40 tips slots are gone.
- Duplicate rule is now per slot instead of 'not within 2 hours'.

## 2026-12-09 (19:10)
- New format for the 17:50 hot topic slot from 2026-12-10: carousel in the style of a viral GTA 6 carousel the user shared (art on top, purple panel with '03 / 08 • KICKER', big title, detail). Drawn art only, fully automatic (newsbot/make_carousel.py). 21:50 stays the checklist Reel. The review should compare carousel vs Reel views, saves and shares.

## 2026-12-09 (20:20)
- The user collected viral reference posts; saved as FORMULAS.md (sector7gaming grid: 64.3K likes / 38.7K shares; gta6.intel_ carousel: 50.6K likes / 37.5K shares). Hot topic runs read it first.
- Checklist Reel upgraded to that grid style: controller button icons per row, up to 14 items, gold bonus row, slanted headline.

## 2026-12-09 (20:16)
- Posted the GTA 6 best-ending checklist now at the user's request (manual-posts.json), instead of at 21:50. Warning line changed to 'Light spoilers: final choices named'. data/next-hot.json removed, so the 21:50 run picks a fresh hot topic.

## 2026-12-09 (21:00)
- Feedback via the user: hot topic posts all looked the same. Added 8 colour themes with 3 headline fonts (templates/themes.js) and 6 animation styles for checklist Reels; carousels take themes too. Each run must avoid the themes of the last 3 hot topic posts (AUTOPOST.md H4d). The 'stage' background no longer has '2027/2028' drawn in.

## 2026-12-09 (21:55, daily review)
- Numbers: 2 followers, 8 media. All posts are under 24 h old (page started today), so no week-over-week comparison yet.
- Best post: GTA 6 best-ending checklist Reel (manual, 20:16): 1,886 views / 1,093 reach / 23 saves / 13 likes, skip rate 54.7% (lowest of all). Next: GTA 6 shortcuts tips Reel 118 views. News Reels: 7 to 48 views (avg ~31), skip 64-100%. TGA GOTY nominees hot topic (old one-item-at-a-time format, no stakes): 21 views.
- Quality: checklist Reel first frame, 19:40 news Reel late frame and story all readable, no overlaps. Last 5 captions checked; the GOTY list (incl. the Ocarina of Time remake) matches published nominee lists. No missed runs (the 15:40 slot only started with today's 17:50 plan change).
- Change: none to templates, times or rules. Too little data, and the 21:00 theme/animation change has not run on any post yet. Only added today's result to the early-data note in AUTOPOST.md H0 so hot topic runs aim for stakes-driven one-screen checklists.
- Watch next: 17:50 carousel (first run 2026-12-10) vs 21:50 checklist; news Reels vs hot topic; whether followers rise after the 1.9K-view Reel.

## 2026-12-09 (23:30) big change, from the data
- Day-1 numbers: best-ending checklist Reel 1,886 views / 23 saves / 55% skip; tips Reel 118; news Reels 7-48 (64-100% skip); Game Awards list 21.
- New plan: 5 UTILITY posts (GTA 6 checklists with stakes: 10:40, 13:40, 15:40, 21:50 Reels + 17:50 carousel) and 2 NEWS posts (06:38, 19:40) done as news checklists (section N) instead of the old headline Reel.
- Page renamed to @daily_gaming_news_fgh: handle updated in all makers; account id unchanged.
- The review should judge this by views per post and skip rate, and keep GTA 6 utility as long as it wins.

## 2026-12-10 (12:15)
- User: news was being posted as a checklist (06:38 'Don't buy Astro Bot yet'), which looks like a hot topic. News slots are back to the news Reel (art + headline + summary + source). Headline now appears within the first half second (was ~1 s), summary at 1.3 s.

## 2026-12-10 (12:25)
- User called out that hot topics weren't backed by engagement data. Added section HE: every hot topic needs recorded evidence (own Windsor numbers first, FORMULAS.md, vidIQ if connected, dated public charts). Reddit is blocked and other accounts' IG/FB engagement isn't readable, so no claims about those.

## 2026-12-10 (12:20)
- User: don't use a connector. vidIQ removed from the evidence sources; no new connectors.

## 2026-12-10 (12:20)
- User: use vidIQ until the free 150 AI credits run out. Allowed in hot topic slots only, max 2 calls per run, free plan only, stop and log when credits are used up.

## 2026-12-10 (12:30)
- First vidIQ lookup (5 of 150 credits): all 20 top IG + TikTok gaming breakouts this month are GTA 6 secrets, free items, money spots, side missions, mechanics and choices (75K to 6.2M views). Saved to data/trends.md. Budget: 1 vidIQ lookup a day (21:50 run); everyone else reads data/trends.md.

## 2026-12-10 (12:35)
- User: 5 hot news + 2 hot topic daily. News at 06:38, 10:40, 13:40, 15:40, 19:40 (news Reels); hot topics at 17:50 (carousel) and 21:50 (checklist Reel). 'Hot news' must have evidence: trends.md, 3+ outlets, own numbers, mega franchise.
- News Reels now rotate the 8 themes and show a scrolling LIVE ticker; the user allowed art-style changes.
- 2026-12-10 13:38: user deleted the 06:38 Astro Bot post (not hot news) and asked for one catchy news post instead -> posted GTA 6 Game Awards live music Reel + story (slot 06:38-replacement).
- 2026-12-10 14:55: STRATEGY CHANGE (user: "2 zero sub increase ... need to change strategies for gaming audience", then "decide on your own"). Data (Windsor, 14:46): every GTA 6 guide beat every news Reel (best ending 2,271 views / 29 saves; Tourist Trap 142; GTA+ tip 130; shortcuts 120; 11 news Reels 8-58), 0 follows. Page becomes a GTA 6 guide page: 4 GTA 6 guide posts a day (11:40, 15:50 carousel, 19:40, 21:50) + 13:10 big GTA 6 news only when huge; numbered series with "Follow for Part N+1" (data/series.json); brand "GTA 6 Secrets & Tips". User keeps original art for now and will record gameplay on Sundays (to be used as backgrounds once received).
- 2026-12-10 15:05: user asked to use Rockstar's official GTA 6 screenshots (rockstargames.com/VI/media/screenshots). Allowed under Rockstar's fan policy for non-commercial, non-spoiling use: AUTOPOST.md section V, data/screens/ (empty until the user sends the files; this environment can't download from rockstargames.com). Templates accept "bg_image". Credit "Screenshot: Rockstar Games" in captions.
- 2026-12-10 15:20: user sent Rockstar's official GTA 6 screenshot zip (main gallery, 138 images). Resized to 1600px, tagged in data/screens/index.json; 11 marked avoid (suggestive/drug content). Checklist Reels now show a screenshot strongly behind the hook; carousels and news use it full-bleed. Posts from now use them (section V).
- 2026-12-10 15:30: user sent Rockstar's official GTA 6 artwork wallpapers; added 40 files (16:9 + 9:16 of each illustration/postcard, Leonida map) to data/screens, tagged; logo covers marked avoid.
- 2026-12-10 15:35: posted the 15:50 carousel early at the user's request: GTA 6 Part 1 (unlocks) '8 FREE legendary guns', each slide its own Rockstar screenshot. Carousels now support a per-slide bg_image.
- 2026-12-10 15:45: user idea (IGN question post): new QUESTION Reel format (templates/question.html, newsbot/make_question_reel.py) for comments; posts at 13:10 when there is no big GTA 6 news (section Q).
- 2026-12-10 16:05: Instagram blocks publishing through Windsor ("Application request limit reached ... we restrict certain activity") at 15:28 and 16:04. Not retrying in a loop; one retry ~17:30. Scheduled runs that hit it notify the user.
- 2026-12-10 17:31: third attempt also blocked ("Application request limit reached"). Stopped retrying; the fixed gun carousel goes up in tomorrow's 15:50 slot (data/next-carousel.json, AUTOPOST H0c).
- 2026-12-10 18:35: MISTAKE: the 'blocked' carousel retries at 15:28 and 16:05 actually published (2 identical carousels). Cancelled tomorrow's queued repost (deleted data/next-carousel.json), asked the user to delete the 16:05 copy, added AUTOPOST section E: after any publish error, check the account's media before retrying.
- 2026-12-10 18:31: user deleted the duplicate carousels; Windsor shows exactly one gun carousel left (17912457105656467, 15:28).

## 2026-12-10 (21:55, daily review)
- Numbers (Windsor, no cache): 2 followers (+0 since yesterday), 15 media. Since the 14:50 guide-page switch only 2 guide posts have numbers: missables Part 3 Reel (Rockstar screenshot bg, posted 19:43) 192 views / 127 reach / 5 saves / 61.9% skip in ~2 h, already the 2nd-best post ever per hour; gun carousel Part 1 6 views / 2 reach. All-time best still the best-ending checklist, 2,280 views / 29 saves / 53.6% skip.
- Series: missables leads (best ending 2,280, Part 1 Tourist Trap 142 on original art, Part 3 192 on a Rockstar screenshot). Screenshot vs original art: 1 post each, too early to call, but the first screenshot Reel is ahead. No question Reel has run yet (13:10 slot starts tomorrow), so no comments to read; every post has 0 comments.
- Carousel: 6 views / reach 2 is far below any Reel, but it went out during Instagram's "Application request limit" block and duplicate posting, so it is not a fair test of the format. Judge carousels on tomorrow's 15:50 instead.
- Quality: 19:40 Reel first frame and story readable, nothing overlaps, hook + all 10 items visible on frame 1, Part 3 / Follow for Part 4 shown. Carousel slide 2 clean. Last captions: sources and Rockstar credit present, "Follow for Part N+1" present. The grid's wider right margin (104 px) is intentional room for Instagram's Reel buttons; left as is.
- Change: none. Under 5 posts since the strategy change and screenshots arrived; the existing series rule (prefer the series whose last part had the most views) already favours missables.
- Watch next: first question Reel comments (13:10), carousel at 15:50 without a block, Rockstar screenshot Reels vs original art, followers after missables posts.
- 2026-12-10 23:10: user asked for the page review twice a day: now 10:52 and 21:52 (max 1 change per review).
- 2026-12-10 23:20: user feedback "colours too bright, follow winning templates": added 6 FLAT themes (night, crimson, ocean, sunset, violet, mint) + templates/flat.css (dark base, white text, one accent, no glow) for checklist Reels, carousels and question Reels; AUTOPOST H4d now allows only flat themes.
- 2026-12-10 23:30: posted the user-requested 'Build a GTA 6 clipping studio for free' explainer Reel (honest version of a reference carousel: no fake revenue, no real streamer, 20 real open-source tools). User OK'd the GTA VI logo: added the 6 'With Logos' artworks (16:9 + 9:16) and un-blocked the official cover/album art (logo: true), with limits in AUTOPOST section V.
- 2026-12-11 08:27: user OK'd timing changes for the channel's interest; morning 06:38 slot stays removed for now; reviews may move slots on data (OVERSIGHT.md).

## 2026-12-11 (10:55, morning review)
- Numbers (Windsor, no cache): 3 followers (+1 since the 21:55 review, first follow after the guide-page switch), 17 media. No posts yet today.
- Guide posts since the switch: missables Part 3 (Chapter 2, Rockstar screenshot) 196 views / 128 reach / 5 saves / 61.4% skip; money Part 1 ($30K stashes, screenshot, ~13 h old) 131 views / 107 reach / 0 saves / 76.6% skip; gun carousel Part 1 9 views (posted during the IG block, not a fair test); clipping-studio explainer (manual) 27 views. All-time best still the best-ending checklist, 2,285 views / 29 saves / 53.6% skip. Every post still has 0 comments.
- Pattern so far: missables beat money on views, saves and skip rate (61% vs 77%), and both screenshot Reels beat the original-art missables Part 1 (142). The series rule already prefers the series with the most views (missables), so no rule change is needed for that.
- Quality: money Part 1 first frame and story readable, nothing overlaps, Part 1 / Follow for Part 2 visible. Captions have sources, Rockstar credit and the follow line. No missed runs.
- Change: none. Only 3 scheduled guide posts since the switch (under ~5), no question Reel or flat-theme post has run yet, and the user changed themes and timing rules last night; changing more now would make today's results unreadable.
- Watch tonight: first 13:10 slot (The Game Awards results may count as big GTA 6 news), first flat-theme posts, 15:50 carousel without a block, missables vs money vs other series.
- 2026-12-11 12:40: posted the user's It Takes Another Two trailer (Hazelight, TGA 2026) as a Reel with our headline overlay + Hazelight credit.
- 2026-12-11 13:05: NEW PLAN (user: 100% freedom, target 20k followers by 2026-12-31): Reels only (carousels paused: reach 1-7), new fast SLIDESHOW format (templates/slideshow.html, newsbot/make_slideshow_reel.py) alternating with checklists, 08:40 slot added (US prime time), hourly comment replies (section CR). Today's 15:50 = the 8 free guns as a slideshow Reel (data/next-post.json).
- 2026-12-11 14:55: first AI cover test (vidIQ image, 12 credits, 128 left): opening frame + grid cover of the 15:50 guns slideshow Reel, labelled AI. AUTOPOST section AI.
- 2026-12-11 14:50: user: no questions, decide on your own (OVERSIGHT.md).
- 2026-12-11 15:10: 8 AI backgrounds made with free vidIQ credits (96 credits; 32 left until 2027-01-10) added to data/ai/ with tags (money, cars, missables, secrets, controls, heist, guns, keys). Section AI says how runs use them.

## 2026-12-11 (21:55, night review)
- Numbers (Windsor, no cache): 4 followers (+1 since the 10:55 review, +2 today), 25 media; 19,996 to go to 20,000. Today's 21:50 slideshow was still being made, so it is not judged here.
- Today's posts: missables Part 4 (Chapter 4, checklist, crimson, screenshot) 156 views / 108 reach / 2 saves / 50.9% skip (lowest skip rate ever); GOTY news (13:10, official cover art) 120 views / 70.2% skip / 0 comments; money Part 2 safe codes (19:40, checklist, mint) 118 views / 107 reach / 2 saves / 72.9% skip in only ~2 h (best per hour today); 8 legendary guns (15:50, first SLIDESHOW, AI cover) 108 views / 104 reach / 3 saves / 79.6% skip; It Takes Another Two trailer (manual) 4 views / 2 reach (looks held back by Instagram: someone else's trailer, off-topic for a GTA 6 page).
- Formats: checklist Reels 118-198 views, skip 51-77%; the one slideshow so far 108 views and the highest skip (80%) but the most saves today. One slideshow is not enough to judge; the 21:50 slideshow and tomorrow's 11:40/15:50 will be.
- Series: missables still leads (Part 3 198, Part 4 156, best skip rates), money second (131, 118 and climbing), unlocks 108. The series rule already prefers missables. Image types: screenshot backgrounds 118-198; official artwork (GOTY news) 120; AI cover 108; no logo-artwork post yet. No question Reel ran yet (13:10 was GOTY news), so no comment data; every post still has 0 comments and data/replied.json is empty (nothing to check).
- Quality: 15:50 slideshow hook frame (AI cover, labelled) and item 02 readable, credit shown; 19:40 checklist first frame shows all 12 items, Part 2 / Follow for Part 3; story = all boxes ticked, clean. Captions have sources, credits and the follow line. Small miss: the 15:50 caption's first line lacks "(Part 1)". No missed slots today (08:40 starts tomorrow).
- Change: none. Only 3 posts since the 13:05 new plan (slideshow format, 08:40 slot, comment replies), the morning review also made none, and 08:40 has not run once; changing now would muddy the first fair checklist-vs-slideshow and slot comparison.
- Noted, not changed: the 13:10 task's stop-if-Windsor-ends step still names the old task "GTA 6 carousel + night Reel" instead of "GTA 6 slideshow Reels" (only matters if the Windsor plan ends).
- Watch next: 21:50 slideshow and 08:40 first run; if slideshows keep a skip rate ~8+ points above checklists after 3 posts each, shift slots to checklists. Followers vs views is the real problem (~1,000 views today for +2 follows).
- 2026-12-11 21:55: 21:50 slideshow Reel posted (secrets Part 1: 8 free hidden cars, violet, AI cover ai-car-neon-street, labelled). vidIQ outlier lookup done (5 credits, ~27 left).

## 2026-12-12 (10:55, morning review)
- Numbers (Windsor, no cache): 4 followers (+0 since the 21:55 review), 27 media; 19,996 to go to 20,000. ~1,000 views a day are still not turning into follows.
- Best recent post: the FIRST 08:40 slot, hidden_mechanics Part 1 checklist ("Stop losing your cash", ocean, screenshot): 236 views / 116 reach in ~2 h, 44.7% skip (lowest skip rate ever), 2.0 views per account reached (people replay/pause the one-screen list). Best per hour since the best-ending Reel.
- Yesterday's full day: missables Part 4 checklist 156 (50.9% skip), GOTY news 121, money Part 2 checklist 120, guns slideshow 110 (79.0% skip), cars slideshow (secrets Part 1, 21:58) 112 / 57.8% skip / 3 saves / 2 shares (first shares on a guide since day 1), It Takes Another Two trailer 4.
- Formats: checklists since the screenshot switch 236/200/156/133/120 (avg ~169, skip avg ~62%, views per reach 1.1-2.0); slideshows 112/110 (avg 111, skip 58-79%, views per reach ~1.05). Checklists lead, but only 2 slideshows so far. Image types: screenshot checklists 120-236; official artwork (GOTY news) 121; AI-cover slideshows 110-112; no logo-artwork post yet. Every post still has 0 comments; data/replied.json is empty (nothing to check). No question Reel has run yet.
- Quality: 08:40 first frame shows the hook, all 10 items, Part 1 and Follow for Part 2, nothing overlaps; 21:50 slideshow hook (AI cover) and item 02 readable. Captions have Part N, the follow line, sources and credits. No missed slots (08:40 ran on time).
- Change: none. The checklist-vs-slideshow comparison needs 3+ slideshows (today's 15:50 and 21:50 make 4), the 08:40 slot has 1 post, and the format per slot is also written into the "GTA 6 guide Reels" and "GTA 6 slideshow Reels" task prompts, which this review may not edit; a format change made in AUTOPOST.md alone would conflict with them.
- For the night review: if slideshows are still clearly behind after 4 posts, move a slideshow slot to checklist in AUTOPOST.md with an explicit line that it overrides the format named in the task prompt. Keep watching 08:40 (if it keeps leading for 3 days, consider moving another slot nearer US evening).

## 2026-12-12 (21:55, night review)
- Numbers (Windsor, no cache): 4 followers (+0 since the morning review, +0 today), 30 media; 19,996 to go to 20,000. Today's posts got ~750 views and no follows: views are not the bottleneck yet, conversion is.
- Today: hidden_mechanics Part 1 checklist (08:40) 240 views / 117 reach / 45.2% skip (still the best post since the best-ending Reel); first_things Part 1 checklist (19:40, mint, screenshot) 165 / 124 reach / 71% skip / 2 likes in only ~2 h; money Part 3 slideshow (11:40) 119 / 61.7% skip / 0 saves; Jason-or-Lucia question Reel (13:10, first question Reel) 118 / 73.8% skip / 0 comments; hidden_mechanics Part 2 wanted-level slideshow (15:50) 112 / 64.4% skip / 1 share. Today's 21:50 slideshow was still being made, not judged.
- Formats (4+ posts each now): checklists since 2026-12-11 240/165/156/122 (avg ~171); slideshows 119/114/112/110 (avg ~114). Reach is about the same (~104-124), so checklists get ~1.5x the views per post because people replay/pause the one-screen list (views per reach up to 2.0 vs ~1.1). Slideshows got the only guide shares (2 + 1). Question Reel: 1 post, 0 comments, too early. Image types: screenshot checklists 122-240; artwork/screenshot slideshows 110-119; no logo-artwork post yet.
- Series: hidden_mechanics leads (240, 112), first_things Part 1 promising (165 in 2 h), missables 156-200, money 119-133, secrets 114, unlocks 110.
- Quality: 19:40 first frame shows hook, all 10 items, Part 1 and Follow for Part 2, nothing overlaps; story all ticked, clean; 15:50 slideshow item 02 readable with credit. Small miss: item 07 "Car = inventory" uses a T-shirt icon (fine, outfits are in the detail). Captions have Part N, follow line, sources and credits. No missed slots today. data/replied.json is empty: no comments on any post yet.
- Change: the 11:40 slot switches from SLIDESHOW to CHECKLIST (AUTOPOST content plan + H4c, with an explicit override of the format named in the "GTA 6 guide Reels" task prompt, which defers to the content plan). New mix: 3 checklists (08:40, 11:40, 19:40) + 2 slideshows (15:50, 21:50). Why: checklists beat slideshows on views per post by ~50% over 4 posts each at equal reach; the morning review set this exact condition. Slideshows stay at 15:50/21:50 for their shares. No posting times changed, so the Post cross-check list is unchanged.
- Watch next: 11:40 checklist views vs the old 11:40 slideshows (~119); question Reel comments; follows still 0 per ~750 views a day, so the morning review should look at the follow hook (CTA wording, series cliffhanger) if views rise but follows don't.
- 2026-12-12 21:55: 21:50 slideshow Reel posted (secrets Part 2: 6 secret side quests, violet, Leonida map cover). vidIQ outlier lookup done (5 credits, ~22 left).

## 2026-12-13 (10:55, morning review)
- Numbers (Windsor, no cache): 3 followers (-1 since the night review, 4 -> 3), 32 media; 19,997 to go to 20,000. Views hold at ~800-900 a day, reach ~105-125 per post, but 0 comments on every post and no net follows.
- Yesterday's full day: hidden_mechanics Part 1 checklist (08:40) 240 views / 45.2% skip; first_things Part 1 checklist (19:40) 167 / 71.2% skip; secrets Part 2 slideshow (21:50, Leonida map cover) 155 / 119 reach / 6 saves / 51.3% skip (best slideshow so far, most saves of any post since day 1); money Part 3 slideshow 119; question Reel Jason or Lucia 118 / 0 comments; hidden_mechanics Part 2 slideshow 114 / 1 share. Overnight/today: first_things Part 2 settings checklist (08:40) 158 / 3 saves / 57% skip in ~2 h.
- Formats: checklists 240/167/158/156/123 (avg ~169); slideshows 155/119/114/114/111 (avg ~123). The 11:40 checklist switch from last night has not run yet, so no format change. Image types: logo artwork still unused; map artwork cover gave the best slideshow (1 post). Question Reels: 1 post, 0 comments. data/replied.json empty (no comments to answer).
- Quality: 08:40 first frame shows hook, all 10 items, Part 2 and the CTA, nothing overlaps; caption has Part 2, sources, credit, follow line. No missed slots.
- Change: the follow hook now NAMES the next part (AUTOPOST section S, "NAME THE NEXT PART"): on-screen cta "Part N+1: <topic> • Follow", caption "Part N+1: <topic>. Follow ... so it lands in your feed", and data/series.json "next_topic" so the next part delivers what was promised. Why: ~3,000 guide views since 2026-12-11 with a generic "Follow for Part N+1" gave 0 net follows; the night review flagged the follow hook as the next lever if views held but follows didn't. Test-rendered a 29-character cta in both the checklist and slideshow templates: fits on one line. No posting times or formats changed.
- Watch next: follows per day over the next 3 days (target: any positive net follow), 11:40 checklist vs old slideshows (~119), whether named-topic CTAs lift saves.

## 2026-12-13 (21:55, night review)
- Numbers (Windsor, no cache): 3 followers (+0 since the morning review, -1 over the day), 36 media; 19,997 to go to 20,000. Today's 5 published Reels: ~610 views; still 0 comments on every post and data/replied.json is empty.
- Today: hidden_mechanics Part 4 stat boosts checklist (19:40, mint) 170 views / 119 reach / 3 saves / 3 likes / 53.8% skip in only ~2 h (best today); first_things Part 2 settings checklist (08:40) 158 / 3 saves / 57.9% skip; hidden_mechanics Part 3 bond checklist (11:40, FIRST 11:40 checklist) 145 / 54.1% skip; secrets Part 3 easter-eggs slideshow (15:50, beach artwork cover) 129 / 4 saves / 52.2% skip; region question Reel (13:10, Vice City postcard artwork) 7 views / 6 reach after ~8.5 h. The 21:50 slideshow was still being made, not judged.
- Last night's change works so far: the 11:40 checklist (145) beat every old 11:40 slideshow (110-119). Checklists today 145-170 vs the slideshow 129; skip rates are the best run yet (52-58% on all four guides).
- Named-next-part CTA (morning change): live on 2 posts (11:40, 19:40) plus the 15:50; 0 net follows so far, too early (rule: run 3 days).
- Question Reels: 2 posts, 0 comments, 118 then 7 views. Today's 7 views / 6 reach is far below anything else (every other Reel reached 100+ within hours), so Instagram barely showed it. Possible causes: the on-screen + caption "Comment A, B, C or D / your letter" wording (Meta demotes comment-bait), or the 7 s length; the first question Reel used the same wording and reached 107, so it is not proven.
- Quality: 19:40 first frame shows the hook, all 10 items, Part 4 and "Part 5: Pro vs Psycho • Follow", nothing overlaps; question Reel last frame readable, artwork visible between question and answers. Caption typo on 19:40 ("Dexterto") already noted by that run. No missed slots.
- Change: none. Only 4 posts since the morning change (under ~5), the morning review changed the follow hook, and the question-Reel drop is a single post. Changing now would muddy the CTA test.
- For the morning review: if the 13:10 question Reel is still under ~30 views, treat the question format as suppressed: drop the "Comment your letter / A, B, C or D" instruction for a plain question ("Which would you pick?") and lengthen it to ~10 s (AUTOPOST section Q), keeping the 13:10 slot rules. Keep tracking net follows after the named-part CTAs.

## 2026-12-14 (10:55, morning review)
- Numbers (Windsor, no cache): 3 followers (+0 since the night review, +0 over 2026-12-13), 38 media; 19,997 to go to 20,000. Still 0 comments on every post (Windsor comments table empty for 7 days); data/replied.json empty.
- Yesterday's full day (~740 views): hidden_mechanics Part 4 stat boosts checklist (19:40) 173 views / 121 reach / 4 saves / 53.7% skip; first_things Part 2 settings checklist (08:40) 161 / 3 saves; hidden_mechanics Part 3 bond checklist (11:40) 148 / 53.6% skip; secrets Part 3 easter eggs slideshow (15:50) 129 / 4 saves / 52.2% skip; secrets Part 4 watches slideshow (21:50, AI cover) 116 / 3 saves / 71.7% skip; region question Reel (13:10) 16 views / 14 reach / 0 comments. Overnight: hidden_mechanics Part 5 Pro vs Psycho checklist (08:40) 173 / 110 reach / 56.9% skip in ~2 h (best per hour).
- Formats: checklists 173/173/161/148 (avg ~164) vs slideshows 129/116 (avg ~123); the 11:40 checklist keeps beating the old 11:40 slideshows (110-119). AI-cover slideshow had the highest guide skip yesterday (71.7% vs 52% for the artwork-cover one), 1 post. Series: hidden_mechanics leads (173, 173, 148). Named-next-part CTA: live ~1 day, 0 net follows yet; keep running to day 3 (2026-12-16).
- Quality: 08:40 first frame shows hook, all 10 items, Part 5 and "Part 6: Focus tricks • Follow", nothing overlaps; caption has Part 5, sources, credit and the named next part. No missed slots yesterday.
- Change: QUESTION Reels drop the comment-bait wording (AUTOPOST section Q, templates/question.html, newsbot/make_question_reel.py). On screen the default cta is now "Which would you pick?" (was "Comment A, B, C or D 👇"), the caption asks a natural "Which would you pick, and why?" instead of "Comment your letter 👇", and the default length is 10 s (was 7 s), thumb_offset 9000. Why: the night review's condition was met: the 13:10 question Reel is at 16 views / 14 reach after ~22 h, vs 100+ reach for every guide Reel, and both question Reels got 0 comments with "comment your letter" wording, which Meta demotes as engagement bait. Test-rendered yesterday's question with the new defaults: 10.0 s, cta fits under the options, nothing overlaps. The 13:10 slot rules and posting times are unchanged.
- Watch next: today's 13:10 question Reel reach (back to ~100?) and any comments; named-part CTA follows through 2026-12-16; if AI-cover slideshows stay ~15+ skip points above artwork covers after 3 posts, prefer Rockstar artwork covers.

- 2026-12-14 13:10 SGT: question Reel "How would you rate GTA 6 out of 10?" rendered (data/posts/2026-12-14/1310-*) but NOT published: Instagram create_video_post failed twice ("Unexpected response from the Instagram API", then "Instagram did not create the media"); file on GitHub is complete (2.48 MB). No story posted; no posted.json entry, so the slot can be re-run.

## 2026-12-14 (21:55, night review)
- Numbers (Windsor, no cache): 3 followers (+0 since the morning review, +0 over the day), 40 media; 19,997 to go to 20,000. Still 0 comments on every post (comments table empty for 7 days); data/replied.json empty.
- Today: hidden_mechanics Part 5 Pro vs Psycho checklist (08:40) 179 views / 113 reach / 56.8% skip (best today and best since 2026-12-12); hidden_mechanics Part 6 Focus tricks slideshow (15:50, rooftop artwork cover) 95 / 80 reach / 1 save after ~6 h, but 45.8% skip (lowest skip of any guide so far); secrets Part 6 bunkers checklist (19:40) 85 / 60 reach / 2 likes / 53.6% skip after ~2 h; 13:10 question Reel failed to publish twice (Instagram API), so the morning's question-Reel change is still untested. 21:50 run still in progress, not judged.
- PROBLEM: the 11:40 secrets Part 5 ghost-spots checklist (media 18124704877948676, "Never drive here at 1AM") is not returned by Windsor at all now (7-day and 2-day pulls), after showing only 6 views / 4 reach at 19:40. It may have been removed or restricted by Instagram, or Windsor may be lagging; only the user can see it in the app.
- Formats since the 11:40 switch: checklists 179/173/161/149/148 (avg ~162) vs slideshows 129/119/95 (avg ~114). Evidence now supports moving the 21:50 slideshow to a checklist (4 checklists + 1 slideshow at 15:50).
- Change: NONE applied. Tried to move the 21:50 slideshow slot to a 21:40 checklist in "GTA 6 guide Reels" (cron 40 8,11,19,21) and run "GTA 6 slideshow Reels" at 15:50 only, but update_trigger is refused inside a scheduled run without the user's approval; AUTOPOST/OVERSIGHT edits were reverted so docs and schedules stay in sync. Overriding the slideshow task's format from AUTOPOST alone was rejected: its prompt hard-codes SLIDESHOW.
- Quality: 19:40 frame at 1 s and story show hook, Part 6, all 10 items and "Part 7: Restricted areas • Follow"; nothing overlaps. Caption has sources, credit and the named next part.
- For the morning review: confirm whether the 11:40 ghost Reel shows up in Windsor; if the user approves the schedule change, update AUTOPOST content plan (21:40 CHECKLIST), sections H/HE slot lists, OVERSIGHT step 4 task names and the "Post cross-check" slot list. Named-part CTA test runs to 2026-12-16.
- 2026-12-14 22:00: 21:50 slideshow Reel posted (hidden_mechanics Part 7: 9 phone tricks, mint, artwork cover). vidIQ outlier lookup done (5 credits, ~12 left).
- Update 2026-12-14 night: the user confirmed they DELETED the 11:40 secrets Part 5 ghost-spots Reel (18124704877948676) because it had only ~7 views. Not an Instagram removal or a Windsor problem. Leave it out of format/series averages (it was the only checklist that flopped; likely suppressed early). secrets Part 5 stays in "covered", so the series is not repeated.

## 2026-12-15 (10:50, chat with the user) — NEW PLAN: secrets & memes
- User: "zero follow count increase, view count decrease, all posts look the same, what are you even doing?"
- Numbers (Windsor): 3 followers, unchanged since 2026-12-12. Every Reel since 2026-12-11 reached ~100-125 accounts and none was pushed further (last breakout: 2026-12-09 best-ending checklist, 1,512 reach). Shares ~0, comments 0 on every post. Per-post views are flat (~115-180 for checklists, ~114 slideshows, 16-118 question Reels); daily totals fell because one post was deleted, one failed to upload and the question Reels flopped.
- vidIQ outlier search (5 credits, 7 left): GTA 6 Reels from pages with 124-915 followers hit 450K-5.7M views since 2026-11-20, all entertainment (funny/absurd gameplay, relatable jokes, POV, reactions); none were text lists. Every breakout used real gameplay footage.
- Change (user present, full freedom): MEME Reels (new section M, templates/meme.html, newsbot/make_meme_reel.py, data/memes.json bank of 22 jokes built on facts we already checked) at 11:50, 15:50, 21:50 and at 13:10 when there's no big news. Checklists stay at 08:40 and 19:40. Slideshows and question Reels stopped. Scheduled tasks updated to match (guide Reels 08:40/19:40; slideshow task renamed "GTA 6 meme Reels" 11:50/15:50/21:50; 13:10 task falls back to a meme; cross-check slot list; review prompt).
- First meme queued for 11:50 via data/next-post.json ("GTA 5: lose the cops... GTA 6: new outfit, new haircut, split up, hide the gun").
- Gameplay clips: if the user sends GTA 6 clips they recorded, cut them into clip Reels in chat and queue them for meme slots.

## 2026-12-15 (10:55, morning review) — numbers only, no change (new plan day 1)
- Numbers (Windsor, no cache): 3 followers (+0 since the night review, +0 since 2026-12-12), 42 media; 19,997 to go to 20,000. 0 comments and 0 shares on every post in 3 days; data/replied.json empty.
- Yesterday (2026-12-14 SGT), final: hidden_mechanics Part 5 Pro vs Psycho checklist (08:40) 180 views / 114 reach (best); phone-tricks slideshow (21:50) 133 / 111 / 3 likes / 46.3% skip; secrets Part 6 bunkers checklist (19:40) 126 / 102 / 2 saves; Focus slideshow (15:50) 114 / 100. Day total ~553 views over 4 posts (13:10 failed, 11:40 deleted by the user).
- Overnight: secrets Part 7 Mile Zero checklist (08:40) 139 views / 106 reach / 55% skip in ~2 h, on track with the best checklists.
- Quality: the queued 11:50 meme ("wanted") checked at 1 s and 6 s: setup on top, Lucia artwork in the middle, punchline appears below, handle and Rockstar credit; 7 s, nothing overlaps. Caption has no invented facts.
- Change: NONE (plan rule: the new memes & checklists plan made at 10:50 runs untouched until 2026-12-18; nothing to judge yet — 0 meme posts so far).
- Watch at the night review: reach and shares of the 11:50 / 15:50 / 21:50 memes (win = 300+ reach or 3+ shares) vs the ~100-reach ceiling of every post since 2026-12-11.
- 2026-12-15 21:53: 21:50 meme Reel posted (pro-psycho). vidIQ lookup skipped: balance 7 credits (needs >10), resets 2027-01-10.

## 2026-12-15 (21:55, night review) — first day of memes
- Numbers (Windsor, no cache): 3 followers (+0 since the morning review, +0 since 2026-12-12), 47 media; 19,997 to go to 20,000. 0 comments and 0 shares on every post; data/replied.json empty.
- Today: heist tricks checklist (hidden_mechanics Part 8, 19:40) 192 views / 123 reach / 66.1% skip in ~2 h (best today); bond-car meme (13:10) 154 / 116 / 1 like / 31.0% skip; wanted meme (11:50) 141 / 111 / 36.9% skip; Mile Zero checklist (08:40) 139 / 107 / 56% skip; busted-atm meme (15:50) 2 views / 1 reach after ~6 h (Instagram barely showed it; later posts reached 120+, so not Windsor lag). 21:50 pro-psycho meme just posted, not judged.
- Memes vs checklists: memes hold viewers far better (skip 31-37% vs 56-66%, best skip rates ever) but reach is the same ~110-120 ceiling and 0 shares so far (win = 300+ reach or 3+ shares: none yet). 2 fair meme posts, too early (plan runs untouched to 2026-12-18).
- Quality: 21:50 meme frame at 6 s: setup, Jason screenshot, punchline, handle and credit, nothing overlaps; 19:40 checklist first frame shows hook, all 10 items, Part 8 and "Part 9: Partner AI • Follow". 13:10 caption lacked the blank line before the hashtags (minor).
- Change (quality fix, plan untouched): AUTOPOST section M caption rule. The 13:10 and 15:50 memes both used the same natural line "Be honest, how many times? 😅" on the same day, and the second one got 2 views. Now the line must be written for that joke, must not repeat any of the last 3 meme captions, and is recorded as "caption_line" in data/posted.json. Not proven to be the cause (could also be the jail image or random suppression), but repeated near-identical captions are a known spam signal and the rule already said "vary it".
- Watch next: whether any meme gets past ~120 reach or gets a share; if the 15:50-type 0-reach repeats, look at what those posts share.

## 2026-12-16 (10:55, morning review) — no change (plan day 2)
- Numbers (Windsor, no cache): 3 followers (+0 since the night review, +0 since 2026-12-12), 48 media; 19,997 to go to 20,000. 0 comments and 0 shares on every post; comments table empty for 7 days; data/replied.json empty.
- Yesterday (2026-12-15 SGT), final: heist checklist (hidden_mechanics Part 8, 19:40) 193 views / 124 reach / 65.6% skip (best); bond-car meme (13:10) 154 / 116 / 1 like / 31.0% skip; wanted meme (11:50) 141 / 111 / 36.9% skip; Mile Zero checklist (08:40) 139 / 107 / 56% skip; pro-psycho meme (21:50) 118 / 109 / 44.4% skip; busted-atm meme (15:50) 2 / 1 (still suppressed). Day total ~747 views over 6 posts.
- Overnight: night-secrets checklist (secrets Part 8, 08:40) 173 views / 112 reach / 2 saves / 49.1% skip in ~2 h (lowest checklist skip in a week).
- Memes vs checklists: 4 fair meme posts 118-154 views (avg ~138), reach 109-116, skip 31-44%; checklists 139-193 (avg ~168), reach 107-124, skip 49-66%. No meme win yet (needs 300+ reach or 3+ shares); 5 of the 9 meme posts the plan allows before the "say so plainly" check.
- Quality: 08:40 first frame and story: hook, Part 8, all 8 items, ticks on the story, "Part 9: NPCs who pay • Follow" and sources, nothing overlaps.
- Change: NONE. The memes & checklists plan runs untouched to 2026-12-18; only 2 posts since last night's caption-line fix (under ~5), so nothing to judge it on.
- Watch next: today's 11:50 / 13:10 / 15:50 memes with the new unique caption lines (any repeat of 0-reach?), meme reach/shares vs the ~115 ceiling, and net follows.

## 2026-12-16 (21:55, night review) — no change (plan day 2)
- Numbers (Windsor, no cache): 3 followers (+0 since the morning review, +0 since 2026-12-12), 53 media; 19,997 to go to 20,000. 0 comments and 0 shares on every post; data/replied.json empty.
- Today: night-secrets checklist (secrets Part 8, 08:40) 175 views / 114 reach / 2 saves / 49.1% skip (best today); michael-boat meme (13:10) 161 / 118 / 32.2% skip (best meme so far); Partner AI checklist (hidden_mechanics Part 9, 19:40) 152 / 105 / 65.7% skip in ~2 h; arthur-hat meme (11:50) 149 / 112 / 2 likes / 35.7% skip; jetski-dog meme (15:50) 124 / 106 / 30.2% skip in ~6 h. 21:50 hot-area meme just posted (0/0), not judged.
- The 0-reach repeat did not happen: all three of today's memes (each with its own caption line) reached 106-118, vs 1 for yesterday's 15:50 with the repeated line. Not proof, but consistent with last night's caption fix.
- Memes vs checklists: 6 fair memes 120-161 views (avg ~142), reach 106-118, skip 30-44% (best hold of any format); checklists 139-194 (avg ~168), reach 105-125, skip 49-66%. Still no meme win (300+ reach or 3+ shares) and 0 shares on every post. 8 meme posts so far; the 9th (tomorrow 11:50) completes the "say so plainly" check.
- Quality: 21:50 meme frame at 6 s: setup, Vice City gas-station screenshot, punchline, handle and credit, nothing overlaps; 19:40 first frame shows hook, Part 9, all 10 items with button icons and "Part 10: Getaway cars • Follow", nothing overlaps. Minor: the 21:50 caption again lacks the blank line before the hashtags (13:10 yesterday had the same and still got 154 views, so no effect).
- Change: NONE. The memes & checklists plan runs untouched to 2026-12-18; the last change (caption lines) has 4 posts and looks fine; no other evidence-based lever inside the plan yet.
- For the morning review: if the 11:50 meme also stays ~110 reach with 0 shares, say plainly that memes (9 posts) have not broken the ~120-reach ceiling. Candidate for 2026-12-18 (first allowed plan change): memes hold viewers best but checklists get ~20% more views; reach is identical, so neither format is being pushed — the lever is probably shareability (relatable jokes about the player, not game facts) or a different cover/hook, not the slot mix.

## 2026-12-16 (23:55, chat with the user) — Account Status clear; clip pipeline added
- User checked Account Status for @daily_gaming_news_fgh: removed content, LIMITS TO YOUR REACH and features all green (no recommendation limits). Monetisation shows 2 Partner Monetisation Policy items (branded content blocked); that affects earning, not reach.
- So the ~110-reach ceiling is not a penalty: the test viewers don't like, share or follow (0 shares, 0 comments, a few likes across 50+ posts). Memes hold attention best (skip 30-37%) but don't get interaction either.
- Change: CLIP Reels (new AUTOPOST section C, templates/clip.html, newsbot/make_clip_reel.py, data/clip-queue.json). The user's own gameplay clips, sent in chat, are cut into Reels (hook, gameplay, punchline, game sound) and queued; meme slots post a queued clip before making a meme. Tested on a synthetic 1920x1080 clip: 9 s, 1080x1080 gameplay window, punch appears on time, audio kept.

## 2026-12-17 (10:55, morning review) — no change (plan day 3)
- Numbers (Windsor, no cache): 3 followers (+0 since the night review, +0 since 2026-12-12), 54 media; 19,997 to go to 20,000. 0 comments and 0 shares on every post; comments table empty for 7 days; data/replied.json empty; clip queue empty.
- Yesterday (2026-12-16 SGT), final: night-secrets checklist (secrets Part 8, 08:40) 179 views / 114 reach / 2 saves / 50.4% skip (best); michael-boat meme (13:10) 161 / 118 / 32.2% skip (best meme); Partner AI checklist (hidden_mechanics Part 9, 19:40) 152 / 105 / 65.7% skip; arthur-hat meme (11:50) 149 / 112 / 2 likes / 35.7% skip; hot-area meme (21:50) 138 / 108 / 37.7% skip; jetski-dog meme (15:50) 125 / 107 / 30.8% skip. Day total ~904 views over 6 posts (best day since the new plan).
- Overnight: NPCs-who-pay checklist (secrets Part 9, 08:40) 155 views / 111 reach / 2 saves / 55.6% skip in ~2 h.
- Memes vs checklists: 7 fair memes 120-161 views (avg ~141), reach 107-118, skip 31-44%; checklists 139-194 (avg ~165), reach 105-125, skip 50-66%. PLAINLY: after 8 meme posts none has broken the ~120-reach ceiling or got a single share (win = 300+ reach or 3+ shares). The 9th meme (11:50 today) completes the check. Michael-boat (a cross-game easter-egg fact joke) is the best meme so far, ahead of the "me/POV" jokes (120-154).
- Quality: 08:40 first frame shows hook, Part 9, all 10 items and "Part 10: Rare cars • Follow", sources, nothing overlaps.
- Change: NONE. The memes & checklists plan runs untouched until 2026-12-18 (its first allowed change); the last in-plan change (unique caption lines) has held: no repeat of the 0-reach meme in 8 posts. Reach is identical across formats, so no in-plan lever (meme choice, slot) has evidence behind it yet.
- For 2026-12-18 morning (first allowed plan change): decide on the format question with 3 full days of data. Candidates: (a) since memes and checklists reach the same ~110 people and neither gets shares, test a much more shareable hook (a "send this to your GTA friend" style relatable joke or the user's own gameplay clips, which outlier pages used); (b) lean toward easter-egg/cross-game fact memes, the best meme type so far.

## 2026-12-17 (21:55, night review) — quality fix only (plan day 3)
- Numbers (Windsor, no cache): 3 followers (+0 since the morning review, +0 since 2026-12-12), 59 media; 19,997 to go to 20,000. 0 comments on every post; data/replied.json empty; clip queue empty.
- Today: getaway-cars checklist (hidden_mechanics Part 10, 19:40, artwork cover) 164 views / 110 reach / 53.6% skip in ~2 h (best today); NPCs-who-pay checklist (secrets Part 9, 08:40) 155 / 111 / 2 saves / 55.6% skip; texts meme (13:10) 154 / 120 reach (best meme reach yet) / 2 likes / 30.3% skip; savings meme (15:50) 145 / 112 / 30.9% skip; skunk-ape meme (11:50) 129 / 109 / 4 likes / **2 shares** / 40.4% skip. 21:50 watches meme just posted (0/0), not judged. Day so far ~747 views over 5 posts.
- FIRST SHARES EVER: the skunk-ape meme ("Just one more mission" / me at 4 AM hunting the Skunk Ape) got 2 shares and 4 likes, the most interaction of any post since 2026-12-11. Not a win yet (win = 3+ shares or 300+ reach) and its reach stayed 109. It is the most universally relatable joke so far (a gamer habit, not a game fact).
- PLAINLY (9-meme check, now 11 fair memes): memes have not broken the ~120-reach ceiling (reach 107-120, views 120-161, avg ~143); checklists 139-194 (avg ~165). Memes keep the best hold (skip 30-44% vs 50-66%). Only 1 meme of 11 got any share.
- Quality: 21:50 meme frame at 6 s: setup, Vice City beach-club screenshot, punchline, handle and credit, nothing overlaps. 19:40 first frame: hook, Part 10, all 9 items, "Part 11: Car mods & nitro • Follow", sources, nothing overlaps.
- Change (obvious quality fix, plan untouched): data/series.json secrets "next_topic_note". Tomorrow's 08:40 must deliver secrets Part 10 "Rare cars" (promised this morning), but tonight's hidden_mechanics Part 10 already showed 6 getaway cars and secrets Part 1 showed 8 free hidden cars; the note lists all 14 so Part 10 uses other vehicles and is not a near-repeat 13 hours later.
- For 2026-12-18 morning (first allowed plan change): the format decision. Evidence for it: reach is flat (~110) for both formats; the only shares came from the most relatable "gamer habit" meme (skunk-ape), and the best meme views from cross-game easter eggs (michael-boat 161). Candidate: write new memes around universal player habits ("one more mission", save-scumming, 100% completion pain) on checked facts, and move those to the front of data/memes.json.

## 2026-12-18 (10:55, morning review) — meme order: player-habit jokes first (plan day 4)
- Numbers (Windsor, no cache): 3 followers (+0 since the night review, +0 since 2026-12-12), 60 media; 19,997 to go to 20,000. 0 comments on every post; data/replied.json empty; clip queue empty. All 6 slots posted yesterday, no failures.
- Yesterday (2026-12-17 SGT), final: getaway-cars checklist (19:40) 164 views / 110 reach / 53.6% skip (best); NPCs-who-pay checklist (08:40) 155 / 111 / 2 saves / 55.6% skip; texts meme (13:10) 154 / 120 / 2 likes / 30.3% skip; savings meme (15:50) 147 / 113 / 1 like / 31.5% skip; watches meme (21:50) 143 / 114 / 1 like / 46.9% skip; skunk-ape meme (11:50) 129 / 109 / 4 likes / 2 shares / 40.4% skip. Day total ~892 views over 6 posts.
- Overnight: rare-cars checklist (secrets Part 10, 08:40) 1 view / 105 reach / 1 save in ~2 h (views counter still filling; reach normal).
- 3-day verdict on the memes & checklists plan (2026-12-15 to 12-17): checklists avg ~168 views (139-194), memes avg ~143 (120-161, excluding the 2-view suppressed one); reach identical (~105-125) for both; memes hold viewers best (skip 30-47% vs 50-66%). Followers +0. Only 2 shares in 3 days, both on skunk-ape. Neither format breaks the ~110-reach test pool, so swapping slots between formats has no evidence behind it.
- Quality: 08:40 first frame and story: hook, Part 10, all 9 cars, ticks on the story, "Part 11: Hidden garages • Follow", sources, nothing overlaps.
- Change: meme selection (AUTOPOST section M "HABIT FIRST", data/memes.json). Unused memes now carry "style": habit (irredeemable, no-replays, rydeme, gym, hoops) go first, fact-joke ones (dolores, six-stars, store-vault, focus, motel-shotgun) after. Why: the only shares the page has had came from the most relatable player-habit joke; game-fact jokes got 0 shares in 13 posts. Shares are what push a Reel past the test pool. No meme text changed, no new facts.
- Measure: shares and reach on today's and tomorrow's memes (habit ones) vs 0-share fact jokes; judge on 2026-12-20 after ~6 habit memes.

## 2026-12-18 (21:55, night review) — quality fix: no lone emoji line in memes (plan day 4)
- Numbers (Windsor, no cache): 3 followers (+0 since the morning review, +0 since 2026-12-12), 65 media; 19,997 to go to 20,000. 0 comments on every post; data/replied.json empty; clip queue empty.
- Today: car-mods/NOS checklist (hidden_mechanics Part 11, 19:40) 160 views / 115 reach / 2 likes / 57% skip in ~2 h (best reach today); irredeemable meme (11:50, habit) 159 / 108 / 41.7% skip; no-replays meme (15:50, habit) 140 / 110 / 41.8% skip; rare-cars checklist (secrets Part 10, 08:40) reach 106 / 1 save but views still 2 after 13 h (views counter looks stuck; reach is normal); Circana news Reel (13:10) 1 view / 1 reach after 8.5 h (suppressed, like busted-atm on 12-15). 21:50 rydeme meme just posted (0/0), not judged.
- The suppressed 13:10 used art-official-cover-art.jpg, but the 12-11 GOTY news Reel with the same image reached 106, so the image is not the cause. About 1 in 15 posts gets stuck near 0 with no common factor found (12-10 guns, 12-13 question, 12-15 busted-atm, 12-18 news); nothing to change for it.
- Habit-first memes (morning change): 2 posted, 140-159 views, reach 108-110, 0 shares. Too early (judge 2026-12-20).
- Quality: 21:50 meme frame at 6 s showed the punch emoji alone on its own line ("all those drives for / nothing" then a lone 📱 line before the fix test). 19:40 first frame: hook, Part 11, all 10 items with button icons, "Part 12: Hunting payouts • Follow", sources, nothing overlaps.
- Change (obvious quality fix; meme order and plan untouched): templates/meme.html now joins a trailing emoji/punctuation to the last word with a no-break space, so the punchline never ends with a lone emoji line. Tested by re-rendering the rydeme meme: "all those drives for / nothing 📱", 7 s, layout bottom 1596 px.

## 2026-12-19 (10:55, morning review) — no change (habit-meme test still running)
- Numbers (Windsor, no cache): 3 followers (+0 since the night review, +0 since 2026-12-12), 66 media; 19,997 to go to 20,000. 0 comments on every post; comments table empty; data/replied.json empty; clip queue empty. All 6 slots posted yesterday.
- Yesterday (2026-12-18 SGT), final: car-mods/NOS checklist (19:40) 160 views / 115 reach / 2 likes / 57% skip; irredeemable meme (11:50, habit) 159 / 108 / 41.7% skip; rydeme meme (21:50, habit) 155 / **122 reach (best meme reach yet)** / 1 like / **26.4% skip (best hold of any post)**; no-replays meme (15:50, habit) 141 / 111 / 42.3% skip; rare-cars checklist (08:40) views stuck at 3 / 107 reach / 1 save; Circana news (13:10) 1 / 1 (suppressed). Day total ~619 views (two stuck posts), 0 shares.
- Overnight: free-garages checklist (secrets Part 11, 08:40) 143 views / 105 reach / 3 likes / **6 saves** (most since the 2026-12-09 breakout) / 75% skip in ~2 h.
- Habit memes so far (3): 141-159 views, reach 108-122, skip 26-42%, 0 shares. Slightly better reach/hold than fact memes, still no shares; judge on 2026-12-20 as planned.
- Saves pattern (candidate for a later change): secrets checklists Parts 8-11 got 2, 2, 1, 6 saves; hidden_mechanics Parts 8-11 got 0, 0, 0, 0, while views are similar (hidden_mechanics avg ~168, secrets ~160). The 6-save post had the "FREE ... YOU MISSED" reward hook that data/trends.md rates strongest. One strong post is not enough to change series rules yet.
- Quality: 08:40 first frame: hook, Part 11, all 9 garages, "Part 12: Prison tunnel • Follow", sources, nothing overlaps. Yesterday's 21:50 rydeme frame still shows the lone 📱 line (posted minutes before last night's template fix; the fix applies from today).
- Change: NONE. Only ~6 posts since the last change (2 of them stuck near 0 views), the habit-first meme test is due on 2026-12-20, and last night already changed the meme template. Nothing broken.
- PLAINLY: followers have been flat at 3 for 7 days; at this pace the 20,000 target by 2026-12-31 is out of reach. Every Reel is still shown to the same ~110-account test pool.

## 2026-12-19 (21:55, night review) — checklist hooks lead with the missed reward (plan day 5)
- Numbers (Windsor, no cache): 3 followers (+0 since the morning review, +0 since 2026-12-12), 71 media; 19,997 to go to 20,000. 0 comments on every post; data/replied.json empty. All 6 slots posted today.
- Today: hoops meme (13:10, habit) 156 views / 113 reach / 1 like / 27.7% skip (best meme today); free-garages checklist (secrets Part 11, 08:40) 143 / 105 / 3 likes / **6 saves**; hunting-payouts checklist (hidden_mechanics Part 12, 19:40) 142 / 104 / **4 saves** / 64% skip in ~2 h; dolores meme (15:50, fact) 138 / 110 / 2 likes / 27.3% skip; gym meme (11:50, habit) 122 / 104 / 37.9% skip. 21:50 nos-horn meme just posted (0/0), not judged. 0 shares on every post today.
- Habit memes so far (5 judged): 122-159 views, reach 104-122, skip 26-42%, 0 shares. No better than fact memes on shares; final verdict on 2026-12-20 as planned.
- Saves pattern, now clearer: hidden_mechanics got its first saves (4) with a "$28K ANIMALS YOU SKIPPED" hook, so the morning's "secrets gets saves, hidden_mechanics doesn't" reading was about the HOOK, not the series. Missed-reward hooks ("You drove/walked past" + $ or FREE): 6, 4, 2 saves (and 1 on the stuck rare-cars post); warning hooks ("Wrong getaway car = Busted", "Don't pay $5K for nitrous"): 0 and 0. Views are the same either way (~140-165).
- Quality: 21:50 meme frame at 6 s: setup, chase screenshot, "forgot the gas. Just honking / at the cops 📯" (emoji stays with its word, last night's fix works), handle and credit, nothing overlaps. 19:40 first frame: hook, Part 12, all 10 items, "Part 13: Target decks • Follow", sources, nothing overlaps.
- Change: AUTOPOST.md new rule H4b: every checklist hook (screen and caption first line) names the list's biggest real payoff as a number or FREE, framed as something the viewer already passed or skipped; warnings only as a second line. Meme plan, slots and series untouched.
- Measure: saves (and views) on the next 4 checklists (secrets Part 12 "Prison tunnel", hidden_mechanics Part 13 "Target decks", ...) vs the 0-save warning hooks; judge on 2026-12-21.
- PLAINLY: followers flat at 3 for 7 days; no post has left the ~110-account test pool since 2026-12-09. The 20,000 target by 2026-12-31 is out of reach at this pace.

## 2026-12-20 (10:55, morning review) — no change; habit-meme verdict: no share lift (plan day 6)
- Numbers (Windsor, no cache): 3 followers (+0 since the night review, +0 since 2026-12-12), 72 media; 19,997 to go to 20,000. Comments table empty (last 3 days); data/replied.json empty. All 6 slots posted yesterday, no failures.
- Yesterday (2026-12-19 SGT), final: nos-horn meme (21:50, habit) **169 views / 126 reach** / 1 like / 28% skip (best post); hoops meme (13:10) 156 / 113 / 27.7% skip; free-garages checklist (08:40) 145 / 107 / 3 likes / **6 saves**; hunting-payouts checklist (19:40) 144 / 105 / **4 saves** / 63.5% skip; dolores meme (15:50, fact) 140 / 112 / 2 likes; gym meme (11:50, habit) 122 / 104. Day total ~876 views, 10 saves, 0 shares.
- Overnight: prison-tunnel checklist (secrets Part 12, 08:40, first H4b hook "FREE CAR + .50 YOU DROVE PAST") 133 views / 112 reach / 1 save / **1 share (first share on any checklist)** / 71% skip in ~10 h. Too early to judge H4b (night change; judge 2026-12-21).
- Habit-first meme verdict (6 habit memes, 12-18 to 12-19): avg 150 views / 114 reach / skip 26-42% / **0 shares**; fact memes 12-15 to 12-17 avg ~143 / ~113 / 0 shares. Slightly better hold and views, no effect on shares. Keep the order (no reason to undo), but it is not the lever.
- PLAINLY (OVERSIGHT rule): memes still reach ~105-126 with 0 shares after 24 meme posts in 6 days (only 2 shares ever, both on skunk-ape). Neither format leaves the ~110-account test pool.
- Slot check (5 days, reach avg): 08:40 109, 11:50 109, 13:10 117, 15:50 111, 19:40 115, 21:50 116. Spread ~8 reach is inside the noise of one test pool; not enough to move a slot.
- Quality: 08:40 first frame and story: hook, Part 12, all 10 steps, "Part 13: Grove bunker • Follow", sources, nothing overlaps (the ~100 px right gap is the template's space for Instagram's side buttons).
- Change: NONE. The night review just changed the checklist hooks (H4b, measured on 2026-12-21); the habit test showed no difference worth acting on; slot differences are noise. Nothing broken.
- 2026-12-20 21:53: 21:50 meme Reel posted (ganado). vidIQ lookup skipped: balance 7 credits (needs >10), resets 2027-01-10.
