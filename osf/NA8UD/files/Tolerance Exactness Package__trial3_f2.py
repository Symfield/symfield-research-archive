"""
Appendix E, Trial 3, rerun over F2.

Claim under test: the collapse d(h, B1) = 0 for dim B1 > 0 (V2 Appendix E,
Trial 3) is an artifact of REAL coefficients (continuum boundary subspace),
and disappears over F2 (finite boundary subspace) — while probe-sensitivity
(Prop 5) survives. If true, the additive drift over F2 occupies the
boundary-sensitive AND probe-sensitive intersection that E.6 reports as
unoccupied.

Setup mirrors E.3/E.4: 12 points on a circle of radius 10, Gaussian radial
noise sd 0.15, seed 7; Vietoris-Rips complex; Probe A = Euclidean edge
length; Probe B = same, x8 on upper-arc edges (midpoint y > 3).
(Noise draws may differ from the original run's RNG convention; the claim
is qualitative — nonzero, probe-dependent distances with dim B1 > 0 — and
does not depend on reproducing the exact complex sizes.)
"""

import numpy as np
from itertools import combinations
from robust_test import nullspace2, colspace2, enum_span, to_masks

rng = np.random.default_rng(7)
theta = 2 * np.pi * np.arange(12) / 12
rad = 10 + 0.15 * rng.standard_normal(12)
pts = np.c_[rad * np.cos(theta), rad * np.sin(theta)]
D = np.linalg.norm(pts[:, None] - pts[None, :], axis=2)

def build(radius):
    edges = [(i, j) for i, j in combinations(range(12), 2) if D[i, j] <= radius]
    eidx = {e: k for k, e in enumerate(edges)}
    tris = [t for t in combinations(range(12), 3)
            if all(D[a, b] <= radius for a, b in combinations(t, 2))]
    d1 = np.zeros((12, len(edges)), np.uint8)
    for k, (i, j) in enumerate(edges):
        d1[i, k] = d1[j, k] = 1
    d2 = np.zeros((len(edges), len(tris)), np.uint8)
    for k, t in enumerate(tris):
        a, b, c = sorted(t)
        for e in [(a, b), (a, c), (b, c)]:
            d2[eidx[e], k] = 1
    return edges, tris, d1, d2

print(f"{'radius':<8}{'|E|':<5}{'|T|':<5}{'dimZ':<6}{'dimB':<6}{'beta1':<6}")
chosen = None
for radius in [6.0, 10.0, 14.0, 17.0]:
    edges, tris, d1, d2 = build(radius)
    Z, B = nullspace2(d1), colspace2(d2)
    beta = Z.shape[0] - B.shape[0]
    print(f"{radius:<8}{len(edges):<5}{len(tris):<5}{Z.shape[0]:<6}"
          f"{B.shape[0]:<6}{beta:<6}")
    if beta == 1 and B.shape[0] > 0 and Z.shape[0] <= 16 and chosen is None:
        chosen = (radius, edges, tris, d1, d2, Z, B)

radius, edges, tris, d1, d2, Z, B = chosen
print(f"\nAnalysis radius: {radius} (dim B1 = {B.shape[0]} > 0 — "
      f"the regime where the real-coefficient diagnostic collapsed to 0.00)\n")

lengths = np.array([D[i, j] for (i, j) in edges])
mid_y = np.array([(pts[i, 1] + pts[j, 1]) / 2 for (i, j) in edges])
wA = lengths
wB = lengths * np.where(mid_y > 3, 8.0, 1.0)

Zel = enum_span(Z, len(edges))
Bel = enum_span(B, len(edges))
Bmasks = set(to_masks(Bel).tolist())
nontrivial = ~np.isin(to_masks(Zel), list(Bmasks))
print(f"cycles enumerated: {len(Zel)}; boundaries: {len(Bel)}; "
      f"nontrivial-class representatives: {nontrivial.sum()}")

# the geometric ring loop (consecutive-neighbor edges), the analogue of h
loop = np.zeros(len(edges), np.uint8)
for i in range(12):
    e = tuple(sorted((i, (i + 1) % 12)))
    loop[edges.index(e)] = 1
assert not (d1 @ loop % 2).any(), "loop is not a cycle?"
in_B = int(to_masks(loop[None, :])[0]) in Bmasks
print(f"geometric ring loop h: is a cycle, nontrivial class: {not in_B}\n")

print(f"{'probe':<7}{'d(h,B1)':<12}{'min d nontriv':<15}"
      f"{'median':<10}{'max (tau*)':<12}")
res = {}
for name, w in [('A', wA), ('B', wB)]:
    Zv = Zel.astype(float) @ w
    Bv = np.sort(Bel.astype(float) @ w)
    idx = np.searchsorted(Bv, Zv)
    lo = np.abs(Zv - Bv[np.clip(idx - 1, 0, len(Bv) - 1)])
    hi = np.abs(Zv - Bv[np.clip(idx, 0, len(Bv) - 1)])
    dd = np.minimum(lo, hi)
    hval = float(loop @ w)
    hidx = np.searchsorted(Bv, hval)
    dh = min(abs(hval - Bv[max(hidx - 1, 0)]),
             abs(hval - Bv[min(hidx, len(Bv) - 1)]))
    dn = dd[nontrivial]
    res[name] = (dh, dn)
    print(f"{name:<7}{dh:<12.4f}{dn.min():<15.4f}"
          f"{np.median(dn):<10.4f}{dn.max():<12.4f}")

dhA, dnA = res['A']
dhB, dnB = res['B']
print("\nVERDICT")
print(f"  collapse absent: all nontrivial distances > 0 under both probes: "
      f"{bool((dnA > 1e-9).all() and (dnB > 1e-9).all())}")
print(f"  probe-sensitive: d(h,B1) differs A vs B "
      f"({dhA:.3f} vs {dhB:.3f}): {abs(dhA - dhB) > 1e-6}")
print(f"  non-trivial rescale (dB/dA != wB/wA pattern): ratio "
      f"{dhB / dhA:.3f} vs naive global x8")
print(f"  boundary machinery active: d(h,B1) < Delta(h) "
      f"(nearest boundary is NOT the zero chain): "
      f"A: {dhA < float(loop @ wA) - 1e-9}, "
      f"B: {dhB < float(loop @ wB) - 1e-9}")
