# Autopost runbook (followed by the Claude scheduled task)

Each run publishes ONE post to Instagram @floating_game_head through the Windsor.ai connector.
Runs at 06:38, 11:40, 14:40, 17:40 and 20:40 Singapore time, so 5 posts a day.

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
 "source": outlet name}

## 5. Render and check
Run: python3 -m newsbot.make_post post.json data/posts/YYYY-MM-DD/HHMM.jpg
Look at the image with the Read tool. If text overlaps or is cut off, shorten the headline or summary and render again.
Then make the story version: python3 -m newsbot.make_story data/posts/YYYY-MM-DD/HHMM.jpg data/posts/YYYY-MM-DD/HHMM-story.jpg
Then make the Reel from the same post.json: python3 -m newsbot.make_reel post.json data/posts/YYYY-MM-DD/HHMM-reel.mp4
Check one late frame of the Reel (ffmpeg -ss 8.5 -i HHMM-reel.mp4 -frames:v 1 check.jpg, then Read it). If text overlaps the button or is cut off, shorten the headline or summary and render again.
Save post.json as data/posts/YYYY-MM-DD/HHMM.json too.

## 6. Publish
- Commit the post image, story image, Reel and post.json, and push. Note the commit SHA.
- Image URL: https://raw.githubusercontent.com/floatingheadgamesofficial-star/gaming-news-bot/<SHA>/data/posts/YYYY-MM-DD/HHMM.jpg
- Windsor execute_action: connector "instagram", account "17841442134555638", action "create_image_post", params:
  image_url, alt_text (headline + summary), caption in this format:

  <Headline> <one emoji>

  <2-3 short sentences in your own words with the key facts>

  Source: <outlet>

  <5-7 hashtags, including #gaming #gamingnews>

- Right after the feed post succeeds, publish the story: Windsor execute_action, connector "instagram", account "17841442134555638", action "create_story", params {"image_url": the same raw URL but ending in HHMM-story.jpg}. If only the story fails, retry once, then just note it; the feed post still counts.
- Then publish the Reel: Windsor execute_action, connector "instagram", account "17841442134555638", action "create_video_post", params {"video_url": the same raw URL but ending in HHMM-reel.mp4, "caption": the same caption as the feed post, "share_to_feed": false, "thumb_offset": 8500}. share_to_feed is false so the grid doesn't show every story twice; the Reel still goes to the Reels tab and to non-followers. If only the Reel fails, retry once, then just note it.

## 7. Record
Append to data/posted.json: date, time, headline, story, source, url, media_id, story_media_id, reel_media_id. Commit and push.

## Errors
If anything fails, retry that step once. If it still fails, do not post, and send the user a push notification with a one-line reason.
