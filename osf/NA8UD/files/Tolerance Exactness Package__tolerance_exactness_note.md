# Tolerance-Modified Exactness: Corrected Definitions, Verified Propositions, Stability, and Separation from Persistent Homology

**Working note — Symfield Research Lab**
**Date:** July 17, 2026
**Status:** Extracted and formalized from the Dimensional Dymaxion section of the consolidated framework drafts. All computational claims are reproducible via the accompanying scripts `tolerance_exactness.py` and `persistence_comparison.py`.

---

## 1. Purpose and provenance

The consolidated framework drafts contain, under the heading *Tolerance-Modified Exactness (Dimensional Dymaxion)*, a proposal for measuring how far a chain complex is from being exact when equality is replaced by a tolerance relation induced by a "drift" function. This note extracts that section, repairs its definitions where they were broken or underspecified, states its propositions precisely, verifies them computationally, proves a stability theorem the drafts listed as an open gap, and establishes by explicit counterexample that the construction is not reducible to one-parameter persistent homology.

Everything here stands independently of the surrounding physics framework. No claim in this note depends on any vacuum, substrate, or dark-matter interpretation.

## 2. Setup and corrected definitions

Let C• be a finite chain complex over the field 𝔽₂, with cycle spaces Zₙ = ker ∂ₙ and boundary spaces Bₙ = im ∂ₙ₊₁ ⊆ Zₙ. Write βₙ = dim Zₙ − dim Bₙ for the n-th Betti number.

**Definition 1 (Drift; admissibility).** A *drift* is a function Δ : Cₙ → ℝ. It is *admissible* if Δ is injective on Zₙ ∪ Bₙ.

Two repairs to the source formulation are recorded here.

*Repair 1 — the coefficient field must be at most countable, and this note takes it finite.* The drafts require injectivity of Δ on Zₙ ∪ Bₙ without restricting coefficients. Over ℝ, cycle and boundary spaces are uncountable and injective real-valued maps on them are set-theoretic pathologies. Over a countable field such as ℚ, however, Zₙ ∪ Bₙ is countable and admissible drifts exist by explicit enumeration — the companion paper (*The Dimensional Dymaxion V2*) constructs them and develops the theory in that regime. This note adopts the stronger assumption of a finite field (𝔽₂) for two reasons: every space becomes enumerable, making all invariants exactly computable; and finiteness of the boundary subspace is what dissolves the boundary/probe sensitivity trade-off documented in that paper's empirical appendix (see the Trial 3 rerun in `trial3_f2.py`).

*Repair 2 — the (Closed) condition is regime-dependent, not vestigial.* The source additionally requires "Δ(Bₙ) closed." Over a finite field this is automatic and is dropped here. Over ℚ it is load-bearing: the companion paper exhibits a linear drift whose boundary image is dense in ℝ, so a nonzero homology class sits at drift distance zero and exactness is falsely reported — conservativity (Proposition 1) fails without (Closed). An earlier version of this note called the condition vestigial; that judgment was correct only inside the finite-field regime and is withdrawn as a general claim.

**Definition 2 (Drift distance; loss; τ-exactness).** For a cycle a ∈ Zₙ,

  d(a, Bₙ) = min over b ∈ Bₙ of |Δ(a) − Δ(b)|.

The *loss set* at tolerance τ ≥ 0 is Loss_τ(n) = { a ∈ Zₙ : d(a, Bₙ) > τ }. The complex is *τ-exact in degree n* if Loss_τ(n) is empty.

**Definition 3 (Loss dimension — corrected).** The source defines a graded loss quantity as "dim πₙ(⟨Loss_τ(n)⟩)." This is undefined: πₙ is homotopy-group notation and does not apply to a set of cycles. The naive repair — the dimension of the 𝔽₂-span of the loss set — is also wrong, and provably so: at τ = 0 the loss set is Zₙ ∖ Bₙ, whose span is all of Zₙ whenever homology is nontrivial, so the naive quantity returns dim Zₙ rather than βₙ. (Computational witness: on the wedge of a hollow triangle with a filled triangle, where β₁ = 1 with dim Z₁ = 2 and dim B₁ = 1, the naive span dimension at τ = 0 is 2.) The correct definition is the quotient:

  L̄ₙ(τ) = dim over 𝔽₂ of ( span(Loss_τ(n)) + Bₙ ) / Bₙ,

the number of independent homology classes witnessed by lost cycles. The source's undefined bound "L̄ₙ ≤ Sₙ" becomes meaningful once Sₙ is pinned as βₙ, which this note does.

**Definition 4 (Extinction tolerance — new).** For an admissible drift Δ,

  τ*(Δ) = max over a ∈ Zₙ of d(a, Bₙ)

is the smallest tolerance at which the loss set is empty. This single number, not named in the source drafts, summarizes how far the tolerance must be relaxed before homology becomes invisible to the drift. For weight-sum drifts (Definition 5 below) it has a concrete meaning: the weight-gap separating essential cycles from the nearest boundary.

**Definition 5 (Sum drifts).** Given real weights w on the generators of Cₙ, the *sum drift* is Δ_w(c) = Σ w over the support of c. For generic weights, Δ_w is injective on any fixed finite set of chains and hence admissible.

**Remark (Δ is a measurement, not a deformation).** Because Δ maps chains to scalars, the distance d(a, Bₙ) compares drift *values*, and nearby values need not correspond to nearby chains: two unrelated cycles can have almost identical drift. Δ therefore behaves as a filtration-style measurement of chains, not as a geometric deformation of them. This is the intended interpretation throughout this note. A deformation-based variant — with Δ valued in Cₙ or in a metric space — would be a genuinely different theory and is listed among the open problems.

## 3. Five propositions, with proofs and computational verification

All five propositions below were verified computationally on five complexes — the circle (β₁ = 1), the disk (β₁ = 0), the wedge of two circles (β₁ = 2), the hollow-triangle-wedge-filled-triangle complex (β₁ = 1 with nontrivial boundaries), and the 2-sphere in degree two (β₂ = 1) — under both random injective drifts and generic sum drifts, with full enumeration of cycle and boundary spaces. Proofs are supplied where they are short.

**Proposition 1 (Recovery at zero tolerance).** For admissible Δ: Loss₀(n) = Zₙ ∖ Bₙ, the complex is 0-exact in degree n if and only if Hₙ = 0, and L̄ₙ(0) = βₙ.

*Proof.* Injectivity gives d(a, Bₙ) = 0 iff a ∈ Bₙ, so Loss₀ = Zₙ ∖ Bₙ, which is empty iff Zₙ = Bₙ. For the dimension claim, suppose Bₙ ⊊ Zₙ and take any b ∈ Bₙ and any a ∈ Zₙ ∖ Bₙ. Then a + b ∉ Bₙ, so both a and a + b lie in the loss set, and b = a + (a + b) lies in its span. Hence span(Loss₀) = Zₙ, and the quotient has dimension dim Zₙ − dim Bₙ = βₙ. ∎

**Proposition 2 (Upper bound).** For all τ ≥ 0: 0 ≤ L̄ₙ(τ) ≤ βₙ.

*Proof.* span(Loss_τ) ⊆ Zₙ, so the quotient embeds in Zₙ/Bₙ. ∎

**Proposition 3 (Vanishing).** If βₙ = 0 then Loss_τ(n) = ∅ for every τ ≥ 0.

*Proof.* βₙ = 0 gives Zₙ = Bₙ, so every cycle has drift distance zero. ∎

**Proposition 4 (Monotonicity and finite extinction).** Loss_τ(n) is antitone in τ, and Loss_τ(n) = ∅ exactly when τ ≥ τ*(Δ). Consequently L̄ₙ(τ) is non-increasing in τ: the loss curve only decreases.

*Proof.* Antitonicity and extinction are immediate from the definitions and finiteness of Zₙ; monotonicity of L̄ follows since shrinking the loss set shrinks its span. ∎

**Proposition 5 (Relationality).** Loss and τ* are invariants of the pair (C•, Δ), not of C• alone: distinct admissible drifts on the same complex yield distinct loss data.

*Proof.* If Δ is admissible then so is 2Δ, and τ*(2Δ) = 2τ*(Δ), which differs from τ*(Δ) whenever homology is nontrivial. ∎ (Computational witness, non-scaling case: on the circle, an independent random drift and a generic sum drift gave τ* ≈ 27.21 and τ* ≈ 14.71 respectively; analogous separations occurred on every complex with nontrivial homology.)

This confirms and sharpens the source's claim that loss is "relational": the drift is not bookkeeping but a constitutive part of the invariant.

## 4. Stability theorem

The source drafts list "persistence stability" as an open gap. For sum drifts, stability is a theorem, and a short one.

**Theorem (Lipschitz stability of τ* for sum drifts).** Let Δ_w and Δ_w′ be sum drifts for weight vectors w, w′, both admissible. Then

  |τ*(Δ_w) − τ*(Δ_w′)| ≤ ‖w − w′‖₁.

*Proof sketch.* For chains a, b over 𝔽₂, the pairwise gap satisfies Δ_w(a) − Δ_w(b) = w·(a − b), where the vector a − b has entries in {−1, 0, 1}. Replacing w by w′ therefore shifts each gap by |(w − w′)·(a − b)| ≤ ‖w − w′‖₁. The drift distance d(a, Bₙ) is a minimum of absolute gaps and τ* is a maximum of drift distances; minima and maxima preserve a common Lipschitz bound. ∎

*The constant is essentially tight, and the proof above corrects a loose first version.* A first proof bounded the two drift values separately, giving constant 2; randomized stress testing (1,520 perturbations across 152 complexes, including the Császár torus) produced a worst observed ratio |Δτ*| / ‖δw‖₁ of 0.9868, which falsified tightness of the constant 2 and pointed to the gap-based argument yielding constant 1.

The argument generalizes: any parametric drift family in which Δ_w(c) is uniformly Lipschitz in the parameter, uniformly over chains, yields a Lipschitz τ*. The theorem answers the stability gap for the drift class where the framework's strongest results live (Section 5); stability for arbitrary admissible drifts is meaningless without a topology on the drift space and is not claimed.

## 5. Separation from persistent homology

The decisive question for this construction is whether it is one-parameter persistent homology in different notation. The answer is no, and the proof is an explicit computed counterexample.

**Setup.** A weighting of a simplicial complex induces a sublevel filtration, whose persistent H₁ is computed here by standard boundary-matrix reduction over 𝔽₂ — the barcodes below are outputs of that algorithm, not assertions.

**Theorem (Separation).** There exist two weightings of the same complex whose sublevel H₁ barcodes are identical but whose extinction tolerances under an admissible sum drift differ. Consequently, no function of the persistence diagram computes τ*, and the invariant (C•, Δ_w) ↦ τ* is strictly finer than the sublevel barcode.

*The counterexample.* Take the complex consisting of a hollow triangle on vertices {0,1,2} wedged at vertex 0 with a filled triangle on {0,3,4}; vertices carry weight 0 and the 2-cell carries weight 6 in both weightings. The edge weights are:

- Weighting A: hollow edges (5, 2, 1); filled-triangle edges (4, 1.5, 1.2).
- Weighting B: hollow edges (5, 4.5, 4.4); filled-triangle edges (4, 3.9, 3.8).

In both weightings, each 1-cycle closes at the maximum weight of its own edges — 5 for the hollow cycle, 4 for the filled-triangle boundary — and the 2-cell entering at weight 6 kills the latter class. The computed barcode is therefore the same for both: one finite bar (4, 6) and one essential bar (5, ∞).

The sum drift sees what the barcode cannot. Under Weighting A the drift values of the nonzero cycles are 8 (hollow), 6.7 (filled boundary), and 14.7 (their sum), with B₁ = {0, filled boundary}; the drift distances are 1.3 and 8, so τ* = 8. Under Weighting B the corresponding values are 13.9, 11.7, and 25.6, giving distances 2.2 and 13.9, so τ* = 13.9. Identical barcodes; τ* of 8 versus 13.9. ∎

*Robustness of the separation.* The designed counterexample is not an isolated artifact. In randomized testing, for each complex with nontrivial H₁ every edge weight that is not an endpoint of an H₁ bar was jittered within its order-preserving window — a perturbation that provably (and, in every instance, verifiably by recomputation) leaves the H₁ barcode unchanged. Across 111 such nondegenerate instances, including the Császár torus, τ* changed in 110 (99.1%), with a median relative change of 3% and a maximum of 87%. This suggests that τ* generically retains information discarded by the ordinary persistence barcode for this admissible drift class.

*Scope of the exclusion.* Because persistence landscapes, persistence images, and every other vectorization computed from the diagram alone are functions of the barcode, the separation theorem excludes all of them at once: no diagram-derived invariant computes τ*. What the theorem does not address are constructions carrying strictly more data than a single diagram — vineyards (diagram families over a parameter) and decorated diagrams (with representative cycles attached) — which remain candidates for recovering τ* and belong to the open comparison of §6.

**Companion observation (the persistence-shaped drift is inadmissible).** The functional Δ_max(a) = maximum weight in the support of a — precisely the functional under which tolerance data would shadow the barcode — is not injective and therefore violates the admissibility axiom. Its generic regularization (max plus an ε-scaled sum tiebreak) restores admissibility, and its τ* values on the counterexample pair agree to leading order (1.000008 versus 1.000014, the difference being the ε tiebreak itself). Informally: the one drift that would collapse this theory into persistence is barred by the theory's own axioms, and the drifts the axioms admit carry strictly more information than the barcode. The novelty of the construction lives exactly where its axioms point.

## 6. What is not claimed, and open problems

*Novelty caveat.* The separation theorem is stated against the **one-parameter sublevel barcode**. It does not by itself establish that tolerance-modified exactness is new to mathematics. Sum-type functionals on cycles may embed into multiparameter persistence or into generalized persistence frameworks (e.g., Patel-style generalized diagrams), where richer invariants already exist. A literature comparison against those frameworks is the outstanding prerequisite for any novelty claim, and it is a reading task, not a computation.

*Open problems.*

1. Comparison with multiparameter and generalized persistence (the novelty question above), including the *reparametrization objection*: could τ*(Δ_w) be the barcode invariant of some other filtration constructed naturally from the same weights? Unrestricted, the question is vacuous — any single number can be encoded in a contrived barcode — so the real task is to formulate and test it against standard, functorial constructions (reweighted sublevel filtrations, multiparameter modules, generalized diagrams).
2. A canonical or preferred choice of drift, or a classification of admissible drift families with useful structure. At present the sum drifts are the only class with both a stability theorem and a separation theorem.
3. Deformation-valued drifts: replacing Δ : Cₙ → ℝ with Δ : Cₙ → Cₙ or Δ : Cₙ → M for a metric space M, so that drift distance compares chains rather than scalar measurements. This is a different theory with a different admissibility axiom, and none of the present results transfer automatically.
4. Computational complexity: the definitions require minimizing |Δ(a) − Δ(b)| over the boundary space, which has exponentially many elements. For sum drifts this is a subset-sum-flavored nearest-point problem and is plausibly NP-hard in general; efficient algorithms or hardness proofs are open. All verifications in this note used full enumeration on small complexes.
5. Extension from 𝔽₂ to arbitrary finite fields, where chains are no longer 0/1 vectors and the stability constant changes.
6. Behavior of L̄ₙ(τ) as a curve — whether the full function of τ, rather than the single number τ*, separates complexes or drifts that τ* alone cannot.

## 7. Reproducibility

- `tolerance_exactness.py` — 𝔽₂ chain-complex machinery, corrected definitions, and the verification suite for Propositions 1–5 on the five test complexes, including the case demonstrating that the naive span definition of loss dimension overcounts.
- `persistence_comparison.py` — sublevel persistence via boundary-matrix reduction, the barcode-equality verification for the counterexample pair, the admissibility test excluding Δ_max, and the τ* computations establishing the separation theorem. The Lipschitz corroboration is a five-line perturbation loop over the same machinery.
- `robust_test.py` — the randomized stress battery: 152 instances (the Császár torus with |Z₁| = 32,768 and |B₁| = 8,192, a wedge of four circles, and 150 random 2-complexes), testing Propositions 1, 2, 4, and the scaling form of Proposition 5 on every instance, the stability ratio over 1,520 perturbations, and the barcode-preserving-jitter separation test with per-instance recomputation of the barcode. All property tests passed on all instances; this suite is what exposed the loose constant in the first stability proof.

Every number appearing in this note is produced by these scripts from stated inputs.
