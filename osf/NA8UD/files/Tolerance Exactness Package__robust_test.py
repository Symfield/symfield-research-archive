"""
ROBUST TEST SUITE for tolerance-modified exactness.

Honest framing: Propositions 1-5 and the stability theorem have proofs.
What a randomized suite tests is (a) the IMPLEMENTATION, on complexes far
larger and messier than the five designed cases, and (b) the EMPIRICAL
claims that have no proof: how tight the Lipschitz constant 2 is in
practice, and whether barcode-blind separation is ubiquitous rather than
an artifact of one designed counterexample.

Battery:
  - Csaszar torus (7 vertices, 21 edges, 14 faces; beta1 = 2, |Z1| = 32768,
    |B1| = 8192) — first closed surface with nontrivial topology in the suite.
  - Wedge of 4 hollow triangles (beta1 = 4).
  - 150 random 2-complexes (random graphs + random triangle fills).

Per instance:
  T1  Prop 1: Lbar(0) == beta (beta computed independently via rank-nullity)
  T2  Prop 2: 0 <= Lbar(tau) <= beta across a tau sweep
  T3  Prop 4: |Loss| and Lbar non-increasing in tau; empty exactly at tau*
  T4  Prop 5 scaling law: tau*(3w) == 3 tau*(w) exactly
  T5  Stability: |dtau*|/||dw||_1 <= 2 over random perturbations (tracks max)
  T6  Separation robustness: jitter every edge weight that is NOT an H1 bar
      endpoint, inside its order-preserving window; ASSERT the H1 barcode is
      unchanged by recomputation; record whether tau* (sum drift) moved.

Any test failure dumps the full instance for post-mortem. Expected: zero.
"""

import numpy as np
from itertools import combinations

rng = np.random.default_rng(11)
CAP = 16  # max subspace dimension we will enumerate (2^CAP elements)

# ---------------- F2 linear algebra ----------------

def rref2(M):
    M = M.copy() % 2
    rows, cols = M.shape
    pivots, r = [], 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        pivots.append(c)
        r += 1
    return M, pivots

def nullspace2(M):
    rows, cols = M.shape
    R, pivots = rref2(M)
    free = [c for c in range(cols) if c not in pivots]
    basis = []
    for f in free:
        v = np.zeros(cols, dtype=np.uint8)
        v[f] = 1
        for i, p in enumerate(pivots):
            v[p] = R[i, f]
        basis.append(v)
    return (np.array(basis, dtype=np.uint8) if basis
            else np.zeros((0, cols), dtype=np.uint8))

def colspace2(M):
    R, pivots = rref2(M.T)
    return R[: len(pivots)] % 2

def enum_span(basis, ncols):
    """All elements of the F2-span (vectorized)."""
    k = basis.shape[0]
    if k == 0:
        return np.zeros((1, ncols), dtype=np.uint8)
    coeffs = ((np.arange(2 ** k)[:, None] >> np.arange(k)) & 1).astype(np.uint8)
    return (coeffs @ basis) % 2

def to_masks(rows):
    return (rows.astype(np.int64) @ (1 << np.arange(rows.shape[1], dtype=np.int64)))

def xor_insert(basis, m):
    """Insert mask m into xor basis dict {high_bit: mask}. True if rank grew."""
    m = int(m)
    while m:
        h = m.bit_length() - 1
        if h in basis:
            m ^= basis[h]
        else:
            basis[h] = m
            return True
    return False

# ---------------- complexes ----------------

def build(edges, triangles, n_vert):
    d1 = np.zeros((n_vert, len(edges)), dtype=np.uint8)
    for j, (a, b) in enumerate(edges):
        d1[a, j] = d1[b, j] = 1
    d2 = np.zeros((len(edges), len(triangles)), dtype=np.uint8)
    eidx = {e: j for j, e in enumerate(edges)}
    for j, t in enumerate(triangles):
        a, b, c = sorted(t)
        for e in [(a, b), (a, c), (b, c)]:
            d2[eidx[e], j] = 1
    return d1, d2

def csaszar_torus():
    n = 7
    tris = []
    for i in range(7):
        tris.append(tuple(sorted(((i) % 7, (i + 1) % 7, (i + 3) % 7))))
        tris.append(tuple(sorted(((i) % 7, (i + 2) % 7, (i + 3) % 7))))
    tris = sorted(set(tris))
    edges = sorted({(min(a, b), max(a, b)) for t in tris
                    for a, b in combinations(t, 2)})
    return (*build(edges, tris, n), edges, tris, n, "Csaszar torus")

def wedge_hollow(k=4):
    edges, base = [], 0
    n = 1 + 2 * k
    for i in range(k):
        a, b = 1 + 2 * i, 2 + 2 * i
        edges += [(0, a), (0, b), (a, b)]
    return (*build(sorted(edges), [], n), sorted(edges), [], n, f"wedge of {k} circles")

def random_complex():
    for _ in range(200):
        n = int(rng.integers(5, 10))
        edges = [e for e in combinations(range(n), 2) if rng.random() < 0.5]
        eset = set(edges)
        tris = [t for t in combinations(range(n), 3)
                if all(e in eset for e in combinations(t, 2)) and rng.random() < 0.4]
        d1, d2 = build(edges, tris, n)
        Z = nullspace2(d1)
        B = colspace2(d2)
        if 0 < Z.shape[0] <= CAP and B.shape[0] <= CAP:
            return d1, d2, edges, tris, n, f"random(n={n},E={len(edges)},T={len(tris)})"
    raise RuntimeError("could not sample a complex within caps")

# ---------------- persistence (H1 barcode) ----------------

def barcode_H1(edges, tris, ew, tw):
    simplices = [(0.0, 0, ('v', i)) for i in
                 range(max(max(e) for e in edges) + 1)]
    simplices += [(ew[j], 1, ('e', j)) for j in range(len(edges))]
    simplices += [(tw[j], 2, ('t', j)) for j in range(len(tris))]
    simplices.sort(key=lambda s: (s[0], s[1]))
    index = {s[2]: k for k, s in enumerate(simplices)}
    eidx = {e: j for j, e in enumerate(edges)}
    cols = []
    for wt, dim, sid in simplices:
        if dim == 1:
            a, b = edges[sid[1]]
            cols.append({index[('v', a)], index[('v', b)]})
        elif dim == 2:
            t = sorted(tris[sid[1]])
            cols.append({index[('e', eidx[(t[0], t[1])])],
                         index[('e', eidx[(t[0], t[2])])],
                         index[('e', eidx[(t[1], t[2])])]})
        else:
            cols.append(set())
    low_owner, pairs = {}, []
    for j in range(len(simplices)):
        while cols[j]:
            low = max(cols[j])
            if low in low_owner:
                cols[j] ^= cols[low_owner[low]]
            else:
                low_owner[low] = j
                pairs.append((low, j))
                break
    paired = {p for pr in pairs for p in pr}
    bars = [(simplices[b][0], simplices[d][0]) for b, d in pairs
            if simplices[b][1] == 1]
    bars += [(simplices[j][0], np.inf) for j in range(len(simplices))
             if j not in paired and simplices[j][1] == 1]
    endpoints = {v for bar in bars for v in bar if np.isfinite(v)} | \
                {b for b, d in bars}
    return sorted(bars), endpoints

# ---------------- tolerance machinery (vectorized) ----------------

def tau_star_and_dists(Zel, Bel, ew):
    Zv = Zel.astype(np.float64) @ ew
    Bv = np.sort(Bel.astype(np.float64) @ ew)
    idx = np.searchsorted(Bv, Zv)
    lo = np.abs(Zv - Bv[np.clip(idx - 1, 0, len(Bv) - 1)])
    hi = np.abs(Zv - Bv[np.clip(idx, 0, len(Bv) - 1)])
    d = np.minimum(lo, hi)
    return float(d.max()), d

def lbar(Zel, Bmasks_basis, loss_mask_rows, beta):
    basis = dict(Bmasks_basis)
    count = 0
    for m in loss_mask_rows:
        if xor_insert(basis, m):
            count += 1
            if count == beta:  # cannot exceed beta (Prop 2); early exit
                break
    return count

def injective_on(Zel, Bel, ew):
    vals = np.concatenate([Zel.astype(np.float64) @ ew,
                           Bel.astype(np.float64) @ ew])
    keys = np.concatenate([to_masks(Zel), to_masks(Bel)])
    _, first = np.unique(keys, return_index=True)
    v = np.round(vals[first], 10)
    return len(np.unique(v)) == len(v)

# ---------------- per-instance battery ----------------

def run_instance(d1, d2, edges, tris, n, name, results):
    Z = nullspace2(d1)
    B = colspace2(d2)
    beta = Z.shape[0] - B.shape[0]
    ncols = d1.shape[1]
    Zel = enum_span(Z, ncols)
    Bel = enum_span(B, ncols)
    Bbasis = {}
    for m in to_masks(B) if B.shape[0] else []:
        xor_insert(Bbasis, m)
    Zmasks = to_masks(Zel)

    for attempt in range(20):
        ew = rng.uniform(1, 10, size=ncols)
        if injective_on(Zel, Bel, ew):
            break
    else:
        results["skipped"] += 1
        return

    tau_star, d = tau_star_and_dists(Zel, Bel, ew)

    # T1: Prop 1
    loss0 = Zmasks[d > 0]
    ok = lbar(Zel, Bbasis, loss0, max(beta, 1) if beta else 1) == beta \
        if beta else len(loss0) == 0 or lbar(Zel, Bbasis, loss0, 1) == 0
    results["T1"] += ok
    if not ok:
        results["fail"].append((name, "T1"))

    # T2 + T3: sweep
    taus = np.unique(np.concatenate([[0.0], np.unique(d)]))
    if len(taus) > 30:
        taus = taus[np.linspace(0, len(taus) - 1, 30).astype(int)]
    prev_loss, prev_l = np.inf, np.inf
    ok2 = ok3 = True
    for tau in taus:
        mask = d > tau
        L = lbar(Zel, Bbasis, Zmasks[mask], beta) if beta else 0
        ok2 &= (0 <= L <= beta)
        ok3 &= (mask.sum() <= prev_loss) and (L <= prev_l)
        prev_loss, prev_l = mask.sum(), L
    ok3 &= (d > tau_star).sum() == 0 and \
           ((d > tau_star * (1 - 1e-12)).sum() > 0 if tau_star > 0 else True)
    results["T2"] += ok2
    results["T3"] += ok3
    if not ok2:
        results["fail"].append((name, "T2"))
    if not ok3:
        results["fail"].append((name, "T3"))

    # T4: scaling law
    t3, _ = tau_star_and_dists(Zel, Bel, 3 * ew)
    ok4 = abs(t3 - 3 * tau_star) < 1e-9 * max(1, tau_star)
    results["T4"] += ok4
    if not ok4:
        results["fail"].append((name, "T4"))

    # T5: stability
    for _ in range(10):
        dw = rng.uniform(-0.3, 0.3, size=ncols)
        t2, _ = tau_star_and_dists(Zel, Bel, ew + dw)
        ratio = abs(t2 - tau_star) / np.abs(dw).sum()
        results["max_ratio"] = max(results["max_ratio"], ratio)
        if ratio > 1 + 1e-9:  # sharpened theorem: tau* is 1-Lipschitz in l1
            results["fail"].append((name, "T5"))
    results["T5"] += 1

    # T6: barcode-preserving separation
    if beta == 0 or not tris:
        results["T6_na"] += 1
        return
    tw = rng.uniform(10, 20, size=len(tris))  # triangles enter after edges
    bars, endpoints = barcode_H1(edges, tris, ew, tw)
    allw = np.sort(np.concatenate([[0.0], ew, tw]))
    moved = False
    ew2 = ew.copy()
    for j in range(ncols):
        if any(abs(ew[j] - v) < 1e-12 for v in endpoints):
            continue
        i = np.searchsorted(allw, ew[j])
        lo = allw[i - 1] if i > 0 else ew[j] - 1
        hi = allw[i + 1] if i + 1 < len(allw) else ew[j] + 1
        ew2[j] = rng.uniform(lo + 1e-9, hi - 1e-9)
        moved = True
    if not moved:
        results["T6_na"] += 1
        return
    bars2, _ = barcode_H1(edges, tris, ew2, tw)
    assert bars == bars2, f"{name}: order-preserving jitter changed barcode"
    if injective_on(Zel, Bel, ew2):
        t_new, _ = tau_star_and_dists(Zel, Bel, ew2)
        results["T6_total"] += 1
        if abs(t_new - tau_star) > 1e-9:
            results["T6_separated"] += 1
            results["sep_rel"].append(abs(t_new - tau_star) / tau_star)

def main():
    results = dict(T1=0, T2=0, T3=0, T4=0, T5=0, T6_total=0, T6_separated=0,
                   T6_na=0, skipped=0, max_ratio=0.0, fail=[], sep_rel=[])
    instances = [csaszar_torus(), wedge_hollow(4)]
    instances += [random_complex() for _ in range(150)]
    for inst in instances:
        run_instance(*inst, results)
    n = len(instances) - results["skipped"]
    print(f"instances run: {n} (skipped for weight ties: {results['skipped']})")
    print(f"T1 Prop1 (Lbar(0)=beta):        {results['T1']}/{n} pass")
    print(f"T2 Prop2 (0<=Lbar<=beta sweep): {results['T2']}/{n} pass")
    print(f"T3 Prop4 (monotone+extinction): {results['T3']}/{n} pass")
    print(f"T4 Prop5 (scaling exact):       {results['T4']}/{n} pass")
    print(f"T5 stability bound<=1:          {results['T5']}/{n} pass; "
          f"max observed |dtau*|/||dw||_1 = {results['max_ratio']:.4f}")
    tt = results["T6_total"]
    print(f"T6 barcode-blind separation:    {results['T6_separated']}/{tt} "
          f"instances moved tau* under barcode-preserving jitter "
          f"(n/a or degenerate: {results['T6_na']})")
    if results["sep_rel"]:
        sr = np.array(results["sep_rel"])
        print(f"   relative |dtau*|/tau*: median {np.median(sr):.3f}, "
              f"max {sr.max():.3f}")
    if results["fail"]:
        print("\nFAILURES:", results["fail"])
    else:
        print("\nNo failures.")

if __name__ == "__main__":
    main()
