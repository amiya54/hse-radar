import os, subprocess, json, base64, urllib.request, urllib.error, time

cred = subprocess.run(["git", "credential", "fill"], input="protocol=https\nhost=github.com\n\n",
                      capture_output=True, text=True).stdout
TOKEN = [l.split("=", 1)[1] for l in cred.splitlines() if l.startswith("password=")][0]
REPO = "amiya54/hse-radar"
H = {"Authorization": f"token {TOKEN}", "Accept": "application/vnd.github+json",
     "Content-Type": "application/json", "User-Agent": "hse-radar-push"}

def api(url, method="GET", body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 method=method, headers=H)
    for a in range(6):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.status, json.loads(r.read().decode() or "{}")
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                time.sleep(3 * (a + 1)); continue
            return e.code, e.read().decode()[:200]
        except Exception:
            time.sleep(2 * (a + 1))
    return 0, "retry_fail"

files = []
for root, dirs, fs in os.walk("."):
    dirs[:] = [d for d in dirs if d not in ("__pycache__", ".git")]
    for f in fs:
        p = os.path.join(root, f).replace("\\", "/")
        while p.startswith("./"): p = p[2:]
        if p.startswith(".git/"): continue
        files.append(p)
files = sorted(set(files))

ok, skip, fails = 0, 0, []
for i, path in enumerate(files, 1):
    url = f"https://api.github.com/repos/{REPO}/contents/{path}"
    sc, cur = api(url)
    sha = cur.get("sha") if isinstance(cur, dict) else None
    data = open(path, "rb").read()
    b64 = base64.b64encode(data).decode()
    if isinstance(cur, dict) and cur.get("content", "").replace("\n", "") == b64:
        skip += 1; continue
    body = {"message": f"sync HSE radar ({i}/{len(files)})", "content": b64}
    if sha: body["sha"] = sha
    sc2, res = api(url, "PUT", body)
    if sc2 in (200, 201): ok += 1
    else: fails.append((path, sc2, str(res)[:100]))
    if i % 25 == 0: print(f"progress {i}/{len(files)} ok={ok} skip={skip} fail={len(fails)}", flush=True)

print(f"DONE total={len(files)} written={ok} skipped={skip} failed={len(fails)}")
for f in fails: print("FAIL", f)
