# Verification

- `doi-resolution.md`: every DOI in the ledger checked against the doi.org handle server, plus the final URL after redirects. Produced by `tools/check_dois.py`.
- `crossref-fetch-status.json`, `osf-fetch-summary.json`: results of the last archive-sync run.

Note on the Crossref rows: the doi.org handle for each 10.66516 DOI points to the correct symfield.ai page. The HTTP 403 in the last column is symfield.ai's bot protection refusing the GitHub Actions runner, not a broken DOI. The same DOIs were opened in a browser on 2026-12-08 and each resolved to its page (see the Wayback captures in the ledger).
