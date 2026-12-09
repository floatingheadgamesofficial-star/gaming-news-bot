"""Gaming news bot.

  python -m newsbot tick          run every hour: prepare today's posts, publish any that are due
  python -m newsbot preview       render example posts to preview/ (no keys needed)
  python -m newsbot check-feeds   show which news feeds respond
  python -m newsbot whoami        check your Instagram token and show your user ID
  python -m newsbot ig-check      test the token on both Instagram API hosts
  python -m newsbot ig-publish    publish whatever is waiting in data/queue/
  python -m newsbot ig-insights   save recent views/reach/saves to data/insights.json
"""
import logging
import shutil
import sys
from datetime import date, datetime, timedelta, timezone

from . import collect, ig_publish, instagram, render, write
from .core import DATA, ROOT, env, git_sync, load_config, load_json, log, save_json

MAX_ATTEMPTS = 3


def spread(hours, k):
    """Pick k of the posting hours, evenly spaced, if there are fewer stories than slots."""
    if k >= len(hours):
        return hours[:k]
    if k == 1:
        return hours[:1]
    return [hours[round(i * (len(hours) - 1) / (k - 1))] for i in range(k)]


def date_label(d):
    return f"{d.day} {d.strftime('%B %Y')}"


def caption_for(item, cfg):
    tags = []
    for t in item["hashtags"] + cfg.extra_hashtags:
        if t.lower() not in (x.lower() for x in tags):
            tags.append(t)
    parts = [item["headline"], item["caption"], f"Source: {item['source']}"]
    if tags:
        parts.append(" ".join("#" + t for t in tags[:10]))
    return "\n\n".join(parts)


def prepare(cfg, now):
    day = now.date().isoformat()
    history = [h for h in load_json("history.json", []) if h["date"] >= (now.date() - timedelta(days=30)).isoformat()]
    items, report = collect.fetch_all(collect.load_feeds())
    for line in report:
        log.info(line)
    cands = collect.rank(items, now.astimezone(timezone.utc), cfg.max_age_hours, history)
    if not cands:
        raise RuntimeError("No fresh stories found. Check the feeds with: python -m newsbot check-feeds")
    n = len(cfg.post_hours)
    posts = write.curate(cfg, cands, n)
    chosen = [collect.tokens(p["title"]) for p in posts]
    links = {p["link"] for p in posts}
    for c in cands:  # top up with the highest-ranked stories if Claude gave fewer than n
        if len(posts) >= n:
            break
        if c["link"] not in links and not any(collect.same_story(c["tok"], t) for t in chosen):
            posts.append(write.fallback_post(c))
            links.add(c["link"])
            chosen.append(c["tok"])
    for rank, (post, hour) in enumerate(zip(posts, spread(cfg.post_hours, len(posts))), 1):
        post.update(rank=rank, hour=hour, image=f"data/posts/{day}/{rank}.jpg", status="pending", attempts=0)
    render.render(posts, DATA / "posts" / day, cfg.brand, cfg.handle, date_label(now.date()))
    queue = {"date": day, "timezone": cfg.timezone, "items": posts}
    save_json("queue.json", queue)
    save_json("history.json", history + [{"date": day, "link": p["link"], "title": p["title"]} for p in posts])
    for old in (DATA / "posts").iterdir():  # keep 3 days of images
        if old.is_dir() and old.name < (now.date() - timedelta(days=3)).isoformat():
            shutil.rmtree(old)
    for p in posts:
        log.info("Slot %02d:00  #%d  [%s] %s  (%s)", p["hour"], p["rank"], p["tag"], p["headline"], p["source"])
    return queue


def publish_due(cfg, queue, now):
    due = [i for i in queue["items"]
           if i["status"] == "pending" and i["hour"] <= now.hour and i["attempts"] < MAX_ATTEMPTS]
    if not due:
        log.info("Nothing due right now.")
        return
    item = due[0]  # at most one post per run keeps them spaced out
    caption = caption_for(item, cfg)
    if cfg.dry_run:
        log.info("DRY RUN, would publish #%d:\n%s", item["rank"], caption)
        return
    url = f"{cfg.image_base_url}/{item['image']}"
    try:
        instagram.wait_until_public(url)
        item["media_id"] = instagram.publish_image(cfg, url, caption, write.clip(f"{item['headline']}. {item['summary']}", 300))
        item["status"] = "posted"
        item["posted_at"] = now.isoformat(timespec="minutes")
        log.info("Published #%d: %s", item["rank"], item["headline"])
    except Exception as e:
        item["attempts"] += 1
        item["error"] = str(e)[:300]
        if item["attempts"] >= MAX_ATTEMPTS:
            item["status"] = "failed"
        save_json("queue.json", queue)
        git_sync(f"bot: publish attempt failed for #{item['rank']}", cfg)
        raise
    save_json("queue.json", queue)
    git_sync(f"bot: published #{item['rank']}", cfg)


def maybe_refresh_token(cfg, now):
    state = load_json("state.json", {})
    last = state.get("token_refreshed")
    if not last:  # assume the token was made at setup time
        state["token_refreshed"] = now.date().isoformat()
        save_json("state.json", state)
        return
    if (now.date() - date.fromisoformat(last)).days < 20 or not cfg.ig_token or cfg.dry_run:
        return
    pat, repo = env("GH_PAT"), env("GITHUB_REPOSITORY")
    if not pat or not repo:
        log.warning("Instagram token is over 20 days old. Add the GH_PAT secret so it renews itself (see README).")
        return
    try:
        new = instagram.refresh_token(cfg.ig_token)
        instagram.save_github_secret(repo, "IG_ACCESS_TOKEN", new, pat)
        state["token_refreshed"] = now.date().isoformat()
        save_json("state.json", state)
        log.info("Instagram token renewed for another 60 days.")
    except Exception as e:
        log.error("Token renewal failed, will retry next hour: %s", e)


def tick():
    cfg = load_config()
    now = datetime.now(cfg.tz)
    if cfg.dry_run:
        for item in prepare(cfg, now)["items"]:
            log.info("\n--- #%d at %02d:00 ---\n%s", item["rank"], item["hour"], caption_for(item, cfg))
        return
    if not (cfg.ig_token and cfg.ig_user_id and cfg.image_base_url):
        raise SystemExit("Missing IG_ACCESS_TOKEN, IG_USER_ID or image hosting. See README, step 3.")
    maybe_refresh_token(cfg, now)
    queue = load_json("queue.json", None)
    if not queue or queue["date"] != now.date().isoformat():
        if now.hour < cfg.prepare_hour:
            log.info("Too early to prepare today's posts (%s, prepare from %02d:00).", now.strftime("%H:%M"), cfg.prepare_hour)
            git_sync("bot: state", cfg)
            return
        queue = prepare(cfg, now)
        git_sync(f"bot: posts for {queue['date']}", cfg)
    publish_due(cfg, queue, now)
    git_sync("bot: state", cfg)


EXAMPLES = [
    ("Breaking", "Example headline: a studio confirms its next game is in development", "IGN"),
    ("Release", "Example: a long-awaited sequel gets a release date", "GameSpot"),
    ("Update", "Example: a big patch rebalances every weapon in a popular shooter, with new maps added next season",
     "PC Gamer"),
    ("Rumor", "Example: an unconfirmed report points to a new handheld", "Eurogamer"),
    ("Esports", "Example: underdogs win the world final", "Polygon"),
]


def preview():
    cfg = load_config()
    posts = [{"rank": i, "tag": tag, "headline": h, "source": s,
              "summary": "This is where the one or two sentence summary goes. It explains what happened and why it matters."}
             for i, (tag, h, s) in enumerate(EXAMPLES, 1)]
    out = ROOT / "preview"
    render.render(posts, out, cfg.brand, cfg.handle or "@yourhandle", date_label(datetime.now(cfg.tz).date()))
    print(f"Saved {len(posts)} example posts to {out}")


def main():
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    cmd = sys.argv[1] if len(sys.argv) > 1 else "help"
    if cmd == "tick":
        tick()
    elif cmd == "preview":
        preview()
    elif cmd == "check-feeds":
        for line in collect.fetch_all(collect.load_feeds())[1]:
            print(line)
    elif cmd == "whoami":
        print(instagram.whoami(load_config()))
    elif cmd == "ig-check":
        for host, res in ig_publish.whoami(load_config()).items():
            print(host, "->", res)
    elif cmd == "ig-publish":
        import os
        failed = ig_publish.run_queue(load_config(), os.environ.get("GITHUB_SHA", "main"), os.environ.get("GITHUB_REPOSITORY", ""))
        sys.exit(1 if failed else 0)
    elif cmd == "ig-insights":
        print("saved insights for", ig_publish.fetch_insights(load_config()), "posts")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
