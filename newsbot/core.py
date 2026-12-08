"""Settings, saved state and git sync."""
import json
import logging
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
log = logging.getLogger("newsbot")


def env(name, default=""):
    value = os.environ.get(name, "").strip()
    return value or default


@dataclass
class Config:
    timezone: str
    post_hours: list
    prepare_hour: int
    brand: str
    handle: str
    extra_hashtags: list
    model: str
    max_age_hours: int
    dry_run: bool
    ig_user_id: str
    ig_token: str
    graph_version: str
    image_base_url: str

    @property
    def tz(self):
        return ZoneInfo(self.timezone)


def load_config():
    try:
        hours = sorted({int(h) for h in env("POST_HOURS", "9,12,15,18,21").split(",") if h.strip()})
    except ValueError:
        raise SystemExit("POST_HOURS must be whole hours like 9,12,15,18,21")
    if not hours or any(h < 0 or h > 23 for h in hours):
        raise SystemExit("POST_HOURS must be hours from 0 to 23, like 9,12,15,18,21")
    timezone = env("TIMEZONE", "UTC")
    try:
        ZoneInfo(timezone)
    except Exception:
        raise SystemExit(f"Unknown TIMEZONE '{timezone}'. Use a name like Asia/Kolkata or Europe/London.")
    repo, branch = env("GITHUB_REPOSITORY"), env("GITHUB_REF_NAME", "main")
    default_base = f"https://raw.githubusercontent.com/{repo}/{branch}" if repo else ""
    tags = [t.lstrip("#") for t in env("EXTRA_HASHTAGS", "gaming,gamingnews").replace(" ", ",").split(",") if t.strip()]
    handle = env("IG_HANDLE")
    return Config(
        timezone=timezone,
        post_hours=hours,
        prepare_hour=int(env("PREPARE_HOUR", str(max(0, hours[0] - 2)))),
        brand=env("BRAND_NAME", "Daily Gaming News"),
        handle=("@" + handle.lstrip("@")) if handle else "",
        extra_hashtags=tags,
        model=env("CLAUDE_MODEL", "claude-haiku-5-5"),
        max_age_hours=int(env("MAX_AGE_HOURS", "30")),
        dry_run=env("DRY_RUN", "false").lower() in ("1", "true", "yes"),
        ig_user_id=env("IG_USER_ID"),
        ig_token=env("IG_ACCESS_TOKEN"),
        graph_version=env("GRAPH_API_VERSION", "v26.0"),
        image_base_url=env("IMAGE_BASE_URL", default_base).rstrip("/"),
    )


def load_json(name, default):
    path = DATA / name
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(name, obj):
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def git_sync(message, cfg):
    """Commit data/ and push, so images are public and state survives between runs."""
    if os.environ.get("GITHUB_ACTIONS") != "true" or cfg.dry_run:
        log.info("Not committing (local run or dry run).")
        return

    def git(*args):
        return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True)

    git("config", "user.name", "gaming-news-bot")
    git("config", "user.email", "gaming-news-bot@users.noreply.github.com")
    git("add", "-A", "data")
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode == 0:
        return
    git("commit", "-m", message)
    for _ in range(3):
        try:
            git("push")
            return
        except subprocess.CalledProcessError as e:
            log.warning("Push failed, retrying: %s", (e.stderr or "").strip()[:200])
            git("pull", "--rebase")
    raise RuntimeError("Could not push saved state to GitHub.")
