"""Read RSS/Atom feeds and rank stories."""
import html
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

import requests

from .core import ROOT, log

UA = "Mozilla/5.0 (X11; Linux x86_64) GamingNewsBot/1.0"
STOP = set(
    "a an the and or of to in on for with at by from as is are was were be been it its this that these those "
    "new your you we our how why what when who will can into over after about up out more than just not now "
    "has have had his her their they he she them get gets got first next all".split()
)
# Headlines that are shopping, guides or puzzle answers, not news.
JUNK = re.compile(
    r"\b(deals?|discount|coupon|price drop|lowest price|on sale|where to (buy|pre-?order)|walkthrough|guide|"
    r"how to|hints?|answers?|wordle|connections|strands|codes|tier list|quiz)\b",
    re.I,
)


def load_feeds(path=ROOT / "feeds.txt"):
    feeds = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "|" in line:
            name, url = (part.strip() for part in line.split("|", 1))
            feeds.append((name, url))
    return feeds


def _name(tag):
    return tag.rsplit("}", 1)[-1].lower()


def _text(el):
    return "".join(el.itertext()).strip()


def clean(text, limit=400):
    text = re.sub(r"<[^>]+>", " ", html.unescape(text or ""))
    text = re.sub(r"\s+", " ", html.unescape(text)).strip()
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + "…"


def _date(value):
    value = (value or "").strip()
    if not value:
        return None
    try:
        dt = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        try:
            dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def parse_feed(raw, source):
    root = ET.fromstring(raw.lstrip())
    items = []
    for el in root.iter():
        if _name(el.tag) not in ("item", "entry"):
            continue
        f = {}
        for child in el:
            tag = _name(child.tag)
            if tag == "link":
                href = child.get("href")
                if href and child.get("rel", "alternate") == "alternate":
                    f.setdefault("link", href)
                elif (child.text or "").strip():
                    f.setdefault("link", child.text.strip())
            elif tag == "title":
                f["title"] = _text(child)
            elif tag in ("description", "summary", "encoded", "content"):
                f.setdefault("summary", _text(child))
            elif tag in ("pubdate", "published", "updated", "date"):
                f.setdefault("date", _text(child))
        published = _date(f.get("date"))
        if f.get("title") and f.get("link") and published:
            items.append({
                "title": clean(f["title"], 200),
                "link": f["link"],
                "summary": clean(f.get("summary", "")),
                "source": source,
                "published": published,
            })
    return items


def fetch_all(feeds):
    items, report = [], []
    for name, url in feeds:
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=20)
            r.raise_for_status()
            got = parse_feed(r.content, name)
            items += got
            report.append(f"OK    {name}: {len(got)} stories")
        except Exception as e:
            report.append(f"FAIL  {name}: {str(e)[:120]}")
    return items, report


def tokens(title):
    words = re.findall(r"[a-z0-9]+", title.lower())
    return {w for w in words if w not in STOP and (len(w) > 2 or w.isdigit())}


def same_story(a, b):
    shared = a & b
    return len(shared) >= 2 and len(shared) / max(1, min(len(a), len(b))) >= 0.5


def rank(items, now_utc, max_age_hours, history, limit=25):
    """Fresh, non-junk stories not posted before, scored by how many outlets cover them and freshness."""
    seen_links = {h["link"] for h in history}
    seen_tokens = [tokens(h["title"]) for h in history[-40:]]
    fresh = []
    for it in items:
        age = (now_utc - it["published"]).total_seconds() / 3600
        if it["link"] in seen_links or JUNK.search(it["title"]) or age < -1 or age > max_age_hours:
            continue
        tok = tokens(it["title"])
        if any(same_story(tok, t) for t in seen_tokens):
            continue
        fresh.append({**it, "age_h": max(age, 0.0), "tok": tok})
    for it in fresh:
        others = {o["source"] for o in fresh if o["source"] != it["source"] and same_story(it["tok"], o["tok"])}
        it["covered_by"] = len(others) + 1
        it["score"] = 2.0 * len(others) + 2.0 * (1 - it["age_h"] / max_age_hours)
    fresh.sort(key=lambda x: x["score"], reverse=True)
    picked, links, per_source = [], set(), {}
    for it in fresh:
        if it["link"] in links or per_source.get(it["source"], 0) >= 6:
            continue
        picked.append(it)
        links.add(it["link"])
        per_source[it["source"]] = per_source.get(it["source"], 0) + 1
        if len(picked) >= limit:
            break
    log.info("%d fresh stories, %d sent to the editor", len(fresh), len(picked))
    return picked


def pick_distinct(cands, n):
    out = []
    for c in cands:
        if not any(same_story(c["tok"], o["tok"]) for o in out):
            out.append(c)
            if len(out) == n:
                break
    return out
