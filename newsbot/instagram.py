"""Instagram API with Instagram Login: publish one image post, refresh the token."""
import base64
import time

import requests

HOST = "https://graph.instagram.com"


class InstagramError(RuntimeError):
    pass


def _ok(resp):
    try:
        data = resp.json()
    except ValueError:
        data = {"raw": resp.text[:300]}
    if resp.status_code >= 400 or "error" in data:
        raise InstagramError(f"HTTP {resp.status_code}: {str(data)[:500]}")
    return data


def wait_until_public(url, tries=12, delay=5):
    """Instagram downloads the image from this URL, so make sure it is live first."""
    for _ in range(tries):
        try:
            r = requests.head(url, timeout=15, allow_redirects=True)
            if r.status_code == 200 and r.headers.get("content-type", "").startswith("image/"):
                return
        except requests.RequestException:
            pass
        time.sleep(delay)
    raise InstagramError(f"Image is not publicly reachable: {url}")


def publish_image(cfg, image_url, caption, alt_text=""):
    auth = {"Authorization": f"Bearer {cfg.ig_token}"}
    base = f"{HOST}/{cfg.graph_version}"
    # 1. Create a media container
    payload = {"image_url": image_url, "caption": caption}
    if alt_text:
        payload["alt_text"] = alt_text
    container = _ok(requests.post(f"{base}/{cfg.ig_user_id}/media", headers=auth, data=payload, timeout=60))["id"]
    # 2. Wait until Instagram has processed it
    for _ in range(20):
        status = _ok(requests.get(f"{base}/{container}", headers=auth,
                                  params={"fields": "status_code"}, timeout=30)).get("status_code")
        if status == "FINISHED":
            break
        if status in ("ERROR", "EXPIRED"):
            raise InstagramError(f"Container {container} status {status}")
        time.sleep(3)
    else:
        raise InstagramError(f"Container {container} was not ready in time")
    # 3. Publish it
    return _ok(requests.post(f"{base}/{cfg.ig_user_id}/media_publish", headers=auth,
                             data={"creation_id": container}, timeout=60))["id"]


def whoami(cfg):
    return _ok(requests.get(f"{HOST}/{cfg.graph_version}/me", headers={"Authorization": f"Bearer {cfg.ig_token}"},
                            params={"fields": "user_id,username,account_type"}, timeout=30))


def refresh_token(token):
    """Long-lived tokens last 60 days; refreshing an unexpired one gives another 60."""
    data = _ok(requests.get(f"{HOST}/refresh_access_token",
                            params={"grant_type": "ig_refresh_token", "access_token": token}, timeout=30))
    return data["access_token"]


def save_github_secret(repo, name, value, pat):
    """Store the refreshed token back into the repo's Actions secrets (needs a GH_PAT secret)."""
    from nacl import encoding, public

    h = {"Authorization": f"Bearer {pat}", "Accept": "application/vnd.github+json",
         "X-GitHub-Api-Version": "2022-11-28"}
    api = f"https://api.github.com/repos/{repo}/actions/secrets"
    r = requests.get(f"{api}/public-key", headers=h, timeout=30)
    r.raise_for_status()
    key = r.json()
    box = public.SealedBox(public.PublicKey(key["key"].encode(), encoding.Base64Encoder()))
    encrypted = base64.b64encode(box.encrypt(value.encode())).decode()
    r = requests.put(f"{api}/{name}", headers=h, json={"encrypted_value": encrypted, "key_id": key["key_id"]}, timeout=30)
    r.raise_for_status()
