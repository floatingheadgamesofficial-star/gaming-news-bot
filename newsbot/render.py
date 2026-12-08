"""Turn posts into 1080x1350 JPEGs with the HTML template and a headless browser."""
import os
import subprocess
import sys

from playwright.sync_api import sync_playwright

from .core import ROOT, log

TEMPLATE = ROOT / "templates" / "post.html"
# One accent per rank, so the five posts of a day look like a set.
ACCENTS = ["#FF6B3D", "#3DD8FF", "#FFC83D", "#FF5FA2", "#7BEA8F"]


def _launch(p):
    try:
        return p.chromium.launch()
    except Exception as e:
        if "playwright install" not in str(e) and "Executable doesn't exist" not in str(e):
            raise
        log.info("Installing the Chromium browser for rendering (first run only)…")
        cmd = [sys.executable, "-m", "playwright", "install", "chromium"]
        if os.environ.get("GITHUB_ACTIONS") == "true":
            cmd.append("--with-deps")
        subprocess.run(cmd, check=True)
        return p.chromium.launch()


def render(posts, out_dir, brand, handle, date_label):
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    with sync_playwright() as p:
        browser = _launch(p)
        page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for post in posts:
            page.goto(TEMPLATE.as_uri())
            page.evaluate("d => window.renderPost(d)", {
                "rank": post["rank"], "tag": post["tag"], "headline": post["headline"],
                "summary": post["summary"], "source": post["source"], "brand": brand,
                "handle": handle, "date": date_label,
                "accent": ACCENTS[(post["rank"] - 1) % len(ACCENTS)],
            })
            path = out_dir / f"{post['rank']}.jpg"
            page.screenshot(path=str(path), type="jpeg", quality=90)
            paths.append(path)
        browser.close()
    return paths
