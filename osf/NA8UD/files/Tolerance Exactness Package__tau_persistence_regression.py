"""
tau* vs PERSISTENCE — a predictive-relationship study (replaces the broken
converse test). GPT's proposal: instead of hunting scalar collisions, ask how
well the ordinary H1 persistence barcode PREDICTS tau* across a large ensemble.
Poor predictability = the invariants carry different information; good
predictability = tau* is largely a persistence surrogate.

For each of many random weighted 2-complexes (F2), compute:
  - features from the H1 barcode ONLY (total persistence, max/sum finite
    lifetimes, essential birth, #bars, birth/death moments) — everything a
    barcode-derived invariant could use;
  - the target tau* (sum drift).
Then:
  - baseline: predict tau* by its own mean (R^2 = 0 by construction);
  - k-NN regression in barcode-feature space (leave-one-out): if the barcode
    determined tau*, LOO-kNN would predict it near-perfectly;
  - report R^2, and the residual after regressing out the single most
    correlated feature.
Also, as an honest control: how well does barcode predict a quantity it SHOULD
determine (beta_1)? That calibrates "good prediction" on this pipeline.
"""
import numpy as np
from robust_test import nullspace2, colspace2, enum_span, random_complex, barcode_H1

rng = np.random.default_rng(7)

def tau_star(Zel, Bel, w):
    Zv = Zel.astype(float) @ w
    Bv = np.sort(Bel.astype(float) @ w)
    idx = np.searchsorted(Bv, Zv)
    lo = np.abs(Zv - Bv[np.clip(idx-1,0,len(Bv)-1)])
    hi = np.abs(Zv - Bv[np.clip(idx,0,len(Bv)-1)])
    return float(np.minimum(lo,hi).max())

def barcode_features(bars):
    fin = [(b, d) for b, d in bars if np.isfinite(d)]
    ess = [b for b, d in bars if not np.isfinite(d)]
    lifetimes = [d - b for b, d in fin]
    births = [b for b, d in fin]
    return np.array([
        len(fin),                                  # number of finite bars
        sum(lifetimes) if lifetimes else 0.0,      # total persistence
        max(lifetimes) if lifetimes else 0.0,      # max lifetime
        np.mean(lifetimes) if lifetimes else 0.0,  # mean lifetime
        min(ess) if ess else 0.0,                  # essential birth (the void)
        max(births) if births else 0.0,            # latest finite birth
        sum(births) if births else 0.0,            # total birth mass
        len(ess),                                  # number of essential bars
    ])

X, y_tau, y_beta = [], [], []
tries = 0
while len(X) < 500 and tries < 6000:
    tries += 1
    try:
        d1, d2, edges, tris, n, name = random_complex()
    except Exception:
        continue
    Z, B = nullspace2(d1), colspace2(d2)
    beta = Z.shape[0] - B.shape[0]
    if beta == 0 or Z.shape[0] > 13 or not tris:
        continue
    Zel, Bel = enum_span(Z, len(edges)), enum_span(B, len(edges))
    w = rng.uniform(1, 10, size=len(edges))
    tw = rng.uniform(10, 20, size=len(tris))
    bars = barcode_H1(edges, tris, w, tw)[0]
    X.append(barcode_features(bars))
    y_tau.append(tau_star(Zel, Bel, w))
    y_beta.append(beta)

X = np.array(X); y_tau = np.array(y_tau); y_beta = np.array(y_beta)
print(f"ensemble: {len(X)} weighted 2-complexes with beta_1 >= 1\n")

# standardize features
Xs = (X - X.mean(0)) / (X.std(0) + 1e-12)

def loo_knn_r2(Xf, y, k=7):
    n = len(y)
    preds = np.zeros(n)
    for i in range(n):
        d = np.sqrt(((Xf - Xf[i])**2).sum(1))
        d[i] = np.inf
        nn = np.argsort(d)[:k]
        preds[i] = y[nn].mean()
    ss_res = ((y - preds)**2).sum()
    ss_tot = ((y - y.mean())**2).sum()
    return 1 - ss_res/ss_tot

r2_tau = loo_knn_r2(Xs, y_tau)
r2_beta = loo_knn_r2(Xs, y_beta.astype(float))

# best single-feature linear correlation with tau*
corrs = [abs(np.corrcoef(Xs[:,j], y_tau)[0,1]) for j in range(Xs.shape[1])]
feat_names = ['#finite_bars','total_persistence','max_lifetime','mean_lifetime',
              'essential_birth','latest_birth','total_birth','#essential']
best = int(np.argmax(corrs))

print("How well does the H1 barcode PREDICT each quantity (leave-one-out kNN R^2)?")
print(f"  target = beta_1  (barcode SHOULD determine this):  R^2 = {r2_beta:.3f}")
print(f"  target = tau*    (the question):                   R^2 = {r2_tau:.3f}")
print(f"\nbest single barcode feature for tau*: '{feat_names[best]}' "
      f"(|corr| = {corrs[best]:.3f})")
print("all feature correlations with tau*:")
for nm, c in sorted(zip(feat_names, corrs), key=lambda x:-x[1]):
    print(f"    {nm:<18} {c:.3f}")

print("\n" + "="*68)
print("VERDICT (predictive relationship, replaces the collision test):")
if r2_tau < 0.5:
    print(f"  The ordinary H1 barcode predicts tau* POORLY (R^2 = {r2_tau:.3f}),")
    print(f"  even though the same pipeline predicts beta_1 at R^2 = {r2_beta:.3f}.")
    print("  tau* carries substantial information the barcode does not supply.")
    print("  This is defensible evidence of non-surrogacy — stated as prediction")
    print("  accuracy on an ensemble, NOT as 'mutual irreducibility' (which these")
    print("  experiments do not establish).")
else:
    print(f"  The barcode predicts tau* reasonably well (R^2 = {r2_tau:.3f}); tau*")
    print("  may be substantially a persistence surrogate on this ensemble.")
print("="*68)

# ---- CONTROL: fix beta_1 = 1, remove #essential, re-ask ----
print("\n\n" + "#"*68)
print("CONTROL: restrict to beta_1 == 1 and DROP the #essential feature.")
print("(#essential = beta_1 is a size proxy; tau* grows with cycle-space size")
print(" mechanically. The real question is whether the barcode's GEOMETRY —")
print(" lifetimes, births — predicts tau* once size is held fixed.)")
print("#"*68)

mask = (y_beta == 1)
Xc = X[mask][:, [0,1,2,3,4,5,6]]  # drop #essential (col 7)
yc = y_tau[mask]
print(f"\nbeta_1 == 1 subset: {mask.sum()} complexes")
Xcs = (Xc - Xc.mean(0)) / (Xc.std(0) + 1e-12)
r2c = loo_knn_r2(Xcs, yc)
feat_names_c = ['#finite_bars','total_persistence','max_lifetime','mean_lifetime',
                'essential_birth','latest_birth','total_birth']
corrs_c = [abs(np.corrcoef(Xcs[:,j], yc)[0,1]) for j in range(Xcs.shape[1])]
print(f"\nbarcode-geometry predicts tau* (beta_1=1 fixed, LOO kNN): R^2 = {r2c:.3f}")
print("feature correlations with tau* (size controlled):")
for nm, c in sorted(zip(feat_names_c, corrs_c), key=lambda x:-x[1]):
    print(f"    {nm:<18} {c:.3f}")
print("\n" + "="*68)
if r2c < 0.4:
    print(f"  CONTROLLED VERDICT: with void-count fixed, the barcode's geometry")
    print(f"  predicts tau* POORLY (R^2 = {r2c:.3f}). The apparent 0.588 was mostly")
    print(f"  beta_1 acting as a size proxy. Persistence GEOMETRY and tau* are")
    print(f"  largely independent once you control for how many voids there are.")
else:
    print(f"  CONTROLLED VERDICT: barcode geometry still predicts tau* at R^2={r2c:.3f}")
    print(f"  with size fixed — tau* is more persistence-related than Gate 1 suggested.")
print("="*68)
