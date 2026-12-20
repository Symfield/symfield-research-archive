---
slug: "debris-ii-the-fate-of-distinctions"
title: "Debris II: The Fate of Distinctions. Executability, Identifiability and Consequential Survival"
pubDate: 2026-12-19
author: "Nicole Flynn"
description: "The replication and adversarial record for Debris as Predictive Compression. The exact return law is recovered; controlled equivalences delimit what executability can identify; archival wind-tunnel comparisons separate predictive compression from physical retention; and exact enumeration of two finite Petri nets traces how distinctions are lost, left unresolved, or remain consequential."
summary: "The replication record for Debris: what executability can identify, and what survives an occurrence."
status: "published"
draft: false
doi: "10.66516/dfd1226"
topics: ["Mathematics & Geometry", "Physics"]
tags: ["Physical Sciences and Mathematics"]
---

*Revised manuscript, December 19, 2026.*

This companion records the mathematical results of the independent replication and subsequent adversarial studies of [*Debris as Predictive Compression*](https://www.symfield.ai/debris-as-predictive-compression/) (DOI: [10.66516/dpc0926](https://doi.org/10.66516/dpc0926)). Results concern specified computational models and secondary analysis of archived physical measurements. No new physical experiment was performed. The open equation spine of the original paper remains open. This is the second record in a continuing investigation; the mathematics is under development, and the questions left open here (§5 and Appendix A) are the subject of further work.

**Summary.** Independent reconstruction recovers the original exact return law and intervention contrasts. Controlled-equivalence proofs and adversarial generators delimit the identifiability of formal admissibility, coupling and storage. Temporary reversible alteration separates selected previously indistinguishable comparisons, while other equivalences persist. Subsequent archival wind-tunnel comparisons distinguish predictive compression from physical historical retention; tested present-selected and clock-free summaries do not outperform the selected clock-decay model. Exact enumeration of two finite nets then separates joint executability from joint inaccessibility, forecasts prospective losses of distinction, and preserves the full unresolved outcome sets. The tested unresolved remnants are poor predictors of new distinctions in the specified net and readout. Nevertheless, crossings can make operations available whose executed firing-count history cannot be uniquely identified under the one-step readout, and their subsequent exercise can produce ascertainable consequences while that ambiguity remains. The principal theorem remains unchanged; six corrections and clarifications to Part I are recorded. These are results within specified models and observation apparatus, not a physical demonstration of capacity formation.

## 1. Return law and intervention

Let $$m=n-1$$ be the number of outgoing edges in the complete directed graph, $$h=\max(\theta,\tau)$$, and $$N$$ the number of competitors deleted on the initial departure. Conditional on the initial winning activation $$x$$, the other activations are independent uniform draws on $$(0,x)$$. Hence

$$
N\mid x\sim\operatorname{Bin}\left(m-1,\frac{(x-h)_+}{x}\right).
$$

The winning activation has density $$mx^{m-1}$$. Integrating the binomial law gives

$$
\Pr(N=j)=\mathbf{1}_{j=0}h^m+m\binom{m-1}{j}\frac{h^{m-1-j}(1-h)^{j+1}}{j+1}.
$$

No additional competitor at the initial vertex is removed before its first return. Under the specified independent excursion law, conditioning on return does not change this distribution. Fresh activations select uniformly among the surviving edges. Therefore

$$
p_m(h)=\sum_{j=0}^{m-1}\frac{\Pr(N=j)}{m-j}
$$

$$
p_m(h)=\frac{h^m}{m}+\frac{1-h^{m+1}-(1-h)^{m+1}}{h(m+1)}.
$$

For $$m=3$$,

$$
p_3(h)=1-\frac32h+h^2-\frac16h^3.
$$

At $$h=7/10$$, the independently derived values are

$$
p_3(7/10)=\frac{2297}{6000},\qquad B=p_3(7/10)-\frac13=\frac{99}{2000}.
$$

The repeat probability at first return does not depend on $$\lambda$$. This is not a claim about the probability of returning. A stationary Markov chain would have repeat probability $$P_{1j}$$ conditional on initial edge $$1\to j$$; by symmetry the tested law requires all three $$P_{1j}=2297/6000$$, inconsistent with their sum being unity.

**Intervention.** Hold the initial winner at $$w=0.9$$ and move an unrealized competitor from $$\eta=0.5$$ to $$0.8$$, crossing $$h=0.7$$. The remaining competitor is deleted with probability $$1-h/w=2/9$$. Thus

$$
\Pr(e_j\mid T_1<\infty,\eta=0.5) =\frac79\frac13+\frac29\frac12=\frac{10}{27}, \qquad \Delta_1=-\frac{10}{27}.
$$

The high-arm target is unavailable. With the other competitor pinned below threshold the contrast is $$-1/3$$. An update depending only on the pre-existing state and realized winner has identical post-update states in both matched arms, hence $$\Delta_k=0$$ at every return under shared subsequent draws. The contrast identifies dependence on the unrealized activation, not its storage mechanism.

**Reversible alternatives.** At return time $$T$$, the tested restoration rule retains a blocked competitor only if $$\lambda^{T-1}\eta>\tau'$$. Applying the return-time mixture of the threshold laws gives

$$
p_{\mathrm{rev}}(\tau')=\sum_t \Pr(T_1=t\mid T_1<\infty)\, p_3\!\left(\min\{1,\max(h,\tau'/\lambda^{t-1})\}\right).
$$

In the tested reversible rule, the first two possible return times have weights $$1/3,2/9$$. For $$\tau'=0.2$$, the effective thresholds are $$0.7,0.8$$, then a fully restored row:

$$
p_{\mathrm{rev}}(0.2)=\frac13p_3(0.7)+\frac29p_3(0.8)+\frac49\frac13 =\frac{19147}{54000}.
$$

The exact results are:

| Restoration threshold $$\tau'$$ | First-return probability | Bias |
| --- | --- | --- |
| 0.2 | 19147/54000 | 1147/54000 |
| 0.35 | 2099/6000 | 33/2000 |
| 0.6 | 1/3 | 0 |

For $$\tau'=0.2$$, the marginal intervention curve at $$w=0.9$$ has levels $$85/243,\ 55/243,\ 4/27$$ on the successive legal intervals $$\eta\le0.7,\ 0.7<\eta\le0.8,\ \eta>0.8$$; the paired contrast from $$0.5$$ to $$0.8$$ is $$-10/81$$. A hidden win-stay or visit-count bonus $$b$$ instead gives $$1/3+b-b^3/3$$; $$b\approx0.049541$$ matches the original first-return probability without the debris mechanism.

## 2. What executability can identify

The deletion and persistent-suppression representations satisfy, respectively,

$$
A_{t+1}=A_t\setminus\{e:D_{t+1}(e)>\tau\},\qquad b_{t+1}(e)=b_t(e)\lor\mathbf1_{D_{t+1}(e)>\tau}.
$$

Set $$S_t=\{e:b_t(e)=0\}$$. Given $$S_t=A_t$$, the same effective candidates and common draws give the same realized edge and residue update, hence $$S_{t+1}=A_{t+1}$$. Induction establishes equality of realized paths even though formal membership differs. This equivalence extends to every controlled transition-and-response kernel that factors through the shared quotient:

$$
K_M(q_M^{-1}(B),J\mid z,c)=L(B,J\mid q_M(z),c),\quad M\in\{D,S\}.
$$

With equal initial quotient laws, induction on the public history gives equality of the observed transcript law under any adaptive public-history policy. With unrestricted latent extensions, the suppressed representation can also simulate a deletion model's controlled kernel. Thus formal-set membership is not uniquely identifiable in that class.

A conditional separating apparatus is possible. If true crossing probabilities satisfy $$P_D(X=1)=0,\ P_S(X=1)\ge c$$, and detector false-positive and sensitivity bounds are $$\alpha,s$$, then

$$
P_D(Y=1)\le\alpha,\qquad P_S(Y=1)\ge cs,\qquad \operatorname{TV}(P_D,P_S)\ge cs-\alpha.
$$

For $$cs>\alpha$$, the midpoint test on $$N$$ independent matched trials has per-hypothesis error at most

$$
\exp[-N(cs-\alpha)^2/2].
$$

This requires a non-reconstructing actuator, an edge-specific witness, and physically justified bounds. In the tested fixtures, across four pooled intervention batches, an independent actuator separated $$79,116/79,116$$ high-arm preparations; scheduler, hidden-interlock, formal-only and repairing probes did not separate the representations. A barrier above the permitted effort likewise makes an intact channel indistinguishable from a cut. No finite failure count establishes unrestricted impossibility.

## 3. Crossed encounters: verified contrasts and countermodels

Let $$P_e(h,k;c)$$ be the response probability with new donors drawn from histories $$h,k$$ in context $$c$$, and $$T_{S,e}(h;c)=P_e(h,00;c)-P_e(00,00;c)$$. Here $$S,A$$ are exchangeable intervention labels, $$0$$ is a time-matched sham command, and $$J$$ addresses both. The matched-clock lag and joint contrast are

$$
D_{A\to S,e}=T_{S,e}(AS)-T_{S,e}(A0)-T_{S,e}(0S)+T_{S,e}(00),
$$

$$
D_{J,S,e}=T_{S,e}(J0)-T_{S,e}(S0)-T_{S,e}(A0)+T_{S,e}(00).
$$

The mirror exchanges labels; the context is held fixed in the contrasts.

For binary mode labels $$x,y$$ and matching witness $$e_1$$, reunion of original pairs versus independent re-pairing with identical histories $$H$$ gives

$$
R_{e_1}(H)-P_{e_1}(H,H) =\mathbb E[xy\mid H]-\mathbb E[x\mid H]\mathbb E[y\mid H] =\operatorname{Cov}(x,y\mid H).
$$

The complementary witness $$(1-x)(1-y)$$ yields the same covariance. The two labels are fixture coordinates, not assertions of absolute absence or a privileged finite unit.

| Generator (matching witness e₁, balanced, fresh context) | Matched lag A→S | Matched lag S→A | Joint excess (each direction) |
| --- | --- | --- | --- |
| Independent / clock-only | 0 | 0 | 0 |
| A→S | 1/64 | 0 | 0 |
| S→A | 0 | 1/64 | 0 |
| Reciprocal | 1/64 | 1/64 | 0 |
| Joint-only | 0 | 0 | 1/8 |
| Shared medium | 1/8 | 1/8 | 0 |

On the complementary matching witness $$e_0$$, the nonzero matched directional lags and the joint excess have the opposite sign ($$-1/64$$, $$-1/8$$). These exact contrasts do not identify direction or location of a physical mechanism. Correlated and anticorrelated controls give reunion advantages $$+1/4$$ and $$-1/4$$, with unchanged marginals. Complementary immutable donors exhibit support gain after recombination without formation of a new local capacity. A support gain relative to reunited donors is $$\{e:P_e(h,k;c)>0,\ R_e(h;c)=R_e(k;c)=0\}$$. The anticorrelated fixture alone contributes 441 gain records and 882 gained edges; new-pair and assembly gates create 2,304 gain records each relative to their applicable donor controls. These are changes in executable combinations under the fixed witness, not proof of formation. Under the aliased context policy, paired/context-held generators agree in all 864 cells; independently varying context separates 714 of 2,592 cells. The mirrored-role check passed all 33,696 non-clock cells; without swapping asymmetric clock sensitivities, 1,836 clock cells fail the plain mirror.

A further adversary equips both units with the same preparation record $$\rho$$ and public command history $$H$$. Their modes are $$x=f(\rho,H),\ y=g(\rho,H)$$; neither reads the other's actual state. This reproduced all $$4\times2592$$ terminal cells of the directional, reciprocal and shared-medium generators with no differences. The lag contrast establishes dependence on commands, not state-to-state modification.

For the storage question, define equivalence relative to allowed manipulations $$\mathcal M$$ by $$g\sim_{\mathcal M}g'$$ when their complete response laws agree for every manipulation. Of 12 storage hypotheses, the seven original manipulation families distinguish eight equivalence classes; ten families distinguish eleven. A fragile pair latch and two fragile individual tokens read jointly remain equivalent.

## 4. Temporary alteration: derivation and exact results

Let $$T_d$$ translate an accessible coordinate by $$d$$, and $$E$$ be the intervening evolution. The immediate full-state comparison is

$$
R_d(Q)=T_d^{-1}ET_d(Q)-E(Q)=E(Q+d)-d-E(Q).
$$

Vanishing for every state in the common domain is equivalent to commutation of $$E$$ and $$T_d$$. Equality at one state or readout is insufficient. For a linear map,

$$
R_d(Q)=(E-I)d.
$$

Invertibility is irrelevant: $$E(Q)=2Q$$ leaves residual $$d$$, despite being linear and invertible. For two additive alterations, $$J_{d,e}=R_{d+e}-R_d-R_e$$ vanishes for linear evolution; a cross-residual can nevertheless remain.

In the independently tested real-coordinate model the pulse law is $$E_x(x,y)=x+(\tfrac15+ky)(1-x)$$, with the mirrored law for the other coordinate. Set $$x=Q,\ y=R$$, leaving $$Q,R,d,e,k$$ symbolic. Alter both coordinates by $$d,e$$, apply the $$x$$-pulse, then subtract the introduced quantities. Expanding gives

$$
R_x(d,e)=E_x(Q+d,R+e)-d-E_x(Q,R)
$$

$$
R_x(d,e)=-\left(\frac15+kR\right)d+k e(1-Q)-kde.
$$

The separated effects follow directly:

$$
R_x(d,0)=-d/5-kRd,
$$

$$
R_x(0,e)=ke(1-Q),
$$

$$
J_x(d,e)=-kde.
$$

A self-residual of $$-d/5$$ remains without coupling. The cross-residual and the joint excess vanish at $$k=0$$ in this model. After withdrawing the alteration $$e$$, a further $$x$$-pulse multiplies the cross-residual by $$\tfrac45-kR$$; a further $$y$$-pulse yields $$ek^2(1-Q)(1-R)$$ in $$y$$. The residual therefore need not stay where first observed.

For binary modes the reversible operation is interchange of the two labels, not numerical addition. Define $$v_g(c)$$ as the three measured edge probabilities for generator $$g$$ in baseline condition $$c$$, and $$v_g^{(a)}(c)$$ following probe arm $$a$$. The GPT audit counts each model-pair/condition triple $$(g,g',c)$$ satisfying both conditions:

- Equal baseline responses: $$v_g(c)=v_{g'}(c)$$.
- At least one separating probe: $$v_g^{(a)}(c)\ne v_{g'}^{(a)}(c)$$ for some probe arm $$a$$.

Exactly 657 triples satisfy both conditions.

| GPT exact perturbation record | Count |
| --- | --- |
| 14 generators × 2,592 conditions × 6 probes | 217,728 |
| Initially equal model-pair/condition comparisons | 36,848 |
| Newly distinguishable by joint alteration | 537 |
| Additional distinctions from individual alterations | 120 |
| Aliased pair/context probe comparisons remaining equal | 5,184 |

The 657 are local matched-condition distinctions, not 657 mechanisms. For example, one shared unaltered edge probability of $$8/25$$ becomes $$4/25$$ in the state-coupled model and remains $$8/25$$ in its private-alteration public-history twin.

In the separate GPT twin check, $$396/1152$$ individual probe comparisons differed (108, 108, 180, and none for the two one-way, reciprocal, and shared-medium generators respectively); 117 of 192 baseline-matched conditions had a separating probe.

The GPT perturbation records were subsequently recomputed by Claude with its own Phase 1 model code, without running the GPT script. All 217,728 probe records and all 1,152 twin records matched exactly, and each count above and the $$8/25$$ example were reproduced. The probe definition itself was taken from the GPT description, so this is an independent implementation of the same specified procedure, not an independent design.

Claude’s own diagnostic audit used different fixtures and denominators; its counts must not be pooled with the GPT totals.

| Claude’s independent diagnostic comparison | Differing cells / comparisons |
| --- | --- |
| One-way state coupling vs covert twin (each direction) | 16/48 |
| Reciprocal coupling vs covert twin | 28/48 |
| Real-coordinate coupling vs covert twin | 56/72 |
| Coupled vs twin registering the alteration | No differences |
| Shared medium vs private command memory | No differences |
| Direct coupling vs state-reading medium | No differences |
| Deletion vs persistent suppression, altered exact grid | 0/54,432 |

In the storage fixtures, adding the basic alteration sequence resolves 12 of 12 hypotheses rather than 11. Adding five adversaries leaves 15 equivalence classes among 17 hypotheses: a fragile pair latch vs shielded local tokens, and two local tokens vs a fragile pair latch destroyed by an altered encounter. A further unaltered joint encounter restores the control responses; idle time preserves the mark. The diagnostic does not establish its carrier without an exclusion/locality assumption.

An additional negative control gives a change in the joint law from $$(1/2,0,0,1/2)$$ to $$(0,1/2,1/2,0)$$ under a flip, joint pulse and withdrawal, although there is no cross-coupling and both marginals remain equal. Witness-level change is not sufficient evidence of coupling. Nor can subtracting a residue alteration restore an edge already removed by a threshold crossing.

## 5. Proposed ongoing-process form (not yet tested)

Let $$\Phi_{s,\tau}$$ denote evolution during an alteration window starting at $$s$$ and lasting $$\tau$$, $$\Psi_u$$ the subsequent evolution over observation interval $$u$$, and $$W$$ a specified readout. An invertible state alteration $$P$$ gives the following candidate contrast (where the readout admits subtraction):

$$
\mathcal R_{P,W}(s,\tau,u;z)= W\!\left(\Psi_u P^{-1}\Phi_{s,\tau}Pz\right) -W\!\left(\Psi_u\Phi_{s,\tau}z\right).
$$

This fixes the timing of the alteration, not the boundaries or existence of an encounter. The observable, accessible alteration and actual participation need not coincide. If an imposed condition rather than state is altered, replace the altered evolution by $$\Phi_{s,\tau}^{P}$$; no inverse state translation at withdrawal is implied. Its appropriate control is the matched unaltered evolution. Equality at a readout or after continuation does not prove equal internal dynamics. Shrinking the hold or alteration is a useful limiting control only under appropriate continuity and matching assumptions; it is not a substitute for the original no-encounter sham.

The next inquiry is whether a capacity can be discovered without prescribing the capacity, challenge, roles or carrier in advance. This proposed diagnostic generalization is not an empirical result, and no previously unobserved response alone proves capacity formation. Published granular and electrochemical-oscillator records contain alteration, withdrawal and continuation but not all requisite control arms. Both alter imposed conditions, not state by a reversible translation; the inverse-state-alteration formula does not apply directly to those records.

## 6. Ongoing records and predictive representation

An archived physical record permits a different investigation from the controlled fixtures above. The wind-tunnel study of Gamella, Peters and Bühlmann ([2025](https://doi.org/10.1038/s42256-024-00964-x)) supplies measured readouts under imposed conditions. Experiment 01 used 200 successive impulse sequences from `wt_intake_impulse_v1`, divided chronologically into 100 discovery and 100 verification sequences. There is no matched unaltered counterfactual; a within-sequence baseline is not such a control. The sequence begins on the tail of the preceding sequence, and settings other than intake load vary between sequences.

Both analysts explored the discovery record and froze their own claims before verification. Claude confirmed 17 of 21 frozen claims on verification; GPT confirmed two of three. The latter's rank-reversal check failed its prescribed magnitude criterion. Both found a delayed exhaust-speed peak after withdrawal of the intake-load command and unequal return rates among readouts. Claude additionally found that the previous hatch setting was readable in the next sequence's starting exhaust speed (discovery and verification test statistics −18.2 and −14.4); the reported association was no longer distinguishable by its test at the end of the new impulse. The starting level's association with the intervening pause was −0.773 and −0.772 in the two blocks. Those tests do not locate a carrier of the preceding information. Drift, incomplete relaxation, serial dependence and instrument response remain possible explanations; the observations are not independent physical replications.

The next three comparisons concern how much of a recorded history is useful for prediction, not how much of the history a physical system possesses. For a standardized observation-and-setting vector $$z_i\in\mathbb R^{13}$$ and recorded interval $$\Delta t_i$$, the normalized exponential accumulator is

$$
h_0=0,\qquad h_{i+1}=e^{-\Delta t_i/\tau}h_i+(1-e^{-\Delta t_i/\tau})z_i.
$$

This is an exponential accumulator of the form used in the SNS regularized memory operator, not an implementation of the full SNS evolution equation or its spatial compression operator. Its usual leaky-integrator realization is equivalent. Common linear ridge predictors estimate the next change in each of 11 readouts using current data, prescribed next settings and elapsed interval. Additional state is either absent (A), a one- or five-observation lag buffer (B1, B5), or the accumulator (C). Models are scored on held-out consecutive blocks by the mean of readout-specific errors relative to persistence,

$$
E=\frac1{11}\sum_{j=1}^{11}\frac{\operatorname{RMSE}(\widehat{\Delta r_j}-\Delta r_j)}{\operatorname{RMSE}(\Delta r_j)}.
$$

A second comparison uses two fitted prototypes, with label $$p_i$$ assigned from the current recorded vector. For past rows $$j<i$$, let $$w_{ij}=1$$ when $$p_i=p_j$$ and $$w_{ij}=r$$ otherwise. The clock-free summary is

$$
H_i^D=\frac{\sum_{j<i}w_{ij}z_j}{\sum_{j<i}w_{ij}},\qquad r=\exp(-\lambda_{\mathrm{eff}}\|c_a-c_b\|).
$$

The combined model E also weights prior rows by elapsed-time decay, implemented using per-label exponential accumulators and normalization. This is a finite quantization of the present-selected weighting proposed in [*The World We Cannot Step Outside*](https://www.symfield.ai/the-world-we-cannot-step-outside/), not an identification of phase-states. The state-selected models lie outside SNS v0.3's convolutional memory operator.

| Verification score (lower is better) | A | B1 | B5 | C | Clock-free D | Combined E |
| --- | --- | --- | --- | --- | --- | --- |
| SNS 01, flags 300–399 (GPT) | 0.675293 | 0.638746 | 0.615866 | 0.618982 | N/A | N/A |
| SNS 01, flags 300–399 (Claude) | 0.675293 | 0.638746 | 0.615851 | 0.618982 | N/A | N/A |
| SNS 02, flags 500–599 (GPT; Claude identical to six places) | 0.757553 | 0.730172 | 0.667778 | 0.667361 | 0.720507 | 0.667361 |

The SNS 01 and SNS 02 rows concern different verification blocks. The SNS 01 frozen B5 scores differ because GPT left elapsed time in seconds while Claude standardized it; ridge regularization is scale-dependent. Accumulator standardization also differed slightly; the A, B1 and C scores of the two implementations nevertheless agree to the six places shown. The separate matched-preprocessing reconciliation reproduced fitted predictions to floating-point precision (maximum raw discrepancy $$5.36\times10^{-12}$$ across the five fitted models). Neither original score was changed. In SNS 01, C uses 13 additional retained historical scalars against B5's 65, with slightly higher error, not demonstrated equal accuracy. Its wrong-history control scores 0.669982; no history model beats A at the boundary transitions. Both implementations select $$\tau=0.5$$ s. In SNS 02, D uses 28 historical scalars, selects $$r=0.1$$ at the grid boundary and performs worse than C. E selects $$r=1$$ and $$\tau=0.5$$ s, so the selected fit has no state-selective weighting beyond clock decay. A learned label alone does not improve on A. Neither comparison identifies physical decay or storage; predictive compression here concerns retained numerical features, not reconstruction of actual history or the SNS spatial compression operator.

Experiment 03 reused flags 500–599 to compare exploratory clock-free C-Calc-inspired sequential and finite-atlas representations. GPT's variants score 0.737608 and 0.730548; Claude's differently specified variants score 0.741175 and 0.717177. The admission thresholds, atlas operations and regression features differ, so the results are not an exact cross-implementation comparison. Neither variant beats C (0.667361) or B5 (0.667778). Reusing a previously scored verification block also precludes fresh held-out confirmation. These negative findings delimit the tested representations rather than decide the status of phase-state or history. The original ongoing-process state-alteration diagnostic in §5 remains untested as such: these physical records alter conditions, and the forecasting comparisons are not inverse state interventions.

## 7. Executability and the removal of distinctions

Experiments 04–10 use two unchanged ordinary place/transition Petri-net benchmarks from the Model Checking Contest (MCC): SimpleLoadBal-PT-02 (32 places, 45 transitions, 832 reachable markings and 2,650 firing edges) and HouseConstruction-PT-002 (26 places, 18 transitions, 1,501 reachable markings and 4,780 firing edges). The first is one-safe; the maximum reachable token count per place in the second is two. Enumeration is exact, without an imposed token bound. The transition vocabulary and enabling rules are those of the supplied nets. No target transition or desired gain is selected, and no marking or observation class is designated a phase-state.

For a marking $$m$$ let $$L_h(m)$$ denote the set of executable nonempty transition words of length at most $$h$$. For an enabled transition $$t$$, write its input and net change vectors as $$p_t$$ and $$d_t$$; for an executable word $$v$$,

$$
F_v(m)=m+d(v),\qquad d(v)=\sum_{t\text{ in }v}d_t.
$$

A shared word preserves the difference between two starting markings: $$F_v(a)-F_v(b)=a-b$$. This is an additive control, not a convergence result.

Experiment 04 enumerates preparations of depths one through six in the first model. At depth six, two endpoint markings (one symmetry orbit) admit histories with genuinely different firing-count vectors beyond reordering and symmetry, and have executable words unavailable initially. At lower depths no such witness survives the controls. The gain condition excludes no endpoint in the tested depths, and equal complete markings have identical continuations by definition. All distinct markings are separated by executable words of length at most four. These witnesses therefore do not establish a novel capacity or unrestricted loss of provenance.

For a common executable continuation $$v$$ of distinct markings $$a,b$$, let

$$
D=L_h(a)\triangle L_h(b),\quad D'=L_h(F_v(a))\triangle L_h(F_v(b)).
$$

The disappearing distinctions have two disjoint forms:

- **Joint executability:** a word that previously distinguished the markings becomes executable from both.

$$
J=D\cap L_h(F_v(a))\cap L_h(F_v(b))
$$

- **Joint inaccessibility:** a word that previously distinguished the markings becomes inaccessible from both.

$$
X=D\setminus\bigl(L_h(F_v(a))\cup L_h(F_v(b))\bigr)
$$

Together these exhaust the disappearing distinctions, without overlap:

$$
D\setminus D'=J\cup X
$$

$$
J\cap X=\varnothing
$$

Neither requires the markings to become equal.

Experiment 05 examines all 299,765 shared continuations of exact lengths one and two in the first net. There are 38 events in which a distinguishable pair becomes indistinguishable at horizon one and none at horizon two; all 38 are again separable at horizon two. Every disappearing one-step distinction is lost through $$X$$ rather than $$J$$. In a one-safe net, a shared firing that adds the missing input token to one marking would add a second token to the other, which already holds that token. Thus an asymmetric one-step enabling condition cannot become symmetric this way. The same conclusion for the two-step word counts is an enumerated result.

Experiment 06 applies the same test to the second net, with 1,909,502 shared-continuation cases. It permits $$J$$ and $$X$$:

| Probe horizon | Continuation length | $$J$$ case counts | $$J$$ word events | $$X$$ word events |
| --- | --- | --- | --- | --- |
| 1 | 1 | 138,114 | 141,050 | 0 |
| 1 | 2 | 228,363 | 246,106 | 9,718 |
| 2 | 1 | 151,921 | 380,974 | 5,771,542 |
| 2 | 2 | 245,171 | 613,825 | 8,764,871 |

Across the four settings there are 763,569 case-horizon records and 1,381,955 word events exhibiting $$J$$. None of those records preserves every previously common executable word. The 3,495 complete observation-profile mergers at horizon one are separable at horizon two; every distinct marking in this net is separated at horizon two. Thus a distinction may become operationally unnecessary for a particular word or horizon even though the underlying marking difference persists.

## 8. Prospective loss of distinction and unresolved observations

For a transition word $$w=t_1\cdots t_k$$, calculate its coordinatewise minimum requirement

$$
r(w)=\max\left(0,\;\max_{1\le j\le k}\left[p_{t_j}-\sum_{i<j}d_{t_i}\right]\right).
$$

Then $$w$$ is executable exactly when $$m\ge r(w)$$ componentwise, and, before executing an admissible $$v$$, the future language can be calculated as

$$
L_h(F_v(m))=\{w:1\le |w|\le h,\ m\ge r(w)-d(v)\}.
$$

Experiment 07 freezes forecasts before direct firing. All 20,419 marking-and-continuation records agree with direct firing; the full-information result is an algebraic calibration. For each pair with a nonempty set of shared continuations, the union and intersection of the branch-wise $$J$$ and $$X$$ sets distinguish what is possible from what is certain without choosing a branch. At horizon one, 5,767 initially distinguishing word-pair events cease distinguishing in every admissible branch, but neither joint executability nor joint inaccessibility is individually certain for those events. At horizon two, 3,550,797 distinguishing word-pair events cease distinguishing in every branch, including 3,534,377 certain joint losses and no certain joint gain.

A reduced observer instead receives the two one-step profiles and proposed continuation. For every compatible marking pair, count the number of alternatives enabling each word before and afterwards. Preserve the full set of possible outcomes $$(n,q)\in\{0,1,2\}^2$$; a singleton is resolved and a larger set unresolved. Across 903,114 such forecast groups, direct enumeration realizes exactly the predicted outcome sets. At horizon one with a single-firing continuation, 3,120 of 141,050 actual $$J$$ word events have unresolved individual outcomes under the reduced observation. The incomplete forecast is not an error and is not evidence of retained physical memory.

Experiment 08 fixes those prior unresolved labels $$R$$ and their resolved complement $$K$$ before one more shared firing. There are 2,647,638 extended cases, and 256,411 prior cases have no further shared firing and remain separate. The proposed association of unresolved remnants with new operational distinctions is negative:

| Middle availability | Prior continuation length | Newly distinguishing / total, $$R$$ | Newly distinguishing / total, $$K$$ |
| --- | --- | --- | --- |
| Neither | 1 | 0 / 266,470 | 124,313 / 13,332,119 |
| Neither | 2 | 0 / 577,684 | 158,610 / 19,876,994 |
| Both | 1 | 1,069 / 66,106 | 242,491 / 1,856,067 |
| Both | 2 | 2,134 / 126,911 | 339,697 / 3,014,878 |

Every newly distinguishing remnant in the latter two rows is the executed transition itself; excluding that transition removes those gains. In the within-case matched comparison, there are 1,633 remnant wins, 115,638 losses and 10,373,634 ties. The unresolved observations are neither universally predictive nor inconsequential; they also exhibit other changes of executability. Their entire outcome sets, including negative comparisons, remain in the archived record.

## 9. Crossings and consequential survival

Experiment 09 changes the unit of examination. From each reachable marking $$m$$, choose systematically every pair of distinct executable words $$a,b$$ of length one or two, and every order-preserving interleaving of their letters in a single evolving net. Stop at the first blocked firing; retain every incomplete attempt. Write $$m_a,m_b$$ for the separately executed endpoints and $$e$$ for the actual joint endpoint, including the endpoint of a blocked prefix. For all $$w$$ in the probe vocabulary, the four-bit tuple

$$
P(w)=\left(\mathbf1_{w\in L_h(m)},\mathbf1_{w\in L_h(m_a)},\mathbf1_{w\in L_h(m_b)},\mathbf1_{w\in L_h(e)}\right)
$$

records all sixteen availability patterns. In particular, 0001 identifies availability at the joint endpoint absent at the starting marking and both separate endpoints. It does not assert that the word has never been available elsewhere or that a new rule has formed. Complete interleavings of any one pair necessarily produce the same marking $$m+d(a)+d(b)$$; this algebraically forced agreement is separated from ambiguity involving different firing-count vectors.

| Preparation lengths | Complete schedules | Blocked schedules |
| --- | --- | --- |
| 1,1 | 11,620 | 0 |
| 1,2 | 96,394 | 71,891 |
| 2,2 | 206,841 | 342,681 |
| Total | 314,855 | 414,572 |

All 729,427 attempts are preserved. Deduplicating identical scheduled words within each preparation pair leaves 598,255 records (302,148 completed, 296,107 blocked).

The observer is given the common starting marking, intended total length and an endpoint readout. There are 3,609 one-step observation groups with multiple executed firing-count vectors and 2,499 groups containing both completed and blocked alternatives. Restricting to completed records leaves 289 groups with multiple count vectors. Neither two-step observation nor the full marking admits count-vector ambiguity in this particular record. Nevertheless 14,571 completed full-marking groups admit different preparation-pair decompositions; knowing which firings occurred need not identify their order or assignment to preparations.

Among the one-step groups with several count vectors, pattern 0001 is certain for 5 one-step group-probe events and 227 group-probe events at the inclusive two-step horizon. Restriction to completed alternatives leaves 9 certain events, all at the latter horizon. The consequence is identifiable from the limited observation and model even when its provenance is not. This is non-identification under the specified apparatus, not loss or destruction of an actual history.

**Subsequent consequentiality.** Experiment 10 uses the frozen 598,255 projected endpoint records without reconstructing the original preparation words, schedule codes or firing-count vectors. At fixed starting marking and intended length, distinct endpoint IDs stand for the distinct executed-count classes established by Experiment 09; they are used only as opaque candidate identifiers. All admissible subsequent words $$v$$ of length one and two and all probes are examined. The four prior bits are crossed with the availability after $$v$$ to give 32 outcome cells; the executed word itself, other words sharing a transition, disjoint words and the earlier blocking transition are reported separately. All prior blocked records, ineligible continuations and empty branch sets remain available for audit.

For a reduced observation group $$O$$ let $$\mathcal C(O)$$ be its compatible candidate endpoints and $$\mathcal C(O,v)=\{e\in\mathcal C(O):v\text{ executable at }e\}$$. For each admissible occurrence with a nonempty candidate set, define

$$
G_v(e)=L_h(F_v(e))\setminus L_h(e),
$$

$$
D_v(e)=L_h(e)\setminus L_h(F_v(e)),
$$

$$
G_v^{\mathrm{certain}}(O)=\bigcap_{e\in\mathcal C(O,v)}G_v(e),
$$

$$
D_v^{\mathrm{certain}}(O)=\bigcap_{e\in\mathcal C(O,v)}D_v(e).
$$

The corresponding unions give possible gains and losses. These sets are evaluated before the subsequent readout; a particular earlier history is not selected. There are 8,760,251 admissible record-and-occurrence cases. Across the previously ambiguous groups in which the continuation had certainly been available only at the joint endpoint (0001), 119 of 222 two-firing branches retain ambiguity under at least one subsequent one-step readout (117 under every such readout; two under some); the other 103 resolve it under every subsequent one-step readout. The five single-firing branches with that prior class resolve endpoint ambiguity. The 119 branches give certain changes to other probes; seven of the nine completed-only events likewise retain ambiguity under every subsequent one-step readout. The following table counts probes at the inclusive two-step horizon. At the one-step horizon the same 119 branches yield 118 certain gains and 193 certain losses of other probes.

| Certain 0001 continuation, ambiguity can persist (inclusive two-step probe horizon) | All earlier records | Completed-only earlier records |
| --- | --- | --- |
| Branches | 119 | 7 |
| Certain gains of other probes | 764 | 30 |
| Certain losses of other probes | 1,203 | 54 |
| Certain gains sharing no transition ID with continuation | 738 | 27 |

The counts are branch-probe events, not distinct global capacities. For example, starting marking 33 and intended length four yield candidate endpoints 993 and 995 with the same one-step profile. The newly executable word `t10 t9` is admissible in both; after its execution the new one-step readout still does not distinguish the endpoint classes. Four other probes are certainly gained and four lost. One gain is `t12`, which shares no transition with the exercised word.

The negative results are equally informative. Among one-step 0001 occurrences, 36,401 of 36,503 exercised transitions (99.7%) are no longer immediately executable. Across all prior classes, 1,861,270 of 2,021,518 exercised one-step transitions (92.1%) are no longer immediately executable; the corresponding rates in the other nonempty classes range from 85.4% (1111) to 98.9% (0101). This is an enabling result, not evidence of physical erasure. In the second net no place has more than one consuming transition, so a single firing cannot disable a different single transition; the forced zeros are verified rather than counted as new discoveries. The 0001 class has the fewest certain gains on other probes per branch among the nonempty one-step continuation classes (1.67 at the two-step probe horizon); for two-step continuations its rate of 7.27 lies within the range of other classes. In this net, novel availability is not generally associated with greater consequentiality as measured by certain gains on other probes per branch. The future of a marking depends on the endpoint alone, given the continuation. Associations between prior availability patterns and subsequent changes compare how the earlier preparation classified that endpoint with its later behavior; they do not demonstrate an effect of independently retained or lost history.

For an observer retaining the initial readout, subsequent eligibility and observation restrict the candidate set by intersection. Its size cannot increase. An observer discarding the earlier readout can merge previously separate alternatives. Counts are over original observation-group, continuation and new-readout parts in the all-record universe, not independent observations:

| Observer | Increased | Unchanged size | Decreased |
| --- | --- | --- | --- |
| Cumulative | 0 | 897,438 | 65,667 |
| Latest-only | 44,276 | 857,094 | 61,735 |

Discarding information can thus increase ambiguity without any change to the net itself. This is distinct from the history becoming unrecoverable in the system.

The experiments distinguish survival through an occurrence, consequentiality in a subsequent occurrence and survival through an operation's own exercise. They need not coincide. Something can cease to be executable through the occurrence in which it becomes consequential. The operative consequence of a crossing may remain ascertainable even when its provenance is indistinguishable through the available observations. These results concern a fixed vocabulary and specified finite transition rules; they do not establish formation of a new vocabulary, a physical carrier, actual phase-state or the constitution of a capacity. They extend the inquiry from predictive compression of a record to the prospective availability, loss and subsequent consequentiality of distinctions.

## 10. Reconciliation and corrections

| Verification record | Result |
| --- | --- |
| Phase-two reconciliation, 75 identifiers | 53 exact; 12 Monte Carlo-consistent; 6 variants; 2 non-comparable; 1 disagreement; 1 open |
| Crossed-encounter common fields | 157,374 keyed records; 2,138,058 rational values; no mismatches |
| Succession | 864 binary values and 144 rational contrasts matched; 3,360 real values agreed to $$2.2\times10^{-16}$$ |
| Executability | All five batches, 72 fixture rows and four exact-grid depths (1,905 extensions) matched |
| Monte Carlo against exact laws | Maximum $$\lvert z\rvert=2.38$$ across 110 comparisons; Bonferroni threshold 3.51 |
| GPT perturbation records, recomputed | 217,728 probe records and 1,152 twin records; no mismatches |

The numerical agreements are not independent physical observations. The original simulation code was unavailable for the published-only families. The single recorded disagreement concerns the printed fraction in P06 (first item of Appendix A), which the withheld reference registry also copied. Agreement on a shared source is therefore not independent verification of that source.

**Corrections to Part I.** Six corrections and clarifications are set out in Appendix A. The principal theorem and its exact return bias are unchanged. The eligibility and first smooth temporary-blocking variants remain unresolved for lack of their original specifications. The binary second-return timing effect remains inconclusive (pooled $$z=3.36$$, heterogeneous records). No claim of unique mechanistic attribution, physical debris or capacity formation follows from the study.

**Reproducibility.** Claude's Phase 1 blind replication was frozen before the reference results were disclosed. The record also includes the withheld GPT reference package, GPT's Phase 1 evaluation and temporary-perturbation audit, Claude's Phase 2 reconciliation and separately frozen diagnostic study, the algebraic correction to the commutation condition, and Claude's recomputation of the GPT perturbation records. Grok was also sent the replication protocol; its results are not included in this reconciliation. All computation was carried out by language models under the author's protocol; this is not independent human peer review. No frozen report or experiment has been changed.

| Archive | SHA-256 |
| --- | --- |
| GPT reproducibility archive | `ff11189f838d37af09b1d9c421c2a65a6ff3120da76242a509cc9144f32ee32d` |
| Claude consolidated archive | `8b3e39bb8cc64a3389e5ee02a87ce64f5bc83e7e6d03483fe800135dbaf0ba27` |
| Claude recomputation of the GPT perturbation record | `6ec6d9a484320e91deb42a902aec91846ee623c80aa13b53e2c8b4fff276a9f6` |

**Subsequent verification.** The wind-tunnel analysts independently froze claims and checked one another's specified calculations on the same archived measurements. In the SNS 01 and 02 comparisons both implementations produced the reported score pattern; the C-Calc exploratory variants differ in specification and are not pooled. Exact finite-net enumerations were independently implemented against shared protocols. For the later agreed archives, comparison of the complete canonical records is stronger than agreement of headline counts: Experiment 08 matches on 2,647,638 extended records; Experiment 09 matches byte-for-byte on 729,427 attempted schedules; Experiment 10 matches byte-for-byte on 983,596 factorized continuation records representing 8,760,251 weighted record-and-occurrence cases. For Experiments 09 and 10, respectively, 4,136 and 6,936 comparable numerical fields agree without differences. Claude's first Debris 10 attempt stopped at the input gate because of a record-width error; the reader constant was corrected and the code re-frozen before scoring. GPT's earlier group gates were verified before result finalization rather than before continuation enumeration. These are implementation consistency checks on shared finite models, not independent physical evidence. The Debris 09 chat summary counted possible-pattern memberships (816, 27,592 and 56,702 for intended lengths two, three and four) rather than unique one-step group-probes (774, 22,068 and 42,120, respectively) in groups with several executed count vectors. The length-four count of certain patterns other than 0000 and 1111 is 1,383, not 1,384. The archived mathematical results agree; these corrections concern only the chat summary. See Appendix B for subsequent archive identifiers and precise scope.

**Links to Part I.** The erratum in Appendix A and a reciprocal link are to be added to the Part I page, and the relationship between the two records declared in their deposit metadata.

**Physical-record references:** [Gamella, Peters and Bühlmann (2025)](https://doi.org/10.1038/s42256-024-00964-x); [Josserand et al. (2000)](https://doi.org/10.1103/PhysRevLett.85.3632); [Zhai et al. (2005)](https://doi.org/10.1103/PhysRevE.71.065202).

## Appendix A

This erratum pertains to [Debris as Predictive Compression: An Exact Return Bias and an Open Equation Spine for Observer-Relative Coupling](https://www.symfield.ai/debris-as-predictive-compression/) (DOI: [10.66516/dpc0926](https://doi.org/10.66516/dpc0926)). It preserves the original record while identifying corrections and open specification issues arising from the independent replication. No previously frozen result is revised.

**Corrections to Part I (erratum and clarifications).** The principal theorem and its exact return bias are unchanged.

| Location in Part I | Correction or clarification |
| --- | --- |
| §8a and Companion Note I (P06) | At $$h=1/3$$, the exact values are $$p=49/81=588/972$$ and $$B=22/81=264/972$$, not $$589/972$$ and $$265/972$$. The printed decimal approximations are correct. |
| Companion Note II, verdict 5 (P08, P25) | Earliest-return residue is $$\lambda\eta$$, bounded by $$0.45$$ in the $$w=0.9$$ intervention window (and by $$1/2$$ naturally), rather than $$0.25$$. The restoration conclusion at $$\tau'=0.6$$ is unchanged. |
| Companion Note II, §2.3 (P21) | The intervention at $$w=0.75$$ requires $$\eta_1<w$$; $$\eta_1=0.8$$ would change the initial winner. The published text does not specify which $$\eta_1$$ was used. The comparison remains unresolved pending recovery of the original specification. |
| Companion Note II, §4 (P25) | The explanation that the first smooth variant never blocks at first return applies to a hard threshold, not generally to a sigmoid. In the audited sigmoid variant, at residue $$0.45$$ and width $$s=0.15$$, the blocking probability is approximately $$0.159$$. The original implementation is unspecified; its reported result remains unresolved. |
| Companion Note II, §5, binary observer row (P13, P28) | Edge identity is unavailable, so the labelled $$B$$ and $$\Delta_j$$ are not measurable. However, the binary record retains information about return timing and nonreturn: in one audited benchmark, 2,370 of 200,000 debris trajectories had not returned by $$t=100$$, versus none for the tested stationary null. This is a finite-horizon distinction, not proof of permanent trapping. |
| Companion Note II, §5, labelled-edge row (P28) | The reported $$0.363$$ appears to mix unconditional and conditional estimands. The exact conditional target is $$10/27$$; distinguish it from the unconditional return-weighted probability. |

The eligibility variant and the first smooth temporary-blocking variant remain open until the original specifications are recovered. The binary second-return timing result is inconclusive. None of these items overturns the principal theorem. The single reported phase-two disagreement is the P06 fraction error; the withheld reference also copied the printed fraction.

## Appendix B: Subsequent experimental record

The archived wind-tunnel data are from [Gamella et al. (2025)](https://doi.org/10.1038/s42256-024-00964-x). The finite nets are public MCC benchmark models: [SimpleLoadBal](https://mcc.lip6.fr/2024/pdf/SimpleLoadBal-form.pdf) and [HouseConstruction](https://mcc.lip6.fr/2024/pdf/HouseConstruction-form.pdf). The SimpleLoadBal input is the unchanged [upstream two-client file](https://github.com/tamarit/pn_suite/blob/c2e512db8811a74b2268b0e48f62bcc09e582738/examples/mcc_models/2012/SimpleLoadBal/simple_lbs-2.pnml), SHA-256 `a990be7a09550940ebaea5aa4d8331980fabdca8853620820d1a4f672340d584`. The particular HouseConstruction PNML copy used is the unchanged [upstream benchmark file](https://github.com/tamarit/pn_suite/blob/c2e512db8811a74b2268b0e48f62bcc09e582738/examples/mcc_models/2013/HouseConstruction/HouseConstruction-002.pnml), SHA-256 `3f955c96ec44267f3665b9b4aaf01713227239a89408b6350b59f31dca1938e5`. The graph, full observation masks, negative cases, protocols, source code, input and result manifests and freezes are retained in the experiment packages. Hashes identify bytes and detect change; by themselves they do not establish the time of a freeze. Claude supplied the hashes marked as reported; those archive bytes were not available for local hash verification. The other listed counterpart hashes were checked against the available archive files. The consolidated GPT reproducibility archive for Experiments 01–10, including the separate SNS and C-Calc comparisons, has SHA-256 `5817faac1cba6475d994751beb2375a5c00f79f3de62637a6093df6a2ae3a079`.

| Study | GPT result archive SHA-256 | Claude counterpart archive SHA-256 |
| --- | --- | --- |
| 01 Wind tunnel | `36926cb3f30b7bf664ad28223083a413553f49c5c2ee349a7c438c5101d38f07` | `0355b9fbaee7549367e10074f78ab96e6c36010783c7872676fa91bbc880b8ff` (reported by Claude) |
| 01 reconciliation | N/A | `82f101f5d5882c7eeb9ebeb2498905bb53b23d8b88bfbfd85256aff427e336a8` (reported by Claude) |
| SNS 01 | `7d94a3b0124d41e1f90813e4694bcd307718eb5a2a88d2033c98ab8b4a6a5838` | `99782e021f43a660cf6dba029ec0348867509e81e302d06ca462ab6a7000815f` |
| SNS 02 | `49f82fb9f58638873c1b61ccb9388b58e884a182e9f63ac76006e0b50ffc6946` | `b107ca3d8e41fb34a3659904472b1536b022f6ee6eb22048348e5f572edd1745` (reported by Claude) |
| C-Calc 03 (method variants) | `9851886514ffef52be8621be18f2847ad00f1e7f4ded80b4071dd3d9ef941701` | `74a6b377220074c51031c051c2ca4537249b602d402e9ac95ab69628863472c0` |
| 04 | `b53ed63d6aa0c699c374dfb261f52aaa31a4a9456ab840b17ed40b2400dba2ef` | `ea3d20b40afa4ba78983ab7db6f6844626992fb187557afd4cbb226771cf238e` (reported by Claude) |
| 05 | `74c56cdeabf70ca1cfd6c692cdae88b4a786114810368c43547b34546286a03e` | `7f915d08372b9f2975ad0f9124956dbfb25b2f3436f7cd60edbc9e4f50f91c53` (reported by Claude) |
| 06 | `9c8446437f563112ecf3680df8cf429eb9ce9efcf0382ce3c327f052e080ec02` | `37d377b18fc851d4723a3f9839d9f0a416a7460d28f2ec1f145d9ada92c94f4c` |
| 07 | `6b11fec587b7a42187082234a93fbcb0cb76d86a556f25b1d00054a956491da2` | `0e480fb53fe2448020f89746edfc95a64f197f0904ab01e79155cb5820144519` |
| 08 | `b1351022091d7a839dcca04b23b301739de4a53e8c9a4ffdaa5cdac2d2f63019` | `bfd3491ef2c264996a84ed948706e3184e7816d7f2d363f4aa45eb06a19549a0` |
| 09 | `da740590fd4eb1a73de35f3aea268be075f8a1b235344f263dcc09a9e609444b` | `270bd6a7be25a5b2941819c1abcba839852ddb7c2d78ed0efa73e4c011ad1a97` |
| 10 | `74e6563fe5fe943ece17f128b395e253f47026d31eeae154fe4efae93cdd6c3b` | `d80856a7934167c70dfc1610ee6bd2005a1d38cefa6307d667dd7a68e12ae9f6` |

| Exact canonical record stream (both implementations) | SHA-256 |
| --- | --- |
| Debris 08 | `0454337630134830abe004252b674643820c7572b2d9822bc65f922dd18cb696` |
| Debris 09 | `e180c2f54cada9d4ee1383c8f5f45279010a0d9b79085c66c2109150a5bf0bc4` |
| Debris 10 | `427baacce2cc7878b6e0dad98af699e5343f56d6abad67cf3b39a899b6336762` |

The subsequent experiments are conditional exact or empirical comparisons, not independent demonstrations of a physical mechanism. All computation and reconciliation were carried out by language models under the author's investigation and instructions. No phase-state was assigned at any stage. The investigation instead examined what became executable, distinguishable or consequential through successive occurrences.
