"""Ask Claude to pick the top stories and write each post, using only facts from the feeds."""
import json
import os
import re

import requests

from .core import log

API_URL = "https://api.anthropic.com/v1/messages"
TAGS = ["News", "Breaking", "Release", "Update", "Reveal", "Industry", "Esports", "Hardware", "Rumor"]

SYSTEM = """You are the editor of an Instagram account that posts the day's top gaming news.
From the candidate stories, choose the __N__ most newsworthy for a general gaming audience and write a post for each, best first.

Rules:
- Use only facts stated in the candidate's title and summary. Never add names, dates, numbers, prices or claims that are not there.
- If a story is a rumor, leak or unconfirmed report, use the tag "Rumor" and say it is unconfirmed.
- Skip deals, shopping lists, game guides, puzzle answers, quizzes and ads.
- Choose __N__ different stories, never two about the same event. Prefer variety across platforms and companies.
- covered_by is how many outlets reported the story; wide coverage usually means bigger news.

For each post write:
- headline: at most 70 characters, plain and specific, no clickbait, no emoji, no hashtags.
- summary: 1 or 2 sentences, at most 170 characters, saying what happened and why it matters.
- tag: one of __TAGS__.
- caption: 2 or 3 short sentences for the Instagram caption, at most 400 characters, at most one emoji, no hashtags, no links.
- hashtags: 4 to 6 relevant hashtags without the # sign.

Reply with JSON only, no other text:
{"posts":[{"id":0,"headline":"","summary":"","tag":"","caption":"","hashtags":[""]}]}"""


def clip(text, limit):
    text = (text or "").strip()
    return text if len(text) <= limit else text[:limit - 1].rsplit(" ", 1)[0].rstrip(",.;:") + "…"


def _parse(text):
    start, end = text.find("{"), text.rfind("}")
    return json.loads(text[start:end + 1]) if start != -1 and end > start else {}


def _base(c):
    return {"title": c["title"], "link": c["link"], "source": c["source"]}


def _validate(data, cands, n):
    posts, used = [], set()
    for p in data.get("posts", []) if isinstance(data, dict) else []:
        i = p.get("id")
        if not isinstance(i, int) or not 0 <= i < len(cands) or i in used:
            continue
        if not str(p.get("headline", "")).strip() or not str(p.get("summary", "")).strip():
            continue
        tag = next((t for t in TAGS if t.lower() == str(p.get("tag", "")).strip().lower()), "News")
        tags = [re.sub(r"[^A-Za-z0-9_]", "", str(h)) for h in p.get("hashtags", []) or []]
        used.add(i)
        posts.append({
            **_base(cands[i]),
            "headline": clip(p["headline"], 80),
            "summary": clip(p["summary"], 190),
            "tag": tag,
            "caption": clip(p.get("caption") or p["summary"], 450),
            "hashtags": [t for t in tags if t][:6],
        })
        if len(posts) == n:
            break
    return posts


def curate(cfg, cands, n):
    key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not key:
        log.warning("No ANTHROPIC_API_KEY set: using feed headlines as written.")
        return []
    system = SYSTEM.replace("__N__", str(n)).replace("__TAGS__", ", ".join(TAGS))
    stories = [
        {"id": i, "title": c["title"], "source": c["source"], "summary": c["summary"][:350],
         "covered_by": c["covered_by"], "hours_old": round(c["age_h"], 1)}
        for i, c in enumerate(cands)
    ]
    body = {
        "model": cfg.model,
        "max_tokens": 3000,
        "system": system,
        "messages": [{"role": "user", "content": json.dumps({"candidates": stories}, ensure_ascii=False)}],
    }
    headers = {"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"}
    for attempt in (1, 2):
        try:
            r = requests.post(API_URL, headers=headers, json=body, timeout=120)
            if r.status_code >= 400:
                raise RuntimeError(f"{r.status_code} {r.text[:300]}")
            text = "".join(b.get("text", "") for b in r.json().get("content", []) if b.get("type") == "text")
            posts = _validate(_parse(text), cands, n)
            if posts:
                return posts
            log.warning("Claude reply had no usable posts (attempt %d).", attempt)
        except Exception as e:
            log.warning("Claude request failed (attempt %d): %s", attempt, e)
    return []


def fallback_post(c):
    """Used when Claude is unavailable: the outlet's own headline and summary, credited."""
    return {
        **_base(c),
        "headline": clip(c["title"], 110),
        "summary": clip(c["summary"], 190),
        "tag": "News",
        "caption": clip(c["summary"] or c["title"], 450),
        "hashtags": [],
    }
