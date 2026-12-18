---
slug: "debris-as-predictive-compression"
title: "Debris as Predictive Compression: An Exact Return Bias and an Open Equation Spine for Observer-Relative Coupling"
pubDate: 2026-09-17
updated: 2026-12-17
author: "Nicole Flynn"
description: "Can unrealized transitions leave detectable residue? A four-state stochastic model yields an exact 4.95% return bias, then maps an open path from predictive compression to observer-relative geometry, coupled debris fields and changing admissibility."
summary: "Can transitions that never happened leave residue? A four-state model with an exact 4.95% return bias."
status: "published"
featured: true
featuredOrder: 3
draft: false
doi: "10.66516/dpc0926"
topics: ["Mathematics & Geometry", "Physics"]
tags: ["Physical Sciences and Mathematics"]
ghostSlug: "debris-as-predictive-compression"
---

*Technical Research Note v0.4, December 17, 2026. Contents: equation spine (§§1–15 and the research progression), companion note I, companion note II.*

**Summary of v0.4.** Three corrections, all in companion note II. The theorem, its closed form and every reported number are unchanged.

**Change log**

- **v0.4, December 17, 2026.** Companion note II, §0: the intervention identifies dependence of the first-return transition law, not of the admissible set. §1.3: the sampled monotonicity check is replaced by a coupling proof for <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>≥</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">m\ge2</annotation></semantics></math>; <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">m=1</annotation></semantics></math> is noted as degenerate. §3.2: the zero-weight countermodel is restated with a suppression flag updated at every step. Verdicts 1 and 4 are brought into line.
- **v0.3, September 18, 2026.** Added companion note II (<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mi>n</mi></msub><annotation encoding="application/x-tex">K_n</annotation></semantics></math> identifiability). Corrected the restoration-timing conclusion in §8a and in companion note I, §3.
- **v0.2, September 17, 2026.** Added §8a and companion note I (mechanism stress tests).
- **v0.1, September 17, 2026.** First publication.

This note is written for readers who want the mathematics and not the motivation. It contains one theorem and one open spine, kept separate.

**Theorem.** In the four-state process defined at (18)–(25), where activation of available but unrealized transitions can remove edges from the admissible set, the probability of repeating the initial transition
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mo>→</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">1\to2</annotation></semantics></math>
on the first return to state
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>1</mn><annotation encoding="application/x-tex">1</annotation></semantics></math>
is

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><msub><mi>T</mi><mn>1</mn></msub></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.222em"></mspace><mo stretchy="true" form="infix">|</mo><mspace width="0.222em"></mspace><msub><mi>r</mi><mn>0</mn></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.222em"></mspace><msub><mi>T</mi><mn>1</mn></msub><mo>&lt;</mo><mi>∞</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac><mn>2297</mn><mn>6000</mn></mfrac><mo>≈</mo><mn>0.3828</mn><mo>,</mo></mrow><annotation encoding="application/x-tex">
\Pr\left(r_{T_1}=(1,2)\ \middle|\ r_0=(1,2),\ T_1&lt;\infty\right)=\frac{2297}{6000}\approx0.3828,
</annotation></semantics></math>

against the null model’s value of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>3</mn></mrow><annotation encoding="application/x-tex">1/3</annotation></semantics></math>
. The return bias
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>B</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><mo>=</mo><mn>99</mn><mi>/</mi><mn>2000</mn></mrow><annotation encoding="application/x-tex">B_{\mathrm{return}}=99/2000</annotation></semantics></math>
is a functional of realized paths alone. It separates the model from every stationary Markov chain on the visible states, including one with re-fit transition probabilities. It does not identify residue from unrealized transitions as the mechanism; another hidden-memory process that favors the last realized edge could reproduce the same return bias. Derivation at (30a)–(30d); status at the end of §8; parameter law and mechanism tests at §8a.

**Open spine.** Sections 9–15 record an observer-relative extension, compression, effective geometry, opposition-weighted coupling, coupled residue, history-dependent coupling, multiscale inference, as typed maps and constraints. No theorem joins it to the four-state result. The status line under (53) says exactly which equations are published, which are schema, which are derived and which are open.

The three failure modes a reader should check for are: whether the projection in §3 is named before memory is claimed; whether (44) is constrained enough to predict anything; and whether any map in §§9–15 has quietly inherited the status of (30).

---

Labels distinguish published mathematics, existing schema, derived results and open extensions.

---

### 1. Observer restriction — *published Markov-trace mathematics*

For a Markov kernel
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>P</mi><annotation encoding="application/x-tex">P</annotation></semantics></math>
, visible window
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>A</mi><annotation encoding="application/x-tex">A</annotation></semantics></math>
and inaccessible complement
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>A</mi><mi>′</mi></mrow><annotation encoding="application/x-tex">A&#39;</annotation></semantics></math>
,

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>P</mi><mi>A</mi></msub><mo>=</mo><msub><mi>I</mi><mi>A</mi></msub><mi>P</mi><mrow><mo stretchy="true" form="prefix">[</mo><munderover><mo>∑</mo><mrow><mi>k</mi><mo>=</mo><mn>0</mn></mrow><mo accent="false">∞</mo></munderover><msup><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>I</mi><mrow><mi>A</mi><mi>′</mi></mrow></msub><mi>P</mi><mo stretchy="true" form="postfix">)</mo></mrow><mi>k</mi></msup><msub><mi>I</mi><mi>A</mi></msub><mo stretchy="true" form="postfix">]</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
P_A = I_A P \left[\sum_{k=0}^{\infty}(I_{A&#39;}P)^k I_A\right].
</annotation></semantics></math>
(1)

The observer’s effective dynamics include excursions through states outside its window. Distinct generators may produce the same trace:

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mi>P</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow></msup><mo>≠</mo><msup><mi>P</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow></msup><mo>,</mo><mspace width="2.0em"></mspace><msubsup><mi>P</mi><mi>A</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow></msubsup><mo>=</mo><msubsup><mi>P</mi><mi>A</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow></msubsup><mi>.</mi></mrow><annotation encoding="application/x-tex">
P^{(1)}\neq P^{(2)},\qquad P_A^{(1)}=P_A^{(2)}.
</annotation></semantics></math>
(2)

---

### 2. Realization and admissible motion — *existing schema*

Let
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>ℰ</mi><annotation encoding="application/x-tex">\mathscr E</annotation></semantics></math>
be the internal-state bundle and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>𝒳</mi><mo>=</mo><mi>Γ</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>ℰ</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\mathcal X=\Gamma(\mathscr E)</annotation></semantics></math>
.

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ℜ</mi><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>M</mi><mo>,</mo><mi>ℰ</mi><mo>,</mo><mi>Φ</mi><mo>,</mo><mi>h</mi><mo>,</mo><mi>Π</mi><mo>,</mo><msub><mi>𝒟</mi><mi>μ</mi></msub><mo>,</mo><mi>W</mi><mo>,</mo><msub><mi>𝒜</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathfrak R=(M,\mathscr E,\Phi,h,\Pi,\mathcal D_\mu,W,\mathcal A_t).
</annotation></semantics></math>
(3)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mover><mi>Φ</mi><mo accent="true">̇</mo></mover><mi>t</mi></msub><mo>=</mo><msub><mi>P</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">[</mo><msub><mi>F</mi><mi>μ</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>Φ</mi><mi>t</mi></msub><mo>,</mo><msub><mi>h</mi><mi>t</mi></msub><mo>,</mo><mi>t</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">]</mo></mrow><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>P</mi><mi>t</mi></msub><mo>:</mo><msub><mi>T</mi><msub><mi>Φ</mi><mi>t</mi></msub></msub><mi>𝒳</mi><mo>→</mo><msub><mi>T</mi><msub><mi>𝒜</mi><mi>t</mi></msub></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>Φ</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
\dot\Phi_t=P_t\left[F_\mu(\Phi_t,h_t,t)\right],\qquad P_t:T_{\Phi_t}\mathcal X\longrightarrow T_{\mathcal A_t}(\Phi_t).
</annotation></semantics></math>
(4)

History may alter the admissible geometry of future motion, not only the next point.

---

### 3. Projection and memory — *standard Mori–Zwanzig, applied*

Let
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>𝒫</mi><annotation encoding="application/x-tex">\mathcal P</annotation></semantics></math>
retain selected variables and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mi>𝒫</mi><mo>⊥</mo></msup><mo>=</mo><mn>1</mn><mo>−</mo><mi>𝒫</mi></mrow><annotation encoding="application/x-tex">\mathcal P^\perp=1-\mathcal P</annotation></semantics></math>
.

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac><mi>d</mi><mrow><mi>d</mi><mi>t</mi></mrow></mfrac><mi>𝒫</mi><msub><mi>u</mi><mi>t</mi></msub><mo>=</mo><mi>𝒫</mi><mi>ℒ</mi><mi>𝒫</mi><msub><mi>u</mi><mi>t</mi></msub><mo>+</mo><msubsup><mo>∫</mo><mn>0</mn><mi>t</mi></msubsup><msub><mi>K</mi><mrow><mi mathvariant="normal">M</mi><mi mathvariant="normal">Z</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>s</mi><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.167em"></mspace><mi>𝒫</mi><msub><mi>u</mi><mrow><mi>t</mi><mo>−</mo><mi>s</mi></mrow></msub><mspace width="0.167em"></mspace><mi>d</mi><mi>s</mi><mo>+</mo><msub><mi>F</mi><mi>t</mi></msub><mo>,</mo></mrow><annotation encoding="application/x-tex">
\frac{d}{dt}\mathcal P u_t=\mathcal P\mathcal L\mathcal P u_t+\int_0^t K_{\mathrm{MZ}}(s)\,\mathcal P u_{t-s}\,ds+F_t,
</annotation></semantics></math>
(5)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>K</mi><mrow><mi mathvariant="normal">M</mi><mi mathvariant="normal">Z</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>s</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mi>𝒫</mi><mi>ℒ</mi><mspace width="0.167em"></mspace><msup><mi>e</mi><mrow><mi>s</mi><msup><mi>𝒫</mi><mo>⊥</mo></msup><mi>ℒ</mi></mrow></msup><mspace width="0.167em"></mspace><msup><mi>𝒫</mi><mo>⊥</mo></msup><mi>ℒ</mi><mi>.</mi></mrow><annotation encoding="application/x-tex">
K_{\mathrm{MZ}}(s)=\mathcal P\mathcal L\,e^{s\mathcal P^\perp\mathcal L}\,\mathcal P^\perp\mathcal L.
</annotation></semantics></math>
(6)

The question is whether residue projected out of the visible description produces a nonzero memory term, and whether its form depends on previously constructed admissibility. The projection must be named: in the four-state toy,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>Φ</mi><mi>t</mi></msub><mo>,</mo><msub><mi>q</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(\Phi_t,q_t)</annotation></semantics></math>
of (27) is a Markov state, so the kernel for that projection vanishes identically; memory appears only under the realized-path projection
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>Φ</mi><mi>t</mi></msub><mo>,</mo><msub><mi>h</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(\Phi_t,h_t)</annotation></semantics></math>
, where (31) exhibits it.

---

### 4. Prospective branching — *proposed discrete schema*

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Z</mi><mi>t</mi></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>Φ</mi><mi>t</mi></msub><mo>,</mo><msub><mi>D</mi><mi>t</mi></msub><mo>,</mo><msub><mi>h</mi><mi>t</mi></msub><mo>,</mo><msub><mi>𝒜</mi><mi>t</mi></msub><mo>,</mo><msub><mi>L</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
Z_t=(\Phi_t,D_t,h_t,\mathcal A_t,L_t).
</annotation></semantics></math>
(7)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>ℬ</mi><mi>t</mi></msub><mo>=</mo><mo>Br</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>P</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">[</mo><msub><mi>F</mi><mi>μ</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>Φ</mi><mi>t</mi></msub><mo>,</mo><msub><mi>h</mi><mi>t</mi></msub><mo>,</mo><mi>t</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">]</mo></mrow><mo>;</mo><mspace width="0.222em"></mspace><msub><mi>𝒜</mi><mi>t</mi></msub><mo>,</mo><msub><mi>L</mi><mi>t</mi></msub><mo>,</mo><msub><mi>ξ</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathcal B_t=\operatorname{Br}\left(P_t[F_\mu(\Phi_t,h_t,t)];\ \mathcal A_t,L_t,\xi_t\right).
</annotation></semantics></math>
(8)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>r</mi><mi>t</mi></msub><mo>=</mo><msub><mo>Sel</mo><mi>W</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>ℬ</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>U</mi><mi>t</mi></msub><mo>=</mo><msub><mi>ℬ</mi><mi>t</mi></msub><mo>∖</mo><mo stretchy="false" form="prefix">{</mo><msub><mi>r</mi><mi>t</mi></msub><mo stretchy="false" form="postfix">}</mo><mi>.</mi></mrow><annotation encoding="application/x-tex">
r_t=\operatorname{Sel}_W(\mathcal B_t),\qquad U_t=\mathcal B_t\setminus\{r_t\}.
</annotation></semantics></math>
(9)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Φ</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><mo>End</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
\Phi_{t+1}=\operatorname{End}(r_t).
</annotation></semantics></math>
(10)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>D</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><mi>𝒬</mi><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>D</mi><mi>t</mi></msub><mo>,</mo><msub><mi>U</mi><mi>t</mi></msub><mo>,</mo><msub><mi>L</mi><mi>t</mi></msub><mo>,</mo><mi>W</mi><mo>,</mo><msub><mi>r</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
D_{t+1}=\mathcal Q(D_t,U_t,L_t,W,r_t).
</annotation></semantics></math>
(11)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>h</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><mi>ℋ</mi><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>h</mi><mi>t</mi></msub><mo>,</mo><msub><mi>r</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>L</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><mi>ℒ</mi><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>L</mi><mi>t</mi></msub><mo>,</mo><msub><mi>r</mi><mi>t</mi></msub><mo>,</mo><msub><mi>ξ</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
h_{t+1}=\mathcal H(h_t,r_t),\qquad L_{t+1}=\mathcal L(L_t,r_t,\xi_t).
</annotation></semantics></math>
(12)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝒜</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><msub><mi>𝒢</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>𝒜</mi><mi>t</mi></msub><mo>,</mo><msub><mi>h</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>,</mo><msub><mi>L</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>,</mo><msub><mi>r</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>∖</mo><msub><mi>R</mi><mi>D</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>D</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathcal A_{t+1}=\mathcal G_0(\mathcal A_t,h_{t+1},L_{t+1},r_t)\setminus R_D(D_{t+1}).
</annotation></semantics></math>
(13)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mtext mathvariant="normal">Null model:</mtext><mspace width="1.0em"></mspace><msub><mi>R</mi><mi>D</mi></msub><mo>≡</mo><mi>⌀</mi><mi>.</mi></mrow><annotation encoding="application/x-tex">
\text{Null model:}\quad R_D\equiv\varnothing.
</annotation></semantics></math>
(14)

---

### 5. Non-detection and causal attribution — *observation limit*

For an incomplete or non-injective witness,

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>W</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>D</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0</mn><mspace width="0.222em"></mspace><mo>⇏</mo><mspace width="0.222em"></mspace><msub><mi>D</mi><mi>t</mi></msub><mo>=</mo><mn>0</mn><mi>.</mi></mrow><annotation encoding="application/x-tex">
W_t(D_t)=0\ \not\Rightarrow\ D_t=0.
</annotation></semantics></math>
(15)

This does not establish that debris exists. A legal intervention changes unrealized availability without changing the realized transition:

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mo>Sel</mo><mi>W</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msubsup><mi>ℬ</mi><mi>t</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow></msubsup><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><msub><mo>Sel</mo><mi>W</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msubsup><mi>ℬ</mi><mi>t</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo stretchy="true" form="postfix">)</mo></mrow></msubsup><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><msub><mi>r</mi><mi>t</mi></msub><mi>.</mi></mrow><annotation encoding="application/x-tex">
\operatorname{Sel}_W(\mathcal B_t^{(1)})=\operatorname{Sel}_W(\mathcal B_t^{(0)})=r_t.
</annotation></semantics></math>
(16)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Δ</mi><mi>k</mi></msub><mo>=</mo><mo>Contrast</mo><mrow><mo stretchy="true" form="prefix">(</mo><mo>Law</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>𝒪</mi><mrow><mi>t</mi><mo>+</mo><mi>k</mi></mrow></msub><mo>∣</mo><mo>do</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>ℬ</mi><mi>t</mi></msub><mo>=</mo><msubsup><mi>ℬ</mi><mi>t</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow></msubsup><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><msub><mi>H</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.222em"></mspace><mo>Law</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>𝒪</mi><mrow><mi>t</mi><mo>+</mo><mi>k</mi></mrow></msub><mo>∣</mo><mo>do</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>ℬ</mi><mi>t</mi></msub><mo>=</mo><msubsup><mi>ℬ</mi><mi>t</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo stretchy="true" form="postfix">)</mo></mrow></msubsup><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><msub><mi>H</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
\Delta_k=\operatorname{Contrast}\left(\operatorname{Law}(\mathcal O_{t+k}\mid \operatorname{do}(\mathcal B_t=\mathcal B_t^{(1)}),H_t),\ \operatorname{Law}(\mathcal O_{t+k}\mid \operatorname{do}(\mathcal B_t=\mathcal B_t^{(0)}),H_t)\right).
</annotation></semantics></math>
(17)

---

### 6. Four-state realization — *fully specified specialization*

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>𝒳</mi><mo>=</mo><mo stretchy="false" form="prefix">{</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo>,</mo><mn>3</mn><mo>,</mo><mn>4</mn><mo stretchy="false" form="postfix">}</mo><mo>,</mo><mspace width="2.0em"></mspace><mi>𝖤</mi><mo>=</mo><mo stretchy="false" form="prefix">{</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>i</mi><mo>,</mo><mi>j</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>:</mo><mi>i</mi><mo>≠</mo><mi>j</mi><mo stretchy="false" form="postfix">}</mo><mo>,</mo><mspace width="2.0em"></mspace><mrow><mo stretchy="true" form="prefix">|</mo><mi>𝖤</mi><mo stretchy="true" form="postfix">|</mo></mrow><mo>=</mo><mn>12</mn><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathcal X=\{1,2,3,4\},\qquad \mathsf E=\{(i,j):i\neq j\},\qquad |\mathsf E|=12.
</annotation></semantics></math>
(18)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>θ</mi><mo>=</mo><mfrac displaystyle="false"><mn>1</mn><mn>3</mn></mfrac><mo>,</mo><mspace width="2.0em"></mspace><mi>λ</mi><mo>=</mo><mfrac displaystyle="false"><mn>1</mn><mn>2</mn></mfrac><mo>,</mo><mspace width="2.0em"></mspace><mi>τ</mi><mo>=</mo><mfrac displaystyle="false"><mn>7</mn><mn>10</mn></mfrac><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>Φ</mi><mn>0</mn></msub><mo>=</mo><mn>1</mn><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>D</mi><mn>0</mn></msub><mo>≡</mo><mn>0</mn><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>𝒜</mi><mn>0</mn></msub><mo>=</mo><mi>𝖤</mi><mi>.</mi></mrow><annotation encoding="application/x-tex">
\theta=\tfrac13,\qquad \lambda=\tfrac12,\qquad \tau=\tfrac7{10},\qquad \Phi_0=1,\qquad D_0\equiv0,\qquad \mathcal A_0=\mathsf E.
</annotation></semantics></math>
(19)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝒞</mi><mi>t</mi></msub><mo>=</mo><mo stretchy="false" form="prefix">{</mo><mspace width="0.167em"></mspace><mi>e</mi><mo>∈</mo><msub><mi>𝒜</mi><mi>t</mi></msub><mo>:</mo><mspace width="0.222em"></mspace><mi>e</mi><mrow><mspace width="0.333em"></mspace><mtext mathvariant="normal"> leaves </mtext><mspace width="0.333em"></mspace></mrow><msub><mi>Φ</mi><mi>t</mi></msub><mspace width="0.167em"></mspace><mo stretchy="false" form="postfix">}</mo><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathcal C_t=\{\,e\in\mathcal A_t:\ e\text{ leaves }\Phi_t\,\}.
</annotation></semantics></math>
(20)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>∼</mo><mo>Uniform</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.222em"></mspace><mrow><mspace width="0.333em"></mspace><mtext mathvariant="normal"> i.i.d. for </mtext><mspace width="0.333em"></mspace></mrow><mi>e</mi><mo>∈</mo><msub><mi>𝒞</mi><mi>t</mi></msub><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>a</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0</mn><mspace width="0.222em"></mspace><mrow><mspace width="0.333em"></mspace><mtext mathvariant="normal"> for </mtext><mspace width="0.333em"></mspace></mrow><mi>e</mi><mo>∉</mo><msub><mi>𝒞</mi><mi>t</mi></msub><mi>.</mi></mrow><annotation encoding="application/x-tex">
a_t(e)\sim\operatorname{Uniform}(0,1)\ \text{ i.i.d. for } e\in\mathcal C_t,\qquad a_t(e)=0\ \text{ for } e\notin\mathcal C_t.
</annotation></semantics></math>
(21)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>ℬ</mi><mi>t</mi></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">{</mo><mtable><mtr><mtd columnalign="left" style="text-align: left"><mo stretchy="false" form="prefix">{</mo><mi>e</mi><mo>∈</mo><msub><mi>𝒞</mi><mi>t</mi></msub><mo>:</mo><mspace width="0.222em"></mspace><msub><mi>a</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>&gt;</mo><mi>θ</mi><mo stretchy="false" form="postfix">}</mo><mo>,</mo></mtd><mtd columnalign="left" style="text-align: left"><mtext mathvariant="normal">if nonempty</mtext><mo>,</mo></mtd></mtr><mtr><mtd columnalign="left" style="text-align: left"><mo stretchy="false" form="prefix">{</mo><mo>arg</mo><munder><mo>max</mo><mrow><mi>e</mi><mo>∈</mo><msub><mi>𝒞</mi><mi>t</mi></msub></mrow></munder><msub><mi>a</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="false" form="postfix">}</mo><mo>,</mo></mtd><mtd columnalign="left" style="text-align: left"><mtext mathvariant="normal">otherwise</mtext><mi>.</mi></mtd></mtr></mtable></mrow></mrow><annotation encoding="application/x-tex">
\mathcal B_t=
\begin{cases}
\{e\in\mathcal C_t:\ a_t(e)&gt;\theta\}, &amp; \text{if nonempty},\\[3pt]
\{\arg\max_{e\in\mathcal C_t}a_t(e)\}, &amp; \text{otherwise}.
\end{cases}
</annotation></semantics></math>
(22)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>r</mi><mi>t</mi></msub><mo>=</mo><mo>arg</mo><munder><mo>max</mo><mrow><mi>e</mi><mo>∈</mo><msub><mi>ℬ</mi><mi>t</mi></msub></mrow></munder><msub><mi>a</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>U</mi><mi>t</mi></msub><mo>=</mo><msub><mi>ℬ</mi><mi>t</mi></msub><mo>∖</mo><mo stretchy="false" form="prefix">{</mo><msub><mi>r</mi><mi>t</mi></msub><mo stretchy="false" form="postfix">}</mo><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>Φ</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><mo>head</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
r_t=\arg\max_{e\in\mathcal B_t}a_t(e),\qquad U_t=\mathcal B_t\setminus\{r_t\},\qquad \Phi_{t+1}=\operatorname{head}(r_t).
</annotation></semantics></math>
(23)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>D</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mi>λ</mi><msub><mi>D</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>+</mo><msub><mi>a</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.167em"></mspace><mn>𝟏</mn><mrow><mo stretchy="true" form="prefix">[</mo><mi>e</mi><mo>∈</mo><msub><mi>U</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">]</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
D_{t+1}(e)=\lambda D_t(e)+a_t(e)\,\mathbf 1[e\in U_t].
</annotation></semantics></math>
(24)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝒜</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><msub><mi>𝒜</mi><mi>t</mi></msub><mo>∖</mo><mo stretchy="false" form="prefix">{</mo><mspace width="0.167em"></mspace><mi>e</mi><mo>:</mo><mspace width="0.222em"></mspace><msub><mi>D</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>&gt;</mo><mi>τ</mi><mspace width="0.167em"></mspace><mo stretchy="false" form="postfix">}</mo><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathcal A_{t+1}=\mathcal A_t\setminus\{\,e:\ D_{t+1}(e)&gt;\tau\,\}.
</annotation></semantics></math>
(25)

Ties in
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>arg</mo><mo>max</mo></mrow><annotation encoding="application/x-tex">\arg\max</annotation></semantics></math>
have probability zero under the continuous activation law; all selections are therefore understood almost surely.
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>𝒞</mi><mi>t</mi></msub><annotation encoding="application/x-tex">\mathcal C_t</annotation></semantics></math>
is nonempty on every reachable state:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>r</mi><mi>t</mi></msub><mo>∉</mo><msub><mi>U</mi><mi>t</mi></msub></mrow><annotation encoding="application/x-tex">r_t\notin U_t</annotation></semantics></math>
, so the realized edge is never deleted at the step it is taken; a state with one admissible outgoing edge always realizes it. Induction from
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝒜</mi><mn>0</mn></msub><mo>=</mo><mi>𝖤</mi></mrow><annotation encoding="application/x-tex">\mathcal A_0=\mathsf E</annotation></semantics></math>
.

---

### 7. Predictive compression — *derived Markov representation*

Because deletion is permanent, each edge is represented by

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>q</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>∈</mo><mrow><mo stretchy="true" form="prefix">[</mo><mn>0</mn><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">]</mo></mrow><mo>∪</mo><mo stretchy="false" form="prefix">{</mo><mo>†</mo><mo stretchy="false" form="postfix">}</mo><mo>,</mo></mrow><annotation encoding="application/x-tex">
q_t(e)\in[0,\tau]\cup\{\dagger\},
</annotation></semantics></math>
(26)

with
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mo>†</mo><annotation encoding="application/x-tex">\dagger</annotation></semantics></math>
denoting deletion, and

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>Φ</mi><mi>t</mi></msub><mo>,</mo><msub><mi>q</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>∈</mo><mi>𝒳</mi><mo>×</mo><msup><mrow><mo stretchy="true" form="prefix">(</mo><mrow><mo stretchy="true" form="prefix">[</mo><mn>0</mn><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">]</mo></mrow><mo>∪</mo><mo stretchy="false" form="prefix">{</mo><mo>†</mo><mo stretchy="false" form="postfix">}</mo><mo stretchy="true" form="postfix">)</mo></mrow><mi>𝖤</mi></msup></mrow><annotation encoding="application/x-tex">
(\Phi_t,q_t)\in\mathcal X\times\left([0,\tau]\cup\{\dagger\}\right)^{\mathsf E}
</annotation></semantics></math>
(27)

is a Markov state for the toy. The compression chain is

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mtext mathvariant="normal">unrealized activation history</mtext><mspace width="0.222em"></mspace><mo>→</mo><mspace width="0.222em"></mspace><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>D</mi><mi>t</mi></msub><mo>,</mo><msub><mi>𝒜</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.222em"></mspace><mo>→</mo><mspace width="0.222em"></mspace><msub><mi>q</mi><mi>t</mi></msub><mspace width="0.222em"></mspace><mo>→</mo><mspace width="0.222em"></mspace><mtext mathvariant="normal">future realized-path law</mtext><mi>.</mi></mrow><annotation encoding="application/x-tex">
\text{unrealized activation history}\ \longrightarrow\ (D_t,\mathcal A_t)\ \longrightarrow\ q_t\ \longrightarrow\ \text{future realized-path law}.
</annotation></semantics></math>
(28)

Complete upstream histories are not in general recoverable from the compressed state.

---

### 8. Exact path-level result — *derived theorem for the toy*

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>T</mi><mn>1</mn></msub><mo>=</mo><mo>inf</mo><mo stretchy="false" form="prefix">{</mo><mi>t</mi><mo>≥</mo><mn>1</mn><mo>:</mo><mspace width="0.222em"></mspace><msub><mi>Φ</mi><mi>t</mi></msub><mo>=</mo><mn>1</mn><mo stretchy="false" form="postfix">}</mo><mi>.</mi></mrow><annotation encoding="application/x-tex">
T_1=\inf\{t\ge1:\ \Phi_t=1\}.
</annotation></semantics></math>
(29)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><msub><mi>T</mi><mn>1</mn></msub></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.222em"></mspace><mo stretchy="true" form="infix">|</mo><mspace width="0.222em"></mspace><msub><mi>r</mi><mn>0</mn></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.222em"></mspace><msub><mi>T</mi><mn>1</mn></msub><mo>&lt;</mo><mi>∞</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac><mn>2297</mn><mn>6000</mn></mfrac><mi>.</mi></mrow><annotation encoding="application/x-tex">
\Pr\left(r_{T_1}=(1,2)\ \middle|\ r_0=(1,2),\ T_1&lt;\infty\right)=\frac{2297}{6000}.
</annotation></semantics></math>
(30)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>B</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><mo>=</mo><mfrac><mn>2297</mn><mn>6000</mn></mfrac><mo>−</mo><mfrac><mn>1</mn><mn>3</mn></mfrac><mo>=</mo><mfrac><mn>99</mn><mn>2000</mn></mfrac><mo>=</mo><mn>0.0495</mn><mi>.</mi></mrow><annotation encoding="application/x-tex">
B_{\mathrm{return}}=\frac{2297}{6000}-\frac13=\frac{99}{2000}=0.0495.
</annotation></semantics></math>
(31)

Condition on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>r</mi><mn>0</mn></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">r_0=(1{,}2)</annotation></semantics></math>
, i.e.
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>x</mi><mo>:=</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mo>max</mo><mo stretchy="false" form="prefix">{</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>3</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>4</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">x:=a_0(1{,}2)=\max\{a_0(1{,}2),a_0(1{,}3),a_0(1{,}4)\}</annotation></semantics></math>
. A competitor
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>e</mi><mo>∈</mo><mo stretchy="false" form="prefix">{</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>3</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>4</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">e\in\{(1{,}3),(1{,}4)\}</annotation></semantics></math>
is deleted at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">t=1</annotation></semantics></math>
iff
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>&gt;</mo><mi>τ</mi></mrow><annotation encoding="application/x-tex">a_0(e)&gt;\tau</annotation></semantics></math>
, which implies
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>&gt;</mo><mi>θ</mi></mrow><annotation encoding="application/x-tex">a_0(e)&gt;\theta</annotation></semantics></math>
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>&lt;</mo><mi>x</mi></mrow><annotation encoding="application/x-tex">a_0(e)&lt;x</annotation></semantics></math>
. Let
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>∈</mo><mo stretchy="false" form="prefix">{</mo><mn>0</mn><mo>,</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">N\in\{0,1,2\}</annotation></semantics></math>
count deleted competitors. Edges out of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>1</mn><annotation encoding="application/x-tex">1</annotation></semantics></math>
can be deleted only while
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Φ</mi><mi>t</mi></msub><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">\Phi_t=1</annotation></semantics></math>
, and the deletion indicators are decided at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">t=0</annotation></semantics></math>
independently of the excursion on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false" form="prefix">{</mo><mn>2</mn><mo>,</mo><mn>3</mn><mo>,</mo><mn>4</mn><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">\{2,3,4\}</annotation></semantics></math>
, hence independently of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false" form="prefix">{</mo><msub><mi>T</mi><mn>1</mn></msub><mo>&lt;</mo><mi>∞</mi><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">\{T_1&lt;\infty\}</annotation></semantics></math>
. Before the first return, residue on edges leaving state
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>1</mn><annotation encoding="application/x-tex">1</annotation></semantics></math>
can only decay and cannot newly cross
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>τ</mi><annotation encoding="application/x-tex">\tau</annotation></semantics></math>
; the first-return result is therefore independent of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
. On return, activations are fresh and selection is uniform over the
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>3</mn><mo>−</mo><mi>N</mi></mrow><annotation encoding="application/x-tex">3-N</annotation></semantics></math>
surviving edges:

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><msub><mi>T</mi><mn>1</mn></msub></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.222em"></mspace><mo stretchy="true" form="infix">|</mo><mspace width="0.222em"></mspace><msub><mi>r</mi><mn>0</mn></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.222em"></mspace><msub><mi>T</mi><mn>1</mn></msub><mo>&lt;</mo><mi>∞</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mi>𝔼</mi><mspace width="-0.167em"></mspace><mrow><mo stretchy="true" form="prefix">[</mo><mfrac><mn>1</mn><mrow><mn>3</mn><mo>−</mo><mi>N</mi></mrow></mfrac><mspace width="0.222em"></mspace><mo stretchy="true" form="infix">|</mo><mspace width="0.222em"></mspace><mi>x</mi><mrow><mspace width="0.333em"></mspace><mtext mathvariant="normal"> is the maximum</mtext></mrow><mo stretchy="true" form="postfix">]</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
\Pr\left(r_{T_1}=(1,2)\ \middle|\ r_0=(1,2),\ T_1&lt;\infty\right)=\mathbb E\!\left[\frac1{3-N}\ \middle|\ x\text{ is the maximum}\right].
</annotation></semantics></math>
(30a)

The unconditional joint density of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mi>x</mi><mo>,</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>3</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>4</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(x,a_0(1{,}3),a_0(1{,}4))</annotation></semantics></math>
is
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>1</mn><annotation encoding="application/x-tex">1</annotation></semantics></math>
on the unit cube. Equation (30b) integrates its unnormalized restriction to the event that
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>x</mi><annotation encoding="application/x-tex">x</annotation></semantics></math>
is maximal; division by the event probability
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>3</mn></mrow><annotation encoding="application/x-tex">1/3</annotation></semantics></math>
supplies the final factor of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>3</mn><annotation encoding="application/x-tex">3</annotation></semantics></math>
. Given
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>x</mi><annotation encoding="application/x-tex">x</annotation></semantics></math>
, each competitor independently lies in
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mi>τ</mi><mo>,</mo><mi>x</mi><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(\tau,x)</annotation></semantics></math>
with measure
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>:=</mo><mo>max</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo>,</mo><mi>x</mi><mo>−</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">m:=\max(0,x-\tau)</annotation></semantics></math>
and in
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false" form="prefix">(</mo><mn>0</mn><mo>,</mo><mi>τ</mi><mo stretchy="false" form="postfix">]</mo></mrow><annotation encoding="application/x-tex">(0,\tau]</annotation></semantics></math>
with measure
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>x</mi><mo>−</mo><mi>m</mi></mrow><annotation encoding="application/x-tex">x-m</annotation></semantics></math>
. Therefore

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>𝔼</mi><mspace width="-0.167em"></mspace><mrow><mo stretchy="true" form="prefix">[</mo><mfrac><mn>1</mn><mrow><mn>3</mn><mo>−</mo><mi>N</mi></mrow></mfrac><mo>;</mo><mspace width="0.222em"></mspace><mi>x</mi><mrow><mspace width="0.333em"></mspace><mtext mathvariant="normal"> is max</mtext></mrow><mo stretchy="true" form="postfix">]</mo></mrow><mo>=</mo><msubsup><mo>∫</mo><mn>0</mn><mi>τ</mi></msubsup><mfrac><msup><mi>x</mi><mn>2</mn></msup><mn>3</mn></mfrac><mspace width="0.167em"></mspace><mi>d</mi><mi>x</mi><mo>+</mo><msubsup><mo>∫</mo><mi>τ</mi><mn>1</mn></msubsup><mrow><mo stretchy="true" form="prefix">[</mo><mfrac><msup><mrow><mo stretchy="true" form="prefix">(</mo><mi>x</mi><mo>−</mo><mi>m</mi><mo stretchy="true" form="postfix">)</mo></mrow><mn>2</mn></msup><mn>3</mn></mfrac><mo>+</mo><mfrac><mrow><mn>2</mn><mi>m</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>x</mi><mo>−</mo><mi>m</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><mn>2</mn></mfrac><mo>+</mo><mfrac><msup><mi>m</mi><mn>2</mn></msup><mn>1</mn></mfrac><mo stretchy="true" form="postfix">]</mo></mrow><mi>d</mi><mi>x</mi><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathbb E\!\left[\frac1{3-N};\ x\text{ is max}\right]
=\int_0^{\tau}\frac{x^2}{3}\,dx+\int_{\tau}^{1}\left[\frac{(x-m)^2}{3}+\frac{2m(x-m)}{2}+\frac{m^2}{1}\right]dx .
</annotation></semantics></math>
(30b)

On
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false" form="prefix">(</mo><mi>τ</mi><mo>,</mo><mn>1</mn><mo stretchy="false" form="postfix">]</mo></mrow><annotation encoding="application/x-tex">(\tau,1]</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>x</mi><mo>−</mo><mi>m</mi><mo>=</mo><mi>τ</mi></mrow><annotation encoding="application/x-tex">x-m=\tau</annotation></semantics></math>
. With
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mo>=</mo><mfrac displaystyle="false"><mn>7</mn><mn>10</mn></mfrac></mrow><annotation encoding="application/x-tex">\tau=\tfrac7{10}</annotation></semantics></math>
the four pieces are

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msubsup><mo>∫</mo><mn>0</mn><mrow><mn>7</mn><mi>/</mi><mn>10</mn></mrow></msubsup><mfrac><msup><mi>x</mi><mn>2</mn></msup><mn>3</mn></mfrac><mspace width="0.167em"></mspace><mi>d</mi><mi>x</mi><mo>=</mo><mfrac><mn>343</mn><mn>9000</mn></mfrac><mo>,</mo><mspace width="2.0em"></mspace><msubsup><mo>∫</mo><mrow><mn>7</mn><mi>/</mi><mn>10</mn></mrow><mn>1</mn></msubsup><mfrac><msup><mi>τ</mi><mn>2</mn></msup><mn>3</mn></mfrac><mspace width="0.167em"></mspace><mi>d</mi><mi>x</mi><mo>=</mo><mfrac><mn>49</mn><mn>1000</mn></mfrac><mo>,</mo><mspace width="2.0em"></mspace><msubsup><mo>∫</mo><mrow><mn>7</mn><mi>/</mi><mn>10</mn></mrow><mn>1</mn></msubsup><mi>τ</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>x</mi><mo>−</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.167em"></mspace><mi>d</mi><mi>x</mi><mo>=</mo><mfrac><mn>63</mn><mn>2000</mn></mfrac><mo>,</mo><mspace width="2.0em"></mspace><msubsup><mo>∫</mo><mrow><mn>7</mn><mi>/</mi><mn>10</mn></mrow><mn>1</mn></msubsup><msup><mrow><mo stretchy="true" form="prefix">(</mo><mi>x</mi><mo>−</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mn>2</mn></msup><mspace width="0.167em"></mspace><mi>d</mi><mi>x</mi><mo>=</mo><mfrac><mn>9</mn><mn>1000</mn></mfrac><mi>.</mi></mrow><annotation encoding="application/x-tex">
\int_0^{7/10}\frac{x^2}{3}\,dx=\frac{343}{9000},\qquad
\int_{7/10}^{1}\frac{\tau^2}{3}\,dx=\frac{49}{1000},\qquad
\int_{7/10}^{1}\tau(x-\tau)\,dx=\frac{63}{2000},\qquad
\int_{7/10}^{1}(x-\tau)^2\,dx=\frac{9}{1000}.
</annotation></semantics></math>
(30c)

Summing and dividing by
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mfrac displaystyle="false"><mn>1</mn><mn>3</mn></mfrac><annotation encoding="application/x-tex">\tfrac13</annotation></semantics></math>
,

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>3</mn><mrow><mo stretchy="true" form="prefix">(</mo><mfrac><mn>343</mn><mn>9000</mn></mfrac><mo>+</mo><mfrac><mn>49</mn><mn>1000</mn></mfrac><mo>+</mo><mfrac><mn>63</mn><mn>2000</mn></mfrac><mo>+</mo><mfrac><mn>9</mn><mn>1000</mn></mfrac><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac><mn>2297</mn><mn>6000</mn></mfrac><mi>.</mi></mrow><annotation encoding="application/x-tex">
3\left(\frac{343}{9000}+\frac{49}{1000}+\frac{63}{2000}+\frac{9}{1000}\right)=\frac{2297}{6000}.
</annotation></semantics></math>
(30d)

Equivalently,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>N</mi><mo>=</mo><mn>0</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac displaystyle="false"><mn>98</mn><mn>125</mn></mfrac></mrow><annotation encoding="application/x-tex">\Pr(N=0)=\tfrac{98}{125}</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>N</mi><mo>=</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac displaystyle="false"><mn>189</mn><mn>1000</mn></mfrac></mrow><annotation encoding="application/x-tex">\Pr(N=1)=\tfrac{189}{1000}</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>N</mi><mo>=</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac displaystyle="false"><mn>27</mn><mn>1000</mn></mfrac></mrow><annotation encoding="application/x-tex">\Pr(N=2)=\tfrac{27}{1000}</annotation></semantics></math>
, and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac displaystyle="false"><mn>98</mn><mn>125</mn></mfrac><mo>⋅</mo><mfrac displaystyle="false"><mn>1</mn><mn>3</mn></mfrac><mo>+</mo><mfrac displaystyle="false"><mn>189</mn><mn>1000</mn></mfrac><mo>⋅</mo><mfrac displaystyle="false"><mn>1</mn><mn>2</mn></mfrac><mo>+</mo><mfrac displaystyle="false"><mn>27</mn><mn>1000</mn></mfrac><mo>⋅</mo><mn>1</mn><mo>=</mo><mfrac displaystyle="false"><mn>2297</mn><mn>6000</mn></mfrac></mrow><annotation encoding="application/x-tex">\tfrac{98}{125}\cdot\tfrac13+\tfrac{189}{1000}\cdot\tfrac12+\tfrac{27}{1000}\cdot1=\tfrac{2297}{6000}</annotation></semantics></math>
. Verified by exact symbolic integration and by Monte Carlo (
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2</mn><mo>×</mo><msup><mn>10</mn><mn>6</mn></msup></mrow><annotation encoding="application/x-tex">2\times10^6</annotation></semantics></math>
samples,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.3827</mn><annotation encoding="application/x-tex">0.3827</annotation></semantics></math>
).

The stationary Markov null gives
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>3</mn></mrow><annotation encoding="application/x-tex">1/3</annotation></semantics></math>
. The debris model produces observable path dependence; the statistic does not uniquely identify debris as its cause.

**Established.** Under (18)–(25), the process is distinguishable from every stationary Markov chain on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>𝒳</mi><annotation encoding="application/x-tex">\mathcal X</annotation></semantics></math>
, including one whose transition probabilities are re-fit to the data, using realized paths only. One-step marginals do not separate the models: by symmetry,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><mtext mathvariant="normal">next</mtext><mo>=</mo><mi>j</mi><mo>∣</mo><mrow><mtext mathvariant="normal">at </mtext><mspace width="0.333em"></mspace></mrow><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac displaystyle="false"><mn>1</mn><mn>3</mn></mfrac></mrow><annotation encoding="application/x-tex">\Pr(\text{next}=j\mid\text{at }1)=\tfrac13</annotation></semantics></math>
under both. Conditioning on the previously realized edge out of the same state does, by (31).

**Not established.** That residue from the unrealized set
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math>
is the mechanism. Another hidden-memory process that favors repeating the last realized edge out of a state could reproduce the same return bias. Causal attribution to
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math>
requires the intervention (16)–(17). Also not established: that any physical system carries such residue; that
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>τ</mi><annotation encoding="application/x-tex">\tau</annotation></semantics></math>
corresponds to a natural boundary rather than an inserted parameter.

**Artifact.** The bias is produced by permanent deletion in (25). A reversible admissibility rule would give a different, possibly vanishing, return bias; one such rule is tested in §8a. No monotonicity on later returns is asserted: the initially realized edge can itself be unrealized on a subsequent visit and then deleted.

**Problems and current status.** 1. First-return bias as a function of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(\theta,\tau)</annotation></semantics></math>
, including its independence from
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
; and later-return bias as a function of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>λ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(\theta,\lambda,\tau)</annotation></semantics></math>
and the number of prior visits. 2. A reversible admissibility rule replacing (25), and whether any return bias survives it. 3. The interventional contrast (17) computed on the legal window
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>θ</mi><mo>&lt;</mo><mi>η</mi><mo>&lt;</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><mn>0</mn></msub><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\theta&lt;\eta&lt;a_0(r_0)</annotation></semantics></math>
, where
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>η</mi><annotation encoding="application/x-tex">\eta</annotation></semantics></math>
is the imposed activation of an unrealized competitor. 4. The minimal predictive state of the unrealized activation history for the future realized-path law, and how much of it is captured by the family of return-bias statistics. *Status as of v0.2:* the first-return part of 1 is closed by (31a); the later-return part of 1 is simulated but has no closed form; 2 is tested for one restoration rule; 3 is computed exactly for the marginal and pinned designs; 4 is partially tested at the first- and second-return horizons. See §8a and the companion note.

---

### 8a. Parameter law and irreversibility dependence — *derived, with companion tests*

The first-return result of (30) is a special case of a closed law.
Let
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mo>max</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">h=\max(\theta,\tau)</annotation></semantics></math>
with
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo>≤</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">0\le\theta,\tau\le1</annotation></semantics></math>
.
For the permanent-deletion toy of (18)–(25), with uniform activations on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(0,1)</annotation></semantics></math>
,

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>1</mn><mo>−</mo><mfrac><mn>3</mn><mn>2</mn></mfrac><mi>h</mi><mo>+</mo><msup><mi>h</mi><mn>2</mn></msup><mo>−</mo><mfrac><mn>1</mn><mn>6</mn></mfrac><msup><mi>h</mi><mn>3</mn></msup><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>B</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac><mn>2</mn><mn>3</mn></mfrac><mo>−</mo><mfrac><mn>3</mn><mn>2</mn></mfrac><mi>h</mi><mo>+</mo><msup><mi>h</mi><mn>2</mn></msup><mo>−</mo><mfrac><mn>1</mn><mn>6</mn></mfrac><msup><mi>h</mi><mn>3</mn></msup><mi>.</mi></mrow><annotation encoding="application/x-tex">
p_{\mathrm{return}}(h)=1-\frac32h+h^2-\frac16h^3,
\qquad
B_{\mathrm{return}}(h)=\frac23-\frac32h+h^2-\frac16h^3.
</annotation></semantics></math>
(31a)

At
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>7</mn><mi>/</mi><mn>10</mn></mrow><annotation encoding="application/x-tex">h=7/10</annotation></semantics></math>
this recovers
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2297</mn><mi>/</mi><mn>6000</mn></mrow><annotation encoding="application/x-tex">2297/6000</annotation></semantics></math>
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>99</mn><mi>/</mi><mn>2000</mn></mrow><annotation encoding="application/x-tex">99/2000</annotation></semantics></math>
.
The law does not depend on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
.
In the first-return experiment,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
affects the probability of returning through trapping, but not the
conditional first-return selection probability. It may matter for later
returns and for other admissibility rules. There is no null region in
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mo>≤</mo><mi>θ</mi></mrow><annotation encoding="application/x-tex">\tau\le\theta</annotation></semantics></math>
:
there
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mi>θ</mi></mrow><annotation encoding="application/x-tex">h=\theta</annotation></semantics></math>
and the bias is larger,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>265</mn><mi>/</mi><mn>972</mn></mrow><annotation encoding="application/x-tex">265/972</annotation></semantics></math>
at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>θ</mi><mo>=</mo><mn>1</mn><mi>/</mi><mn>3</mn></mrow><annotation encoding="application/x-tex">\theta=1/3</annotation></semantics></math>
.
The bias vanishes only as
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>→</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">h\to1</annotation></semantics></math>
.

The effect depends on when restoration occurs relative to the first readout. Under one tested restoration rule, in which residue decays each step and a deleted edge is restored on arrival at its source once its residue has fallen to or below a threshold
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi></mrow><annotation encoding="application/x-tex">\tau'</annotation></semantics></math>
, the earliest possible return is two steps and the residue at the check is
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mi>η</mi><mo>≤</mo><mn>0.45</mn></mrow><annotation encoding="application/x-tex">\lambda\eta\le0.45</annotation></semantics></math>
for every activation in the legal window. At
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.6</mn></mrow><annotation encoding="application/x-tex">\tau'=0.6</annotation></semantics></math>
every deleted edge is therefore restored before the first return and the bias vanishes by construction; at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.2</mn></mrow><annotation encoding="application/x-tex">\tau'=0.2</annotation></semantics></math>
a reduced bias (0.356) and a reduced intervention step (−0.12) remain. These tests compare restoration timing, not degrees of reversibility. The exact
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>99</mn><mi>/</mi><mn>2000</mn></mrow><annotation encoding="application/x-tex">99/2000</annotation></semantics></math>
is a property of permanent deletion. See companion note II, §3.1 and §4.

Three hidden-memory alternatives with no record of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math>
were calibrated to the same first-return probability. Two diverge from
the debris process by the second return. The third, a visit-count
concentration rule, remains close across the first three returns and is
not cleanly separated by those path statistics; it is separated by the
legal intervention of (16)–(17): within the toy, raising an unrealized
competitor’s activation while holding
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>r</mi><mn>0</mn></msub><annotation encoding="application/x-tex">r_0</annotation></semantics></math>
fixed changes that competitor’s first-return selection probability from
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>10</mn><mi>/</mi><mn>27</mn></mrow><annotation encoding="application/x-tex">10/27</annotation></semantics></math>
to
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0</mn><annotation encoding="application/x-tex">0</annotation></semantics></math>
.
None of the three alternatives responds to that intervention, because
the intervened variable is absent from their update rules.

Full tables, the intervention designs, the compression comparison,
and the observer-map argument are in companion note I appended below; the general-
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>n</mi><annotation encoding="application/x-tex">n</annotation></semantics></math>
parameter law, the paired-arm intervention, and the identifiability limits are in companion note II. Nothing in either note tests (34)–(44).

---

### 9. Observer-relative compression — *open extension*

Let
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>H</mi><mi>t</mi></msub><annotation encoding="application/x-tex">H_t</annotation></semantics></math>
be a shared event record. Observer
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>i</mi><annotation encoding="application/x-tex">i</annotation></semantics></math>
receives

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msubsup><mi>Y</mi><mrow><mi>ρ</mi><mo>,</mo><mi>t</mi></mrow><mi>i</mi></msubsup><mo>=</mo><msub><mi>C</mi><mrow><mi>i</mi><mo>,</mo><mi>ρ</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>H</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
Y^i_{\rho,t}=C_{i,\rho}(H_t).
</annotation></semantics></math>
(32)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>C</mi><mi>F</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>H</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><msub><mi>H</mi><mi>t</mi></msub><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>C</mi><mi>C</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>H</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mi>π</mi><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>C</mi><mi>F</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>H</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
C_F(H_t)=H_t,\qquad C_C(H_t)=\pi\left(C_F(H_t)\right).
</annotation></semantics></math>
(33)

If
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>π</mi><annotation encoding="application/x-tex">\pi</annotation></semantics></math>
retains repeat-versus-change information it preserves the return bias; if it retains only state
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>1</mn><annotation encoding="application/x-tex">1</annotation></semantics></math>
versus “not
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>1</mn><annotation encoding="application/x-tex">1</annotation></semantics></math>
,” the return bias is not observable. Detectability depends on which distinctions survive
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>C</mi><mrow><mi>i</mi><mo>,</mo><mi>ρ</mi></mrow></msub><annotation encoding="application/x-tex">C_{i,\rho}</annotation></semantics></math>
.

---

### 10. Effective observer geometry — *open extension*

Residue and coupling are indexed by transitions
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>e</mi><mo>∈</mo><mi>𝖤</mi></mrow><annotation encoding="application/x-tex">e\in\mathsf E</annotation></semantics></math>
, so the observer geometry is a geometry on transitions:

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>ε</mi><mrow><mi>i</mi><mo>,</mo><mi>t</mi></mrow></msub><mo>:</mo><mi>𝖤</mi><mo>→</mo><msubsup><mi>V</mi><mi>t</mi><mi>i</mi></msubsup><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>ε</mi><mrow><mi>i</mi><mo>,</mo><mi>t</mi></mrow></msub><mo>=</mo><msub><mi>ε</mi><mrow><mi>i</mi><mo>,</mo><mi>t</mi></mrow></msub><mo minsize="1.2" maxsize="1.2" stretchy="false" form="prefix">[</mo><msubsup><mi>Y</mi><mrow><mi>ρ</mi><mo>,</mo><mi>t</mi></mrow><mi>i</mi></msubsup><mo minsize="1.2" maxsize="1.2" stretchy="false" form="postfix">]</mo><mi>.</mi></mrow><annotation encoding="application/x-tex">
\varepsilon_{i,t}:\mathsf E\longrightarrow V^i_t,\qquad \varepsilon_{i,t}=\varepsilon_{i,t}\big[Y^i_{\rho,t}\big].
</annotation></semantics></math>
(34)

No claim is made that
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msubsup><mi>V</mi><mi>t</mi><mi>i</mi></msubsup><annotation encoding="application/x-tex">V^i_t</annotation></semantics></math>
is the geometry of an observer-independent substrate. Let
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msubsup><mi>V</mi><mi>t</mi><mi>i</mi></msubsup><annotation encoding="application/x-tex">V^i_t</annotation></semantics></math>
be an inner-product space,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msubsup><mover><mi>v</mi><mo accent="true">̂</mo></mover><mrow><mi>e</mi><mi>e</mi><mi>′</mi></mrow><mrow><mspace width="0.167em"></mspace><mi>i</mi></mrow></msubsup><annotation encoding="application/x-tex">\hat v^{\,i}_{ee&#39;}</annotation></semantics></math>
the unit vector from
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>ε</mi><mrow><mi>i</mi><mo>,</mo><mi>t</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\varepsilon_{i,t}(e)</annotation></semantics></math>
to
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>ε</mi><mrow><mi>i</mi><mo>,</mo><mi>t</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mi>′</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\varepsilon_{i,t}(e&#39;)</annotation></semantics></math>
, and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>N</mi><mi>k</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">N_k(e)</annotation></semantics></math>
the
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>k</mi><annotation encoding="application/x-tex">k</annotation></semantics></math>
nearest neighbors of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>e</mi><annotation encoding="application/x-tex">e</annotation></semantics></math>
in
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msubsup><mi>V</mi><mi>t</mi><mi>i</mi></msubsup><annotation encoding="application/x-tex">V^i_t</annotation></semantics></math>
with
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false" form="prefix">⟨</mo><mo>⋅</mo><msub><mo stretchy="false" form="postfix">⟩</mo><mi>n</mi></msub></mrow><annotation encoding="application/x-tex">\langle\cdot\rangle_n</annotation></semantics></math>
the uniform average over
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>∈</mo><msub><mi>N</mi><mi>k</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">n\in N_k(e)</annotation></semantics></math>
. Then

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msubsup><mo>⊗</mo><mi>t</mi><mi>i</mi></msubsup><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo>,</mo><mi>e</mi><mi>′</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mo>−</mo><msub><mrow><mo stretchy="true" form="prefix">⟨</mo><msubsup><mover><mi>v</mi><mo accent="true">̂</mo></mover><mrow><mi>e</mi><mi>e</mi><mi>′</mi></mrow><mrow><mspace width="0.167em"></mspace><mi>i</mi></mrow></msubsup><mo>⋅</mo><msubsup><mover><mi>v</mi><mo accent="true">̂</mo></mover><mrow><mi>e</mi><mi>n</mi></mrow><mrow><mspace width="0.167em"></mspace><mi>i</mi></mrow></msubsup><mo stretchy="true" form="postfix">⟩</mo></mrow><mi>n</mi></msub><mi>.</mi></mrow><annotation encoding="application/x-tex">
\otimes^i_t(e,e&#39;)=-\left\langle \hat v^{\,i}_{ee&#39;}\cdot\hat v^{\,i}_{en}\right\rangle_n.
</annotation></semantics></math>
(35)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>ε</mi><mrow><mi>i</mi><mo>,</mo><mi>t</mi></mrow></msub><mo>≠</mo><msub><mi>ε</mi><mrow><mi>j</mi><mo>,</mo><mi>t</mi></mrow></msub><mspace width="1.0em"></mspace><mo>⇒</mo><mspace width="1.0em"></mspace><msubsup><mo>⊗</mo><mi>t</mi><mi>i</mi></msubsup><mo>≠</mo><msubsup><mo>⊗</mo><mi>t</mi><mi>j</mi></msubsup><mspace width="0.222em"></mspace><mrow><mspace width="0.333em"></mspace><mtext mathvariant="normal"> in general</mtext></mrow><mo>,</mo></mrow><annotation encoding="application/x-tex">
\varepsilon_{i,t}\neq\varepsilon_{j,t}\quad\Rightarrow\quad \otimes^i_t\neq\otimes^j_t\ \text{ in general},
</annotation></semantics></math>
(36)

even when both originate from the same record.

---

### 11. Opposition-weighted coupling — *proposed constrained family*

Let
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msubsup><mi>V</mi><mrow><mi>e</mi><mi>e</mi><mi>′</mi><mo>,</mo><mi>t</mi></mrow><mi>i</mi></msubsup><mo>:=</mo><mn>𝟏</mn><mrow><mo stretchy="true" form="prefix">[</mo><msub><mi>C</mi><mrow><mi>e</mi><mi>e</mi><mi>′</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>t</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>≠</mo><mi>⌀</mi><mo stretchy="true" form="postfix">]</mo></mrow></mrow><annotation encoding="application/x-tex">V^i_{ee&#39;,t}:=\mathbf 1\left[C_{ee&#39;}(t)\neq\varnothing\right]</annotation></semantics></math>
be the viability mask of §12. Using the column-vector convention of (41),
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>e</mi><mi>′</mi></mrow><annotation encoding="application/x-tex">e&#39;</annotation></semantics></math>
indexes the source of residue and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>e</mi><annotation encoding="application/x-tex">e</annotation></semantics></math>
its destination:

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msubsup><mi>𝐊</mi><mrow><mi>e</mi><mi>e</mi><mi>′</mi><mo>,</mo><mi>t</mi></mrow><mi>i</mi></msubsup><mo>=</mo><mfrac><mrow><msubsup><mi>V</mi><mrow><mi>e</mi><mi>e</mi><mi>′</mi><mo>,</mo><mi>t</mi></mrow><mi>i</mi></msubsup><mspace width="0.278em"></mspace><mi>g</mi><mrow><mo stretchy="true" form="prefix">(</mo><msubsup><mo>⊗</mo><mi>t</mi><mi>i</mi></msubsup><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo>,</mo><mi>e</mi><mi>′</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow></mrow><mrow><munder><mo>∑</mo><mover><mi>e</mi><mo accent="true">‾</mo></mover></munder><msubsup><mi>V</mi><mrow><mover><mi>e</mi><mo accent="true">‾</mo></mover><mi>e</mi><mi>′</mi><mo>,</mo><mi>t</mi></mrow><mi>i</mi></msubsup><mspace width="0.278em"></mspace><mi>g</mi><mrow><mo stretchy="true" form="prefix">(</mo><msubsup><mo>⊗</mo><mi>t</mi><mi>i</mi></msubsup><mrow><mo stretchy="true" form="prefix">(</mo><mover><mi>e</mi><mo accent="true">‾</mo></mover><mo>,</mo><mi>e</mi><mi>′</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow></mrow></mfrac><mo>,</mo><mspace width="2.0em"></mspace><mi>g</mi><mo>&gt;</mo><mn>0</mn><mspace width="0.222em"></mspace><mtext mathvariant="normal">increasing</mtext><mo>,</mo><mspace width="2.0em"></mspace><msubsup><mi>𝐊</mi><mi>t</mi><mi>i</mi></msubsup><mo>∈</mo><msup><mi>ℝ</mi><mrow><mi>𝖤</mi><mo>×</mo><mi>𝖤</mi></mrow></msup><mo>,</mo></mrow><annotation encoding="application/x-tex">
\mathbf K^i_{ee&#39;,t}=\frac{V^i_{ee&#39;,t}\;g\left(\otimes^i_t(e,e&#39;)\right)}{\displaystyle\sum_{\bar e}V^i_{\bar e e&#39;,t}\;g\left(\otimes^i_t(\bar e,e&#39;)\right)},\qquad g&gt;0\ \text{increasing},\qquad \mathbf K^i_t\in\mathbb R^{\mathsf E\times\mathsf E},
</annotation></semantics></math>
(37)

for every source column
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>e</mi><mi>′</mi></mrow><annotation encoding="application/x-tex">e&#39;</annotation></semantics></math>
having at least one viable destination. Then
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mo>∑</mo><mi>e</mi></msub><msubsup><mi>𝐊</mi><mrow><mi>e</mi><mi>e</mi><mi>′</mi><mo>,</mo><mi>t</mi></mrow><mi>i</mi></msubsup><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">\sum_e\mathbf K^i_{ee&#39;,t}=1</annotation></semantics></math>
for each such column, so
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mn>𝟏</mn><mi>𝖳</mi></msup><msubsup><mi>𝐊</mi><mi>t</mi><mi>i</mi></msubsup><mo>=</mo><msup><mn>𝟏</mn><mi>𝖳</mi></msup></mrow><annotation encoding="application/x-tex">\mathbf 1^{\mathsf T}\mathbf K^i_t=\mathbf 1^{\mathsf T}</annotation></semantics></math>
and (37) agrees with the conservative-transport condition (42). The mask is required: without it,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>g</mi><mo>&gt;</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">g&gt;0</annotation></semantics></math>
makes every entry of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>𝐊</mi><annotation encoding="application/x-tex">\mathbf K</annotation></semantics></math>
positive, contradicting the support constraint (47). If a source column has no viable destination, (37) is undefined for that column; this note declares no fallback. A realization must either show that its admissibility constraints exclude the case or declare a fallback explicitly.

<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msubsup><mi>𝐊</mi><mi>t</mi><mi>i</mi></msubsup><annotation encoding="application/x-tex">\mathbf K^i_t</annotation></semantics></math>
couples transitions, not objects; this is what types (41) below.

A candidate rule, not a derived result.
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>ε</mi><mrow><mi>i</mi><mo>,</mo><mi>t</mi></mrow></msub><annotation encoding="application/x-tex">\varepsilon_{i,t}</annotation></semantics></math>
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>g</mi><annotation encoding="application/x-tex">g</annotation></semantics></math>
must be declared independently of the coupling outcomes being predicted.

---

### 12. Relationship viability and composition — *existing relational proposal*

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>ρ</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>a</mi><mo>,</mo><mi>b</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>R</mi><mi>a</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>t</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.167em"></mspace><msub><mi>R</mi><mi>b</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>t</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.167em"></mspace><msub><mi>C</mi><mrow><mi>a</mi><mi>b</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>t</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo></mrow><annotation encoding="application/x-tex">
\rho_t(a,b)=\left(R_a(t),\,R_b(t),\,C_{ab}(t)\right),
</annotation></semantics></math>
(38)

where
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo>,</mo><mi>b</mi></mrow><annotation encoding="application/x-tex">a,b</annotation></semantics></math>
are objects and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>C</mi><mrow><mi>a</mi><mi>b</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>t</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">C_{ab}(t)</annotation></semantics></math>
contains jointly viable trajectories. To constrain a transition-level coupling, viability must be stated on transition pairs. The lift declared here is
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>C</mi><mrow><mi>e</mi><mi>e</mi><mi>′</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>t</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>:=</mo><msub><mi>C</mi><mrow><mo>head</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.167em"></mspace><mo>tail</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mi>′</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>t</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">C_{ee&#39;}(t):=C_{\operatorname{head}(e)\,\operatorname{tail}(e&#39;)}(t)</annotation></semantics></math>
when
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>head</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mo>tail</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mi>′</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\operatorname{head}(e)=\operatorname{tail}(e&#39;)</annotation></semantics></math>
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>⌀</mi><annotation encoding="application/x-tex">\varnothing</annotation></semantics></math>
otherwise, so that (39) restricts
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>supp</mo><msubsup><mi>𝐊</mi><mi>t</mi><mi>i</mi></msubsup></mrow><annotation encoding="application/x-tex">\operatorname{supp}\mathbf K^i_t</annotation></semantics></math>
to the line-graph adjacency of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>𝖤</mi><annotation encoding="application/x-tex">\mathsf E</annotation></semantics></math>
: transitions couple only through a shared vertex. Any wider support requires a different declared lift.

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msubsup><mi>𝐊</mi><mrow><mi>e</mi><mi>e</mi><mi>′</mi><mo>,</mo><mi>t</mi></mrow><mi>i</mi></msubsup><mo>&gt;</mo><mn>0</mn><mspace width="0.222em"></mspace><mo>⇒</mo><mspace width="0.222em"></mspace><msub><mi>C</mi><mrow><mi>e</mi><mi>e</mi><mi>′</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>t</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>≠</mo><mi>⌀</mi><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathbf K^i_{ee&#39;,t}&gt;0\ \Rightarrow\ C_{ee&#39;}(t)\neq\varnothing.
</annotation></semantics></math>
(39)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>δ</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>a</mi><mo>,</mo><mi>b</mi><mo>,</mo><mi>c</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><msub><mi>ρ</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>a</mi><mo>,</mo><mi>b</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>∘</mo><msub><mi>ρ</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>b</mi><mo>,</mo><mi>c</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>−</mo><msub><mi>ρ</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>a</mi><mo>,</mo><mi>c</mi><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
\delta_t(a,b,c)=\rho_t(a,b)\circ\rho_t(b,c)-\rho_t(a,c).
</annotation></semantics></math>
(40)

Equation (40) is schematic until
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mo>∘</mo><annotation encoding="application/x-tex">\circ</annotation></semantics></math>
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mo>−</mo><annotation encoding="application/x-tex">-</annotation></semantics></math>
are specified.

---

### 13. Coupled debris field — *open extension*

With
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>D</mi><mi>t</mi></msub><mo>∈</mo><msup><mi>ℝ</mi><mi>𝖤</mi></msup></mrow><annotation encoding="application/x-tex">D_t\in\mathbb R^{\mathsf E}</annotation></semantics></math>
a column vector,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>u</mi><mi>t</mi></msub><mo>∈</mo><msup><mi>ℝ</mi><mi>𝖤</mi></msup></mrow><annotation encoding="application/x-tex">u_t\in\mathbb R^{\mathsf E}</annotation></semantics></math>
the residue-generating input, and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝐊</mi><mi>t</mi></msub><mo>,</mo><msub><mi>Λ</mi><mi>t</mi></msub><mo>,</mo><msub><mi>𝐉</mi><mi>t</mi></msub><mo>∈</mo><msup><mi>ℝ</mi><mrow><mi>𝖤</mi><mo>×</mo><mi>𝖤</mi></mrow></msup></mrow><annotation encoding="application/x-tex">\mathbf K_t,\Lambda_t,\mathbf J_t\in\mathbb R^{\mathsf E\times\mathsf E}</annotation></semantics></math>
,

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>D</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><msub><mi>𝐌</mi><mi>t</mi></msub><msub><mi>D</mi><mi>t</mi></msub><mo>+</mo><msub><mi>u</mi><mi>t</mi></msub><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>𝐌</mi><mi>t</mi></msub><mo>=</mo><msub><mi>Λ</mi><mi>t</mi></msub><msub><mi>𝐊</mi><mi>t</mi></msub><mi>.</mi></mrow><annotation encoding="application/x-tex">
D_{t+1}=\mathbf M_tD_t+u_t,\qquad \mathbf M_t=\Lambda_t\mathbf K_t.
</annotation></semantics></math>
(41)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mtext mathvariant="normal">Conservative transport:</mtext><mspace width="1.0em"></mspace><msup><mn>𝟏</mn><mi>𝖳</mi></msup><msub><mi>𝐊</mi><mi>t</mi></msub><mo>=</mo><msup><mn>𝟏</mn><mi>𝖳</mi></msup><mi>.</mi></mrow><annotation encoding="application/x-tex">
\text{Conservative transport:}\quad \mathbf 1^{\mathsf T}\mathbf K_t=\mathbf 1^{\mathsf T}.
</annotation></semantics></math>
(42)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>R</mi><mi>D</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>D</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mo stretchy="false" form="prefix">{</mo><mspace width="0.167em"></mspace><mi>e</mi><mo>:</mo><mspace width="0.222em"></mspace><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>𝐉</mi><mi>t</mi></msub><msub><mi>D</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>&gt;</mo><msub><mi>τ</mi><mi>e</mi></msub><mspace width="0.167em"></mspace><mo stretchy="false" form="postfix">}</mo><mi>.</mi></mrow><annotation encoding="application/x-tex">
R_D(D_t)=\{\,e:\ (\mathbf J_tD_t)(e)&gt;\tau_e\,\}.
</annotation></semantics></math>
(43)

<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>𝐊</mi><mi>t</mi></msub><annotation encoding="application/x-tex">\mathbf K_t</annotation></semantics></math>
transports residue,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Λ</mi><mi>t</mi></msub><annotation encoding="application/x-tex">\Lambda_t</annotation></semantics></math>
retains or dissipates it,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>𝐉</mi><mi>t</mi></msub><annotation encoding="application/x-tex">\mathbf J_t</annotation></semantics></math>
translates it into admissibility. None is assumed equal to another. The four-state toy is
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>Λ</mi><mo>=</mo><mi>λ</mi><mi>I</mi></mrow><annotation encoding="application/x-tex">\Lambda=\lambda I</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>𝐊</mi><mo>=</mo><mi>𝐉</mi><mo>=</mo><mi>I</mi></mrow><annotation encoding="application/x-tex">\mathbf K=\mathbf J=I</annotation></semantics></math>
.

---

### 14. History-dependent coupling — *central open map*

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝐊</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><mi>𝒰</mi><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>𝐊</mi><mi>t</mi></msub><mo>,</mo><msub><mo>⊗</mo><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>,</mo><msub><mi>ρ</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>,</mo><msub><mi>δ</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>,</mo><msub><mi>D</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathbf K_{t+1}=\mathcal U\left(\mathbf K_t,\otimes_{t+1},\rho_{t+1},\delta_{t+1},D_{t+1}\right).
</annotation></semantics></math>
(44)

Admissible family, constraints rather than a rule:

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝐊</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>≥</mo><mn>0</mn><mo>,</mo></mrow><annotation encoding="application/x-tex">
\mathbf K_{t+1}\ge0,
</annotation></semantics></math>
(45)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mn>𝟏</mn><mi>𝖳</mi></msup><msub><mi>𝐊</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><msup><mn>𝟏</mn><mi>𝖳</mi></msup><mspace width="1.0em"></mspace><mtext mathvariant="normal">when transport conserves residue</mtext><mo>,</mo></mrow><annotation encoding="application/x-tex">
\mathbf 1^{\mathsf T}\mathbf K_{t+1}=\mathbf 1^{\mathsf T}\quad\text{when transport conserves residue},
</annotation></semantics></math>
(46)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>supp</mo><msub><mi>𝐊</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>⊆</mo><mo stretchy="false" form="prefix">{</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo>,</mo><mi>e</mi><mi>′</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>:</mo><mspace width="0.222em"></mspace><msub><mi>C</mi><mrow><mi>e</mi><mi>e</mi><mi>′</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>t</mi><mo>+</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>≠</mo><mi>⌀</mi><mo stretchy="false" form="postfix">}</mo><mo>,</mo></mrow><annotation encoding="application/x-tex">
\operatorname{supp}\mathbf K_{t+1}\subseteq\{(e,e&#39;):\ C_{ee&#39;}(t+1)\neq\varnothing\},
</annotation></semantics></math>
(47)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mrow><mo stretchy="true" form="prefix">∥</mo><msub><mi>𝐊</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>−</mo><msub><mi>𝐊</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">∥</mo></mrow><mrow><mi mathvariant="normal">o</mi><mi mathvariant="normal">p</mi></mrow></msub><mo>≤</mo><msub><mi>ε</mi><mi>K</mi></msub><mo>,</mo></mrow><annotation encoding="application/x-tex">
\left\|\mathbf K_{t+1}-\mathbf K_t\right\|_{\mathrm{op}}\le\varepsilon_K,
</annotation></semantics></math>
(48)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msubsup><mi>𝒫</mi><mi>t</mi><mrow><mo>−</mo><mi>X</mi></mrow></msubsup><mo>≠</mo><mi>⌀</mi><mspace width="1.0em"></mspace><mo>⇒</mo><mspace width="1.0em"></mspace><msubsup><mi>𝒫</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow><mrow><mo>−</mo><mi>X</mi></mrow></msubsup><mo>≠</mo><mi>⌀</mi><mo>,</mo></mrow><annotation encoding="application/x-tex">
\mathscr P^{-X}_t\neq\varnothing\quad\Longrightarrow\quad \mathscr P^{-X}_{t+1}\neq\varnothing,
</annotation></semantics></math>
(49)

where
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msubsup><mi>𝒫</mi><mi>t</mi><mrow><mo>−</mo><mi>X</mi></mrow></msubsup><annotation encoding="application/x-tex">\mathscr P^{-X}_t</annotation></semantics></math>
is the declared set of admissible procedures or paths capable of testing the counter-account at time
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>t</mi><annotation encoding="application/x-tex">t</annotation></semantics></math>
. Equation (49) is the X (Un)factor as an admissibility predicate on updates
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>𝒜</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>,</mo><msub><mi>𝐊</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(\mathcal A_{t+1},\mathbf K_{t+1})</annotation></semantics></math>
: no update may empty the set of ways the counter-account can be tested. Graph reachability is neither necessary nor sufficient for (49) — a graph may disconnect while the relevant counter-test survives, or stay connected while observer compression renders it untestable. Preservation of reachability of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mi>𝒳</mi><mo>,</mo><msub><mi>𝒜</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(\mathcal X,\mathcal A_{t+1})</annotation></semantics></math>
is one possible sufficient realization of (49), not a consequence of X (Un)factor itself. It is not imposed on the four-state theorem: permanent deletion there permits trapping, and prohibiting it defines a new X-constrained variant whose return bias must be recalculated.

These constraints bound the family; they do not determine a unique update.

---

### 15. Multiscale inference without reconstruction — *open inferential layer*

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msubsup><mi>S</mi><mrow><mi>ρ</mi><mo>,</mo><mi>k</mi></mrow><mi>i</mi></msubsup><mo>=</mo><mo>Contrast</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>C</mi><mrow><mi>i</mi><mo>,</mo><mi>ρ</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>𝒪</mi><mrow><mi>t</mi><mo>+</mo><mi>k</mi></mrow></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.222em"></mspace><msub><mi>C</mi><mrow><mi>i</mi><mo>,</mo><mi>ρ</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>𝒪</mi><mrow><mn>0</mn><mo>,</mo><mi>t</mi><mo>+</mo><mi>k</mi></mrow></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
S^i_{\rho,k}=\operatorname{Contrast}\left(C_{i,\rho}(\mathcal O_{t+k}),\ C_{i,\rho}(\mathcal O_{0,t+k})\right).
</annotation></semantics></math>
(50)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>ℭ</mi><mrow><mi>i</mi><mo>,</mo><mi>ρ</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>S</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mo stretchy="false" form="prefix">{</mo><mspace width="0.167em"></mspace><mi>H</mi><mo>:</mo><mspace width="0.222em"></mspace><msub><mi>ℱ</mi><mrow><mi>i</mi><mo>,</mo><mi>ρ</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>H</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><msubsup><mi>S</mi><mrow><mi>ρ</mi><mo>,</mo><mi>k</mi></mrow><mi>i</mi></msubsup><mspace width="0.167em"></mspace><mo stretchy="false" form="postfix">}</mo><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathfrak C_{i,\rho}(S)=\{\,H:\ \mathcal F_{i,\rho}(H)=S^i_{\rho,k}\,\}.
</annotation></semantics></math>
(51)

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>w</mi><mi>i</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>H</mi><mo>∣</mo><msub><mi>S</mi><mrow><mi>ρ</mi><mo>∈</mo><mi>I</mi></mrow></msub><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.222em"></mspace><mo>∝</mo><mspace width="0.222em"></mspace><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>S</mi><mrow><mi>ρ</mi><mo>∈</mo><mi>I</mi></mrow></msub><mo>∣</mo><mi>H</mi><mo stretchy="true" form="postfix">)</mo></mrow><mspace width="0.167em"></mspace><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>H</mi><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
w_i(H\mid S_{\rho\in I})\ \propto\ \Pr(S_{\rho\in I}\mid H)\,\Pr(H).
</annotation></semantics></math>
(52)

The result is not a reconstructed debris object; it is a weighted class of histories compatible with the deformation available to that observer.

---

## Proposed research progression

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><menclose notation="box"><mtable><mtr><mtd columnalign="right" style="text-align: right"><mtext mathvariant="normal">shared interaction history</mtext></mtd><mtd columnalign="left" style="text-align: left"><mo>→</mo><mtext mathvariant="normal">observer compression</mtext></mtd></mtr><mtr><mtd columnalign="right" style="text-align: right"></mtd><mtd columnalign="left" style="text-align: left"><mo>→</mo><mtext mathvariant="normal">effective observer geometry</mtext></mtd></mtr><mtr><mtd columnalign="right" style="text-align: right"></mtd><mtd columnalign="left" style="text-align: left"><mo>→</mo><mtext mathvariant="normal">opposition-weighted coupling</mtext></mtd></mtr><mtr><mtd columnalign="right" style="text-align: right"></mtd><mtd columnalign="left" style="text-align: left"><mo>→</mo><mtext mathvariant="normal">residue propagation</mtext></mtd></mtr><mtr><mtd columnalign="right" style="text-align: right"></mtd><mtd columnalign="left" style="text-align: left"><mo>→</mo><mtext mathvariant="normal">admissibility change</mtext></mtd></mtr><mtr><mtd columnalign="right" style="text-align: right"></mtd><mtd columnalign="left" style="text-align: left"><mo>→</mo><mtext mathvariant="normal">future interaction history</mtext></mtd></mtr><mtr><mtd columnalign="right" style="text-align: right"></mtd><mtd columnalign="left" style="text-align: left"><mo>→</mo><mtext mathvariant="normal">new observer compression</mtext></mtd></mtr></mtable></menclose><annotation encoding="application/x-tex">
\boxed{
\begin{aligned}
\text{shared interaction history}
&amp;\longrightarrow \text{observer compression}\\
&amp;\longrightarrow \text{effective observer geometry}\\
&amp;\longrightarrow \text{opposition-weighted coupling}\\
&amp;\longrightarrow \text{residue propagation}\\
&amp;\longrightarrow \text{admissibility change}\\
&amp;\longrightarrow \text{future interaction history}\\
&amp;\longrightarrow \text{new observer compression}
\end{aligned}}
</annotation></semantics></math>
(53)

Status: (53) is a diagram of proposed dependencies, not a derivation. Equations (1)–(2), (5)–(6) are published; (3)–(4), (7)–(17) are the existing schema; (18)–(29) specify the model; (30)–(31a) are derived results; (32)–(52) are open and carry no inherited status from (30). The chain does not show that no underlying reality exists. It shows why no observer’s effective dimension, geometry or reconstruction should automatically be identified with it.

---

## Companion computational note I: Mechanism stress tests

*Nicole Flynn / Symfield PBC. Computational note, September 17, 2026.*

Equation numbers refer to the note above.

### Scope

These tests do not recompute the already derived value
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2297</mn><mi>/</mi><mn>6000</mn></mrow><annotation encoding="application/x-tex">2297/6000</annotation></semantics></math>
.
They test which consequences belong to the specified four-state debris
mechanism, which survive changes to that mechanism, and which can be
reproduced by hidden-memory alternatives.

The permanent-deletion model uses

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>θ</mi><mo>=</mo><mfrac><mn>1</mn><mn>3</mn></mfrac><mo>,</mo><mspace width="2.0em"></mspace><mi>λ</mi><mo>=</mo><mfrac><mn>1</mn><mn>2</mn></mfrac><mo>,</mo><mspace width="2.0em"></mspace><mi>τ</mi><mo>=</mo><mfrac><mn>7</mn><mn>10</mn></mfrac><mo>,</mo></mrow><annotation encoding="application/x-tex">
\theta=\frac13,\qquad \lambda=\frac12,\qquad \tau=\frac7{10},
</annotation></semantics></math>

and conditions on the initial realized transition
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>r</mi><mn>0</mn></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">r_0=(1,2)</annotation></semantics></math>
.
Monte Carlo results use 200,000 conditioned paths per model, a horizon
of 350 steps for the debris models, and seed 20260917. The compression
comparison uses 500,000 conditioned paths and ten train/test splits.
Exact results are identified separately from simulations.

### Results at a glance

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Test</th>
<th>Result</th>
<th>Status</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>First-return parameter sweep</td>
<td>Depends on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mo>max</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">h=\max(\theta,\tau)</annotation></semantics></math>,
not on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math></td>
<td>Exact</td>
</tr>
<tr class="even">
<td>Region
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mo>≤</mo><mi>θ</mi></mrow><annotation encoding="application/x-tex">\tau\le\theta</annotation></semantics></math></td>
<td>Bias increases rather than collapsing</td>
<td>Exact; contradicts the proposed expectation</td>
</tr>
<tr class="odd">
<td>Later returns</td>
<td>Bias persists near 5.5 to 5.7 percentage points but is not
monotone</td>
<td>Monte Carlo</td>
</tr>
<tr class="even">
<td>Reversible admissibility</td>
<td>Most of the bias disappears under the tested restoration rules</td>
<td>Mechanism-dependent Monte Carlo</td>
</tr>
<tr class="odd">
<td>Legal intervention</td>
<td>Raising unrealized competitor
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>3</mn><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(1,3)</annotation></semantics></math>
from
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.5</mn><annotation encoding="application/x-tex">0.5</annotation></semantics></math>
to
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.8</mn><annotation encoding="application/x-tex">0.8</annotation></semantics></math>
changes that competitor’s first-return selection probability from
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>10</mn><mi>/</mi><mn>27</mn></mrow><annotation encoding="application/x-tex">10/27</annotation></semantics></math>
to
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0</mn><annotation encoding="application/x-tex">0</annotation></semantics></math></td>
<td>Exact within the toy</td>
</tr>
<tr class="even">
<td>Matched hidden-memory alternatives</td>
<td>All three reproduce the first-return bias without using
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math></td>
<td>Monte Carlo after calibration</td>
</tr>
<tr class="odd">
<td>Compression</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>𝒜</mi><annotation encoding="application/x-tex">\mathcal A</annotation></semantics></math>
saturates first-return prediction; binned subthreshold
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>D</mi><annotation encoding="application/x-tex">D</annotation></semantics></math>
adds a tiny gain at the second return</td>
<td>Train/test Monte Carlo</td>
</tr>
<tr class="even">
<td>Observer maps</td>
<td>A binary state-1/not-state-1 map loses the statistic; a
repeat/change map retains it</td>
<td>Structural consequence of the definitions</td>
</tr>
</tbody>
</table>

### 1. Exact first-return parameter law

Let

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mo>max</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
h=\max(\theta,\tau).
</annotation></semantics></math>

A losing competitor is deleted at the initial departure exactly when
its activation exceeds both the candidate threshold and the deletion
threshold. The conditional probability of repeating
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mo>→</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">1\to2</annotation></semantics></math>
on the first return is

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>1</mn><mo>−</mo><mfrac><mn>3</mn><mn>2</mn></mfrac><mi>h</mi><mo>+</mo><msup><mi>h</mi><mn>2</mn></msup><mo>−</mo><mfrac><mn>1</mn><mn>6</mn></mfrac><msup><mi>h</mi><mn>3</mn></msup><mo>,</mo></mrow><annotation encoding="application/x-tex">
p_{\mathrm{return}}(\theta,\tau)
=1-\frac32h+h^2-\frac16h^3,
</annotation></semantics></math>

and therefore

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>B</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac><mn>2</mn><mn>3</mn></mfrac><mo>−</mo><mfrac><mn>3</mn><mn>2</mn></mfrac><mi>h</mi><mo>+</mo><msup><mi>h</mi><mn>2</mn></msup><mo>−</mo><mfrac><mn>1</mn><mn>6</mn></mfrac><msup><mi>h</mi><mn>3</mn></msup><mi>.</mi></mrow><annotation encoding="application/x-tex">
B_{\mathrm{return}}(\theta,\tau)
=\frac23-\frac32h+h^2-\frac16h^3.
</annotation></semantics></math>

At
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mi>/</mi><mn>3</mn><mo>,</mo><mn>7</mn><mi>/</mi><mn>10</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">(\theta,\tau)=(1/3,7/10)</annotation></semantics></math>
,

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><mo>=</mo><mfrac><mn>2297</mn><mn>6000</mn></mfrac><mo>=</mo><mn>0.382833</mn><mi>…</mi><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>B</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><mo>=</mo><mfrac><mn>99</mn><mn>2000</mn></mfrac><mo>=</mo><mn>0.0495</mn><mi>.</mi></mrow><annotation encoding="application/x-tex">
p_{\mathrm{return}}=\frac{2297}{6000}=0.382833\ldots,
\qquad
B_{\mathrm{return}}=\frac{99}{2000}=0.0495.
</annotation></semantics></math>

The formula contains no
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
.
Three simulations at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0.1</mn><mo>,</mo><mn>0.5</mn><mo>,</mo><mn>0.9</mn></mrow><annotation encoding="application/x-tex">\lambda=0.1,0.5,0.9</annotation></semantics></math>
returned estimated biases
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.04969</mn><annotation encoding="application/x-tex">0.04969</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.04901</mn><annotation encoding="application/x-tex">0.04901</annotation></semantics></math>
,
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.04879</mn><annotation encoding="application/x-tex">0.04879</annotation></semantics></math>
,
respectively, all consistent with the exact
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.0495</mn><annotation encoding="application/x-tex">0.0495</annotation></semantics></math>
within Monte Carlo error. This tests the implementation; the exact
formula, not these three simulations, establishes independence. The
fraction of paths returning by the horizon decreases as
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
rises, so trapping, not the conditional first-return probability, is
where
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
first appears here.

The proposed expectation for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mo>≤</mo><mi>θ</mi></mrow><annotation encoding="application/x-tex">\tau\le\theta</annotation></semantics></math>
was reversed. When
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mo>≤</mo><mi>θ</mi></mrow><annotation encoding="application/x-tex">\tau\le\theta</annotation></semantics></math>
,
every unrealized candidate that clears
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>θ</mi><annotation encoding="application/x-tex">\theta</annotation></semantics></math>
also clears
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>τ</mi><annotation encoding="application/x-tex">\tau</annotation></semantics></math>
,
making deletion easier. At
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>θ</mi><mo>=</mo><mn>1</mn><mi>/</mi><mn>3</mn></mrow><annotation encoding="application/x-tex">\theta=1/3</annotation></semantics></math>
and any
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mo>≤</mo><mn>1</mn><mi>/</mi><mn>3</mn></mrow><annotation encoding="application/x-tex">\tau\le1/3</annotation></semantics></math>
,

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><mo>=</mo><mfrac><mn>589</mn><mn>972</mn></mfrac><mo>≈</mo><mn>0.60494</mn><mo>,</mo><mspace width="2.0em"></mspace><msub><mi>B</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><mo>=</mo><mfrac><mn>265</mn><mn>972</mn></mfrac><mo>≈</mo><mn>0.27160</mn><mi>.</mi></mrow><annotation encoding="application/x-tex">
p_{\mathrm{return}}=\frac{589}{972}\approx0.60494,
\qquad
B_{\mathrm{return}}=\frac{265}{972}\approx0.27160.
</annotation></semantics></math>

The bias tends to zero only as
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>max</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>→</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">\max(\theta,\tau)\to1</annotation></semantics></math>
.

### 2. Later returns under permanent deletion

The estimated probability of repeating the initial edge
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mo>→</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">1\to2</annotation></semantics></math>
,
conditional on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mi>T</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>k</mi><mo stretchy="true" form="postfix">)</mo></mrow></msup><mo>&lt;</mo><mi>∞</mi></mrow><annotation encoding="application/x-tex">T^{(k)}&lt;\infty</annotation></semantics></math>
by the 350-step simulation horizon, was:

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<thead>
<tr class="header">
<th>Return
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>k</mi><annotation encoding="application/x-tex">k</annotation></semantics></math></th>
<th>Conditional paths</th>
<th>Repeat probability</th>
<th>Bias from
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>3</mn></mrow><annotation encoding="application/x-tex">1/3</annotation></semantics></math></th>
<th>Monte Carlo SE</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>1</td>
<td>197,682</td>
<td>0.38172</td>
<td>0.04839</td>
<td>0.00109</td>
</tr>
<tr class="even">
<td>2</td>
<td>193,239</td>
<td>0.38941</td>
<td>0.05608</td>
<td>0.00111</td>
</tr>
<tr class="odd">
<td>3</td>
<td>187,612</td>
<td>0.38781</td>
<td>0.05448</td>
<td>0.00113</td>
</tr>
<tr class="even">
<td>4</td>
<td>181,561</td>
<td>0.38991</td>
<td>0.05657</td>
<td>0.00115</td>
</tr>
<tr class="odd">
<td>5</td>
<td>175,265</td>
<td>0.38909</td>
<td>0.05576</td>
<td>0.00117</td>
</tr>
<tr class="even">
<td>6</td>
<td>169,363</td>
<td>0.38994</td>
<td>0.05661</td>
<td>0.00119</td>
</tr>
<tr class="odd">
<td>7</td>
<td>163,871</td>
<td>0.38848</td>
<td>0.05515</td>
<td>0.00120</td>
</tr>
<tr class="even">
<td>8</td>
<td>158,849</td>
<td>0.39000</td>
<td>0.05667</td>
<td>0.00122</td>
</tr>
</tbody>
</table>

The estimates rise after the first return and then fluctuate around
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.389</mn><annotation encoding="application/x-tex">0.389</annotation></semantics></math>
.
They do not support a monotonicity claim. The declining conditioned
sample matters: permanent deletion can make state 1 unreachable, so
later-return estimates describe the surviving returning paths.

### 3. Reversible admissibility

One explicit reversible variant was tested. An edge is deleted when
its residue exceeds
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mo>=</mo><mn>0.7</mn></mrow><annotation encoding="application/x-tex">\tau=0.7</annotation></semantics></math>
.
Residue then decays by
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">\lambda=0.5</annotation></semantics></math>
per step, and the edge is restored when its decayed residue is at or
below
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi></mrow><annotation encoding="application/x-tex">\tau&#39;</annotation></semantics></math>
at the next visit to its source. This is only one reversible rule, not a
general result about reversibility.

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Restore threshold
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi></mrow><annotation encoding="application/x-tex">\tau&#39;</annotation></semantics></math></th>
<th>First-return probability</th>
<th>First-return bias</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>0.20</td>
<td>0.35615</td>
<td>0.02281</td>
</tr>
<tr class="even">
<td>0.35</td>
<td>0.35175</td>
<td>0.01842</td>
</tr>
<tr class="odd">
<td>0.60</td>
<td>0.33317</td>
<td>−0.00016</td>
</tr>
</tbody>
</table>

*Correction, September 18, 2026. Under this update order (residue decays each step; restoration is checked on arrival at the source before selection), the earliest possible return to state 1 is two steps and a deleted competitor carries residue λη ≤ 0.45 at the check. At τ′ = 0.6 every deleted edge is therefore restored before it can matter, and the near-zero bias is structural, not a finding about reversibility. The lower thresholds retain a reduced bias because some edges survive the check on short returns. The paragraphs that follow are left as originally published; companion note II, §3.1 and §4, carries the corrected interpretation.*

For
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.60</mn></mrow><annotation encoding="application/x-tex">\tau&#39;=0.60</annotation></semantics></math>
,
the estimated bias is indistinguishable from zero at Monte Carlo
resolution. Smaller restoration thresholds retain a reduced positive
bias because sufficiently short excursions can return before
restoration.

Most of the reported
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>4.95</mn><annotation encoding="application/x-tex">4.95</annotation></semantics></math>
-percentage-point
effect is therefore an artifact of irreversibility under these
restoration rules. These tests do not bound all reversible residue
operators and do not show that every reversible mechanism must have zero
path signatures.

### 4. Legal intervention on an unrealized competitor

Fix the selected edge activation at

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0.9</mn></mrow><annotation encoding="application/x-tex">
a_0(1,2)=0.9
</annotation></semantics></math>

and intervene on unrealized competitor
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>e</mi><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>3</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">e=(1,3)</annotation></semantics></math>
within the legal window
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>3</mn><mo>&lt;</mo><mi>η</mi><mo>&lt;</mo><mn>0.9</mn></mrow><annotation encoding="application/x-tex">1/3&lt;\eta&lt;0.9</annotation></semantics></math>
.
There are two distinct valid designs.

In the marginal intervention, the remaining competitor has the same
conditional distribution,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>4</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>∼</mo><mrow><mi mathvariant="normal">U</mi><mi mathvariant="normal">n</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">f</mi><mi mathvariant="normal">o</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">m</mi></mrow><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>0.9</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">a_0(1,4)\sim\mathrm{Uniform}(0,0.9)</annotation></semantics></math>
,
in both arms. Then

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><msub><mi>T</mi><mn>1</mn></msub></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>3</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>∣</mo><mo>do</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>η</mi><mo>=</mo><mn>0.5</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><msub><mi>T</mi><mn>1</mn></msub><mo>&lt;</mo><mi>∞</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac><mn>10</mn><mn>27</mn></mfrac><mo>≈</mo><mn>0.37037</mn><mo>,</mo></mrow><annotation encoding="application/x-tex">
\Pr(r_{T_1}=(1,3)\mid\operatorname{do}(\eta=0.5),T_1&lt;\infty)
=\frac{10}{27}\approx0.37037,
</annotation></semantics></math>

whereas

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><msub><mi>T</mi><mn>1</mn></msub></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>3</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>∣</mo><mo>do</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>η</mi><mo>=</mo><mn>0.8</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><msub><mi>T</mi><mn>1</mn></msub><mo>&lt;</mo><mi>∞</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0</mn><mi>.</mi></mrow><annotation encoding="application/x-tex">
\Pr(r_{T_1}=(1,3)\mid\operatorname{do}(\eta=0.8),T_1&lt;\infty)=0.
</annotation></semantics></math>

The exact marginal contrast is

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Δ</mi><mrow><mi mathvariant="normal">m</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">g</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">n</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">l</mi></mrow></msub><mo>=</mo><mo>−</mo><mfrac><mn>10</mn><mn>27</mn></mfrac><mo>≈</mo><mo>−</mo><mn>0.37037</mn><mi>.</mi></mrow><annotation encoding="application/x-tex">
\Delta_{\mathrm{marginal}}=-\frac{10}{27}\approx-0.37037.
</annotation></semantics></math>

In the conditional slice,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>4</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0.1</mn></mrow><annotation encoding="application/x-tex">a_0(1,4)=0.1</annotation></semantics></math>
is pinned. The corresponding probabilities are
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>3</mn></mrow><annotation encoding="application/x-tex">1/3</annotation></semantics></math>
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0</mn><annotation encoding="application/x-tex">0</annotation></semantics></math>
,
giving

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Δ</mi><mrow><mi mathvariant="normal">p</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">n</mi><mi mathvariant="normal">n</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">d</mi></mrow></msub><mo>=</mo><mo>−</mo><mfrac><mn>1</mn><mn>3</mn></mfrac><mi>.</mi></mrow><annotation encoding="application/x-tex">
\Delta_{\mathrm{pinned}}=-\frac13.
</annotation></semantics></math>

The two fractions must not be mixed:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>10</mn><mi>/</mi><mn>27</mn></mrow><annotation encoding="application/x-tex">-10/27</annotation></semantics></math>
averages the other competitor, while
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>1</mn><mi>/</mi><mn>3</mn></mrow><annotation encoding="application/x-tex">-1/3</annotation></semantics></math>
fixes it.

The realized initial edge remains
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mo>→</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">1\to2</annotation></semantics></math>
in both arms of both designs. Within the specified model, the later
difference is caused by changing unrealized competitor
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>3</mn><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(1,3)</annotation></semantics></math>
.
This is an internal causal result about the toy; it is not evidence that
a physical debris channel exists.

### 5. Matched hidden-memory confounders

Three models containing no prospectively generated
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math>
were calibrated to reproduce the same first-return probability:

- **Win-stay:** a fixed bonus is assigned to the last
  realized outgoing edge.
- **Visit-count concentration:** weight accumulates on
  previously realized edges.
- **Taken-edge eligibility:** a decaying eligibility
  trace is assigned only to realized edges.

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<thead>
<tr class="header">
<th>Model</th>
<th>Return 1</th>
<th>Return 2</th>
<th>Return 3</th>
<th>Marginal intervention response</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Permanent debris</td>
<td>0.38172</td>
<td>0.38941</td>
<td>0.38781</td>
<td>−0.37037</td>
</tr>
<tr class="even">
<td>Win-stay</td>
<td>0.38102</td>
<td>0.33638</td>
<td>0.33369</td>
<td>0</td>
</tr>
<tr class="odd">
<td>Visit-count concentration</td>
<td>0.38277</td>
<td>0.38428</td>
<td>0.38380</td>
<td>0</td>
</tr>
<tr class="even">
<td>Taken-edge eligibility</td>
<td>0.38218</td>
<td>0.34242</td>
<td>0.33286</td>
<td>0</td>
</tr>
</tbody>
</table>

Later returns separate the tested debris process from win-stay and
taken-edge eligibility under these calibrations. Visit-count
concentration remains the serious path-only cousin. None of these three
alternatives responds to an intervention on an unchosen activation
because that variable is absent from their update rules.

The first-return statistic does not identify debris. The legal
intervention distinguishes the debris channel from these three specified
no-
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math>
alternatives. This battery is not exhaustive over possible latent-memory
models.

### 6. Predictive compression

Predictors were trained from the state immediately after the
conditioned initial departure. The first used only the outgoing
admissible-set pattern
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>𝒜</mi><annotation encoding="application/x-tex">\mathcal A</annotation></semantics></math>
.
The second added a three-bin representation of surviving subthreshold
residue
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>D</mi><annotation encoding="application/x-tex">D</annotation></semantics></math>
,
a finite proxy for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>q</mi><annotation encoding="application/x-tex">q</annotation></semantics></math>
.
Ten 70/30 train/test splits were evaluated by log loss.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr class="header">
<th>Target</th>
<th>Mean log loss:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>𝒜</mi><annotation encoding="application/x-tex">\mathcal A</annotation></semantics></math></th>
<th>Mean log loss:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>𝒜</mi><mo>+</mo></mrow><annotation encoding="application/x-tex">\mathcal A+</annotation></semantics></math>
binned
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>D</mi><annotation encoding="application/x-tex">D</annotation></semantics></math></th>
<th>Gain from
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>D</mi><annotation encoding="application/x-tex">D</annotation></semantics></math></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Departure on first return</td>
<td>0.992284</td>
<td>0.992318</td>
<td>−0.000033</td>
</tr>
<tr class="even">
<td>Departure on second return</td>
<td>0.992359</td>
<td>0.992237</td>
<td>+0.000122</td>
</tr>
</tbody>
</table>

At the first return, current admissibility saturates prediction and
residue adds no information. The gain was negative in all 10 splits:
mean
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>3.35</mn><mo>×</mo><msup><mn>10</mn><mrow><mo>−</mo><mn>5</mn></mrow></msup></mrow><annotation encoding="application/x-tex">-3.35\times10^{-5}</annotation></semantics></math>
,
split-wise standard error
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>5.34</mn><mo>×</mo><msup><mn>10</mn><mrow><mo>−</mo><mn>6</mn></mrow></msup></mrow><annotation encoding="application/x-tex">5.34\times10^{-6}</annotation></semantics></math>
.

At the second return, binned residue produced a positive gain in all
10 splits: mean
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1.22</mn><mo>×</mo><msup><mn>10</mn><mrow><mo>−</mo><mn>4</mn></mrow></msup></mrow><annotation encoding="application/x-tex">1.22\times10^{-4}</annotation></semantics></math>
,
split-wise standard error
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1.90</mn><mo>×</mo><msup><mn>10</mn><mrow><mo>−</mo><mn>5</mn></mrow></msup></mrow><annotation encoding="application/x-tex">1.90\times10^{-5}</annotation></semantics></math>
.
The effect is consistently signed but extremely small. Subthreshold
residue cannot alter selection before another visit updates
admissibility, but it can affect a later return after that update.

The test does not establish that
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>q</mi><annotation encoding="application/x-tex">q</annotation></semantics></math>
is minimal. It shows only that subthreshold residue is idle beyond
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>𝒜</mi><annotation encoding="application/x-tex">\mathcal A</annotation></semantics></math>
at the first-return horizon and weakly predictive at the second under
this parameterization.

### 7. Observer maps

This test is structural rather than numerical.

A map retaining only “state 1” versus “not state 1” erases
outgoing-edge identity.
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>B</mi><mrow><mi mathvariant="normal">r</mi><mi mathvariant="normal">e</mi><mi mathvariant="normal">t</mi><mi mathvariant="normal">u</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">n</mi></mrow></msub><annotation encoding="application/x-tex">B_{\mathrm{return}}</annotation></semantics></math>
is not a statistic of that record.

A map recording “repeat” versus “change” on returns to a previously
visited state retains the information required to estimate the return
bias, even without state or edge labels.

The same generated process therefore supports different detectable
statistics under different observer windows. This demonstrates
observer-relative detectability, not observer-created dynamics.

### Conclusions

The exact first-return theorem survives testing and has a closed
parameter law.

The suggested
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mo>≤</mo><mi>θ</mi></mrow><annotation encoding="application/x-tex">\tau\le\theta</annotation></semantics></math>
null region does not exist; that region strengthens deletion. The
zero-bias boundary occurs as
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>max</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>→</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">\max(\theta,\tau)\to1</annotation></semantics></math>
.

The later-return signature persists under permanent deletion but is
not monotone.

Most of the first-return effect disappears under the tested
restoration rules. The exact
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>99</mn><mi>/</mi><mn>2000</mn></mrow><annotation encoding="application/x-tex">99/2000</annotation></semantics></math>
is specific to irreversible deletion; these tests do not bound all
reversible residue operators.

Path-only return bias detects hidden path dependence but does not
identify unrealized-transition residue.

The legal intervention is the discriminating test inside the toy: it
changes the unrealized competitor while holding the realized initial
transition fixed.

Compression by
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>𝒜</mi><annotation encoding="application/x-tex">\mathcal A</annotation></semantics></math>
is sufficient at the first-return horizon. Subthreshold residue
contributes only weakly at the second-return horizon under the tested
parameters.

Nothing here tests equations (34) to (44). Geometry, coupling, and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>𝒰</mi><annotation encoding="application/x-tex">\mathcal U</annotation></semantics></math>
remain underspecified and were deliberately excluded.

The two governing facts are:

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>B</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac><mn>2</mn><mn>3</mn></mfrac><mo>−</mo><mfrac><mn>3</mn><mn>2</mn></mfrac><mi>h</mi><mo>+</mo><msup><mi>h</mi><mn>2</mn></msup><mo>−</mo><mfrac><mn>1</mn><mn>6</mn></mfrac><msup><mi>h</mi><mn>3</mn></msup><mo>,</mo><mspace width="2.0em"></mspace><mi>h</mi><mo>=</mo><mo>max</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo></mrow><annotation encoding="application/x-tex">
B(h)=\frac23-\frac32h+h^2-\frac16h^3,
\qquad h=\max(\theta,\tau),
</annotation></semantics></math>

and identifying
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math>
still requires the intervention
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>do</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>η</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\operatorname{do}(\eta)</annotation></semantics></math>
.

---

## Companion computational note II: Debris on <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mi>n</mi></msub><annotation encoding="application/x-tex">K_n</annotation></semantics></math> , exact first-return law and identifiability of the unrealized-transition channel

*Nicole Flynn / Symfield PBC. Computational test, September 17 to
18, 2026; revision 2 after cross-review; revision 3, December 17, 2026. Equation numbers (18) to (31a)
refer to the equation spine above.*

### 0. Scope and what changed from the brief

The brief posed a generalization and three conjectured formulas as
things to derive, falsify, or repair. Outcome in one paragraph: the
binomial law for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>∣</mo><mi>x</mi></mrow><annotation encoding="application/x-tex">N\mid x</annotation></semantics></math>
is correct; the closed form for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">p_m(h)</annotation></semantics></math>
is correct and is derived here by an independent route; the finite sum
for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,1}</annotation></semantics></math>
is correct and has a closed form. The intervention identifies dependence
of the first-return transition law on unrealized activations against every
model whose update ignores them, exactly. It does not identify permanent
residue, accumulation, or
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
:
a transient-suppression model constructed here is observationally and
interventionally identical to permanent debris at the first return and
separates only at the second. The strongest limitation found is
retrospective: the reversible restoration rule tested in v0.2 at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.6</mn></mrow><annotation encoding="application/x-tex">\tau&#39;=0.6</annotation></semantics></math>
restores every deleted edge before the earliest possible return, so its
“bias disappears” result is a timing triviality, not evidence about
reversibility. A second correction, owed to this report’s first draft
and supplied by the cross-review: the first-return intervention
identifies dependence of the transition law on unrealized activation,
not dependence of the admissible set
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>𝒜</mi><mi>t</mi></msub><annotation encoding="application/x-tex">\mathcal A_t</annotation></semantics></math>
;
a persistent zero-weight countermodel (Section 3.2) reproduces every
result here while leaving
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>𝒜</mi><mi>t</mi></msub><annotation encoding="application/x-tex">\mathcal A_t</annotation></semantics></math>
untouched. Section 7 records this as a correction owed to v0.2.

Nothing here touches (32) to (53).

### 1. Exact first-return law on <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mi>n</mi></msub><annotation encoding="application/x-tex">K_n</annotation></semantics></math>

Setting: complete directed graph on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>n</mi><annotation encoding="application/x-tex">n</annotation></semantics></math>
states,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>=</mo><mi>n</mi><mo>−</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">m=n-1</annotation></semantics></math>
out-edges per state, rules (20) to (25) unchanged,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mo>max</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">h=\max(\theta,\tau)</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>≤</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo>≤</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">0\le\theta,\tau\le1</annotation></semantics></math>
,
activations iid
Uniform
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(0,1)</annotation></semantics></math>
.
Condition on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>r</mi><mn>0</mn></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">r_0=(1,2)</annotation></semantics></math>
with winning activation
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>x</mi><mo>=</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">x=a_0(1,2)</annotation></semantics></math>
.

#### 1.1 Assumptions the derivation uses, each checked

A1. A competitor
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>e</mi><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mi>j</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">e=(1,j)</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>j</mi><mo>≠</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">j\ne2</annotation></semantics></math>
,
is deleted at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">t=0</annotation></semantics></math>
iff
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>&gt;</mo><mi>h</mi></mrow><annotation encoding="application/x-tex">a_0(e)&gt;h</annotation></semantics></math>
.
Reason: it must be a candidate
(
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo>&gt;</mo><mi>θ</mi></mrow><annotation encoding="application/x-tex">a&gt;\theta</annotation></semantics></math>
)
and cross the deletion threshold with
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>D</mi><mn>1</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">D_1(e)=a_0(e)</annotation></semantics></math>
(
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo>&gt;</mo><mi>τ</mi></mrow><annotation encoding="application/x-tex">a&gt;\tau</annotation></semantics></math>
,
since
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>D</mi><mn>0</mn></msub><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">D_0=0</annotation></semantics></math>
).
Both hold iff
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo>&gt;</mo><mi>h</mi></mrow><annotation encoding="application/x-tex">a&gt;h</annotation></semantics></math>
.
If
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>x</mi><mo>≤</mo><mi>θ</mi></mrow><annotation encoding="application/x-tex">x\le\theta</annotation></semantics></math>
the candidate set falls back to the argmax and no competitor is a
candidate; consistent, since then
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo>&lt;</mo><mi>x</mi><mo>≤</mo><mi>h</mi></mrow><annotation encoding="application/x-tex">a&lt;x\le h</annotation></semantics></math>
.

A2. Given
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>x</mi><annotation encoding="application/x-tex">x</annotation></semantics></math>
is the maximum, the
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>−</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">m-1</annotation></semantics></math>
competitors are iid
Uniform
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo>,</mo><mi>x</mi><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(0,x)</annotation></semantics></math>
,
so each is deleted independently with probability
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>q</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>x</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>x</mi><mo>−</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>+</mo></msub><mi>/</mi><mi>x</mi></mrow><annotation encoding="application/x-tex">q(x)=(x-h)_+/x</annotation></semantics></math>
.
Hence
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>∣</mo><mi>x</mi><mo>∼</mo><mrow><mi mathvariant="normal">B</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">n</mi><mi mathvariant="normal">o</mi><mi mathvariant="normal">m</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">l</mi></mrow><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>−</mo><mn>1</mn><mo>,</mo><mi>q</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>x</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">N\mid x\sim\mathrm{Binomial}(m-1,q(x))</annotation></semantics></math>
.
The brief’s conjecture is correct. Verified by simulation at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>4</mn><mo>,</mo><mn>6</mn><mo>,</mo><mn>8</mn></mrow><annotation encoding="application/x-tex">n=4,6,8</annotation></semantics></math>
:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>P</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>N</mi><mo>=</mo><mi>k</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">P(N=k)</annotation></semantics></math>
matches to four decimals (Section 1.4).

A3. No out-edge of state 1 changes admissibility between
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">t=0</annotation></semantics></math>
and the first return: edges out of 1 accrue residue only while the
walker is at 1, and residue only decays in between. So the surviving set
at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>T</mi><mn>1</mn></msub><annotation encoding="application/x-tex">T_1</annotation></semantics></math>
is exactly the
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>−</mo><mi>N</mi></mrow><annotation encoding="application/x-tex">m-N</annotation></semantics></math>
edges not deleted at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">t=0</annotation></semantics></math>
.

A4. At
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>T</mi><mn>1</mn></msub><annotation encoding="application/x-tex">T_1</annotation></semantics></math>
activations are fresh and selection is the argmax, so the realized edge
is uniform on the
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>−</mo><mi>N</mi></mrow><annotation encoding="application/x-tex">m-N</annotation></semantics></math>
survivors.
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><mtext mathvariant="normal">repeat</mtext><mo>∣</mo><mi>N</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>1</mn><mi>/</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>−</mo><mi>N</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\Pr(\text{repeat}\mid N)=1/(m-N)</annotation></semantics></math>
.

A5.
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>N</mi><annotation encoding="application/x-tex">N</annotation></semantics></math>
is independent of the excursion on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false" form="prefix">{</mo><mn>2</mn><mo>,</mo><mi>…</mi><mo>,</mo><mi>n</mi><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">\{2,\dots,n\}</annotation></semantics></math>
and therefore of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false" form="prefix">{</mo><msub><mi>T</mi><mn>1</mn></msub><mo>&lt;</mo><mi>∞</mi><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">\{T_1&lt;\infty\}</annotation></semantics></math>
:
trapping is caused by deletion of edges into state 1, which is decided
by activity at other states. So conditioning on return does not bias
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>N</mi><annotation encoding="application/x-tex">N</annotation></semantics></math>
.
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
enters the excursion (it controls how much residue survives to cause
later deletions) and therefore trapping, but not
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>N</mi><annotation encoding="application/x-tex">N</annotation></semantics></math>
and not the selection at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>T</mi><mn>1</mn></msub><annotation encoding="application/x-tex">T_1</annotation></semantics></math>
.

Ties have probability zero. All statements are almost sure.

#### 1.2 Derivation

Given
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>x</mi><annotation encoding="application/x-tex">x</annotation></semantics></math>
is maximal,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>x</mi><annotation encoding="application/x-tex">x</annotation></semantics></math>
has density
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><msup><mi>x</mi><mrow><mi>m</mi><mo>−</mo><mn>1</mn></mrow></msup></mrow><annotation encoding="application/x-tex">mx^{m-1}</annotation></semantics></math>
on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(0,1)</annotation></semantics></math>
.
With
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>Y</mi><mo>=</mo><mi>m</mi><mo>−</mo><mn>1</mn><mo>−</mo><mi>N</mi><mo>∼</mo><mrow><mi mathvariant="normal">B</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">n</mi><mi mathvariant="normal">o</mi><mi mathvariant="normal">m</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">l</mi></mrow><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>−</mo><mn>1</mn><mo>,</mo><mn>1</mn><mo>−</mo><mi>q</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">Y=m-1-N\sim\mathrm{Binomial}(m-1,1-q)</annotation></semantics></math>
the number of surviving competitors,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>−</mo><mi>N</mi><mo>=</mo><mn>1</mn><mo>+</mo><mi>Y</mi></mrow><annotation encoding="application/x-tex">m-N=1+Y</annotation></semantics></math>
,
and the standard identity
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>𝔼</mi><mrow><mo stretchy="true" form="prefix">[</mo><mn>1</mn><mi>/</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>+</mo><mi>Y</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">]</mo></mrow><mo>=</mo><mfrac><mrow><mn>1</mn><mo>−</mo><msup><mi>q</mi><mrow><mspace width="0.167em"></mspace><mi>m</mi></mrow></msup></mrow><mrow><mi>m</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><mi>q</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow></mfrac></mrow><annotation encoding="application/x-tex">\mathbb E[1/(1+Y)]=\frac{1-q^{\,m}}{m(1-q)}</annotation></semantics></math>
gives, for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>x</mi><mo>&gt;</mo><mi>h</mi></mrow><annotation encoding="application/x-tex">x&gt;h</annotation></semantics></math>
where
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mo>−</mo><mi>q</mi><mo>=</mo><mi>h</mi><mi>/</mi><mi>x</mi></mrow><annotation encoding="application/x-tex">1-q=h/x</annotation></semantics></math>
,

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>𝔼</mi><mspace width="-0.167em"></mspace><mrow><mo stretchy="true" form="prefix">[</mo><mfrac><mn>1</mn><mrow><mi>m</mi><mo>−</mo><mi>N</mi></mrow></mfrac><mspace width="0.167em"></mspace><mo stretchy="true" form="infix">|</mo><mspace width="0.167em"></mspace><mi>x</mi><mo stretchy="true" form="postfix">]</mo></mrow><mo>=</mo><mfrac><mrow><mi>x</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><msup><mrow><mo stretchy="true" form="prefix">(</mo><mfrac><mrow><mi>x</mi><mo>−</mo><mi>h</mi></mrow><mi>x</mi></mfrac><mo stretchy="true" form="postfix">)</mo></mrow><mi>m</mi></msup><mo stretchy="true" form="postfix">)</mo></mrow></mrow><mrow><mi>m</mi><mi>h</mi></mrow></mfrac><mo>,</mo><mspace width="2.0em"></mspace><mi>𝔼</mi><mspace width="-0.167em"></mspace><mrow><mo stretchy="true" form="prefix">[</mo><mfrac><mn>1</mn><mrow><mi>m</mi><mo>−</mo><mi>N</mi></mrow></mfrac><mspace width="0.167em"></mspace><mo stretchy="true" form="infix">|</mo><mspace width="0.167em"></mspace><mi>x</mi><mo>≤</mo><mi>h</mi><mo stretchy="true" form="postfix">]</mo></mrow><mo>=</mo><mfrac><mn>1</mn><mi>m</mi></mfrac><mi>.</mi></mrow><annotation encoding="application/x-tex">
\mathbb E\!\left[\frac1{m-N}\,\middle|\,x\right]=\frac{x\left(1-\left(\frac{x-h}{x}\right)^{m}\right)}{mh},
\qquad
\mathbb E\!\left[\frac1{m-N}\,\middle|\,x\le h\right]=\frac1m .
</annotation></semantics></math>

Integrating against
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><msup><mi>x</mi><mrow><mi>m</mi><mo>−</mo><mn>1</mn></mrow></msup></mrow><annotation encoding="application/x-tex">mx^{m-1}</annotation></semantics></math>
,

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><msubsup><mo>∫</mo><mn>0</mn><mi>h</mi></msubsup><msup><mi>x</mi><mrow><mi>m</mi><mo>−</mo><mn>1</mn></mrow></msup><mspace width="0.167em"></mspace><mi>d</mi><mi>x</mi><mo>+</mo><mfrac><mn>1</mn><mi>h</mi></mfrac><msubsup><mo>∫</mo><mi>h</mi><mn>1</mn></msubsup><mrow><mo stretchy="true" form="prefix">[</mo><msup><mi>x</mi><mi>m</mi></msup><mo>−</mo><msup><mrow><mo stretchy="true" form="prefix">(</mo><mi>x</mi><mo>−</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mi>m</mi></msup><mo stretchy="true" form="postfix">]</mo></mrow><mi>d</mi><mi>x</mi><mo>=</mo><mfrac><msup><mi>h</mi><mi>m</mi></msup><mi>m</mi></mfrac><mo>+</mo><mfrac><mrow><mn>1</mn><mo>−</mo><msup><mi>h</mi><mrow><mi>m</mi><mo>+</mo><mn>1</mn></mrow></msup><mo>−</mo><msup><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mrow><mi>m</mi><mo>+</mo><mn>1</mn></mrow></msup></mrow><mrow><mi>h</mi><mspace width="0.167em"></mspace><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>+</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow></mfrac><mi>.</mi></mrow><annotation encoding="application/x-tex">
p_m(h)=\int_0^h x^{m-1}\,dx+\frac1h\int_h^1\left[x^m-(x-h)^m\right]dx
=\frac{h^m}{m}+\frac{1-h^{m+1}-(1-h)^{m+1}}{h\,(m+1)} .
</annotation></semantics></math>

This is the conjectured closed form. It was verified symbolically
against the direct binomial-sum integral for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>=</mo><mn>2</mn><mo>,</mo><mn>3</mn><mo>,</mo><mn>4</mn><mo>,</mo><mn>5</mn><mo>,</mo><mn>7</mn></mrow><annotation encoding="application/x-tex">m=2,3,4,5,7</annotation></semantics></math>
(difference identically zero) and reduces at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>=</mo><mn>3</mn></mrow><annotation encoding="application/x-tex">m=3</annotation></semantics></math>
to
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mo>−</mo><mfrac displaystyle="false"><mn>3</mn><mn>2</mn></mfrac><mi>h</mi><mo>+</mo><msup><mi>h</mi><mn>2</mn></msup><mo>−</mo><mfrac displaystyle="false"><mn>1</mn><mn>6</mn></mfrac><msup><mi>h</mi><mn>3</mn></msup></mrow><annotation encoding="application/x-tex">1-\tfrac32h+h^2-\tfrac16h^3</annotation></semantics></math>
,
i.e. (31a), with
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mn>3</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>7</mn><mi>/</mi><mn>10</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>2297</mn><mi>/</mi><mn>6000</mn></mrow><annotation encoding="application/x-tex">p_3(7/10)=2297/6000</annotation></semantics></math>
.

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>B</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>−</mo><mfrac><mn>1</mn><mi>m</mi></mfrac><mo>=</mo><mfrac><msup><mi>h</mi><mi>m</mi></msup><mi>m</mi></mfrac><mo>−</mo><mfrac><mn>1</mn><mi>m</mi></mfrac><mo>+</mo><mfrac><mrow><mn>1</mn><mo>−</mo><msup><mi>h</mi><mrow><mi>m</mi><mo>+</mo><mn>1</mn></mrow></msup><mo>−</mo><msup><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mrow><mi>m</mi><mo>+</mo><mn>1</mn></mrow></msup></mrow><mrow><mi>h</mi><mspace width="0.167em"></mspace><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>+</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow></mfrac><mi>.</mi></mrow><annotation encoding="application/x-tex">
B_m(h)=p_m(h)-\frac1m=\frac{h^m}{m}-\frac1m+\frac{1-h^{m+1}-(1-h)^{m+1}}{h\,(m+1)} .
</annotation></semantics></math>

#### 1.3 Limits and monotonicity

As 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>→</mo><msup><mn>0</mn><mo>+</mo></msup></mrow><annotation encoding="application/x-tex">h\to0^+</annotation></semantics></math>
, 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>→</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">p_m(h)\to1</annotation></semantics></math>
 for every 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>≥</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">m\ge1</annotation></semantics></math>
: every competitor is deleted and only the realized edge survives. At 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">h=1</annotation></semantics></math>
, 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>1</mn><mi>/</mi><mi>m</mi></mrow><annotation encoding="application/x-tex">p_m(1)=1/m</annotation></semantics></math>
 and 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>B</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">B_m(1)=0</annotation></semantics></math>
.

For 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>≥</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">m\ge2</annotation></semantics></math>
 the bias is strictly decreasing in 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
. By §1.2, 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mi>𝔼</mi><mrow><mo stretchy="true" form="prefix">[</mo><mn>1</mn><mi>/</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>−</mo><msub><mi>N</mi><mi>h</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">]</mo></mrow></mrow><annotation encoding="application/x-tex">p_m(h)=\mathbb E\left[1/(m-N_h)\right]</annotation></semantics></math>
, where 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>N</mi><mi>h</mi></msub><annotation encoding="application/x-tex">N_h</annotation></semantics></math>
 is the number of competitors whose 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">t=0</annotation></semantics></math>
 activation exceeds 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
. Hold the activation draws fixed and vary 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
. Raising 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
 can only remove competitors from the deleted set, so 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>N</mi><mi>h</mi></msub><annotation encoding="application/x-tex">N_h</annotation></semantics></math>
 is non-increasing in 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
 on every draw, and 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>−</mo><msub><mi>N</mi><mi>h</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">1/(m-N_h)</annotation></semantics></math>
 is non-increasing with it. For any 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0</mn><mo>&lt;</mo><msub><mi>h</mi><mn>1</mn></msub><mo>&lt;</mo><msub><mi>h</mi><mn>2</mn></msub><mo>≤</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">0&lt;h_1&lt;h_2\le1</annotation></semantics></math>
 there is positive probability that some competitor's activation lies in 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false" form="prefix">(</mo><msub><mi>h</mi><mn>1</mn></msub><mo>,</mo><msub><mi>h</mi><mn>2</mn></msub><mo stretchy="false" form="postfix">]</mo></mrow><annotation encoding="application/x-tex">(h_1,h_2]</annotation></semantics></math>
, and on that event 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>N</mi><msub><mi>h</mi><mn>1</mn></msub></msub><mo>&gt;</mo><msub><mi>N</mi><msub><mi>h</mi><mn>2</mn></msub></msub></mrow><annotation encoding="application/x-tex">N_{h_1}&gt;N_{h_2}</annotation></semantics></math>
. Hence 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>h</mi><mn>1</mn></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>&gt;</mo><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>h</mi><mn>2</mn></msub><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">p_m(h_1)&gt;p_m(h_2)</annotation></semantics></math>
, so 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>B</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>&gt;</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">B_m(h)&gt;0</annotation></semantics></math>
 on 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(0,1)</annotation></semantics></math>
 and vanishes only at 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">h=1</annotation></semantics></math>
. This replaces the sampled check of revision 2 (
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>∂</mi><msub><mi>B</mi><mi>m</mi></msub><mi>/</mi><mi>∂</mi><mi>h</mi><mo>&lt;</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\partial B_m/\partial h&lt;0</annotation></semantics></math>
 at 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>=</mo><mn>3</mn><mo>,</mo><mn>5</mn><mo>,</mo><mn>9</mn></mrow><annotation encoding="application/x-tex">m=3,5,9</annotation></semantics></math>
 and 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>0.2</mn><mo>,</mo><mn>0.5</mn><mo>,</mo><mn>0.8</mn></mrow><annotation encoding="application/x-tex">h=0.2,0.5,0.8</annotation></semantics></math>
), which agrees with it.

The case 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">m=1</annotation></semantics></math>
 is degenerate: there are no competitors, 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mn>1</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>≡</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">p_1(h)\equiv1</annotation></semantics></math>
 and 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>B</mi><mn>1</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>≡</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">B_1(h)\equiv0</annotation></semantics></math>
.

In
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>m</mi><annotation encoding="application/x-tex">m</annotation></semantics></math>
the bias is not monotone at small
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
:

<table>
<thead>
<tr class="header">
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>m</mi><annotation encoding="application/x-tex">m</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>0.1</mn></mrow><annotation encoding="application/x-tex">h=0.1</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>0.3</mn></mrow><annotation encoding="application/x-tex">h=0.3</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">h=0.5</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>0.7</mn></mrow><annotation encoding="application/x-tex">h=0.7</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>0.9</mn></mrow><annotation encoding="application/x-tex">h=0.9</annotation></semantics></math></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>2</td>
<td>0.4050</td>
<td>0.2450</td>
<td>0.1250</td>
<td>0.0450</td>
<td>0.0050</td>
</tr>
<tr class="even">
<td>3</td>
<td>0.5265</td>
<td>0.3022</td>
<td>0.1458</td>
<td>0.0495</td>
<td>0.0052</td>
</tr>
<tr class="odd">
<td>4</td>
<td>0.5690</td>
<td>0.3050</td>
<td>0.1406</td>
<td>0.0470</td>
<td>0.0050</td>
</tr>
<tr class="even">
<td>5</td>
<td>0.5809</td>
<td>0.2903</td>
<td>0.1292</td>
<td>0.0435</td>
<td>0.0049</td>
</tr>
<tr class="odd">
<td>7</td>
<td>0.5691</td>
<td>0.2498</td>
<td>0.1063</td>
<td>0.0372</td>
<td>0.0046</td>
</tr>
<tr class="even">
<td>9</td>
<td>0.5402</td>
<td>0.2128</td>
<td>0.0887</td>
<td>0.0322</td>
<td>0.0043</td>
</tr>
<tr class="odd">
<td>15</td>
<td>0.4425</td>
<td>0.1410</td>
<td>0.0583</td>
<td>0.0226</td>
<td>0.0036</td>
</tr>
</tbody>
</table>

At
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>0.1</mn></mrow><annotation encoding="application/x-tex">h=0.1</annotation></semantics></math>
the bias peaks near
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>=</mo><mn>5</mn></mrow><annotation encoding="application/x-tex">m=5</annotation></semantics></math>
;
for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>≥</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">h\ge0.5</annotation></semantics></math>
it is decreasing in
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>m</mi><annotation encoding="application/x-tex">m</annotation></semantics></math>
.
At the v0.2 parameters
(
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>0.7</mn></mrow><annotation encoding="application/x-tex">h=0.7</annotation></semantics></math>
)
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mn>4</mn></msub><annotation encoding="application/x-tex">K_4</annotation></semantics></math>
is the maximum over
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>≥</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">m\ge2</annotation></semantics></math>
.

#### 1.4 Numerical verification

Sweep over
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>∈</mo><mo stretchy="false" form="prefix">{</mo><mn>4</mn><mo>,</mo><mn>6</mn><mo>,</mo><mn>8</mn><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">n\in\{4,6,8\}</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>∈</mo><mo stretchy="false" form="prefix">{</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mi>/</mi><mn>3</mn><mo>,</mo><mn>0.7</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mi>/</mi><mn>3</mn><mo>,</mo><mn>0.5</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>0.6</mn><mo>,</mo><mn>0.3</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>0.5</mn><mo>,</mo><mn>0.5</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">(\theta,\tau)\in\{(1/3,0.7),(1/3,0.5),(0.6,0.3),(0.5,0.5)\}</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>∈</mo><mo stretchy="false" form="prefix">{</mo><mn>0.1</mn><mo>,</mo><mn>0.5</mn><mo>,</mo><mn>0.9</mn><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">\lambda\in\{0.1,0.5,0.9\}</annotation></semantics></math>
,
20,000 to 40,000 paths per cell, horizon 100 (bundle files
`sweep_n*.json`). All 36 cells lie within
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mo stretchy="true" form="prefix">|</mo><mi>z</mi><mo stretchy="true" form="postfix">|</mo></mrow><mo>≤</mo><mn>2.2</mn></mrow><annotation encoding="application/x-tex">|z|\le2.2</annotation></semantics></math>
of the closed form. Two small-sample patterns appeared and were run down
rather than left: at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>6</mn></mrow><annotation encoding="application/x-tex">n=6</annotation></semantics></math>
every
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0.9</mn></mrow><annotation encoding="application/x-tex">\lambda=0.9</annotation></semantics></math>
cell sat above the formula, and at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>8</mn></mrow><annotation encoding="application/x-tex">n=8</annotation></semantics></math>
ten of twelve cells sat below. Decomposing by
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>N</mi><annotation encoding="application/x-tex">N</annotation></semantics></math>
at 300,000 to 360,000 paths shows both factors exact:

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<thead>
<tr class="header">
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>6</mn></mrow><annotation encoding="application/x-tex">n=6</annotation></semantics></math>,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0.9</mn></mrow><annotation encoding="application/x-tex">\lambda=0.9</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>P</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>N</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">P(N)</annotation></semantics></math></th>
<th>returned
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>∣</mo><mi>N</mi></mrow><annotation encoding="application/x-tex">\mid N</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><mtext mathvariant="normal">repeat</mtext><mo>∣</mo><mi>N</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\Pr(\text{repeat}\mid N)</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>−</mo><mi>N</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">1/(m-N)</annotation></semantics></math></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">N=0</annotation></semantics></math></td>
<td>0.5320</td>
<td>0.9636</td>
<td>0.1970</td>
<td>0.2000</td>
</tr>
<tr class="even">
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">N=1</annotation></semantics></math></td>
<td>0.3047</td>
<td>0.9618</td>
<td>0.2526</td>
<td>0.2500</td>
</tr>
<tr class="odd">
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>=</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">N=2</annotation></semantics></math></td>
<td>0.1317</td>
<td>0.9643</td>
<td>0.3341</td>
<td>0.3333</td>
</tr>
<tr class="even">
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>=</mo><mn>3</mn></mrow><annotation encoding="application/x-tex">N=3</annotation></semantics></math></td>
<td>0.0293</td>
<td>0.9726</td>
<td>0.5090</td>
<td>0.5000</td>
</tr>
</tbody>
</table>

At
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0.1</mn></mrow><annotation encoding="application/x-tex">\lambda=0.1</annotation></semantics></math>
the same table has
returned
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>∣</mo><mi>N</mi><mo>≈</mo><mn>0.992</mn></mrow><annotation encoding="application/x-tex">\mid N\approx0.992</annotation></semantics></math>
for every
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>N</mi><annotation encoding="application/x-tex">N</annotation></semantics></math>
and identical
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><mtext mathvariant="normal">repeat</mtext><mo>∣</mo><mi>N</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\Pr(\text{repeat}\mid N)</annotation></semantics></math>
.
So
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
changes the return probability (trapping) by about three points here and
leaves
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>N</mi><annotation encoding="application/x-tex">N</annotation></semantics></math>
and the conditional selection untouched, which is A5 confirmed. At
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>8</mn></mrow><annotation encoding="application/x-tex">n=8</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">\lambda=0.5</annotation></semantics></math>
,
300,000 paths, aggregate
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.1815</mn><annotation encoding="application/x-tex">0.1815</annotation></semantics></math>
vs exact
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.1800</mn><annotation encoding="application/x-tex">0.1800</annotation></semantics></math>
,
and all seven
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><mtext mathvariant="normal">repeat</mtext><mo>∣</mo><mi>N</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\Pr(\text{repeat}\mid N)</annotation></semantics></math>
rows within
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mo stretchy="true" form="prefix">|</mo><mi>z</mi><mo stretchy="true" form="postfix">|</mo></mrow><mo>≤</mo><mn>1.1</mn></mrow><annotation encoding="application/x-tex">|z|\le1.1</annotation></semantics></math>
.
The
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mn>4</mn></msub><annotation encoding="application/x-tex">K_4</annotation></semantics></math>
decomposition:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>P</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>N</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>0.7836</mn><mo>,</mo><mspace width="0.167em"></mspace><mn>0.1889</mn><mo>,</mo><mspace width="0.167em"></mspace><mn>0.0275</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">P(N)=(0.7836,\,0.1889,\,0.0275)</annotation></semantics></math>
against exact
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mn>98</mn><mi>/</mi><mn>125</mn><mo>,</mo><mspace width="0.167em"></mspace><mn>189</mn><mi>/</mi><mn>1000</mn><mo>,</mo><mspace width="0.167em"></mspace><mn>27</mn><mi>/</mi><mn>1000</mn><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(98/125,\,189/1000,\,27/1000)</annotation></semantics></math>
.

Trapping is reported separately from the conditional law throughout:
return-by-horizon fractions in the sweep range from 0.99 (small
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>0.7</mn></mrow><annotation encoding="application/x-tex">h=0.7</annotation></semantics></math>
)
to 0.89
(
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>8</mn></mrow><annotation encoding="application/x-tex">n=8</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>=</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">h=0.5</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0.9</mn></mrow><annotation encoding="application/x-tex">\lambda=0.9</annotation></semantics></math>
).

### 2. Prospective unrealized-set intervention

Fix
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>r</mi><mn>0</mn></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">r_0=(1,2)</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><mn>0</mn></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mi>w</mi></mrow><annotation encoding="application/x-tex">a_0(r_0)=w</annotation></semantics></math>
,
pick competitor
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>e</mi><mi>j</mi></msub><annotation encoding="application/x-tex">e_j</annotation></semantics></math>
,
and set
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>θ</mi><mo>&lt;</mo><msub><mi>η</mi><mn>0</mn></msub><mo>&lt;</mo><mi>h</mi><mo>&lt;</mo><msub><mi>η</mi><mn>1</mn></msub><mo>&lt;</mo><mi>w</mi></mrow><annotation encoding="application/x-tex">\theta&lt;\eta_0&lt;h&lt;\eta_1&lt;w</annotation></semantics></math>
.
The realized edge is unchanged in both arms because
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>&lt;</mo><mi>w</mi></mrow><annotation encoding="application/x-tex">\eta&lt;w</annotation></semantics></math>
;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>e</mi><mi>j</mi></msub><annotation encoding="application/x-tex">e_j</annotation></semantics></math>
is an unrealized candidate in both because
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>&gt;</mo><mi>θ</mi></mrow><annotation encoding="application/x-tex">\eta&gt;\theta</annotation></semantics></math>
.
Under
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>η</mi><mn>0</mn></msub><annotation encoding="application/x-tex">\eta_0</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>e</mi><mi>j</mi></msub><annotation encoding="application/x-tex">e_j</annotation></semantics></math>
survives; under
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>η</mi><mn>1</mn></msub><annotation encoding="application/x-tex">\eta_1</annotation></semantics></math>
,
it is deleted.

#### 2.1 Exact <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,1}</annotation></semantics></math>

Marginal design: the other
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>−</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">m-2</annotation></semantics></math>
competitors are iid
Uniform
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo>,</mo><mi>w</mi><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(0,w)</annotation></semantics></math>
,
each deleted with probability
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>q</mi><mo>=</mo><msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>w</mi><mo>−</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>+</mo></msub><mi>/</mi><mi>w</mi></mrow><annotation encoding="application/x-tex">q=(w-h)_+/w</annotation></semantics></math>
,
so
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>L</mi><mo>∼</mo><mrow><mi mathvariant="normal">B</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">n</mi><mi mathvariant="normal">o</mi><mi mathvariant="normal">m</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">l</mi></mrow><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>−</mo><mn>2</mn><mo>,</mo><mi>q</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">L\sim\mathrm{Binomial}(m-2,q)</annotation></semantics></math>
of them are deleted and the survivor count under
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>η</mi><mn>0</mn></msub><annotation encoding="application/x-tex">\eta_0</annotation></semantics></math>
is
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2</mn><mo>+</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>−</mo><mn>2</mn><mo>−</mo><mi>L</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mi>m</mi><mo>−</mo><mi>L</mi></mrow><annotation encoding="application/x-tex">2+(m-2-L)=m-L</annotation></semantics></math>
.
Uniform selection gives

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mspace width="-0.167em"></mspace><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><msub><mi>T</mi><mn>1</mn></msub></msub><mo>=</mo><msub><mi>e</mi><mi>j</mi></msub><mo>∣</mo><mo>do</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>η</mi><mn>0</mn></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><msub><mi>T</mi><mn>1</mn></msub><mo>&lt;</mo><mi>∞</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><munderover><mo>∑</mo><mrow><mo>ℓ</mo><mo>=</mo><mn>0</mn></mrow><mrow><mi>m</mi><mo>−</mo><mn>2</mn></mrow></munderover><mrow><mo stretchy="true" form="prefix">(</mo><mfrac linethickness="0"><mrow><mi>m</mi><mo>−</mo><mn>2</mn></mrow><mo>ℓ</mo></mfrac><mo stretchy="true" form="postfix">)</mo></mrow><msup><mi>q</mi><mo>ℓ</mo></msup><msup><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><mi>q</mi><mo stretchy="true" form="postfix">)</mo></mrow><mrow><mi>m</mi><mo>−</mo><mn>2</mn><mo>−</mo><mo>ℓ</mo></mrow></msup><mfrac><mn>1</mn><mrow><mi>m</mi><mo>−</mo><mo>ℓ</mo></mrow></mfrac><mo>,</mo><mspace width="2.0em"></mspace><mo>Pr</mo><mspace width="-0.167em"></mspace><mrow><mo stretchy="true" form="prefix">(</mo><mi>⋯</mi><mo>∣</mo><mo>do</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>η</mi><mn>1</mn></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mi>⋯</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0</mn><mo>,</mo></mrow><annotation encoding="application/x-tex">
\Pr\!\left(r_{T_1}=e_j\mid \operatorname{do}(\eta_0),T_1&lt;\infty\right)=\sum_{\ell=0}^{m-2}\binom{m-2}{\ell}q^\ell(1-q)^{m-2-\ell}\frac1{m-\ell},
\qquad
\Pr\!\left(\cdots\mid\operatorname{do}(\eta_1),\cdots\right)=0 ,
</annotation></semantics></math>

so the brief’s finite sum for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,1}</annotation></semantics></math>
is correct. Writing
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>p</mi><mo>=</mo><mn>1</mn><mo>−</mo><mi>q</mi><mo>=</mo><mi>h</mi><mi>/</mi><mi>w</mi></mrow><annotation encoding="application/x-tex">p=1-q=h/w</annotation></semantics></math>
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>M</mi><mo>=</mo><mi>m</mi><mo>−</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">M=m-2</annotation></semantics></math>
,
the sum is
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>𝔼</mi><mrow><mo stretchy="true" form="prefix">[</mo><mn>1</mn><mi>/</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>2</mn><mo>+</mo><mrow><mi mathvariant="normal">B</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">n</mi></mrow><mrow><mo stretchy="true" form="prefix">(</mo><mi>M</mi><mo>,</mo><mi>p</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">]</mo></mrow></mrow><annotation encoding="application/x-tex">\mathbb E[1/(2+\mathrm{Bin}(M,p))]</annotation></semantics></math>
,
which has the closed form

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><mo>=</mo><mo>−</mo><mfrac><mn>1</mn><msup><mi>p</mi><mn>2</mn></msup></mfrac><mrow><mo stretchy="true" form="prefix">[</mo><mfrac><mrow><mn>1</mn><mo>−</mo><msup><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><mi>p</mi><mo stretchy="true" form="postfix">)</mo></mrow><mrow><mi>M</mi><mo>+</mo><mn>2</mn></mrow></msup></mrow><mrow><mi>M</mi><mo>+</mo><mn>2</mn></mrow></mfrac><mo>−</mo><mfrac><mrow><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><mi>p</mi><mo stretchy="true" form="postfix">)</mo></mrow><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><msup><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><mi>p</mi><mo stretchy="true" form="postfix">)</mo></mrow><mrow><mi>M</mi><mo>+</mo><mn>1</mn></mrow></msup><mo stretchy="true" form="postfix">)</mo></mrow></mrow><mrow><mi>M</mi><mo>+</mo><mn>1</mn></mrow></mfrac><mo stretchy="true" form="postfix">]</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">
\Delta_{j,1}=-\frac1{p^2}\left[\frac{1-(1-p)^{M+2}}{M+2}-\frac{(1-p)\left(1-(1-p)^{M+1}\right)}{M+1}\right].
</annotation></semantics></math>

Both expressions agree numerically at every
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>,</mo><mi>w</mi><mo>,</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(m,w,h)</annotation></semantics></math>
tested. The curve
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>↦</mo><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><msub><mi>T</mi><mn>1</mn></msub></msub><mo>=</mo><msub><mi>e</mi><mi>j</mi></msub><mo>∣</mo><mo>do</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>η</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\eta\mapsto\Pr(r_{T_1}=e_j\mid\operatorname{do}(\eta))</annotation></semantics></math>
on the legal window is a step: constant at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>𝔼</mi><mrow><mo stretchy="true" form="prefix">[</mo><mn>1</mn><mi>/</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>−</mo><mi>L</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">]</mo></mrow></mrow><annotation encoding="application/x-tex">\mathbb E[1/(m-L)]</annotation></semantics></math>
for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>θ</mi><mo>&lt;</mo><mi>η</mi><mo>&lt;</mo><mi>h</mi></mrow><annotation encoding="application/x-tex">\theta&lt;\eta&lt;h</annotation></semantics></math>
,
zero for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>&lt;</mo><mi>η</mi><mo>&lt;</mo><mi>w</mi></mrow><annotation encoding="application/x-tex">h&lt;\eta&lt;w</annotation></semantics></math>
.
Nothing in the first-return law depends on where in
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(\theta,h)</annotation></semantics></math>
or
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo>,</mo><mi>w</mi><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(h,w)</annotation></semantics></math>
the intervention sits.

Pinned design: the untreated competitors are fixed at a value below
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
,
so
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>L</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">L=0</annotation></semantics></math>
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><mo>=</mo><mo>−</mo><mn>1</mn><mi>/</mi><mi>m</mi></mrow><annotation encoding="application/x-tex">\Delta_{j,1}=-1/m</annotation></semantics></math>
.

#### 2.2 The two <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mn>4</mn></msub><annotation encoding="application/x-tex">K_4</annotation></semantics></math> numbers, stated as estimands

Marginal,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>10</mn><mi>/</mi><mn>27</mn><mo>→</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">10/27\to0</annotation></semantics></math>
:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mo minsize="1.2" maxsize="1.2" stretchy="false" form="prefix">(</mo><msub><mi>r</mi><msub><mi>T</mi><mn>1</mn></msub></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>3</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>∣</mo><msub><mi>r</mi><mn>0</mn></msub><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.167em"></mspace><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0.9</mn><mo>,</mo><mspace width="0.167em"></mspace><mo>do</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>3</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mi>η</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.167em"></mspace><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>4</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>∼</mo><mi mathvariant="normal">U</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>0</mn><mo>,</mo><mn>0.9</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.167em"></mspace><msub><mi>T</mi><mn>1</mn></msub><mo>&lt;</mo><mi>∞</mi><mo minsize="1.2" maxsize="1.2" stretchy="false" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">\Pr\big(r_{T_1}=(1,3)\mid r_0=(1,2),\,a_0(1,2)=0.9,\,\operatorname{do}(a_0(1,3)=\eta),\,a_0(1,4)\sim\mathrm{U}(0,0.9),\,T_1&lt;\infty\big)</annotation></semantics></math>
at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>=</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">\eta=0.5</annotation></semantics></math>
versus
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>=</mo><mn>0.8</mn></mrow><annotation encoding="application/x-tex">\eta=0.8</annotation></semantics></math>
.
The
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>10</mn><mi>/</mi><mn>27</mn></mrow><annotation encoding="application/x-tex">10/27</annotation></semantics></math>
is
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac displaystyle="false"><mn>7</mn><mn>9</mn></mfrac><mo>⋅</mo><mfrac displaystyle="false"><mn>1</mn><mn>3</mn></mfrac><mo>+</mo><mfrac displaystyle="false"><mn>2</mn><mn>9</mn></mfrac><mo>⋅</mo><mfrac displaystyle="false"><mn>1</mn><mn>2</mn></mfrac></mrow><annotation encoding="application/x-tex">\tfrac79\cdot\tfrac13+\tfrac29\cdot\tfrac12</annotation></semantics></math>
.

Pinned,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>3</mn><mo>→</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">1/3\to0</annotation></semantics></math>
:
the same with
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>,</mo><mn>4</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0.1</mn></mrow><annotation encoding="application/x-tex">a_0(1,4)=0.1</annotation></semantics></math>
fixed. The two are different conditional probabilities of the same event
and must not be averaged or compared across designs.

#### 2.3 Paired Monte Carlo, common random numbers

Both arms use identical
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">t=0</annotation></semantics></math>
activations for the untreated competitors and an identical random stream
afterwards, so return events coincide arm to arm (the return fractions
below are equal to four decimals by construction, not by luck). 40,000
paths per arm.

<table style="width:100%;">
<colgroup>
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
<col style="width: 16%" />
</colgroup>
<thead>
<tr class="header">
<th>design</th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>n</mi><annotation encoding="application/x-tex">n</annotation></semantics></math></th>
<th>exact
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,1}</annotation></semantics></math></th>
<th>MC
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math></th>
<th>MC
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">k=2</annotation></semantics></math></th>
<th>MC
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>3</mn></mrow><annotation encoding="application/x-tex">k=3</annotation></semantics></math></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>marginal</td>
<td>4</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3704</mn></mrow><annotation encoding="application/x-tex">-0.3704</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3700</mn><mo>±</mo><mn>0.0024</mn></mrow><annotation encoding="application/x-tex">-0.3700\pm0.0024</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3634</mn></mrow><annotation encoding="application/x-tex">-0.3634</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3632</mn></mrow><annotation encoding="application/x-tex">-0.3632</annotation></semantics></math></td>
</tr>
<tr class="even">
<td>pinned</td>
<td>4</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3333</mn></mrow><annotation encoding="application/x-tex">-0.3333</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3330</mn><mo>±</mo><mn>0.0024</mn></mrow><annotation encoding="application/x-tex">-0.3330\pm0.0024</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3222</mn></mrow><annotation encoding="application/x-tex">-0.3222</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3227</mn></mrow><annotation encoding="application/x-tex">-0.3227</annotation></semantics></math></td>
</tr>
<tr class="odd">
<td>marginal</td>
<td>6</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.2388</mn></mrow><annotation encoding="application/x-tex">-0.2388</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.2362</mn><mo>±</mo><mn>0.0021</mn></mrow><annotation encoding="application/x-tex">-0.2362\pm0.0021</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.2351</mn></mrow><annotation encoding="application/x-tex">-0.2351</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.2338</mn></mrow><annotation encoding="application/x-tex">-0.2338</annotation></semantics></math></td>
</tr>
<tr class="even">
<td>pinned</td>
<td>6</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.2000</mn></mrow><annotation encoding="application/x-tex">-0.2000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1997</mn><mo>±</mo><mn>0.0020</mn></mrow><annotation encoding="application/x-tex">-0.1997\pm0.0020</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1942</mn></mrow><annotation encoding="application/x-tex">-0.1942</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1928</mn></mrow><annotation encoding="application/x-tex">-0.1928</annotation></semantics></math></td>
</tr>
<tr class="odd">
<td>marginal</td>
<td>8</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1749</mn></mrow><annotation encoding="application/x-tex">-0.1749</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1771</mn><mo>±</mo><mn>0.0019</mn></mrow><annotation encoding="application/x-tex">-0.1771\pm0.0019</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1707</mn></mrow><annotation encoding="application/x-tex">-0.1707</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1691</mn></mrow><annotation encoding="application/x-tex">-0.1691</annotation></semantics></math></td>
</tr>
<tr class="even">
<td>pinned</td>
<td>8</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1429</mn></mrow><annotation encoding="application/x-tex">-0.1429</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1449</mn><mo>±</mo><mn>0.0018</mn></mrow><annotation encoding="application/x-tex">-0.1449\pm0.0018</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1355</mn></mrow><annotation encoding="application/x-tex">-0.1355</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1360</mn></mrow><annotation encoding="application/x-tex">-0.1360</annotation></semantics></math></td>
</tr>
</tbody>
</table>

Other
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>w</mi><annotation encoding="application/x-tex">w</annotation></semantics></math>
(marginal,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math>
):
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>4</mn></mrow><annotation encoding="application/x-tex">n=4</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>w</mi><mo>=</mo><mn>0.75</mn></mrow><annotation encoding="application/x-tex">w=0.75</annotation></semantics></math>
:
exact
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3444</mn></mrow><annotation encoding="application/x-tex">-0.3444</annotation></semantics></math>
,
MC
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3404</mn><mo>±</mo><mn>0.0028</mn></mrow><annotation encoding="application/x-tex">-0.3404\pm0.0028</annotation></semantics></math>
;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>w</mi><mo>=</mo><mn>0.95</mn></mrow><annotation encoding="application/x-tex">w=0.95</annotation></semantics></math>
:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3772</mn></mrow><annotation encoding="application/x-tex">-0.3772</annotation></semantics></math>
,
MC
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3750</mn><mo>±</mo><mn>0.0028</mn></mrow><annotation encoding="application/x-tex">-0.3750\pm0.0028</annotation></semantics></math>
.
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>6</mn></mrow><annotation encoding="application/x-tex">n=6</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>w</mi><mo>=</mo><mn>0.75</mn></mrow><annotation encoding="application/x-tex">w=0.75</annotation></semantics></math>
:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.2105</mn></mrow><annotation encoding="application/x-tex">-0.2105</annotation></semantics></math>
,
MC
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.2117</mn><mo>±</mo><mn>0.0024</mn></mrow><annotation encoding="application/x-tex">-0.2117\pm0.0024</annotation></semantics></math>
;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>w</mi><mo>=</mo><mn>0.95</mn></mrow><annotation encoding="application/x-tex">w=0.95</annotation></semantics></math>
:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.2473</mn></mrow><annotation encoding="application/x-tex">-0.2473</annotation></semantics></math>
,
MC
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.2485</mn><mo>±</mo><mn>0.0025</mn></mrow><annotation encoding="application/x-tex">-0.2485\pm0.0025</annotation></semantics></math>
.

Under permanent deletion
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mi>k</mi></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,k}</annotation></semantics></math>
stays near its
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math>
value at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>2</mn><mo>,</mo><mn>3</mn></mrow><annotation encoding="application/x-tex">k=2,3</annotation></semantics></math>
,
because the deleted competitor never returns. That persistence is the
later-return signature of permanence (Section 3).

Unconditional (competing-risk) version,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>4</mn></mrow><annotation encoding="application/x-tex">n=4</annotation></semantics></math>
marginal:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><msub><mi>T</mi><mn>1</mn></msub></msub><mo>=</mo><msub><mi>e</mi><mi>j</mi></msub><mo>,</mo><mspace width="0.222em"></mspace><msub><mi>T</mi><mn>1</mn></msub><mo>≤</mo><mtext mathvariant="normal">horizon</mtext><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0.3659</mn></mrow><annotation encoding="application/x-tex">\Pr(r_{T_1}=e_j,\ T_1\le\text{horizon})=0.3659</annotation></semantics></math>
vs
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0</mn><annotation encoding="application/x-tex">0</annotation></semantics></math>
;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>T</mi><mn>1</mn></msub><mo>≤</mo><mtext mathvariant="normal">horizon</mtext><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0.9885</mn></mrow><annotation encoding="application/x-tex">\Pr(T_1\le\text{horizon})=0.9885</annotation></semantics></math>
in both arms. Since return is independent of the intervention (A5), the
unconditional contrast is the conditional one scaled by the return
probability, and the selection effect from trapping is zero across
arms.

### 3. Identification challenge

All models run on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mn>4</mn></msub><annotation encoding="application/x-tex">K_4</annotation></semantics></math>
at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mrow><mo stretchy="true" form="prefix">(</mo><mi>θ</mi><mo>,</mo><mi>λ</mi><mo>,</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mi>/</mi><mn>3</mn><mo>,</mo><mn>1</mn><mi>/</mi><mn>2</mn><mo>,</mo><mn>7</mn><mi>/</mi><mn>10</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">(\theta,\lambda,\tau)=(1/3,1/2,7/10)</annotation></semantics></math>
,
30,000 paths, horizon 100. The three
no-
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math>
alternatives were calibrated by bisection to the debris first-return
value
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2297</mn><mi>/</mi><mn>6000</mn></mrow><annotation encoding="application/x-tex">2297/6000</annotation></semantics></math>
(calibration accuracy about one standard error; residual mismatch is
visible in the first column and does not affect the intervention
columns). Intervention: marginal design,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>w</mi><mo>=</mo><mn>0.9</mn></mrow><annotation encoding="application/x-tex">w=0.9</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>η</mi><mn>0</mn></msub><mo>=</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">\eta_0=0.5</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>η</mi><mn>1</mn></msub><mo>=</mo><mn>0.8</mn></mrow><annotation encoding="application/x-tex">\eta_1=0.8</annotation></semantics></math>
.

<table style="width:100%;">
<colgroup>
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 14%" />
</colgroup>
<thead>
<tr class="header">
<th>model</th>
<th>repeat
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">k=2</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>3</mn></mrow><annotation encoding="application/x-tex">k=3</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,1}</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>2</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,2}</annotation></semantics></math></th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>3</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,3}</annotation></semantics></math></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Stationary Markov null</td>
<td>0.3310</td>
<td>0.3356</td>
<td>0.3322</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
</tr>
<tr class="even">
<td>Win-stay (bonus 0.0471)</td>
<td>0.3780</td>
<td>0.3379</td>
<td>0.3285</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
</tr>
<tr class="odd">
<td>Visit-count (0.0456)</td>
<td>0.3755</td>
<td>0.3851</td>
<td>0.3793</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
</tr>
<tr class="even">
<td>Eligibility (0.0461,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>ρ</mi><mo>=</mo><mn>0.9</mn></mrow><annotation encoding="application/x-tex">\rho=0.9</annotation></semantics></math>)</td>
<td>0.3753</td>
<td>0.3803</td>
<td>0.3688</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
</tr>
<tr class="odd">
<td>Permanent debris</td>
<td>0.3867</td>
<td>0.3953</td>
<td>0.3956</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3713</mn></mrow><annotation encoding="application/x-tex">-0.3713</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3659</mn></mrow><annotation encoding="application/x-tex">-0.3659</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3613</mn></mrow><annotation encoding="application/x-tex">-0.3613</annotation></semantics></math></td>
</tr>
<tr class="even">
<td>Transient suppression</td>
<td>0.3879</td>
<td>0.3315</td>
<td>0.3357</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3715</mn></mrow><annotation encoding="application/x-tex">-0.3715</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0111</mn></mrow><annotation encoding="application/x-tex">+0.0111</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0003</mn></mrow><annotation encoding="application/x-tex">+0.0003</annotation></semantics></math></td>
</tr>
<tr class="odd">
<td>Reversible,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.6</mn></mrow><annotation encoding="application/x-tex">\tau&#39;=0.6</annotation></semantics></math></td>
<td>0.3310</td>
<td>0.3356</td>
<td>0.3322</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0000</mn></mrow><annotation encoding="application/x-tex">+0.0000</annotation></semantics></math></td>
</tr>
<tr class="even">
<td>Reversible,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.2</mn></mrow><annotation encoding="application/x-tex">\tau&#39;=0.2</annotation></semantics></math></td>
<td>0.3559</td>
<td>0.3371</td>
<td>0.3350</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1219</mn></mrow><annotation encoding="application/x-tex">-0.1219</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.0042</mn></mrow><annotation encoding="application/x-tex">+0.0042</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.0002</mn></mrow><annotation encoding="application/x-tex">-0.0002</annotation></semantics></math></td>
</tr>
<tr class="odd">
<td>Smooth deletion,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>s</mi><mo>=</mo><mn>0.05</mn></mrow><annotation encoding="application/x-tex">s=0.05</annotation></semantics></math></td>
<td>0.3855</td>
<td>0.3914</td>
<td>0.3886</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3191</mn></mrow><annotation encoding="application/x-tex">-0.3191</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3107</mn></mrow><annotation encoding="application/x-tex">-0.3107</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.3134</mn></mrow><annotation encoding="application/x-tex">-0.3134</annotation></semantics></math></td>
</tr>
<tr class="even">
<td>Smooth deletion,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>s</mi><mo>=</mo><mn>0.15</mn></mrow><annotation encoding="application/x-tex">s=0.15</annotation></semantics></math></td>
<td>0.3980</td>
<td>0.4042</td>
<td>0.4107</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1696</mn></mrow><annotation encoding="application/x-tex">-0.1696</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1658</mn></mrow><annotation encoding="application/x-tex">-0.1658</annotation></semantics></math></td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.1696</mn></mrow><annotation encoding="application/x-tex">-0.1696</annotation></semantics></math></td>
</tr>
</tbody>
</table>

Monte Carlo SE on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>Δ</mi><annotation encoding="application/x-tex">\Delta</annotation></semantics></math>
is 0.003 to 0.004; the zeros in the
no-
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math>
rows are exact zeros, not small estimates, because under pairing the two
arms are the same sample path.

Model definitions. Win-stay: bonus
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>b</mi><annotation encoding="application/x-tex">b</annotation></semantics></math>
added to the activation of the last realized edge out of the current
state. Visit-count: bonus
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>c</mi><mo>×</mo></mrow><annotation encoding="application/x-tex">c\times</annotation></semantics></math>
(times
realized). Eligibility: bonus
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>g</mi><mspace width="0.167em"></mspace><mi>E</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">g\,E(e)</annotation></semantics></math>
with
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>E</mi><mo>←</mo><mi>ρ</mi><mi>E</mi><mo>+</mo><mn>𝟏</mn><mrow><mo stretchy="true" form="prefix">[</mo><mtext mathvariant="normal">realized</mtext><mo stretchy="true" form="postfix">]</mo></mrow></mrow><annotation encoding="application/x-tex">E\leftarrow\rho E+\mathbf 1[\text{realized}]</annotation></semantics></math>
.
Transient: an unrealized candidate with
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo>&gt;</mo><mi>τ</mi></mrow><annotation encoding="application/x-tex">a&gt;\tau</annotation></semantics></math>
is excluded at the next visit to its source only; no residue is stored.
Reversible: as v0.2, restored when decayed residue
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>≤</mo><mi>τ</mi><mi>′</mi></mrow><annotation encoding="application/x-tex">\le\tau&#39;</annotation></semantics></math>
at a visit to the source. Smooth: at accrual an unrealized candidate is
permanently deleted with probability
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>σ</mi><mrow><mo stretchy="true" form="prefix">(</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>D</mi><mo>−</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mi>/</mi><mi>s</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\sigma((D-\tau)/s)</annotation></semantics></math>
,
so
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>s</mi><mo>→</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">s\to0</annotation></semantics></math>
is the permanent rule.

#### 3.1 Intervention curve across the legal window ( <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math> , marginal, 25,000 paths per point)

<table>
<colgroup>
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
<col style="width: 12%" />
</colgroup>
<thead>
<tr class="header">
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>η</mi><annotation encoding="application/x-tex">\eta</annotation></semantics></math></th>
<th>0.40</th>
<th>0.55</th>
<th>0.65</th>
<th>0.69</th>
<th>0.71</th>
<th>0.75</th>
<th>0.85</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Permanent</td>
<td>0.371</td>
<td>0.371</td>
<td>0.371</td>
<td>0.371</td>
<td>0.000</td>
<td>0.000</td>
<td>0.000</td>
</tr>
<tr class="even">
<td>Transient</td>
<td>0.370</td>
<td>0.370</td>
<td>0.370</td>
<td>0.370</td>
<td>0.000</td>
<td>0.000</td>
<td>0.000</td>
</tr>
<tr class="odd">
<td>Reversible
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.2</mn></mrow><annotation encoding="application/x-tex">\tau&#39;=0.2</annotation></semantics></math></td>
<td>0.350</td>
<td>0.350</td>
<td>0.350</td>
<td>0.350</td>
<td>0.228</td>
<td>0.228</td>
<td>0.149</td>
</tr>
<tr class="even">
<td>Smooth
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>s</mi><mo>=</mo><mn>0.15</mn></mrow><annotation encoding="application/x-tex">s=0.15</annotation></semantics></math></td>
<td>0.331</td>
<td>0.275</td>
<td>0.221</td>
<td>0.196</td>
<td>0.183</td>
<td>0.159</td>
<td>0.102</td>
</tr>
<tr class="odd">
<td>Win-stay</td>
<td>0.308</td>
<td>0.308</td>
<td>0.308</td>
<td>0.308</td>
<td>0.308</td>
<td>0.308</td>
<td>0.308</td>
</tr>
</tbody>
</table>

Permanent and transient are the same step at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
.
Reversible
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.2</mn></mrow><annotation encoding="application/x-tex">\tau&#39;=0.2</annotation></semantics></math>
is a multi-level step: the level after
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
depends on how much residue survives the shortest returns. Under the
code’s update order (global decay in each step, restoration checked on
arrival before selection), an edge deleted at activation
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>η</mi><annotation encoding="application/x-tex">\eta</annotation></semantics></math>
has residue
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mi>η</mi><mo>=</mo><mn>0.5</mn><mi>η</mi></mrow><annotation encoding="application/x-tex">\lambda\eta=0.5\eta</annotation></semantics></math>
when checked at the two-step return and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mi>λ</mi><mn>2</mn></msup><mi>η</mi><mo>=</mo><mn>0.25</mn><mi>η</mi></mrow><annotation encoding="application/x-tex">\lambda^2\eta=0.25\eta</annotation></semantics></math>
at the three-step return, so every
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>η</mi><annotation encoding="application/x-tex">\eta</annotation></semantics></math>
in the window stays deleted through a two-step return and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>&gt;</mo><mn>0.8</mn></mrow><annotation encoding="application/x-tex">\eta&gt;0.8</annotation></semantics></math>
stays deleted through a three-step return as well. Verified by
single-path trace. Smooth deletion is a sigmoid in
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>η</mi><annotation encoding="application/x-tex">\eta</annotation></semantics></math>
.
Every
no-
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math>
model is flat.

#### 3.2 What the intervention rules out, and what it does not

The largest class ruled out exactly: every model whose
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>t</mi><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">t=0</annotation></semantics></math>
state update is a function of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><mn>0</mn></msub><mo>,</mo><mspace width="0.222em"></mspace><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>r</mi><mn>0</mn></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(r_0,\ a_0(r_0))</annotation></semantics></math>
and the pre-existing state only, i.e. any model that never reads
unrealized activations. For such a model the two arms are the same
sample path and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mi>k</mi></mrow></msub><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\Delta_{j,k}=0</annotation></semantics></math>
for all
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>k</mi><annotation encoding="application/x-tex">k</annotation></semantics></math>
,
identically. Win-stay, visit-count, and eligibility are three members;
the class is much larger and includes any hidden-memory model driven by
the realized path, however elaborate, with arbitrary latent
dimension.

Models that consume unrealized activation through a different latent
mechanism are not ruled out as a class; they are separated from
permanent debris, where they are separated at all, by the shape of the
curve and by later returns. Smooth deletion is distinguished by curve
shape at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math>
.
Reversible rules are distinguished at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math>
by level and by the dependence of the
post-
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
level on return time. Transient suppression is not distinguished at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math>
by any statistic, observational or interventional; it is distinguished
at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">k=2</annotation></semantics></math>
(
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>2</mn></mrow></msub><mo>=</mo><mo>−</mo><mn>0.366</mn></mrow><annotation encoding="application/x-tex">\Delta_{j,2}=-0.366</annotation></semantics></math>
vs
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.011</mn></mrow><annotation encoding="application/x-tex">+0.011</annotation></semantics></math>
)
and by the observational second-return repeat rate
(
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.395</mn><annotation encoding="application/x-tex">0.395</annotation></semantics></math>
vs
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.332</mn><annotation encoding="application/x-tex">0.332</annotation></semantics></math>
).

Explicit observationally equivalent constructions. The transient
model shows that permanence is not identified at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math>
:
any rule whose first-return selection excludes exactly the competitors
with
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>a</mi><mn>0</mn></msub><mo>&gt;</mo><mi>h</mi></mrow><annotation encoding="application/x-tex">a_0&gt;h</annotation></semantics></math>
reproduces the full
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math>
curve, whatever it does afterwards.

A stronger countermodel, arising from the GPT review of this report, shows that persistence over later returns does not establish deletion from the formal admissible set 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>𝒜</mi><mi>t</mi></msub><annotation encoding="application/x-tex">\mathcal A_t</annotation></semantics></math>
. Keep the formal admissible set fixed throughout,

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mover><mi>𝒜</mi><mo accent="true">̃</mo></mover><mi>t</mi></msub><mo>=</mo><mi>𝖤</mi><mo>,</mo></mrow><annotation encoding="application/x-tex">\widetilde{\mathcal A}_t=\mathsf E,</annotation></semantics></math>

and give each edge a persistent binary suppression flag, initialized by 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>b</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">b_0(e)=0</annotation></semantics></math>
. At each step, restrict activation, candidate formation and selection to the effective set

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝒮</mi><mi>t</mi></msub><mo>=</mo><mo stretchy="false" form="prefix">{</mo><mi>e</mi><mo>∈</mo><mi>𝖤</mi><mo>:</mo><mspace width="0.222em"></mspace><msub><mi>b</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0</mn><mo stretchy="false" form="postfix">}</mo><mo>,</mo></mrow><annotation encoding="application/x-tex">\mathcal S_t=\{e\in\mathsf E:\ b_t(e)=0\},</annotation></semantics></math>

so that suppressed edges carry zero selection weight. Apply the original activation and residue dynamics (20) to (24) to this effective set, and update the flag by

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>b</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mo>max</mo><mrow><mo stretchy="true" form="prefix">{</mo><msub><mi>b</mi><mi>t</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>,</mo><mspace width="0.222em"></mspace><mn>𝟏</mn><mrow><mo stretchy="true" form="prefix">[</mo><msub><mi>D</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>&gt;</mo><mi>τ</mi><mo stretchy="true" form="postfix">]</mo></mrow><mo stretchy="true" form="postfix">}</mo></mrow><mi>.</mi></mrow><annotation encoding="application/x-tex">b_{t+1}(e)=\max\left\{b_t(e),\ \mathbf 1[D_{t+1}(e)&gt;\tau]\right\}.</annotation></semantics></math>

Couple the two models through identical activation draws on corresponding effective edges. At initialization 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝒮</mi><mn>0</mn></msub><mo>=</mo><msub><mi>𝒜</mi><mn>0</mn></msub></mrow><annotation encoding="application/x-tex">\mathcal S_0=\mathcal A_0</annotation></semantics></math>
. If 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝒮</mi><mi>t</mi></msub><mo>=</mo><msub><mi>𝒜</mi><mi>t</mi></msub></mrow><annotation encoding="application/x-tex">\mathcal S_t=\mathcal A_t</annotation></semantics></math>
, the two models produce the same candidates, the same realized transition and the same residue update, so the flag update gives 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>𝒮</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>=</mo><msub><mi>𝒜</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub></mrow><annotation encoding="application/x-tex">\mathcal S_{t+1}=\mathcal A_{t+1}</annotation></semantics></math>
. By induction the realized paths agree at every step, including under the paired interventions considered here. The two representations therefore agree on every realized-path statistic at every return horizon while differing in their formal treatment of admissibility. This is a statement about representation: the effective set reproduces the original admissibility dynamics exactly, and no second mechanism is implied.

At the first return, conditional on return occurring, permanence, accumulation and 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
 are invisible to the intervention; the probability of return itself may depend on 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
 (§1.4). Membership in 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>𝒜</mi><mi>t</mi></msub><annotation encoding="application/x-tex">\mathcal A_t</annotation></semantics></math>
 is invisible to it at every 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>k</mi><annotation encoding="application/x-tex">k</annotation></semantics></math>
. What the intervention
identifies at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">k=1</annotation></semantics></math>
is precisely: the first-return transition law carries thresholded memory
of unrealized activation through the event
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false" form="prefix">{</mo><msub><mi>a</mi><mn>0</mn></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>e</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>&gt;</mo><mi>h</mi><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">\{a_0(e)&gt;h\}</annotation></semantics></math>
.
Whether that memory lives in
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>𝒜</mi><mi>t</mi></msub><annotation encoding="application/x-tex">\mathcal A_t</annotation></semantics></math>
or in selection weights is a separate question that needs an
executability probe, not a path statistic.

### 4. Robustness

Reported above:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>∈</mo><mo stretchy="false" form="prefix">{</mo><mn>4</mn><mo>,</mo><mn>6</mn><mo>,</mo><mn>8</mn><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">n\in\{4,6,8\}</annotation></semantics></math>
;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>∈</mo><mo stretchy="false" form="prefix">{</mo><mn>0.5</mn><mo>,</mo><mn>0.6</mn><mo>,</mo><mn>0.7</mn><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">h\in\{0.5,0.6,0.7\}</annotation></semantics></math>
in the observational sweep;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>w</mi><mo>∈</mo><mo stretchy="false" form="prefix">{</mo><mn>0.75</mn><mo>,</mo><mn>0.9</mn><mo>,</mo><mn>0.95</mn><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">w\in\{0.75,0.9,0.95\}</annotation></semantics></math>
;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>∈</mo><mo stretchy="false" form="prefix">{</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo>,</mo><mn>3</mn><mo stretchy="false" form="postfix">}</mo></mrow><annotation encoding="application/x-tex">k\in\{1,2,3\}</annotation></semantics></math>
;
marginal and pinned designs; conditional and unconditional estimands;
permanent, hard reversible (two thresholds), smooth probabilistic
deletion (two widths), and transient. Trapping is reported as the
return-by-horizon fraction in every table and is identical across paired
arms.

The one place robustness failed is instructive: the reversible rule
at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.6</mn></mrow><annotation encoding="application/x-tex">\tau&#39;=0.6</annotation></semantics></math>
and the first version of the smooth rule (temporary blocking with
probability
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>σ</mi><mrow><mo stretchy="true" form="prefix">(</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>D</mi><mo>−</mo><mi>τ</mi><mo stretchy="true" form="postfix">)</mo></mrow><mi>/</mi><mi>s</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\sigma((D-\tau)/s)</annotation></semantics></math>
at each visit) both showed zero bias and zero
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>Δ</mi><annotation encoding="application/x-tex">\Delta</annotation></semantics></math>
,
for the same reason. With
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">\lambda=0.5</annotation></semantics></math>
the residue on an out-edge of state 1 has decayed by a factor
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">\lambda=0.5</annotation></semantics></math>
by the earliest possible (two-step) return, so a deleted edge with
activation
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>η</mi><mo>&lt;</mo><mn>0.9</mn></mrow><annotation encoding="application/x-tex">\eta&lt;0.9</annotation></semantics></math>
carries residue below
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0.45</mn><mo>&lt;</mo><mn>0.6</mn></mrow><annotation encoding="application/x-tex">0.45&lt;0.6</annotation></semantics></math>
at the check, and any rule that evaluates admissibility from the decayed
residue at the visit never blocks anything at the first return. Those
two rules are the stationary Markov null in disguise. The smooth rule
was redefined (deletion decided at accrual); the reversible
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.6</mn></mrow><annotation encoding="application/x-tex">\tau&#39;=0.6</annotation></semantics></math>
result is retained in the table because it is what v0.2 reported, and
Section 7 says what to do about it.

### 5. Observer maps

Applied to the same paired record (permanent debris,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>4</mn></mrow><annotation encoding="application/x-tex">n=4</annotation></semantics></math>
,
marginal, 30,000 paths,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>η</mi><mn>0</mn></msub><mo>=</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">\eta_0=0.5</annotation></semantics></math>
vs
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>η</mi><mn>1</mn></msub><mo>=</mo><mn>0.8</mn></mrow><annotation encoding="application/x-tex">\eta_1=0.8</annotation></semantics></math>
):

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr class="header">
<th>observer map</th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>B</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">B_m(h)</annotation></semantics></math>
measurable</th>
<th><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mi>k</mi></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,k}</annotation></semantics></math>
measurable</th>
<th>what it shows in this record</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Binary: state 1 vs not</td>
<td>no</td>
<td>no</td>
<td>nothing; edge identity is gone</td>
</tr>
<tr class="even">
<td>One current state, no history</td>
<td>no</td>
<td>no</td>
<td>a single symbol; no return event is even definable</td>
</tr>
<tr class="odd">
<td>Full sequence of current states</td>
<td>yes</td>
<td>yes</td>
<td>on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mi>n</mi></msub><annotation encoding="application/x-tex">K_n</annotation></semantics></math>
an edge is an ordered pair of states, so the state sequence recovers the
labeled edge history exactly</td>
</tr>
<tr class="even">
<td>Repeat/change at a revisited state</td>
<td>yes</td>
<td>not
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mi>k</mi></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,k}</annotation></semantics></math>
itself; a derived contrast, yes</td>
<td>repeat rate
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0.376</mn><mo>→</mo><mn>0.612</mn></mrow><annotation encoding="application/x-tex">0.376\to0.612</annotation></semantics></math>
across arms, exactly
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>𝔼</mi><mrow><mo stretchy="true" form="prefix">[</mo><mn>1</mn><mi>/</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>3</mn><mo>−</mo><mi>L</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">]</mo></mrow><mo>→</mo><mi>𝔼</mi><mrow><mo stretchy="true" form="prefix">[</mo><mn>1</mn><mi>/</mi><mrow><mo stretchy="true" form="prefix">(</mo><mn>2</mn><mo>−</mo><mi>L</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo stretchy="true" form="postfix">]</mo></mrow></mrow><annotation encoding="application/x-tex">\mathbb E[1/(3-L)]\to\mathbb E[1/(2-L)]</annotation></semantics></math>;
the observer sees the intervention effect but cannot attribute it to
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>e</mi><mi>j</mi></msub><annotation encoding="application/x-tex">e_j</annotation></semantics></math></td>
</tr>
<tr class="odd">
<td>Labeled outgoing-edge history</td>
<td>yes</td>
<td>yes</td>
<td><math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Pr</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>e</mi><mi>j</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>0.363</mn><mo>→</mo><mn>0.000</mn></mrow><annotation encoding="application/x-tex">\Pr(e_j)=0.363\to0.000</annotation></semantics></math></td>
</tr>
</tbody>
</table>

In every row the underlying intervention effect is present in the
generated process. Rows one and three lose detectability or attribution
under coarse-graining; the effect itself does not disappear. Nothing in
this section is a statement about observer-created dynamics.

### 6. Reproducibility

The reproducibility bundle (`debris-kn-bundle.zip`, available from the author; not linked here) contains: `debris_kn.py` (simulator, all rules
and alternatives), `run1b.py` (observational sweep),
`run2_intervention.py` (exact
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>Δ</mi><annotation encoding="application/x-tex">\Delta</annotation></semantics></math>
and paired arms), `run3a.py`, `run3b.py`,
`run3c.py` (identification battery and curves),
`sweep_n{4,6,8}.json`,
`results_intervention.json`,
`results_identify_{a,b,c}.json`,
`results_obs_robust.json`. Seeds are fixed in each script
(sweep:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1000</mn><mo>+</mo><mn>7</mn><mi>n</mi><mo>+</mo><mn>10</mn><mi>λ</mi></mrow><annotation encoding="application/x-tex">1000+7n+10\lambda</annotation></semantics></math>
;
interventions:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>500</mn><mo>+</mo><mi>n</mi></mrow><annotation encoding="application/x-tex">500+n</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>700</mn><annotation encoding="application/x-tex">700</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>900</mn><annotation encoding="application/x-tex">900</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>901</mn><annotation encoding="application/x-tex">901</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>1200</mn><annotation encoding="application/x-tex">1200</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1300</mn><mo>+</mo><mi>n</mi></mrow><annotation encoding="application/x-tex">1300+n</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>1400</mn><annotation encoding="application/x-tex">1400</annotation></semantics></math>
;
decompositions:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>11</mn><annotation encoding="application/x-tex">11</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>21</mn><annotation encoding="application/x-tex">21</annotation></semantics></math>
to
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>23</mn><annotation encoding="application/x-tex">23</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>31</mn><annotation encoding="application/x-tex">31</annotation></semantics></math>
to
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>33</mn><annotation encoding="application/x-tex">33</annotation></semantics></math>
).
Sample sizes appear in each table. Uncertainty is binomial SE on
proportions; paired contrasts use the difference of arm proportions,
which is conservative under common random numbers. Requires Python 3
with NumPy and SymPy.

Every exact result has a Monte Carlo comparison:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">p_m(h)</annotation></semantics></math>
at 36 parameter cells and three large decompositions;
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,1}</annotation></semantics></math>
at six
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mi>n</mi><mo>,</mo><mtext mathvariant="normal">design</mtext><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(n,\text{design})</annotation></semantics></math>
pairs and four further
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="true" form="prefix">(</mo><mi>n</mi><mo>,</mo><mi>w</mi><mo stretchy="true" form="postfix">)</mo></mrow><annotation encoding="application/x-tex">(n,w)</annotation></semantics></math>
pairs; the
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mn>4</mn></msub><annotation encoding="application/x-tex">K_4</annotation></semantics></math>
constants
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2297</mn><mi>/</mi><mn>6000</mn></mrow><annotation encoding="application/x-tex">2297/6000</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>10</mn><mi>/</mi><mn>27</mn></mrow><annotation encoding="application/x-tex">10/27</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>1</mn><mi>/</mi><mn>3</mn></mrow><annotation encoding="application/x-tex">1/3</annotation></semantics></math>
.

### 7. Verdicts

**1. Proved exactly.** For the permanent-deletion
mechanism on
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mi>n</mi></msub><annotation encoding="application/x-tex">K_n</annotation></semantics></math>
with uniform activations:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>∣</mo><mi>x</mi><mo>∼</mo><mrow><mi mathvariant="normal">B</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">n</mi><mi mathvariant="normal">o</mi><mi mathvariant="normal">m</mi><mi mathvariant="normal">i</mi><mi mathvariant="normal">a</mi><mi mathvariant="normal">l</mi></mrow><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>−</mo><mn>1</mn><mo>,</mo><msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>x</mi><mo>−</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>+</mo></msub><mi>/</mi><mi>x</mi><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">N\mid x\sim\mathrm{Binomial}(m-1,(x-h)_+/x)</annotation></semantics></math>
;
the closed form
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mfrac><msup><mi>h</mi><mi>m</mi></msup><mi>m</mi></mfrac><mo>+</mo><mfrac><mrow><mn>1</mn><mo>−</mo><msup><mi>h</mi><mrow><mi>m</mi><mo>+</mo><mn>1</mn></mrow></msup><mo>−</mo><msup><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo>−</mo><mi>h</mi><mo stretchy="true" form="postfix">)</mo></mrow><mrow><mi>m</mi><mo>+</mo><mn>1</mn></mrow></msup></mrow><mrow><mi>h</mi><mrow><mo stretchy="true" form="prefix">(</mo><mi>m</mi><mo>+</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow></mrow></mfrac></mrow><annotation encoding="application/x-tex">p_m(h)=\frac{h^m}{m}+\frac{1-h^{m+1}-(1-h)^{m+1}}{h(m+1)}</annotation></semantics></math>
with
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mi>m</mi></msub><mo>→</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">p_m\to1</annotation></semantics></math>
as
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>h</mi><mo>→</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">h\to0</annotation></semantics></math>
,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>p</mi><mi>m</mi></msub><mrow><mo stretchy="true" form="prefix">(</mo><mn>1</mn><mo stretchy="true" form="postfix">)</mo></mrow><mo>=</mo><mn>1</mn><mi>/</mi><mi>m</mi></mrow><annotation encoding="application/x-tex">p_m(1)=1/m</annotation></semantics></math>
,
and, for 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>m</mi><mo>≥</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">m\ge2</annotation></semantics></math>
, 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>B</mi><mi>m</mi></msub><annotation encoding="application/x-tex">B_m</annotation></semantics></math>
 strictly decreasing in 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
 (coupling argument, §1.3);
independence of the first-return selection from
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
under assumptions A1 to A5; the marginal-design
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,1}</annotation></semantics></math>
as the stated finite sum and its closed form; the pinned-design
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><mo>=</mo><mo>−</mo><mn>1</mn><mi>/</mi><mi>m</mi></mrow><annotation encoding="application/x-tex">\Delta_{j,1}=-1/m</annotation></semantics></math>
;
the step shape of the first-return intervention curve; and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mi>k</mi></mrow></msub><mo>=</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">\Delta_{j,k}=0</annotation></semantics></math>
identically for every model whose update reads only the realized
path.

**2. Supported computationally only.** Later-return
repeat probabilities and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mi>k</mi></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,k}</annotation></semantics></math>
for
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>≥</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">k\ge2</annotation></semantics></math>
under every rule; the level structure of the reversible curve after
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
;
the sigmoid shape of the smooth-deletion curve; the non-monotonicity of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>B</mi><mi>m</mi></msub><annotation encoding="application/x-tex">B_m</annotation></semantics></math>
in
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>m</mi><annotation encoding="application/x-tex">m</annotation></semantics></math>
at small
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
(computed from the exact formula, not proved as an inequality); trapping
fractions.

**3. What identifies dependence on unrealized
activation.** A nonzero
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,1}</annotation></semantics></math>
in the paired design. It is exactly zero for every model that does not
read
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>U</mi><mi>t</mi></msub><annotation encoding="application/x-tex">U_t</annotation></semantics></math>
,
with arbitrary latent memory of the realized path, and it is
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.37</mn></mrow><annotation encoding="application/x-tex">-0.37</annotation></semantics></math>
(marginal,
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>K</mi><mn>4</mn></msub><annotation encoding="application/x-tex">K_4</annotation></semantics></math>
)
for the debris mechanism. What it identifies is thresholded memory of
unrealized activation in the first-return transition law. It does not
identify where that memory is stored. This is the discriminating test
the v0.2 note called for, now stated for general
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>n</mi><annotation encoding="application/x-tex">n</annotation></semantics></math>
and with the class it defeats, and the class it does not, named
precisely.

**4. What remains compatible with other hidden
mechanisms.** Everything beyond the threshold event. At the first return, conditional on return occurring, the selection law cannot distinguish permanent deletion from transient suppression, nor identify the decay parameter 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
 or residue accumulation. The probability of return itself may depend on 
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>λ</mi><annotation encoding="application/x-tex">\lambda</annotation></semantics></math>
. At every return horizon, realized-path observations remain insufficient to distinguish formal deletion from dynamically maintained zero selection weight under the construction in §3.2. Distinguishing permanent from transient needs
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi><mo>≥</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">k\ge2</annotation></semantics></math>
(
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>2</mn></mrow></msub><annotation encoding="application/x-tex">\Delta_{j,2}</annotation></semantics></math>
:
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>−</mo><mn>0.366</mn></mrow><annotation encoding="application/x-tex">-0.366</annotation></semantics></math>
vs
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>+</mo><mn>0.011</mn></mrow><annotation encoding="application/x-tex">+0.011</annotation></semantics></math>
);
distinguishing deletion from zero weight needs an executability probe
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo>Try</mo><mrow><mo stretchy="true" form="prefix">(</mo><msub><mi>e</mi><mi>j</mi></msub><mo>,</mo><msub><mi>Z</mi><mi>t</mi></msub><mo stretchy="true" form="postfix">)</mo></mrow></mrow><annotation encoding="application/x-tex">\operatorname{Try}(e_j,Z_t)</annotation></semantics></math>
defined independently of
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><msub><mi>𝒜</mi><mi>t</mi></msub><annotation encoding="application/x-tex">\mathcal A_t</annotation></semantics></math>
,
which is an open protocol, not a result. Distinguishing hard reversible
from permanent needs the
post-
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mi>h</mi><annotation encoding="application/x-tex">h</annotation></semantics></math>
level and its return-time dependence. Distinguishing smooth from hard
needs the curve shape. None of these later tests has an exact result
here.

**5. Strongest falsification or limitation.** The
reversible restoration rule tested in v0.2 at
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.6</mn></mrow><annotation encoding="application/x-tex">\tau&#39;=0.6</annotation></semantics></math>
is degenerate under
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>λ</mi><mo>=</mo><mn>0.5</mn></mrow><annotation encoding="application/x-tex">\lambda=0.5</annotation></semantics></math>
:
the earliest return is two steps, residue has decayed to at most
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.25</mn><annotation encoding="application/x-tex">0.25</annotation></semantics></math>
,
and
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>0.25</mn><mo>&lt;</mo><mn>0.6</mn></mrow><annotation encoding="application/x-tex">0.25&lt;0.6</annotation></semantics></math>
,
so every deleted edge is restored before it can matter. Its zero bias is
therefore the stationary null, not a finding about reversibility, and
the v0.2 sentence “most of the first-return effect disappears under the
tested restoration rules” should be replaced by: the tested rule
restores before the first possible return and is observationally the
null; the
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>τ</mi><mi>′</mi><mo>=</mo><mn>0.2</mn></mrow><annotation encoding="application/x-tex">\tau&#39;=0.2</annotation></semantics></math>
rule, which does bite, retains a reduced first-return bias
(
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mn>0.356</mn><annotation encoding="application/x-tex">0.356</annotation></semantics></math>
)
and a reduced step
(
<math display="inline" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>Δ</mi><mrow><mi>j</mi><mo>,</mo><mn>1</mn></mrow></msub><mo>=</mo><mo>−</mo><mn>0.12</mn></mrow><annotation encoding="application/x-tex">\Delta_{j,1}=-0.12</annotation></semantics></math>
).
The second limitation is the one in verdict 4: the first-return
intervention identifies a threshold dependence on unrealized activation
and nothing more specific than that. “Debris” as a persistent, decaying
residue is not identified by it.

---

## What the tested model establishes

The realized path does not necessarily contain all information relevant to later behavior. In the specified model, two runs can share the same realized transition while differing only in an available but unrealized alternative, and nevertheless produce different future transition laws.

Intervention establishes causal dependence on that unrealized activation. It does not by itself identify whether the dependence is stored as deletion, temporary exclusion, zero selection weight, or another hidden mechanism. A separately validated executability probe can distinguish feasibility from natural suppression.

The result is therefore narrow: unrealized alternatives can carry detectable causal consequences within this stochastic process. No physical debris field, geometry, or spacetime interpretation follows from the theorem.

*This section summarizes the results through the executability test; it does not confer derived status on the open constructions above.*
