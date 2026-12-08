# Gaming news bot for Instagram

Every day it reads gaming news feeds, picks the top 5 stories, designs a post for each and publishes them on Instagram at spaced-out times. After setup it runs by itself on GitHub Actions.

**How a day works**

1. Every hour GitHub runs the bot (`.github/workflows/bot.yml`).
2. The first run after `PREPARE_HOUR` reads the feeds in `feeds.txt`, drops deals, guides and stories already posted, and ranks the rest by how many outlets cover them and how fresh they are.
3. Claude picks the top 5 and writes headline, summary, caption and hashtags, using only facts from the feeds. Rumors are tagged "Rumor". If Claude is unavailable, the outlets' own headlines are used.
4. Each post is rendered to a 1080×1350 JPEG from `templates/post.html` and committed to `data/posts/`, which gives it a public link Instagram can download.
5. At each posting hour one post is published. If a run is missed, the next one catches up. A failed post is retried up to 3 times, and GitHub emails you when a run fails.

## Setup (about 30–45 minutes, on a computer)

### 1. Instagram
Switch your account to a **Business** or **Creator** account (Instagram settings → Account type and tools).

### 2. Meta developer app and token
Meta's dashboard changes often, so follow their current guides:
- Overview: https://developers.facebook.com/documentation/instagram-platform/overview
- Business Login and tokens: https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login/business-login
- Publishing: https://developers.facebook.com/documentation/instagram-platform/content-publishing

In short: create an app at developers.facebook.com, add the Instagram product using **API setup with Instagram login**, add your own Instagram account, and generate an access token with the `instagram_business_basic` and `instagram_business_content_publish` permissions. Because the app only posts to your own account, Standard Access is enough.

Copy the **long-lived access token** (valid 60 days; the bot renews it, see step 4). To find your Instagram user ID, run locally: `IG_ACCESS_TOKEN=... python -m newsbot whoami` and copy `user_id`.

### 3. GitHub
1. Create a **public** repository (images must be publicly reachable for Instagram) and upload all these files, including the hidden `.github` folder.
2. Settings → Secrets and variables → Actions → **Secrets**:
   - `ANTHROPIC_API_KEY`: from console.anthropic.com
   - `IG_ACCESS_TOKEN`: the token from step 2
   - `IG_USER_ID`: your Instagram user ID
3. Same page → **Variables**:
   - `TIMEZONE`: your time zone, like `Asia/Kolkata` or `Europe/London` (default UTC)
   - `POST_HOURS`: posting hours in that time zone (default `9,12,15,18,21`; the number of hours = posts per day)
   - `BRAND_NAME`: shown on every post (default "Daily Gaming News")
   - `IG_HANDLE`: your handle, shown at the bottom of each post
   - Optional: `EXTRA_HASHTAGS` (default `gaming,gamingnews`), `CLAUDE_MODEL` (default `claude-haiku-5-5`)

### 4. Automatic token renewal (so it never stops)
The Instagram token expires after 60 days. Every 20 days the bot renews it and saves the new one into your `IG_ACCESS_TOKEN` secret. For that it needs a GitHub token:
GitHub → Settings → Developer settings → Fine-grained tokens → Generate, only for this repository, with **Secrets: Read and write**. Save it as the secret `GH_PAT`. Give it the longest expiry you're comfortable with and renew it before it ends.

### 5. Test, then go live
Actions tab → "Gaming news bot" → Run workflow (leave "Test run" ticked). Open the run to read the captions and download the images under "test-posts". Nothing is published.
From then on it runs every hour by itself.

## Try it on your computer
```
pip install -r requirements.txt
python -m newsbot preview        # 5 example posts in preview/, no keys needed
python -m newsbot check-feeds    # which feeds respond
DRY_RUN=true ANTHROPIC_API_KEY=... python -m newsbot tick   # real news, nothing published
```

## Customize
- News sources: `feeds.txt`
- Design: `templates/post.html` (fonts are bundled under the SIL Open Font License)
- Editor instructions: `SYSTEM` in `newsbot/write.py`

## Good to know
- Instagram allows 100 API-published posts per 24 hours; 5 a day is far below.
- Posts use your own design and rewritten summaries with the source credited. Don't add the outlets' photos: they're copyrighted.
- GitHub's hourly schedule can start a few minutes late at busy times.
- `data/` holds the day's queue, posting history and the last 3 days of images. The bot commits it after each step.
