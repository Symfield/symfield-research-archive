# Tolerance-Modified Exactness — Verification Scripts

Companion code for **"The Dimensional Dymaxion V3: Tolerance-Modified Exactness
and a Drift Diagnostic on Finite Chain Complexes"** and its technical note
**"Tolerance-Modified Exactness: Corrected Definitions, Verified Propositions,
Stability, and Separation from Persistent Homology."**

Every numerical claim in those documents is produced by one of the scripts
below. All scripts use fixed random seeds, so runs are **deterministic**: your
output should match the expected values to the printed precision on any
platform. If it does not, something is wrong — please report it.

## Setup

```
pip install -r requirements.txt
```

Requires Python 3.10+. `robust_test.py` must be in the same directory as the
other scripts (they import its F2 linear algebra).

## Scripts, the claims they back, and expected key outputs

| Script | Claim backed | Expected key output |
|---|---|---|
| `tolerance_exactness.py` | Propositions 1–5 verified on five designed complexes; naive span definition of loss dimension overcounts (Lbar vs span = 1 vs 2 on hollow∨filled) | all Prop columns `True`; hollow∨filled row shows `Lbar(0)=1, naive-span(0)=2` |
| `persistence_comparison.py` | Separation theorem counterexample: identical H1 barcodes `[(4,6),(5,inf)]`, different tau* | `sum: tau* = 8.000000` (A) vs `13.900000` (B); `Delta_max` admissible = `False` |
| `robust_test.py` | 152-instance stress battery (incl. Csaszar torus); 1-Lipschitz stability (max observed ratio 0.9868); generic separation (110/111 barcode-preserving jitters moved tau*) | `T1..T5: 152/152 pass`; `max ratio = 0.9868`; `T6: 110/111` |
| `trial3_f2.py` | Appendix E Trial 5: over F2, additive drift is simultaneously boundary- and probe-sensitive (dim B1 = 7, d(h,B1) = 0.9150 vs 0.1951) | `probe A d(h,B1)=0.9150`, `probe B d(h,B1)=0.1951`, collapse absent = `True` |
| `void_reading.py` | **Confounded first attempt** (kept for the record): probes changed the barcode too, so the tau* difference proved nothing. Motivated Gate 1's design | verdict: `No separation isolated on this instance.` |
| `void_reading_gate1.py` | Gate 1: on a real Delaunay void, barcode-preserving jitter (all 17 bars identical to 9 decimals) still moves tau* (6.15133 → 7.68713) | `barcode identical: True`; `tau* moved: True` |
| `gate2_forward_model.py` | Gate 2: a physically motivated grazing-angle probe **disturbs** the barcode (essential bar shift 0.6338), so persistence already registers this probe-dependence | verdict `(a/c)`; ratio `0.370` |
| `tau_persistence_regression.py` | Non-surrogacy: barcode summaries predict beta_1 at R²≈0.905 but tau* at only R²≈0.588, collapsing to R²≈−0.02 with beta_1 fixed | control section: `R^2 = -0.022` |
| `converse_test.py` | **SUPERSEDED** — invalid controlled sweep and overclaiming verdict; see the status header in the file. Replaced by `tau_persistence_regression.py` | (do not cite its printed verdict) |

## What is proven vs. evidenced

- **Proven (proofs in the papers):** Propositions 1–5; 1-Lipschitz stability of
  tau* for sum drifts; the separation theorem (tau* is not a function of the
  ordinary H1 persistence barcode).
- **Computational evidence (not proofs):** genericity of the separation;
  Gate 1 on a real mesh; the non-surrogacy regression. Each is a finite,
  seeded, reproducible experiment — the table above tells you exactly what to
  expect.
- **Negative results, reported as obtained:** the Gate 2 forward model
  (realistic sensor probes disturb the barcode) and the superseded converse
  test. Superseded or failed experiments are retained with status headers
  because the correction trail is part of the verification record.

## License

MIT.
