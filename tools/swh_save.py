"""Ask Software Heritage to archive this repository and record the result.

Uses the public Save Code Now API (no account needed, rate limited).
Software Heritage deduplicates, so repeat requests are harmless.
"""
import json, os, urllib.request, urllib.error
ORIGIN = "https://github.com/Symfield/symfield-research-archive"
API = "https://archive.softwareheritage.org/api/1"
UA = {"User-Agent": "symfield-research-archive/1.0", "Accept": "application/json"}
out = {"origin": ORIGIN}
def call(url, method="GET"):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA, method=method), timeout=60) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, (e.read() or b"").decode(errors="replace")[:500]
out["save_request"] = call(f"{API}/origin/save/git/url/{ORIGIN}/", "POST")
out["visits"] = call(f"{API}/origin/{ORIGIN}/visit/latest/")
os.makedirs("verification", exist_ok=True)
json.dump(out, open("verification/software-heritage.json", "w"), indent=2)
print(json.dumps(out, indent=2))
