"""
Tolerance-Modified Exactness — standalone formalization and testbed.
Extracted from the Dimensional Dymaxion section of the Symfield consolidated drafts.

FORMAL SETUP (as pinned down here; deviations from the draft are noted):
  - Chain complexes over F2 (REQUIRED: admissible drifts must be injective on
    Z_n ∪ B_n, which is only reasonable when these are finite sets).
  - Drift Δ : C_n -> R, injective on Z_n ∪ B_n. "Δ(B_n) closed" is automatic
    for finite sets and is dropped as vestigial.
  - d(a, B_n) = min_{b in B_n} |Δ(a) - Δ(b)|.
  - Loss_τ(n) = { a in Z_n : d(a, B_n) > τ }.
  - CORRECTED loss dimension (draft's π_n(<Loss>) is undefined):
        Lbar_n(τ) = dim over F2 of (span(Loss_τ) + B_n) / B_n
    i.e. number of independent homology classes witnessed by lost cycles.
  - τ*(Δ) = min { τ : Loss_τ = ∅ }  — new derived invariant of (complex, Δ).

VERIFIED CLAIMS (run this file):
  - Prop 1: Lbar_n(0) = Betti number β_n; loss empty at τ=0 iff H_n = 0.
  - Prop 3 (with S_n := β_n): 0 <= Lbar_n(τ) <= β_n for all τ.
  - Prop 5: loss depends on Δ, not the complex alone (different drifts on the
    same complex give different loss curves and different τ*).
"""

import numpy as np
from itertools import product

rng = np.random.default_rng(7)

# ---------- F2 linear algebra ----------

def rref2(M):
    """Row-reduce M over F2. Returns (R, pivots)."""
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
    """Basis (as rows) of ker(M) over F2."""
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
    return np.array(basis, dtype=np.uint8) if basis else np.zeros((0, cols), dtype=np.uint8)

def colspace2(M):
    """Basis (as rows, in C_n coords) of the column space of M over F2."""
    R, pivots = rref2(M.T)
    return R[: len(pivots)] % 2

def span_elements(basis):
    """Enumerate all elements of the F2-span of basis rows (dim capped at 14)."""
    k = basis.shape[0]
    assert k <= 14, "subspace too large to enumerate"
    if k == 0:
        return [np.zeros(basis.shape[1] if basis.size else 0, dtype=np.uint8)]
    return [np.bitwise_xor.reduce(basis[list(c)], axis=0) % 2 if c else
            np.zeros(basis.shape[1], dtype=np.uint8)
            for c in (list(cc) for r in range(k + 1)
                      for cc in _combos(k, r))]

def _combos(k, r):
    from itertools import combinations
    return combinations(range(k), r)

def rank2(vectors):
    if len(vectors) == 0:
        return 0
    M = np.array(vectors, dtype=np.uint8)
    _, piv = rref2(M)
    return len(piv)

# ---------- complexes: (boundary_1, boundary_2) with H1 known; sphere adds H2 ----------

def circle():
    d1 = np.array([[1,1,0],[1,0,1],[0,1,1]], dtype=np.uint8)      # 3 vtx, 3 edges
    d2 = np.zeros((3,0), dtype=np.uint8)
    return d1, d2, 1  # beta_1

def disk():
    d1, _, _ = circle()
    d2 = np.array([[1],[1],[1]], dtype=np.uint8)
    return d1, d2, 0

def wedge_two_circles():
    # vertices 0..4; edges: (01)(02)(12)(03)(04)(34)
    d1 = np.array([
        [1,1,0,1,1,0],
        [1,0,1,0,0,0],
        [0,1,1,0,0,0],
        [0,0,0,1,0,1],
        [0,0,0,0,1,1]], dtype=np.uint8)
    d2 = np.zeros((6,0), dtype=np.uint8)
    return d1, d2, 2

def hollow_wedge_filled():
    # hollow triangle (0,1,2) wedge filled triangle (0,3,4):
    # Z1 dim 2, B1 dim 1, beta_1 = 1 — nontrivial B AND nontrivial H together.
    d1 = np.array([
        [1,1,0,1,1,0],
        [1,0,1,0,0,0],
        [0,1,1,0,0,0],
        [0,0,0,1,0,1],
        [0,0,0,0,1,1]], dtype=np.uint8)
    d2 = np.array([[0],[0],[0],[1],[1],[1]], dtype=np.uint8)  # boundary of (0,3,4)
    return d1, d2, 1

def sphere_H2():
    # tetrahedron boundary; test in degree 2: Z2 = ker d2, B2 = 0
    edges = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
    faces = [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]
    d2 = np.zeros((6,4), dtype=np.uint8)
    for j,(a,b,c) in enumerate(faces):
        for e in [(a,b),(a,c),(b,c)]:
            d2[edges.index(e), j] = 1
    d3 = np.zeros((4,0), dtype=np.uint8)
    return d2, d3, 1  # beta_2

# ---------- drifts ----------

def random_injective_drift(chains):
    keys = [c.tobytes() for c in chains]
    vals = rng.uniform(0, 100, size=len(keys))
    while len(set(np.round(vals, 12))) < len(vals):
        vals = rng.uniform(0, 100, size=len(keys))
    return dict(zip(keys, vals))

def weight_drift(chains, n_gens):
    """Δ(chain) = sum of generic positive weights over the support (filtration-flavored)."""
    for _ in range(50):
        w = rng.uniform(1, 10, size=n_gens)
        vals = {c.tobytes(): float(w @ c) for c in chains}
        if len(set(np.round(list(vals.values()), 10))) == len(vals):
            return vals
    raise RuntimeError("could not achieve injectivity")

# ---------- tolerance exactness ----------

def loss_analysis(d_low, d_high, taus):
    """d_low: boundary out of degree n; d_high: boundary into degree n."""
    Z = nullspace2(d_low) if d_low.shape[1] else nullspace2(np.zeros((1, d_low.shape[0]), dtype=np.uint8))
    B = colspace2(d_high) if d_high.shape[1] else np.zeros((0, d_low.shape[1] if d_low.size else d_high.shape[0]), dtype=np.uint8)
    Zel = span_elements(Z) if Z.shape[0] else [np.zeros(d_low.shape[1], dtype=np.uint8)]
    Bel = span_elements(B) if B.shape[0] else [np.zeros(d_low.shape[1], dtype=np.uint8)]
    all_chains = {c.tobytes(): c for c in Zel + Bel}
    return Z, B, list(all_chains.values()), Zel, Bel

def run_case(name, d_low, d_high, betti, n_gens=None):
    Z, B, chains, Zel, Bel = loss_analysis(d_low, d_high, None)
    n_gens = d_low.shape[1]  # chain-group dimension; derive, don't trust the caller
    results = {}
    for drift_name, drift in [("random", random_injective_drift(chains)),
                              ("weights", weight_drift(chains, n_gens))]:
        Bvals = sorted(drift[b.tobytes()] for b in Bel)
        def d_to_B(a):
            va = drift[a.tobytes()]
            return min(abs(va - vb) for vb in Bvals)
        dists = {a.tobytes(): d_to_B(a) for a in Zel}
        tau_star = max(dists.values())
        # sweep
        taus = sorted(set([0.0] + list(dists.values())))
        curve = []
        ok_prop3 = True
        for tau in taus:
            loss = [a for a in Zel if dists[a.tobytes()] > tau]
            span_dim = rank2(loss)
            lbar = rank2(loss + list(B)) - rank2(list(B))  # corrected quotient dim
            curve.append((tau, len(loss), span_dim, lbar))
            ok_prop3 &= (0 <= lbar <= betti)
        lbar0 = curve[0][3]
        results[drift_name] = dict(tau_star=tau_star, curve=curve,
                                   prop1=(lbar0 == betti), prop3=ok_prop3)
    return results

def main():
    cases = [
        ("circle (β1=1)",           *circle(),           3),
        ("disk (β1=0)",             *disk(),             3),
        ("wedge 2 circles (β1=2)",  *wedge_two_circles(), 6),
        ("hollow∨filled (β1=1)",    *hollow_wedge_filled(), 6),
        ("sphere H2 (β2=1)",        *sphere_H2(),        6),
    ]
    print(f"{'complex':<24}{'drift':<9}{'Prop1':<7}{'Prop3':<7}{'tau*':<10}{'Lbar(0)  naive-span(0)'}")
    print("-" * 78)
    for name, d_low, d_high, betti, n_gens in cases:
        res = run_case(name, d_low, d_high, betti, n_gens)
        for dn, r in res.items():
            t0 = r["curve"][0]
            print(f"{name:<24}{dn:<9}{str(r['prop1']):<7}{str(r['prop3']):<7}"
                  f"{r['tau_star']:<10.4f}{t0[3]:<9}{t0[2]}")
        # Prop 5 evidence: different drifts, different tau*
        ts = [r["tau_star"] for r in res.values()]
        if len(set(np.round(ts, 6))) > 1:
            print(f"{'':<24}-> Prop 5: loss is drift-dependent (tau* differ)")
    print("\nNote the naive-span column: at tau=0 it equals dim Z_n, not the Betti")
    print("number, whenever homology is nontrivial — the draft's Lbar definition")
    print("must be the quotient (span(Loss)+B)/B, as implemented here.")

if __name__ == "__main__":
    main()
