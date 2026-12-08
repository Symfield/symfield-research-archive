"""
TEST: Is tolerance-modified exactness just persistent homology in new notation?

Design:
  Two weightings (W_A, W_B) of the same complex (hollow triangle wedge filled
  triangle), constructed so their sublevel-filtration H1 BARCODES ARE IDENTICAL
  (verified by an actual boundary-matrix reduction, not asserted).

  If tolerance-exactness data (d(a,B), tau*) were recoverable from the barcode,
  it would have to agree between W_A and W_B. So:

    - If tau* differs between W_A and W_B under some admissible drift
      -> that drift class carries information the barcode cannot express.
    - If tau* agrees under the persistence-flavored (max) drift
      -> that drift class is barcode-shadowed, and novelty lives elsewhere.

Also tested: the persistence-native functional Delta_max(a) = max weight in
support is NON-INJECTIVE, i.e. INADMISSIBLE under the draft's own axioms.
"""

import numpy as np
from tolerance_exactness import nullspace2, colspace2, span_elements

# ---------- shared complex: hollow (0,1,2) wedge filled (0,3,4) ----------
# vertices 0..4 (weight 0)
EDGES = [(0,1),(0,2),(1,2),(0,3),(0,4),(3,4)]
TRIANGLE = (0,3,4)  # boundary = edges 3,4,5

D1 = np.array([
    [1,1,0,1,1,0],
    [1,0,1,0,0,0],
    [0,1,1,0,0,0],
    [0,0,0,1,0,1],
    [0,0,0,0,1,1]], dtype=np.uint8)
D2 = np.array([[0],[0],[0],[1],[1],[1]], dtype=np.uint8)

# Two weightings: identical maxes per cycle + identical triangle weight
# (so barcodes match), different sums (so sum-drift can differ).
W_A = dict(edges=[5.0, 2.0, 1.0, 4.0, 1.5, 1.2], tri=6.0)
W_B = dict(edges=[5.0, 4.5, 4.4, 4.0, 3.9, 3.8], tri=6.0)

# ---------- persistent homology (standard F2 column reduction) ----------

def barcode_H1(w):
    simplices = [(0.0, 0, ('v', i)) for i in range(5)]
    simplices += [(w['edges'][j], 1, ('e', j)) for j in range(6)]
    simplices += [(w['tri'], 2, ('t', 0))]
    simplices.sort(key=lambda s: (s[0], s[1]))
    index = {s[2]: k for k, s in enumerate(simplices)}
    n = len(simplices)

    cols = []
    for wt, dim, sid in simplices:
        col = set()
        if dim == 1:
            a, b = EDGES[sid[1]]
            col = {index[('v', a)], index[('v', b)]}
        elif dim == 2:
            col = {index[('e', j)] for j in (3, 4, 5)}
        cols.append(col)

    low_owner = {}
    pairs = []
    for j in range(n):
        while cols[j]:
            low = max(cols[j])
            if low in low_owner:
                cols[j] ^= cols[low_owner[low]]
            else:
                low_owner[low] = j
                pairs.append((low, j))
                break

    paired = {p for pr in pairs for p in pr}
    bars = []
    for (b, d) in pairs:
        if simplices[b][1] == 1:  # H1 bar
            bars.append((simplices[b][0], simplices[d][0]))
    for j in range(n):
        if j not in paired and simplices[j][1] == 1:
            bars.append((simplices[j][0], np.inf))
    return sorted(bars)

# ---------- tolerance-exactness side ----------

def drift_values(w, kind):
    ew = np.array(w['edges'])
    def val(chain):
        if kind == 'sum':
            return float(ew @ chain)
        if kind == 'max':      # persistence-native; NON-injective
            return float(np.max(ew * chain)) if chain.any() else 0.0
        if kind == 'max_tb':   # generic tiebreak restores admissibility
            m = float(np.max(ew * chain)) if chain.any() else 0.0
            return m + 1e-6 * float(ew @ chain)
    return val

def tolerance_data(w, kind):
    Z = nullspace2(D1)
    B = colspace2(D2)
    Zel = span_elements(Z)
    Bel = span_elements(B)
    val = drift_values(w, kind)
    injective = len({round(val(c), 12) for c in Zel + Bel}) == len(
        {c.tobytes() for c in Zel + Bel})
    Bvals = [val(b) for b in Bel]
    dists = {tuple(a): min(abs(val(a) - vb) for vb in Bvals) for a in Zel}
    tau_star = max(dists.values())
    return injective, dists, tau_star

def main():
    bar_A, bar_B = barcode_H1(W_A), barcode_H1(W_B)
    print("H1 barcode, weighting A:", bar_A)
    print("H1 barcode, weighting B:", bar_B)
    same = bar_A == bar_B
    print(f"Barcodes identical: {same}\n")
    assert same, "test design broken — barcodes must match"

    print(f"{'drift':<10}{'weighting':<11}{'admissible':<12}{'tau*':<12}")
    print("-" * 45)
    verdicts = {}
    for kind in ('max', 'max_tb', 'sum'):
        ts = []
        for name, w in (('A', W_A), ('B', W_B)):
            inj, dists, tau = tolerance_data(w, kind)
            print(f"{kind:<10}{name:<11}{str(inj):<12}{tau:<12.6f}")
            ts.append(round(tau, 6))
        verdicts[kind] = (ts[0] == ts[1])
    print()
    print("VERDICTS")
    print(f"  Delta_max admissible (injective)?  -> see column above "
          f"(expected False: draft's own axiom excludes the persistence-native drift)")
    print(f"  max_tb: tau* barcode-consistent across A/B: {verdicts['max_tb']}")
    print(f"  sum:    tau* barcode-consistent across A/B: {verdicts['sum']}")
    if not verdicts['sum']:
        print("\n  => Identical barcodes, different tau* under an admissible sum-type")
        print("     drift: tolerance-exactness is NOT a function of the persistence")
        print("     diagram. The invariant (complex, Delta) is strictly finer than")
        print("     the sublevel barcode for this drift class.")

if __name__ == "__main__":
    main()
