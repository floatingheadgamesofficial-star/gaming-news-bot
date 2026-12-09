"""Publish queued Reels, stories and carousels straight to Instagram (no Windsor, no Dropbox).

Claude renders a post, commits the files plus a small json in data/queue/, and the GitHub
Action runs `python -m newsbot ig-publish`, which posts them with your own Instagram token.

Queue file (data/queue/<id>.json):
  {"id": "2026-12-10-1040", "type": "reel" | "carousel",
   "caption": "...", "video": "data/posts/2026-12-10/1040-reel.mp4",      # reel
   "images": ["data/posts/.../01.jpg", ...],                              # carousel (2-10)
   "story_image": "data/posts/2026-12-10/1040-story.jpg",                 # optional
   "thumb_offset": 500}
Results go to data/published.json so nothing is posted twice.
"""
import json
import time
from datetime import datetime, timezone

import requests

from .core import DATA, ROOT, env, log

MAX_ATTEMPTS = 3


class IGError(RuntimeError):
    pass


_SECRETS = []


def _redact(text):
    """Logs of a public repo are public: never let the token or ids reach them."""
    for v in _SECRETS:
        if v:
            text = text.replace(v, "***")
    return text


_HOST = None


def _host():
    return _HOST or env("IG_API_HOST", "https://graph.instagram.com").rstrip("/")


def detect_host(cfg):
    """Use whichever Instagram server accepts this token (unified-login tokens can need graph.facebook.com)."""
    global _HOST
    _SECRETS[:] = [cfg.ig_token, cfg.ig_user_id]
    errors = {}
    hosts = [env("IG_API_HOST").rstrip("/")] if env("IG_API_HOST") else []
    hosts += ["https://graph.instagram.com", "https://graph.facebook.com"]
    for host in dict.fromkeys(hosts):
        try:
            r = requests.get(f"{host}/{cfg.graph_version}/{cfg.ig_user_id}", headers=_auth(cfg),
                             params={"fields": "username"}, timeout=30)
            data = _ok(r)
            log.info("Token accepted by %s (account %s)", host, data.get("username"))
            _HOST = host
            return host
        except Exception as e:  # noqa: BLE001
            errors[host] = _redact(str(e))[:300]
            log.warning("%s rejected the token: %s", host, errors[host])
    raise IGError("Token rejected by both Instagram servers: " + json.dumps(errors))


def _base(cfg):
    return f"{_host()}/{cfg.graph_version}"


def _auth(cfg):
    return {"Authorization": f"Bearer {cfg.ig_token}"}


def _ok(resp):
    try:
        data = resp.json()
    except ValueError:
        data = {"raw": resp.text[:300]}
    if resp.status_code >= 400 or "error" in data:
        raise IGError(_redact(f"HTTP {resp.status_code}: {str(data)}")[:500])
    return data


def whoami(cfg):
    """Try both API hosts and say which one accepts the token."""
    out = {}
    for host in ("https://graph.instagram.com", "https://graph.facebook.com"):
        try:
            r = requests.get(f"{host}/{cfg.graph_version}/{cfg.ig_user_id}",
                             headers=_auth(cfg), params={"fields": "username,account_type"}, timeout=30)
            out[host] = _ok(r)
        except Exception as e:  # noqa: BLE001
            out[host] = f"failed: {e}"
    return out


def wait_public(url, tries=12, delay=5):
    for _ in range(tries):
        try:
            if requests.head(url, timeout=20, allow_redirects=True).status_code == 200:
                return
        except requests.RequestException:
            pass
        time.sleep(delay)
    raise IGError(f"File is not publicly reachable: {url}")


def _wait_finished(cfg, container, tries=60, delay=5):
    for _ in range(tries):
        status = _ok(requests.get(f"{_base(cfg)}/{container}", headers=_auth(cfg),
                                  params={"fields": "status_code"}, timeout=30)).get("status_code")
        if status == "FINISHED":
            return
        if status in ("ERROR", "EXPIRED"):
            raise IGError(f"Container {container} ended with status {status}")
        time.sleep(delay)
    raise IGError(f"Container {container} was not ready in time")


def _publish(cfg, payload):
    base = f"{_base(cfg)}/{cfg.ig_user_id}"
    container = _ok(requests.post(f"{base}/media", headers=_auth(cfg), data=payload, timeout=120))["id"]
    _wait_finished(cfg, container)
    return _ok(requests.post(f"{base}/media_publish", headers=_auth(cfg),
                             data={"creation_id": container}, timeout=120))["id"]


def publish_reel(cfg, video_url, caption, thumb_offset=500, share_to_feed=True):
    return _publish(cfg, {"media_type": "REELS", "video_url": video_url, "caption": caption,
                          "share_to_feed": "true" if share_to_feed else "false",
                          "thumb_offset": str(thumb_offset)})


def publish_story(cfg, image_url):
    return _publish(cfg, {"media_type": "STORIES", "image_url": image_url})


def publish_carousel(cfg, image_urls, caption):
    base = f"{_base(cfg)}/{cfg.ig_user_id}"
    kids = []
    for url in image_urls:
        kid = _ok(requests.post(f"{base}/media", headers=_auth(cfg),
                                data={"image_url": url, "is_carousel_item": "true"}, timeout=120))["id"]
        _wait_finished(cfg, kid)
        kids.append(kid)
    return _publish(cfg, {"media_type": "CAROUSEL", "children": ",".join(kids), "caption": caption})


def _load_published():
    p = DATA / "published.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def _save_published(pub):
    (DATA / "published.json").write_text(json.dumps(pub, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def run_queue(cfg, sha, repo):
    """Publish every queue item that is not done yet. Returns the number of items that failed."""
    if not (cfg.ig_token and cfg.ig_user_id):
        raise SystemExit("IG_ACCESS_TOKEN and IG_USER_ID must be set (GitHub repo secrets).")
    raw = f"https://raw.githubusercontent.com/{repo}/{sha}/"
    pub = _load_published()
    pending = [p for p in (DATA / "queue").glob("*.json")]
    if pending:
        try:
            detect_host(cfg)
        except IGError as e:
            log.error("%s", e)
            for path in pending:
                qid = json.loads(path.read_text(encoding="utf-8"))["id"]
                rec = pub.setdefault(qid, {"type": "?", "attempts": 0})
                if not (rec.get("reel_media_id") or rec.get("carousel_media_id")):
                    rec["error"] = _redact(str(e))[:400]
            _save_published(pub)
            return len(pending)
    failed = 0
    for path in sorted((DATA / "queue").glob("*.json")):
        item = json.loads(path.read_text(encoding="utf-8"))
        qid = item["id"]
        rec = pub.setdefault(qid, {"type": item["type"], "attempts": 0})
        main_key = "carousel_media_id" if item["type"] == "carousel" else "reel_media_id"
        story_wanted = bool(item.get("story_image"))
        if rec.get(main_key) and (rec.get("story_media_id") or not story_wanted or rec.get("story_gave_up")):
            continue
        if rec["attempts"] >= MAX_ATTEMPTS:
            continue
        rec["attempts"] += 1
        try:
            if not rec.get(main_key):
                if item["type"] == "reel":
                    url = raw + item["video"]
                    wait_public(url)
                    rec[main_key] = publish_reel(cfg, url, item["caption"], item.get("thumb_offset", 500))
                elif item["type"] == "carousel":
                    urls = [raw + p for p in item["images"]]
                    for u in urls:
                        wait_public(u)
                    rec[main_key] = publish_carousel(cfg, urls, item["caption"])
                else:
                    raise IGError(f"Unknown type {item['type']}")
                rec["published_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
                log.info("Published %s %s", item["type"], rec[main_key])
            if story_wanted and not rec.get("story_media_id"):
                url = raw + item["story_image"]
                wait_public(url)
                rec["story_media_id"] = publish_story(cfg, url)
                log.info("Published story %s", rec["story_media_id"])
            rec.pop("error", None)
        except Exception as e:  # noqa: BLE001
            failed += 1
            rec["error"] = _redact(str(e))[:400]
            if rec.get(main_key):
                rec["story_gave_up"] = rec["attempts"] >= MAX_ATTEMPTS
            log.error("Failed %s: %s", qid, e)
        _save_published(pub)
    _save_published(pub)
    return failed


INSIGHT_METRICS = ["views", "reach", "saved", "shares", "likes", "comments", "reels_skip_rate"]


def fetch_insights(cfg, days=14):
    """Save views/reach/saves/skip rate of recent posts to data/insights.json."""
    since = time.time() - days * 86400
    media = _ok(requests.get(f"{_base(cfg)}/{cfg.ig_user_id}/media", headers=_auth(cfg), timeout=60,
                             params={"fields": "id,timestamp,caption,media_product_type,permalink", "limit": 50}))["data"]
    rows = []
    for m in media:
        ts = datetime.fromisoformat(m["timestamp"].replace("Z", "+00:00")).timestamp()
        if ts < since:
            continue
        row = {"id": m["id"], "timestamp": m["timestamp"], "type": m.get("media_product_type"),
               "caption": (m.get("caption") or "")[:80], "permalink": m.get("permalink")}
        for metric in INSIGHT_METRICS:  # one by one, so a metric that does not apply to this post is skipped
            try:
                d = _ok(requests.get(f"{_base(cfg)}/{m['id']}/insights", headers=_auth(cfg),
                                     params={"metric": metric}, timeout=30))["data"]
                row[metric] = d[0]["values"][0]["value"] if d else None
            except Exception:  # noqa: BLE001
                pass
        rows.append(row)
    (DATA / "insights.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return len(rows)
