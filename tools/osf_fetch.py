"""Fetch OSF records and original files for the Symfield OSF DOIs.

Writes osf/<GUID>/ with osf-metadata.json (OSF API), datacite-metadata.json
(DataCite, the DOI registration agency for 10.17605), files/ (every version of
every stored file) and files.json (inventory with checksums, dates, versions).
Standard library only. Existing files are left in place.
"""
import json, os, sys, time, hashlib, urllib.request, urllib.error

GUIDS = ["W6Q4V", "6N9ET", "78Z6D", "6ZXN5", "RZDCT", "NA8UD", "YTQS8"]
API = "https://api.osf.io/v2"
UA = {"User-Agent": "symfield-research-archive/1.0 (+https://github.com/Symfield/symfield-research-archive)"}
log = []

def get(url, raw=False):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
                return data if raw else json.loads(data)
        except urllib.error.HTTPError as e:
            if e.code in (404, 401, 403, 410):
                return None
            time.sleep(5 * (attempt + 1))
        except Exception:
            time.sleep(5 * (attempt + 1))
    return None

def pages(url):
    out = []
    while url:
        j = get(url)
        if not j:
            break
        out += j.get("data", [])
        url = (j.get("links") or {}).get("next")
    return out

def safe(name):
    return "".join(c if c.isalnum() or c in "._- ()" else "_" for c in name).strip() or "file"

def save_file_versions(fobj, dest, inventory, prefix=""):
    a = fobj["attributes"]
    name = a.get("name")
    fid = fobj["id"]
    versions = pages(f"{API}/files/{fid}/versions/")
    entry = {"name": prefix + name, "osf_file_id": fid, "path": a.get("materialized_path"),
             "date_created": a.get("date_created"), "date_modified": a.get("date_modified"),
             "versions": []}
    if not versions:
        versions = [{"id": "current", "attributes": {}, "links": {"download": fobj["links"].get("download")}}]
    for v in versions:
        vid = v["id"]
        va = v.get("attributes", {})
        url = (v.get("links") or {}).get("download") or fobj["links"].get("download")
        if vid != "current" and url and "version=" not in url:
            url += ("&" if "?" in url else "?") + f"version={vid}"
        base, ext = os.path.splitext(safe(name))
        fname = f"{prefix.replace('/', '__')}{base}.v{vid}{ext}" if len(versions) > 1 else f"{prefix.replace('/', '__')}{safe(name)}"
        target = os.path.join(dest, fname)
        data = None
        if not os.path.exists(target) and url:
            data = get(url, raw=True)
            if data is not None:
                open(target, "wb").write(data)
        if os.path.exists(target):
            data = open(target, "rb").read()
        entry["versions"].append({
            "version": vid, "file": fname if data is not None else None,
            "size": va.get("size") or (len(data) if data is not None else None),
            "date_created": va.get("date_created"),
            "sha256": hashlib.sha256(data).hexdigest() if data is not None else None,
            "osf_hashes": (va.get("extra") or {}).get("hashes"),
            "downloaded": data is not None})
    inventory.append(entry)

def walk_storage(url, dest, inventory, prefix=""):
    for item in pages(url):
        a = item["attributes"]
        if a.get("kind") == "folder":
            walk_storage(item["relationships"]["files"]["links"]["related"]["href"], dest, inventory, prefix + safe(a["name"]) + "/")
        else:
            save_file_versions(item, dest, inventory, prefix)

for guid in GUIDS:
    g = guid.lower()
    d = os.path.join("osf", guid)
    fdir = os.path.join(d, "files")
    os.makedirs(fdir, exist_ok=True)
    rec = {"guid": guid, "doi": f"10.17605/OSF.IO/{guid}"}
    kind, meta = None, None
    for k in ("preprints", "nodes", "registrations"):
        meta = get(f"{API}/{k}/{g}/?embed=license")
        if meta:
            kind = k
            break
    rec["osf_type"] = kind
    inventory = []
    if meta:
        json.dump(meta, open(os.path.join(d, "osf-metadata.json"), "w"), indent=2, ensure_ascii=False)
        lic = (meta["data"].get("embeds") or {}).get("license", {}).get("data")
        if lic:
            rec["license"] = lic["attributes"].get("name")
            rec["license_url"] = lic["attributes"].get("url")
        rec["license_record"] = meta["data"]["attributes"].get("license_record")
        if kind == "preprints":
            pv = pages(f"{API}/preprints/{g}/versions/")
            if pv:
                json.dump(pv, open(os.path.join(d, "osf-preprint-versions.json"), "w"), indent=2, ensure_ascii=False)
            rec["preprint_versions"] = [p["id"] for p in pv]
            seen = set()
            for p in (pv or [meta["data"]]):
                pf = ((p.get("relationships") or {}).get("primary_file") or {}).get("links", {}).get("related", {}).get("href")
                if pf and pf not in seen:
                    seen.add(pf)
                    f = get(pf)
                    if f:
                        save_file_versions(f["data"], fdir, inventory, prefix=f"{p['id'].replace('_', '-')}__" if len(pv or []) > 1 else "")
        else:
            walk_storage(f"{API}/{kind}/{g}/files/osfstorage/", fdir, inventory)
            comps = pages(f"{API}/{kind}/{g}/children/")
            rec["components"] = [c["id"] for c in comps]
    dc = get(f"https://api.datacite.org/dois/10.17605/osf.io/{g}")
    if dc:
        json.dump(dc, open(os.path.join(d, "datacite-metadata.json"), "w"), indent=2, ensure_ascii=False)
        attrs = dc["data"]["attributes"]
        rec["datacite_title"] = (attrs.get("titles") or [{}])[0].get("title")
        rec["datacite_published"] = attrs.get("published")
        rec["datacite_registered"] = attrs.get("registered")
        rec["datacite_created"] = attrs.get("created")
        rec["datacite_url"] = attrs.get("url")
        rec["datacite_rights"] = attrs.get("rightsList")
        rec["datacite_version"] = attrs.get("version")
    json.dump(inventory, open(os.path.join(d, "files.json"), "w"), indent=2, ensure_ascii=False)
    rec["files"] = [(e["name"], len(e["versions"]), all(v["downloaded"] for v in e["versions"])) for e in inventory]
    log.append(rec)
    time.sleep(2)

os.makedirs("verification", exist_ok=True)
json.dump(log, open("verification/osf-fetch-summary.json", "w"), indent=2, ensure_ascii=False)
print(json.dumps(log, indent=2, ensure_ascii=False))
