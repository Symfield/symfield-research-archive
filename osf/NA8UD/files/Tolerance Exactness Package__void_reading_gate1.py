"""
VOID-READING, GATE 1 — barcode-preserving probe separation on a real mesh.

Fixes the confound in void_reading.py. One fixed Delaunay triangulation with a
single void. We build a second probe by jittering ONLY edge weights that are
not birth/death endpoints of any H1 bar, each within its order-preserving
window, so the ENTIRE persistence barcode is provably unchanged (verified by
recomputation to every decimal). Then we ask whether tau* still moves.

GATE 1 (this script settles it): can a barcode-preserving probe change tau* on
a real mesh void? If yes, tau* is not a function of the ordinary H1 barcode
here — the mathematical separation holds on a genuine triangulation.

GATE 2 (this script does NOT settle it): is any barcode-preserving probe
sensor-meaningful? Order-preserving interior jitter is a mathematical
perturbation, not a sensing modality. Whether a real lidar/radar probe change
can be barcode-preserving is a modeling question no code closes.
"""
import numpy as np
from itertools import combinations
from scipy.spatial import Delaunay
from robust_test import nullspace2, colspace2, enum_span

rng = np.random.default_rng(1)
M = 12
ang = np.linspace(0, 2*np.pi, M, endpoint=False)
cx, cy, cr = 5.0, 5.0, 3.0
ring = np.c_[cx + cr*np.cos(ang) + 0.1*rng.standard_normal(M),
             cy + cr*np.sin(ang) + 0.1*rng.standard_normal(M)]
outer = np.c_[cx + 5.5*np.cos(ang[::3]), cy + 5.5*np.sin(ang[::3])]
pts = np.vstack([ring, outer]); V = len(pts)
tri = Delaunay(pts)

def circumcenter(a, b, c):
    ax, ay = a; bx, by = b; cx_, cy_ = c
    d = 2*(ax*(by-cy_) + bx*(cy_-ay) + cx_*(ay-by))
    ux = ((ax**2+ay**2)*(by-cy_) + (bx**2+by**2)*(cy_-ay) + (cx_**2+cy_**2)*(ay-by))/d
    uy = ((ax**2+ay**2)*(cx_-bx) + (bx**2+by**2)*(ax-cx_) + (cx_**2+cy_**2)*(bx-ax))/d
    return np.array([ux, uy])

faces = sorted({tuple(sorted(s)) for s in tri.simplices
                if np.hypot(*(circumcenter(*pts[s]) - [cx, cy])) > cr*0.8})
edges = sorted({tuple(sorted(e)) for f in faces for e in combinations(f, 2)})
eidx = {e: k for k, e in enumerate(edges)}
d1 = np.zeros((V, len(edges)), np.uint8)
for k, (i, j) in enumerate(edges): d1[i, k] = d1[j, k] = 1
d2 = np.zeros((len(edges), len(faces)), np.uint8)
for k, f in enumerate(faces):
    a, b, c = f
    for e in [(a, b), (a, c), (b, c)]: d2[eidx[e], k] = 1
Z = nullspace2(d1); B = colspace2(d2)
assert Z.shape[0] - B.shape[0] == 1
print(f"mesh: {V} pts, {len(edges)} edges, {len(faces)} faces, beta_1 = 1, dim Z1 = {Z.shape[0]}")

# ---- full persistence pairing, returning which SIMPLICES are birth/death ----
def persistence(weights):
    order = [('v', i, 0.0) for i in range(V)]
    order += [('e', k, float(weights[k])) for k in range(len(edges))]
    order += [('f', k, float(max(weights[eidx[tuple(sorted((faces[k][x], faces[k][y])))]]
                                 for x, y in [(0,1),(0,2),(1,2)]))) for k in range(len(faces))]
    order.sort(key=lambda s: (s[2], {'v':0,'e':1,'f':2}[s[0]]))
    index = {(t, k): p for p, (t, k, _) in enumerate(order)}
    cols = []
    for (t, k, w) in order:
        if t == 'e':
            i, j = edges[k]; cols.append({index[('v', i)], index[('v', j)]})
        elif t == 'f':
            a, b, c = faces[k]
            cols.append({index[('e', eidx[e])] for e in [(a,b),(a,c),(b,c)]})
        else: cols.append(set())
    low, pairs = {}, []
    for jj in range(len(order)):
        while cols[jj]:
            l = max(cols[jj])
            if l in low: cols[jj] ^= cols[low[l]]
            else: low[l] = jj; pairs.append((l, jj)); break
    paired = {p for pr in pairs for p in pr}
    bars, crit_edges = [], set()
    for b_, d_ in pairs:
        if order[b_][0] == 'e':
            bars.append((round(order[b_][2], 9), round(order[d_][2], 9)))
            crit_edges.add(order[b_][1])
            if order[d_][0] == 'e': crit_edges.add(order[d_][1])
    for jj in range(len(order)):
        if jj not in paired and order[jj][0] == 'e':
            bars.append((round(order[jj][2], 9), np.inf))
            crit_edges.add(order[jj][1])
    return sorted(bars, key=lambda x:(x[0], 1e18 if not np.isfinite(x[1]) else x[1])), crit_edges

length = np.array([np.linalg.norm(pts[i] - pts[j]) for (i, j) in edges])
wA = length.copy()
barA, crit = persistence(wA)

# ---- build wB: jitter ONLY non-critical edges, within order-preserving window ----
sorted_w = np.sort(np.unique(np.concatenate([[0.0], wA])))
wB = wA.copy()
moved = 0
for k in range(len(edges)):
    if k in crit:
        continue
    w = wA[k]
    i = np.searchsorted(sorted_w, w)
    lo = sorted_w[i-1] if i > 0 else w - 0.5
    hi = sorted_w[i+1] if i+1 < len(sorted_w) else w + 0.5
    wB[k] = rng.uniform(lo + 1e-6, hi - 1e-6)  # stays strictly between neighbors
    moved += 1

barB, _ = persistence(wB)
identical = barA == barB

Zel = enum_span(Z, len(edges)); Bel = enum_span(B, len(edges))
def tau_star(weights):
    Zv = Zel.astype(float) @ weights
    Bv = np.sort(Bel.astype(float) @ weights)
    idx = np.searchsorted(Bv, Zv)
    lo = np.abs(Zv - Bv[np.clip(idx-1, 0, len(Bv)-1)])
    hi = np.abs(Zv - Bv[np.clip(idx, 0, len(Bv)-1)])
    return float(np.minimum(lo, hi).max())

tA, tB = tau_star(wA), tau_star(wB)

print(f"\ncritical (barcode-defining) edges: {len(crit)} of {len(edges)}; "
      f"jittered {moved} non-critical edges")
print(f"barcode identical after jitter (all bars, 9 decimals): {identical}")
print(f"  bars A: {[(round(b,3), 'inf' if not np.isfinite(d) else round(d,3)) for b,d in barA]}")
print(f"  bars B: {[(round(b,3), 'inf' if not np.isfinite(d) else round(d,3)) for b,d in barB]}")
print(f"\ntau*(A) = {tA:.5f}")
print(f"tau*(B) = {tB:.5f}")
print(f"tau* moved: {abs(tA-tB) > 1e-6}   (|delta| = {abs(tA-tB):.5f})")

print("\n" + "="*68)
print("GATE 1 (settled by this script):")
if identical and abs(tA-tB) > 1e-6:
    print("  PASS. Barcode provably unchanged (every bar identical to 9 decimals),")
    print("  yet tau* moved. On a real Delaunay void, tau* is NOT a function of the")
    print("  ordinary H1 persistence barcode. The mathematical separation holds on")
    print("  a genuine mesh, not just the hand-built counterexample.")
elif identical and abs(tA-tB) <= 1e-6:
    print("  FAIL. Barcode preserved but tau* did not move on this instance.")
else:
    print("  INVALID. Jitter changed the barcode; window logic needs tightening.")
print("\nGATE 2 (NOT settled by this script):")
print("  The jitter above is a mathematical perturbation of interior edges, not")
print("  a sensing modality. Whether any SENSOR-MEANINGFUL probe change (grazing")
print("  angle, material response, modality swap) can be barcode-preserving is a")
print("  modeling question. If every physically realistic probe reshuffles the")
print("  filtration, persistence already captures the probe-dependence on real")
print("  data and paper 2 is a citation. If a sensor-meaningful barcode-preserving")
print("  probe exists, paper 2 has a spine. No script closes this gate.")
print("="*68)
