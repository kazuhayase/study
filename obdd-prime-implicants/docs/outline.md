# Paper outline (draft 2026-12-18)

Status: outline only, for discussion with the user. Every technical item points to a reviewed source in `proofs/` or
`docs/xai.md`. Items marked **[check]** must be resolved before submission (see the last section).

## Working titles (pick one)

1. *No Polynomial Relation Between the OBDD of a Monotone Function and the ZDD of Its Prime Implicants*
2. *Small OBDDs, Exponential Prime-Implicant ZDDs: Answering a Question of Coudert*
3. *Compiling All Explanations Is Hard Even for Monotone Classifiers with Small OBDDs* (if the XAI angle leads)

Recommendation: title 1 or 2. The theorem is the answer to Coudert's question; fault trees and XAI are the motivations.

## Abstract (≈150 words, sketch)

Coudert (SODA 1995) asked for the relation between the size of the BDD of a Boolean function and the size of the
combinational set (CS, i.e. ZDD) of its prime implicants. Hayase (1996) showed that the BDD can be exponentially larger,
even for monotone functions and every variable order. We settle the converse direction. We give an explicit monotone family
G_m on n variables whose OBDD has polynomial size under **every** variable order, but whose prime-implicant ZDD has size
2^{Ω(n)} under **every** order. So neither size is polynomially bounded by the other, even for monotone functions and
independently chosen best orders. The construction is a three-level slice function with a modular weighted-sum index; the
lower bound uses an Erdős–Heilbronn-type theorem of Dias da Silva and Hamidoune. Consequences: (i) the minimal cut sets of a
coherent fault tree can need an exponential ZDD while its BDD is small, and minimal path sets stay small; (ii) for monotone
classifiers, the family of all abductive explanations of one decision can be incompressible as an OBDD/ZDD while the
contrastive family is compact, and vice versa; (iii) minimal-transversal computation can blow up a ZDD exponentially under
every order.

## 1. Introduction (≈2 pages)

1.1 **Coudert's question.** Quote SODA'95 question (3) verbatim. Context: BDD/CS-based two-level minimisation (SCHERZO) and
the "shift of complexity" Coudert wanted to explain. The five questions; we treat (3) (and recall (2), settled by Hayase).

1.2 **State of the art.** Hayase 1996 / Hayase–Imai 1996/98: mesh function, BDD 2^{Ω(√n)} for every order, CS of PI O(n)
for every order; (3) "left open partially". Coudert's footnote 6 (CS ≤ O(n·#PI)): the open direction needs exponentially
many PIs. Nakamura–Nishino–Denzumi 2024: Min on general (not up-closed) families blows up; upward closure kills their example.

1.3 **Our results.** One-paragraph statement of Theorem 1 (main), Theorem 2 (answer to (3), both directions), Theorem 3
(contrastive side / dualization), Corollaries for fault trees and XAI. Table:

| | BDD of f | ZDD/CS of PI(f) |
|---|---|---|
| Hayase 1996 (mesh) | 2^{Ω(√n)} every order | O(n) every order |
| This paper (G_m) | poly(n) every order | 2^{Ω(n)} every order |

1.4 **Motivation.** (a) Fault-tree analysis: coherent structure functions are monotone; minimal cut sets = PI(f), computed
with BDD→ZDD pipelines (Rauzy; Coudert–Madre). (b) Accountability-driven decisions (credit, life-insurance underwriting and
claims assessment): monotonicity constraints are standard, and customer-facing use of AI is limited by the need to explain.
State the honest scope already here (one explanation is cheap; what fails is compiling the whole explanation family into an
OBDD/ZDD; worst case only).

1.5 **Organisation.**

## 2. Preliminaries (≈1.5 pages)

- OBDD, ZDD, sizes, orders; subfunction counting (nodes at a level = distinct subfunctions); restriction does not increase
  OBDD size.
- Coudert's CS = ZDD over 2n literal-variables (Appendix B; the "left branch" slip and Fig. 3). **Lemma C**: for positive
  families CS_τ = Z_σ (induced order). Source: proofs/coudert-b.md §1, §3.
- Monotone functions, PI(f) = minimal true points, the identity χ(PI(f)) = f ∧ ⋀_i ¬(x_i ∧ f|_{x_i=0}) (Hayase 1996).
- Duality f^d; PI(f^d) = complements of maximal false points = Tr(PI(f)).
- Size measure: poly(n, ·) form (docs/notes.md 2026-12-17); BDD/ZDD within factor O(n).

## 3. The construction G_m (≈1 page)

Definition (k, p, r, t, constant-weight code, L(a)), monotonicity (three-level slice; Berkowitz's slice trick).
**Proposition D**: OBDD poly(n) under every order (O(m³) under π0). Source: proofs/slice-weighted-sum.md (Construction, (i)),
proofs/coudert-b.md §5.

## 4. Lower bound for PI(G_m) (≈2.5 pages, core)

- Warm-up: π0 cut gives 2^{m−O(log m)} subfunctions (refutes Q-same quickly). Source: slice-weighted-sum.md (ii).
- Restriction to y* = code(ℓ): Lemma 1 (form of R), Lemma 2 (restriction), Lemma 3 (every order of a, via Dias da Silva–
  Hamidoune), ZDD versions. **Theorem 1**: Z_σ(PI(G_m)), B_σ(χ(PI(G_m))) ≥ C(⌊m/3⌋, ⌊m/6⌋) for every σ, m ≥ 16.
  Source: slice-weighted-sum.md (iii) and the ZDD versions after the Theorem.
- Small-m table (16 ≤ m ≤ 28) for the arithmetic condition → appendix.

## 5. Answer to Coudert's question (≈1 page)

**Theorem 2** (= Theorem B + Proposition D): both directions, every order, monotone; coupled orders; general f a fortiori.
Remarks: strongest ordering separation; exponents 2^{Ω(√n)} vs 2^{Ω(n)}. Source: proofs/coudert-b.md §4, §6.

## 6. The dual side and dualization (≈1.5 pages)

**Lemma F** (maximal false points of G_m, three types), closed-form count, **Proposition E** (PI(G_m^d) poly for every
order). **Theorem 3**: minimal transversals can blow a ZDD up exponentially under every order although the input ZDD and the
hitting-set BDD (= G_m) are poly under every order; Toda–Minato steps 2–3; output-polynomial dualization is open
(Fredman–Khachiyan), so this is a size statement. The blow-up itself, without the poly-OBDD clause, is Nakamura–Nishino–Denzumi
ISAAC 2024 Thm 12 (grid rows/columns → permutation matrices): credit it and claim only the strengthening. Source: proofs/xai-cxp.md.

## 7. Applications (≈2 pages)

7.1 **Fault trees.** Minimal cut sets vs minimal path sets for the coherent structure G_m (and G_m^d): BDD small, MCS ZDD
exponential, MPS ZDD small, every order. Relation to Rauzy's minimal-cutset algorithms. **[check]** Rauzy 1993/2001.

7.2 **Explanations of monotone classifiers.** Dictionary (PI-explanation, sufficient reason, AXp, CXp, complete reason),
Lemma A, Corollaries 1–3 (single decision, global, Shih–Choi–Darwiche compiler), §2 distinction (complete reason vs reason
family; easy per-feature queries), denial version and mirror case, symmetry (κ, x) ↔ (κ^d, ¬x). Neither explanation type is
compact in general. Source: docs/xai.md §1–§3 and §5 item 7, proofs/xai-cxp.md §3.

7.3 **Accountability-driven domains.** Credit decisions; life-insurance underwriting (risk indicators, U-shaped factors
split, multi-level outcomes as chains of thresholds, numerical rating systems as weighted thresholds); claims assessment
(requirements/defences oriented to the claimant). What the result does and does not say; not the regulatory "principal
reasons". **[check]** regulatory primary sources (ECOA/Reg B, GDPR Art. 22/13–15, EU AI Act Annex III, Japanese FSA
guidance) — cite only after reading.

## 8. Experiments (≈0.5 page, optional)

Sizes of f, χ(PI(f)), χ(PI(f^d)) under π0 for m ≤ 16 (results/gm_dual_pi0.csv); per-level bounds under many orders
(results/gm_cxp_check.csv, check_propd_*). Label as illustration; asymptotic separation needs m ≥ 16; do not quote small-m
numbers from non-π0 orders.

## 9. Related work (≈1 page)

Two-level minimisation with BDD/CS (Coudert, Coudert–Madre, Minato, Sasao TDD); family algebra and its complexity (Knuth
7.1.4, Nakamura–Nishino–Denzumi, Denzumi et al., Emoto–Iwamasa–Minato matroid contrast); OBDD lower bounds for monotone
functions (Hayase–Imai, Razgon, Nikolskaia); knowledge compilation (Darwiche–Marquis map: OBDD vs explicit IP, general f);
XAI (Shih–Choi–Darwiche, Darwiche–Hirth, Marques-Silva et al., Audemard et al., de Colnet–Marquis); dualization
(Fredman–Khachiyan, Toda–Minato). Literature map: docs/lit-citations.md, docs/lit-novelty.md.

## 10. Open problems (≈0.5 page)

1. Coudert's (1), (4), (5) (user: later).
2. Time version: PRIME-POSITIVE / output-sensitive construction of χ(PI(f)) from OBDD(f) (Hayase 1996 future work).
3. Exponent: improve C(⌊m/3⌋, ⌊m/6⌋); is 2^{Ω(n)} with a better constant possible? Upper bound?
4. One instance with both AXp and CXp families exponential (docs/xai.md §5 item 3).
5. Beyond ordered diagrams: d-DNNF / SDD of PI(G_m).
6. Formalisation in Lean (phase 4).

## Appendices

A. Lemma 3 arithmetic table and script. B. Proof details of Lemma C and the ZDD versions. C. Experimental setup
(dd 0.6.0, complemented-edge counting convention).

## Venue and length options (to decide with the user)

| Option | Fit | Length |
|---|---|---|
| ISAAC (LIPIcs) | continuity with Hayase–Imai ISAAC'96; algorithms/complexity | 12 pp + appendix |
| MFCS / STACS (LIPIcs) | complexity of representations | 12–15 pp |
| Theoretical Computer Science / Inf. Process. Lett. | journal; IPL only for a short core (Thm 1–2) | IPL ≈ 5 pp |
| KR / IJCAI / AAAI | XAI angle leading | 7–9 pp |
| Reliability Eng. & System Safety | fault-tree angle leading | journal |

Suggested path: arXiv preprint with the full version, then ISAAC or MFCS for the theory core; possibly a separate short
XAI-facing paper later.

## Before submission (checklist)

- **[check]** Novelty: paywalled Coudert 1994 survey (Integration 17), Coudert–Madre DAC'92 / Kluwer'93 / RAMS'93, Rauzy 1993 /
  2001, Knuth 7.1.4 around (137) and exercises. (Dualization blow-up: done 2026-12-18, weak form known, docs/lit-novelty.md §11.)
- **[check]** Hayase–Imai TOCS'98 theorem numbering and the abstract's wording (author's recollection recorded 2026-12-18).
- **[check]** Regulatory sources for §7.3.
- Full-draft review by proof-critic (fresh context) after writing; consistency of n vs m and of order quantifiers.
- Authorship, acknowledgements and the venue's policy on disclosing AI assistance (user to decide).
- Optional: Lean formalisation of Lemma C, Lemma F, Proposition D/E (phase 4).
