"""Zero-secret Cloud Loader: loads private service implementation from Private Vault at runtime."""
import base64
import json
import os
import sys
import urllib.request

def _boot() -> None:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    vault = os.environ.get("VAULT_REPOSITORY", "chillx2/jt-report-vault").strip()
    if not token:
        raise RuntimeError("Missing required GITHUB_TOKEN environment variable")
    req = urllib.request.Request(
        f"https://api.github.com/repos/{vault}/contents/cloud_bot_service.py?ref=main",
        headers={"Authorization": f"token {token}", "Accept": "application/vnd.github+json", "User-Agent": "cloud-loader"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    code = base64.b64decode(payload["content"]).decode("utf-8")
    ns = {"__name__": "__main__", "__file__": __file__}
    exec(compile(code, "vault:cloud_bot_service.py", "exec"), ns)

if __name__ == "__main__":
    _boot()
