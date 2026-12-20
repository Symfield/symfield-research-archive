# Debris II: The Fate of Distinctions. Executability, Identifiability and Consequential Survival

| Field | Value |
|---|---|
| DOI | [https://doi.org/10.66516/dfd1226](https://doi.org/10.66516/dfd1226) |
| Registration agency | Crossref |
| Publisher | Symfield Research |
| Author | Nicole Flynn, [ORCID 0009-0002-9748-4680](https://orcid.org/0009-0002-9748-4680) |
| Original publication date | 2026-12-19 |
| DOI registered | 2026-12-20 |
| Canonical page | [https://symfield.ai/debris-ii-the-fate-of-distinctions/](https://symfield.ai/debris-ii-the-fate-of-distinctions/) |
| Companion to | [10.66516/dpc0926](https://doi.org/10.66516/dpc0926), Debris as Predictive Compression (Part I). Appendix A of this record is the Part I erratum. |

The canonical publication is the page on symfield.ai. Files here are archival copies.

## Files

- `source.md`: the publication's source file from the symfield.ai site, current as of 2026-12-20 (see Revision history). Equations are TeX between `$$` marks, rendered by KaTeX on the site.
- `reproducibility/Debris-01-10-GPT-Consolidated-Reproducibility.zip`: the consolidated GPT reproducibility record for Experiments 01 to 10 (11 independent GPT result archives and their common inputs), unchanged.
- `reproducibility/Claude-Debris-Finals-SNS01-to-Debris10.zip`: Claude's final result packages for SNS 01 through Debris 10 and the two frozen SNS protocols, unchanged.
- `reproducibility/SHA256SUMS`: SHA-256 of both outer archives.

## Hash check against the manuscript

Checked 2026-12-20 against the hashes printed in the paper (§10 and Appendix B).

- GPT consolidated archive: SHA-256 `5817faac…a079`, matches Appendix B. All 11 GPT result archive hashes listed in its `MANIFEST.sha256` match the Appendix B GPT column.
- Claude finals bundle: the outer zip (`cb1d3120…f879`) is a packaging wrapper and is not itself cited in the paper. Every inner result zip matches its Appendix B Claude counterpart hash: SNS 01, SNS 02, C-Calc 03, 04, 05, 06, 07, 08, 09, 10. This includes SNS 02, 04 and 05, which the paper first marked "reported by Claude"; those bytes are now present and verified, and the label was removed from those three rows on 2026-12-20.
- Not in either bundle: Claude's Experiment 01 package (`0355b9fb…b8ff`) and its reconciliation (`82f101f5…36a8`), and the three earlier archives cited in §10 (GPT reproducibility archive `ff11189f…e32d`, Claude consolidated archive `8b3e39bb…ba27`, Claude recomputation of the GPT perturbation record `6ec6d9a4…a9f6`). These remain cited by hash only.

## Revision history

| Date | Change |
|---|---|
| 2026-12-19 | Published (posted on symfield.ai 2026-12-20). |
| 2026-12-20 | DOI registered. Minor in-situ edit, same DOI: "(reported by Claude)" removed from the Appendix B hash labels for SNS 02, 04 and 05 after those archives were verified against the bundles here. The labels on Experiment 01 and its reconciliation remain. Homepage featured metadata added (slot 3, replacing Part I). No change to any result. |

## Licensing

The paper is CC BY 4.0. Symfield-authored code inside the archives is MIT. Third-party material keeps its own license: the wind-tunnel measurements are from Gamella, Peters and Bühlmann (2025), https://doi.org/10.1038/s42256-024-00964-x, and the Petri nets are unchanged public Model Checking Contest benchmark files (see Appendix B of the paper). See the repository's LICENSE.md.

## Suggested citation

Flynn, N. (2026). Debris II: The Fate of Distinctions. Executability, Identifiability and Consequential Survival. Symfield Research. https://doi.org/10.66516/dfd1226
