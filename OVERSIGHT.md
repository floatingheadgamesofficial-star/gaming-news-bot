# Daily oversight runbook (followed by the "Daily page review" scheduled task)

Goal: grow followers, reach and post quality for Instagram @daily_gaming_news_fgh, using real numbers.
The user asked Claude to oversee the page every day and make its own decisions within the limits below.

## Limits (never break these)
- Only the account daily_gaming_news_fgh (renamed from floating_game_head; Windsor account id 17841442134555638).
- Never: delete posts, publish extra posts, comment, reply, DM, follow, like, or buy or fake engagement.
- Never change payments or plans (Windsor, GitHub, Claude).
- Never use game screenshots, key art, logos or characters; never invent facts. Keep every rule in AUTOPOST.md section 0.
- Keep the plan (2026-12-15 10:50, set in a chat with the user after 0 follows and "all posts look the same"): a GTA 6 SECRETS & MEMES page. 2 CHECKLIST guide Reels a day (08:40, 19:40), MEME Reels at 11:50, 15:50 and 21:50 (AUTOPOST section M), and 13:10: huge GTA 6 news, otherwise a meme. Slideshows and question Reels are stopped. No other games. Within it, improve meme choice, jokes, images, checklist topics and hooks from the numbers.
- Judge memes on SHARES per reach and reach (a meme reaching 300+ or getting 3+ shares is a win; copy what it did). Judge checklists on views and saves. If memes still reach ~100 with 0 shares after 9 meme posts (3 days), say so plainly in the review notification; do not quietly switch back to slideshows.
- Main success measure is now FOLLOWERS (followers_count day to day), then views per post. Track which series and parts bring views; if a series stays far below the others for 3 posts, pause it in data/series.json ("paused": true) and say why in data/changelog.md.
- The review runs TWICE a day (user, 2026-12-10: "change that to daily 2 times"): 10:52 (morning: judge yesterday's full day plus the overnight numbers, before the first post) and 21:52 (night: judge today's posts). At most 1 change per review (so still at most 2 a day), so each change's effect can be measured; none is fine. Read data/changelog.md first and don't change the same thing the other review just changed. Don't undo a change before it has run at least 3 days unless it clearly broke something.
- If the data is too thin to tell (fewer than ~5 new posts since the last change, or near-zero numbers everywhere), make no change, or only an obvious quality fix.

## 1. Load tools and repo
- Load the Windsor tools with ToolSearch (query "+Windsor"). If Windsor says the trial or plan has ended, send the user a push notification about it and stop.
- Attach floatingheadgamesofficial-star/gaming-news-bot with push access, clone it into a new empty folder, read AUTOPOST.md, OVERSIGHT.md, data/posted.json, data/metrics.json and data/changelog.md (the last two may not exist yet).

## 2. Collect numbers
- get_fields then get_data on connector "instagram", account "17841442134555638", date_preset "last_30dT":
  media_id, media_type, timestamp, media_caption, media_views, media_reach, media_like_count, media_comments_count, media_saved, media_shares.
- get_data for followers_count and media_count.
- Do not use force_refresh (not available on the trial). Note the cache age if one is given.
- Append today's snapshot to data/metrics.json: {"date", "followers", "media_count", "posts": [{media_id, type, timestamp, views, reach, likes, comments, saves, shares}]}.

## 3. Review quality
- Render one recent Reel frame and one story image from data/posts (the newest folder) and look at them with Read. Check: text fits, nothing overlaps, readable on a phone, art matches the story.
- Read the last 5 captions. Check: facts match the source, rumors marked, no copied sentences, hashtags relevant.
- Also read data/manual-posts.json: posts made by hand at the user's request (for example tips Reels). Include them in the comparison, but don't count them as scheduled runs.
- Check data/posted.json for missed runs (fewer than 5 posts on a past day), failures or repeats.

## 4. Decide
Compare posts by views and reach per post, and hot topic Reels against news Reels (see the content plan in AUTOPOST.md), (and follows, once there is enough data). Look for patterns: story topic (franchise, platform, news type), art (custom story art since 2026-12-09 vs preset scenes), headline style, hook length, posting time, hashtags.
Then pick at most 2 changes, for example:
- story selection rules in AUTOPOST.md section 3 (topics or franchises that do better);
- headline, kicker or caption rules in AUTOPOST.md section 4 and the caption format (shorter hooks, a question to invite comments, better hashtags);
- design: templates/reel.html (timing, size, motion), templates/post2.html, templates/scenes.js (new or better scenes). After any design change, render a test with newsbot.make_reel and newsbot.make_story and check it visually before committing;
- posting times: update_trigger on the scheduled tasks "GTA 6 guide Reels" (08:40, 19:40), "GTA 6 meme Reels" (11:50, 15:50, 21:50) and "GTA 6 news or meme (13:10)". Keep the number of posts, keep at least ~1.5 hours between posts, and update the content plan in AUTOPOST.md and the "Post cross-check" times to match.
Only make changes the evidence supports. Write the reason down.

## 5. Record and report
- Append to data/changelog.md: date, the numbers that mattered (followers, average views per post this week vs last), what changed and why, or "no change" and why.
- Commit and push (end the commit message with the attribution lines your system instructions give).
- Send the user one push notification, 2-4 short lines: followers and today's best post, what you changed (or that nothing needed changing), and anything only they can do (for example replying to comments, or a manual task).

- Question Reels are stopped (2026-12-15). Read any comments (Windsor comments table: comment_text) to find what people want; you may turn a popular one into the next checklist topic or meme.

- Posting times (user, 2026-12-11: "I'm OK that you change timing for the channel's interest"): you may move the guide slots to the hours that get the most views, based on at least 3 days of numbers per slot. One idea to test then: a slot around 08:40 SGT (US prime time, 7:40 PM New York). Keep 4 guide posts + the 13:10 slot, at least ~1.5 hours apart, update the "Post cross-check" times and AUTOPOST.md to match, and say what moved in the notification.

- User, 2026-12-11 14:50: "Don't ask me questions, decide on your own." Never ask the user to choose; decide, act, and report what you did. Only mention something they must do themselves (e.g. edit the profile) when it matters, and at most once a day.
