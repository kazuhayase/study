# XAI direction: what G_m says about explanations of monotone classifiers

Status: **reviewed (2026-12-18)** for §1–§3 — proof-critic (fresh context) verdict *accept with fixes*, all fixes applied
(`proofs/reviews/xai-2026-12-18.md`). The reviewer read the definitions in the cited sources (Shih–Choi–Darwiche Def. 5 and
Alg. 4–5; Darwiche–Hirth Def. 1–2, Thm 2, Prop. 4, Thm 8; Marques-Silva et al. eqs. (1)–(2); Toda–Minato Alg. 2, Thm 2).
§4–§5 are evidence and open questions, not reviewed claims.

Convention: the "OBDD (ZDD) of a family" of subsets of [n] means the OBDD of its characteristic function χ over the n features
(resp. its ZDD).

## 1. Dictionary

Classifier: a Boolean function f on features x_1..x_n, here **monotone** and given as an OBDD.
Instance: a point x ∈ {0,1}^n with decision f(x).

| XAI notion | Source | For monotone f |
|---|---|---|
| PI-explanation of instance x | Shih–Choi–Darwiche, IJCAI 2018, Def. 5 | minimal partial instance z ⊆ x with f(x') = f(x) for all x' ⊇ z, i.e. a minimal term t ⊆ literals of x with t ⊨ f (or ⊨ ¬f) |
| sufficient reason of x | Darwiche–Hirth (arXiv:2002.09284), Def. 1 | same object as PI-explanation |
| abductive explanation (AXp) | Marques-Silva et al. 2021 (arXiv:2106.00154), eq. (1) | same object (minimal set of features fixed to their values in x that guarantees the prediction) |
| contrastive explanation (CXp) | same, eq. (2) | minimal set Y of features such that some z agreeing with x outside Y has a different prediction (Y is freed to any value); CXps and AXps of x are minimal hitting sets of each other (credited there to Ignatiev et al. 2020) |
| complete reason of x | Darwiche–Hirth, Def. 2, Thm 2, Thm 8 | the disjunction of all sufficient reasons of x, as a Boolean function; its PIs are the sufficient reasons; a monotone NNF circuit (every literal is a literal of x) computable in time linear in a Decision-DNNF of the classifier, e.g. its OBDD |

**Lemma A (reduction to minimal true points).** Let f be monotone and f(x) = 1, S = supp(x). A term t consistent with x, with
positive literals P ⊆ S, entails f iff f(1_P) = 1: every assignment satisfying t is ≥ 1_P componentwise, 1_P satisfies t, and f
is monotone. Entailment therefore depends only on P, so a minimal entailing term has no negative literals and its P is minimal
in {P ⊆ S : f(1_P) = 1}. Because f⁻¹(1) is upward closed, such P are exactly the minimal true points of f contained in S. So the
sufficient reasons of x are the terms ∧_{i∈T} x_i with T ∈ PI(f), T ⊆ S, i.e. PI(f|_{x_i=0, i∉S}). Dually, for f(x) = 0 the
sufficient reasons are ∧_{i∈N} ¬x_i, where N ranges over the elements of PI(f^d) contained in [n]∖S (f^d(z) = ¬f(¬z), so
f^d(1_N) = 1 iff f(1 − 1_N) = 0; the largest assignment satisfying such a term is 1 − 1_N).

Special case x = 1^n (a positive instance whenever f ≢ 0): the sufficient reasons of the all-ones instance are **all of
PI(f)**. Its CXps are the minimal N with f(1 − 1_N) = 0, i.e. PI(f^d), the minimal transversals of PI(f). (By monotonicity the
witness z of a CXp Y can be taken as 1 − 1_Y; for Boolean features, freeing and flipping give the same minimal sets.)

**Representations of the set of reasons.** Shih–Choi–Darwiche compile PI-explanations into a ternary ODD with values ∗ / 1 / 0,
which are our absent / positive / negative, in the order π of the input OBDD (Alg. 4 pi-cover: prime implicants of f; Alg. 5
pi-inst: prime implicants compatible with x). Keep the ∗-edge as the 0-edge and the 1-edge as the 1-edge, and drop the 0-edge.
Each ODD node becomes a binary node with the same label, and a skipped variable remains a don't-care. This yields a possibly
unreduced σ-OBDD of χ of the positive-only terms of the family, which is χ(reasons) for a positive instance of a monotone f;
reducing only shrinks it. Hence OBDD_σ(χ(reasons)) ≤ ODD_σ for any ODD in order σ, reduced or not. Also
ZDD_σ ≤ O(n)·OBDD_σ(χ) ≤ O(n)·ODD_σ; only this direction is used. (For an antichain the reduced OBDD of χ skips variables only
into ⊥, so for a reduced ODD the two sizes coincide; observed for G_m, m = 3..7, by the reviewer's simulation of Alg. 5.)

## 2. The point to keep straight

Two different objects:
- **the complete reason** (a Boolean function). For x = 1^n it is f itself, the disjunction of all PIs, so its OBDD is as small as f's.
- **the set of reasons** (a family of terms), i.e. χ(PI(f)). The G_m result is about this object.

So "the reason circuit is linear-size" (Darwiche–Hirth) and "the reason family has no small OBDD/ZDD" (below) are compatible.
The blow-up hits any method that materialises the reason family as an OBDD/ZDD (e.g. ZDD-based counting, poly-delay
enumeration by path traversal, or family-algebra queries on the reason ZDD). It does not by itself make these tasks hard:
counting or enumeration might go through other representations (§5.4). Some per-feature queries remain easy for monotone f:
i occurs in some reason of a positive x iff f|_{x_j=0, j∉S} depends on x_i, and i occurs in every reason iff f(x − e_i) = 0
(Darwiche–Hirth Prop. 4: necessary characteristics are those implied by the complete reason). Both are linear-time on the OBDD.

## 3. Corollaries of the G_m theorem (reviewed)

Recall (`proofs/slice-weighted-sum.md`): n = m + O(log m); OBDD_{π0}(G_m) = O(m³) = O(n³); for every order σ and m ≥ 16,
OBDD_σ(χ(PI(G_m))) ≥ C(⌊m/3⌋, ⌊m/6⌋) = 2^{m/3−O(log m)} = 2^{Ω(n)}, and likewise ZDD_σ(PI(G_m)) by the ZDD versions of Lemmas
2–3 given after the Theorem.

**Corollary 1 (single decision).** For m ≥ 16 the monotone classifier G_m has an O(m³)-node OBDD under π0 (= O(n³)), and for
the single instance x = 1^n, which is positive (|a| = m ≥ k + 2), the family of all sufficient reasons (PI-/AXp-explanations)
of the decision has OBDD and ZDD size ≥ C(⌊m/3⌋, ⌊m/6⌋) = 2^{Ω(n)} **under every variable order**. *Proof:* Lemma A with
x = 1^n gives reasons = PI(G_m); apply the theorem.

**Corollary 2 (global).** The family ∪_{x: f(x)=1} reasons(x) of all sufficient reasons of all positive decisions equals PI(f)
(⊆ by Lemma A; ⊇ since each T ∈ PI(f) is a reason of x = 1_T, or already of 1^n). So the bound of Corollary 1 holds for it; it
already follows from x = 1^n alone. If negative decisions are included, restricting the ternary family to positive-only terms
still yields PI(f) (every negative reason has N ≠ ∅), so the bound persists.

**Corollary 3 (symbolic explanation compilers).** Shih–Choi–Darwiche's Alg. 5 (pi-inst) on the instance x = 1^n, and equally
Alg. 4 (pi-cover), whose output for monotone f encodes PI(f), return a ternary ODD (values 0/1/∗) in the input OBDD's order π
that encodes exactly PI(G_m). By the remark in §1 its size is ≥ OBDD_π(χ(PI(G_m))) ≥ C(⌊m/3⌋, ⌊m/6⌋) = 2^{Ω(m)} for every π
(m ≥ 16). In particular, with π = π0 the input OBDD has O(m³) nodes, and by proofs/coudert-b.md Proposition D the input
OBDD is poly(n) under every order π. This answers negatively, for ODD size, the hope stated
there that "those [prime implicants] compatible with an instance may be small".

The same lower bound applies to the MIN step of Toda's BDD-based dualization (Toda–Minato JSAI 2013, Alg. 2) run standalone on
q = BDD_π(G_m): its output ZDD is 2^{Ω(m)} for every π, so any implementation needs exponential time, while |q| = O(m³) for
π = π0. Thm 2 there gives the upper bound O(|q|·L(q)²) with L(q) ≥ |MIN(q)|; G_m shows L(q) can be exponential in |q|.
(Inside the full dualization pipeline, q = HIT(p) requires input p = ZDD(PI(G_m^d)). That family is poly for every order by
proofs/xai-cxp.md Proposition E (reviewed 2026-12-18), so the ZDD→ZDD part of the pipeline has polynomial input and
exponential output; see proofs/xai-cxp.md Remark 2.)

Contrast (opposite direction, Hayase–Imai 1996/98, Thm 3.3): f = ¬χ(IS(M_k)) on the k×k mesh (n = k²) is monotone with OBDD
size exponential — 2^{Ω(√n)} by our reading of Lemma 3.2 (docs/background.md) — under every order, while χ(PI(f)) (the edge
set) has polynomial OBDD size under every order. So "hard to compile the classifier" and "hard to represent its explanations"
are independent in both directions.

## 4. Evidence on the contrastive side (experiment, NOT proof) — now proved

**Update 2026-12-18:** the conjecture below is proved, for every order (not only π0): proofs/xai-cxp.md, Proposition E
(reviewed). The table is kept as the original evidence.

Computed 2026-12-18 under π0 (`experiments/dual_gm.py` → `results/gm_dual_pi0.csv`, m = 3..16; sizes include both terminals):

| m | n | OBDD f | OBDD χPI(f) (AXps of 1^n) | OBDD χPI(f^d) (CXps of 1^n) | #AXps | #CXps |
|---|---|---|---|---|---|---|
| 8 | 14 | 144 | 399 | 170 | 938 | 1106 |
| 10 | 16 | 236 | 1173 | 263 | 3312 | 4116 |
| 12 | 18 | 386 | 3761 | 416 | 11715 | 15444 |
| 14 | 20 | 638 | 12698 | 674 | 41470 | 58344 |
| 16 | 22 | 880 | 45125 | 917 | 146718 | 221650 |

Observation: under π0 the CXp family of 1^n stays about as small as f (917 vs 880 at m = 16), although it has more members
than the AXp family. The AXp family grows roughly ×1.9 per step of m. **Conjecture (open):** OBDD_{π0}(χPI(G_m^d)) = poly(m).
If it holds, G_m separates the two explanation types: the contrastive family is compact and the abductive family is not
(every order for the latter).

## 5. Open questions / next steps

1. ~~proof-critic review of Lemma A and Corollaries 1–3~~ done 2026-12-18 (accept with fixes, applied).
2. Prove or refute the conjecture in §4 (CXp side small under π0). Mechanism: by Lemma A, PI(f^d) corresponds to complements of
   maximal false points; for G_m the maximal false points sit at weights k and k+1 with simple y-structure.
3. Is there a monotone f where **both** AXp and CXp families of 1^n blow up (Q for f and f^d simultaneously)?
4. Beyond OBDD/ZDD: does PI(G_m) have a small d-DNNF / SDD? Our lower bound is only for ordered diagrams. Counting reasons
   from a d-DNNF would still be easy if it exists.
5. Literature still unchecked for this framing: Huang–Izza–Ignatiev–Marques-Silva 2021 (graph-based classifiers, incl. OBDDs);
   any XAI paper that stores explanations in ZDDs.
6. Write-up use: one paragraph of motivation plus Corollaries 1 and 3 in the paper. Wording for the XAI audience: "the set of
   sufficient reasons of a single decision of a monotone classifier has exponential OBDD/ZDD size under every variable order,
   although the classifier has a cubic-size OBDD under one order and its complete reason (here f itself) stays that small".
7. **Denial version (reviewed 2026-12-18, proofs/reviews/xai-denial-2026-12-18.md; motivated by the framing in
   docs/plan.md).** Take the approval classifier g := G_m^d (monotone; B_π(g) = B_π(G_m) = poly(n) for every π by
   Proposition D, since in a fixed order swapping lo/hi edges and the terminals is a bijection between reduced OBDDs). For the
   rejected applicant x = 0^n (g(0^n) = ¬G_m(1^n) = 0, since |a| = m ≥ k+2):
   - the AXps of this negative decision (as feature sets, Marques-Silva et al. eq. (1)) are exactly the N ∈ PI(g^d) = PI(G_m);
     as terms (sufficient reasons / PI-explanations) they are ∧_{i∈N} ¬x_i. The family has OBDD and ZDD size
     ≥ C(⌊m/3⌋, ⌊m/6⌋) = 2^{Ω(n)} under every order for m ≥ 16. The term version is covered by the §1 representation remark
     with the 0-valued edge in place of the 1-valued edge (Shih et al. treat negative instances by running Alg. 4/5 on ¬g,
     whose OBDD has size B_π(g)). Encoding a term by [n]∖N instead changes OBDD size not at all and ZDD size by at most a
     factor O(n).
   - the CXps (Marques-Silva et al. eq. (2)) are the inclusion-minimal Y with g(1_Y) = 1 ("improvement" = raising binary
     features to 1, valid because g is monotone increasing), i.e. PI(g) = PI(G_m^d): poly(n) OBDD and ZDD under every order
     (Proposition E, m ≥ 3). Consistent with duality: Tr(PI(G_m)) = PI(G_m^d).

   Equivalently: for any classifier κ and instance x, the AXp and CXp families (as feature sets) of (κ, x) and of (κ^d, ¬x)
   coincide, since z ↦ ¬z preserves "agrees with x on X" ↔ "agrees with ¬x on X" and κ(z) = κ(x) ↔ κ^d(¬z) = κ^d(¬x). With
   κ = G_m and x = 1^n, this item is the Corollary of proofs/xai-cxp.md §3, transported (independently of Lemma A's dual case).

   So for one specific rejected applicant (the all-zero profile) of a monotone approval classifier with a polynomial-size OBDD
   under every order, the family of all sufficient reasons (AXps) of the denial has no polynomial-size OBDD or ZDD under any
   variable order, while the family of all minimal improvement sets (CXps) has a polynomial-size OBDD and ZDD under every
   order. Both families are exponentially large as sets, and the complete reason of the denial (here ¬g) has an OBDD as small
   as g's; the blow-up concerns compiling the family as an OBDD/ZDD only. (This is not the regulatory notion of "principal
   reasons for denial", which asks for a few reasons, not the whole AXp family.)

   Mirror case: with approval classifier G_m and the rejected applicant 0^n, the roles swap: reasons for denial = PI(G_m^d)
   (poly, every order), minimal improvement sets = PI(G_m) (exponential, every order, m ≥ 16). Which explanation family blows
   up depends on the classifier; neither type is compact in general. (Whether both can blow up for the same instance is
   item 3.)

   Caution for illustrations: at small m (< 16) and orders other than π0, the AXp family is sometimes smaller than B(g) (e.g.
   m = 12, reversed order: 1696 vs 2056). The separation is asymptotic; do not quote small-m numbers from other orders.
