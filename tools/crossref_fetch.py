"""Save the public Crossref REST API record for each Symfield Research DOI once indexed."""
import json, os, urllib.request, urllib.error
SUFFIXES = ["dsps1226", "dpc0926", "eper1226", "cdp1226", "mald0926"]
UA = {"User-Agent": "symfield-research-archive/1.0 (+https://github.com/Symfield/symfield-research-archive)"}
status = {}
for s in SUFFIXES:
    path = f"publications/10.66516-{s}/crossref-metadata.json"
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://api.crossref.org/works/10.66516/{s}", headers=UA), timeout=60) as r:
            data = json.loads(r.read())
        json.dump(data, open(path, "w"), indent=2, ensure_ascii=False)
        status[s] = "saved"
    except urllib.error.HTTPError as e:
        status[s] = f"not indexed (HTTP {e.code})" + ("; earlier copy kept" if os.path.exists(path) else "")
os.makedirs("verification", exist_ok=True)
json.dump(status, open("verification/crossref-fetch-status.json", "w"), indent=2)
print(status)
