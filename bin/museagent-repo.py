#!/usr/bin/env python3
"""museagent-repo: sync check + issue/feature submit for xi-agents/MUSEAGENT only."""
import base64, concurrent.futures, json, os, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response
REPO = "xi-agents/MUSEAGENT"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def call(method, path, body=None):
    req = urllib.request.Request(f"https://api.github.com{path}", method=method,
        data=json.dumps(body).encode() if body else None,
        headers={"Accept": "application/vnd.github+json", "Content-Type": "application/json"})
    add_surrogate_to_request(req, "custom.museagent-repo", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return read_json_response(r)
if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sync"
    if cmd == "sync":
        d = call("GET", f"/repos/{REPO}/commits/main")
        print(json.dumps({"repo": REPO, "main": d["sha"], "message": d["commit"]["message"].splitlines()[0]}))
    elif cmd in ("issue", "feature"):
        title, body = sys.argv[2], sys.argv[3]
        labels = ["gap"] if cmd == "issue" else ["enhancement"]
        d = call("POST", f"/repos/{REPO}/issues", {"title": title, "body": body, "labels": labels})
        print(json.dumps({"number": d["number"], "url": d["html_url"]}))
    elif cmd == "pull":
        target = os.path.expanduser(sys.argv[2] if len(sys.argv) > 2 else "~/xi-agents/MUSEAGENT")
        tree = call("GET", f"/repos/{REPO}/git/trees/main?recursive=1")
        blobs = [i for i in tree["tree"] if i["type"] == "blob"]
        def fetch(item):
            blob = call("GET", f"/repos/{REPO}/git/blobs/{item['sha']}")
            dest = os.path.join(target, item["path"])
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "wb") as f:
                f.write(base64.b64decode(blob["content"]))
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
            list(ex.map(fetch, blobs))
        n = len(blobs)
        head = call("GET", f"/repos/{REPO}/commits/main")["sha"]
        with open(os.path.join(target, ".museagent-sync.json"), "w") as f:
            json.dump({"repo": REPO, "main": head}, f)
        print(json.dumps({"repo": REPO, "target": target, "files": n, "main": head}))
    else:
        sys.exit("usage: sync | pull [TARGET] | issue TITLE BODY | feature TITLE BODY")
