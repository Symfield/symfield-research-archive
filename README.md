# Symfield Research archive

A public archival record of publications by Nicole Flynn ([ORCID 0009-0002-9748-4680](https://orcid.org/0009-0002-9748-4680)) issued under Symfield Research.

**symfield.ai is the canonical publication destination for every Crossref DOI listed here.** Each DOI resolves to its page on symfield.ai. This repository keeps an independent, self-contained copy of each publication and its registration record so the work remains verifiable if a page moves or changes.

## Contents

- [`LEDGER.md`](LEDGER.md): the master publication ledger. Crossref DOIs (prefix 10.66516, publisher Symfield Research) and OSF preprint DOIs (prefix 10.17605) are listed in separate tables.
- `publications/10.66516-<suffix>/`: one folder per Crossref DOI, containing
  - `README.md`: DOI, original publication date, canonical URL, Wayback Machine snapshot, deposit details, revision history, computational artifacts and suggested citation;
  - `source.md`: the publication's source file as published, equations included;
  - `paper.html`: a standalone rendering with equations as MathML and no external dependencies;
  - `crossref-metadata.json`: the registered record from the Crossref REST API.
- `osf/<GUID>/`: one folder per OSF DOI, containing the original files exactly as stored on OSF (every stored version), the OSF and DataCite metadata records, and a record page with identifiers, dates, license and version history.
- `verification/`: DOI resolution checks and the results of the last archive run.
- `tools/` and `.github/workflows/archive-sync.yml`: the scripts that retrieve Crossref, DataCite and OSF records and check DOI resolution. Re-run from the Actions tab.

## Scope

Only material already published on symfield.ai is included. Drafts, unpublished research, credentials and private correspondence are excluded. Computational material that has not been published (for example the Debris reproducibility bundle) is noted but not included.

OSF materials are preserved as unaltered copies. Their registered landing pages remain on osf.io and their OSF licenses are unchanged.

## Preservation

- Each canonical page is captured in the Internet Archive Wayback Machine; snapshot URLs are in the ledger.
- This repository is public. GitHub selects public repositories for its long-term Archive Program (the Arctic Code Vault and partner archives) by its own criteria; there is no opt-in setting, and inclusion is not guaranteed. Public visibility is what makes the repository eligible. The [Software Heritage](https://www.softwareheritage.org/) archive also crawls public GitHub repositories, and a capture can be requested at archive.softwareheritage.org/save.

## License

This repository uses several licenses, not one. Published papers are CC BY 4.0, Symfield's own code is MIT, and OSF materials keep the licenses they were published under. See [LICENSE.md](LICENSE.md).

## Citing

Cite the DOI, not this repository. Suggested citations are in each publication folder and in the ledger.
