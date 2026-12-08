"""Check that every DOI in the ledger resolves, and record where it points."""
import json, os, datetime, urllib.request, urllib.error
DOIS = [("10.66516/dsps1226","Crossref"),("10.66516/dpc0926","Crossref"),("10.66516/eper1226","Crossref"),
        ("10.66516/cdp1226","Crossref"),("10.66516/mald0926","Crossref"),
        ("10.17605/OSF.IO/W6Q4V","OSF"),("10.17605/OSF.IO/6N9ET","OSF"),("10.17605/OSF.IO/78Z6D","OSF"),
        ("10.17605/OSF.IO/6ZXN5","OSF"),("10.17605/OSF.IO/RZDCT","OSF"),("10.17605/OSF.IO/NA8UD","OSF"),
        ("10.17605/OSF.IO/YTQS8","OSF")]
UA = {"User-Agent": "symfield-research-archive/1.0 (+https://github.com/Symfield/symfield-research-archive)"}
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
rows = []
for doi, agency in DOIS:
    target, final, code = "", "", ""
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://doi.org/api/handles/{doi}", headers=UA), timeout=60) as r:
            j = json.loads(r.read())
        target = next((v["data"]["value"] for v in j.get("values", []) if v.get("type") == "URL"), "")
    except Exception as e:
        target = f"handle lookup failed: {e}"
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://doi.org/{doi}", headers=UA), timeout=60) as r:
            final, code = r.geturl(), r.status
    except urllib.error.HTTPError as e:
        final, code = e.url, e.code
    except Exception as e:
        final, code = str(e), "error"
    rows.append((doi, agency, target, final, code))
os.makedirs("verification", exist_ok=True)
with open("verification/doi-resolution.md", "w") as f:
    f.write(f"# DOI resolution check\n\nChecked {now} from a GitHub Actions runner.\n\n")
    f.write("| DOI | Agency | Registered URL (doi.org handle) | Final URL after redirects | HTTP status |\n|---|---|---|---|---|\n")
    for r in rows:
        f.write("| " + " | ".join(str(x) for x in r) + " |\n")
print(open("verification/doi-resolution.md").read())
