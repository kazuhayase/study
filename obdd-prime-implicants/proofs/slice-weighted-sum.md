# Candidate counterexample: monotone slice + weighted-sum index

**Status: reviewed (round 2, 2026-12-17)** — proof-critic (fresh context): round 1 *accept with
fixes* (`proofs/reviews/slice-weighted-sum-2026-12-16.md`); round 2 on the fixed text *accept with
fixes (minor / presentation only), no mathematical error* (`proofs/reviews/slice-weighted-sum-2026-12-17.md`).
The round-2 fixes are applied below.

Claim: answers **both** Q-same and Q-best negatively, with an exponential gap:
a monotone family G_m on n = m + O(log m) variables with OBDD_{π0}(G_m) = O(m³) for an explicit
order π0, but OBDD_σ(χ(PI(G_m))) ≥ C(⌊m/3⌋, ⌊m/6⌋) = 2^{m/3 − O(log m)} for **every** order σ (m ≥ 16).

## Construction

Parameters (m ≥ 3):
- k = ⌊m/2⌋; p = smallest prime > m (so p < 2m by Bertrand);
- r minimal with C(r, ⌊r/2⌋) ≥ p, t = ⌊r/2⌋ (so r = log₂ p + O(log log p));
- code: Z_p → {0,1}^r injective, every code(ℓ) of weight exactly t.

Variables a = (a_1,…,a_m), y = (y_1,…,y_r). Identify a with supp(a) ⊆ [m].
L(a) := Σ_j j·a_j mod p.

    G_m(a,y) = 0                      if |a| < k
               [y ≥ code(L(a))]       if |a| = k        (componentwise ≥)
               [|y| ≥ t]              if |a| = k+1
               1                      if |a| ≥ k+2

**Monotone.** Each case is monotone in y. Raising one a-bit moves to the next case, and
0 ≤ [y ≥ code(·)] ≤ [|y| ≥ t] ≤ 1 pointwise because codes have weight t. ∎
(a three-level variant of the slice-function trick — S. J. Berkowitz, "On some relationships between
monotone and non-monotone circuit complexity", Tech. Rep., Univ. of Toronto, 1982; see also Wegener,
*The Complexity of Boolean Functions*, 1987: only the weight-k slice carries the non-monotone mod-p information).

## (i) Small OBDD for G_m under π0 = (a_1,…,a_m, y_1,…,y_r)

After reading a prefix of a, it suffices to remember (weight w capped at k+2, and L mod p while
w ≤ k): at most (k+1)p + 2 nodes per level, O(m²p) in the a-block. Subfunctions at the cut are
{0, 1, [|y|≥t], g_ℓ = [y ≥ code(ℓ)] (ℓ ∈ Z_p)}; each g_ℓ is a conjunction of t variables
(O(r) nodes), the threshold O(rt). Total O(m²p + pr + r²) = O(m³).

## (ii) Exponentially many subfunctions of χ(PI(G_m)) at the cut of π0

For monotone f: χ(PI(f))(x) = f(x) ∧ ⋀_{i: x_i=1} ¬f(x − e_i).

For |a| = k+1: f(a,·) = [|y|≥t]; f(a−e_j, y) = [y ≥ code(L(a) − j)]. Hence

    χPI(a, y) = [|y| = t] ∧ y ∉ C_a,   C_a := { code(L(a) − j mod p) : j ∈ supp(a) }.

Since p > m, |C_a| = k+1 and distinct C_a give distinct subfunctions of y. Given the set
T = {L(a) − j}, each value v = L(a) ∈ Z_p determines supp(a) = v − T, so at most p vectors a
share a set. Therefore the number of distinct subfunctions after fixing the a-block is
≥ C(m, k+1)/p = 2^{m − O(log m)}, and OBDD_{π0}(χPI(G_m)) ≥ 2^{m−O(log m)}.

(This counts all distinct subfunctions after fixing the a-block, each realised by a distinct node,
not the Sieling–Wegener level width.) This alone refutes **Q-same** (one order per n suffices).

## (iii) Every order: restriction to a fixed y

Fix ℓ ∈ Z_p and y* = code(ℓ). Let R(a) := χPI(G_m)(a, y*), and ι(a) := (L(a) − ℓ) mod p ∈ {0,…,p−1}.

**Lemma 1.** R(a) = [ι(a) ∉ supp(a)] if |a| = k+1; R(a) = [L(a) = ℓ] if |a| = k; R(a) = 0 otherwise.

*Proof.* Note t ≥ 1 (in fact t ≥ 2: m ≥ 3 gives p ≥ 5 > C(3,1), so r ≥ 4; only t ≥ 1 is used). |a| = k+1: f(a,y*) = 1; since |y*| = t exactly, removing a y-bit gives weight t−1 < t, so f = 0; removing a_j gives
[y* ≥ code(L(a)−j)] = [ℓ = L(a) − j] (equal weights), i.e. [j = ι(a)]. So R = 1 iff ι(a) ∉ supp(a).
|a| = k: f(a,y*) = [L(a) = ℓ]; removing a_j gives weight k−1, f = 0; removing a y-bit leaves
weight t−1, not ≥ any code. |a| ≥ k+2: f(a, y*−e_i) = 1 for any i ∈ supp(y*) (t ≥ 1). |a| < k: f = 0. ∎

**Lemma 2 (restriction).** For every order σ on all n variables,
OBDD_σ(χPI(G_m)) ≥ OBDD_{σ|a}(R). (Fixing variables in an OBDD yields an OBDD of the restriction in
the induced order, without increasing size.) *Proof.* In the σ-OBDD redirect every edge into a
y-node to that node's y*-child (iterating through consecutive y-nodes); the a-nodes reachable from the
root form an OBDD in order σ|a computing R, with no more nodes (possibly unreduced; reducing only
shrinks it). ∎

**Lemma 3.** Let s = ⌊m/3⌋, w = ⌊s/2⌋, h = k+1−w. For m ≥ 16 and every order τ of a_1..a_m,
OBDD_τ(R) ≥ C(s, w) = 2^{m/3 − O(log m)}.

*Proof.* Let A ⊆ [m] be the first s variables of τ, B = [m] ∖ A (|B| = m − s ≥ 2|A|, in particular |B| > |A|). For
α ∈ {0,1}^A with |α| = w let R_α(β) = R(α,β), β ∈ {0,1}^B. Distinct subfunctions after fixing the
first s variables correspond to distinct nodes, so it suffices to show R_α ≠ R_{α'} for α ≠ α'
(both weight w). We always pick β with |β| = h, so (α,β) lies on the slice |a| = k+1.
Write L_A(α) = Σ_{j∈A} j α_j, Δ := L_A(α') − L_A(α) mod p.

Additive tool (Dias da Silva–Hamidoune 1994, Erdős–Heilbronn generalisation): for p prime and
nonempty X ⊆ Z_p and h ≥ 1, the set h^∧X of sums of h *distinct* elements of X has
|h^∧X| ≥ min(p, h|X| − h² + 1). [J. A. Dias da Silva, Y. O. Hamidoune, "Cyclic spaces for Grassmann
derivatives and additive theory", Bull. London Math. Soc. 26(2) (1994) 140–146; independent proof:
N. Alon, M. B. Nathanson, I. Ruzsa, J. Number Theory 56 (1996) 404–417.]
Elements of [m] are distinct residues mod p since p > m.

- Case Δ = 0. Pick i ∈ A with α_i = 1, α'_i = 0 (exists: equal weights, α ≠ α'). Choose β ⊆ B,
  |β| = h, L(β) ≡ i + ℓ − L_A(α). Then ι(α,β) = ι(α',β) = i. R(α,β) = 0 (i ∈ supp α), R(α',β) = 1
  (α'_i = 0, and i ∈ A so i ∉ supp β). Existence needs h(|B| − h) ≥ p − 1.
- Case Δ ≠ 0. b ↦ b + Δ mod p is injective and |B| > |A|, so some b ∈ B has b' := (b + Δ) mod p ∈ {0,…,p−1} with b' ∉ A;
  b' ≠ b since Δ ≠ 0, so b' ∈ B ∖ {b} or b' ∉ [m] (not a variable index). Choose β = {b} ∪ γ with γ ⊆ B ∖ {b, b'}, |γ| = h − 1,
  L(γ) ≡ ℓ − L_A(α) (so L(β) ≡ b + ℓ − L_A(α)). Then ι(α,β) = b ∈ supp β ⇒ R(α,β) = 0; and
  ι(α',β) = ι(α,β) + Δ = b' ∉ supp(α',β) ⇒ R(α',β) = 1. Existence needs (h−1)(|B| − 2 − h + 1) ≥ p − 1.

With h ≈ m/3, |B| ≈ 2m/3, both products are ≈ m²/9 ≥ 2m > p − 1. Exactly: both inequalities hold for
all m ≥ 16. For m ≥ 29 analytically: h ≥ m/3 + 1/2, |B| ≥ 2m/3, p < 2m give
(h−1)(|B|−1−h) ≥ (m/3 − 1/2)(m/3 − 3) ≥ 2m − 2 ≥ p − 1, and the Δ = 0 condition is weaker since
h(|B|−h) − (h−1)(|B|−1−h) = |B| − 1 > 0. For 16 ≤ m ≤ 28 by the
table below (hand-checkable; also `experiments/check_gm_lemma3_arith.py`, which checks m ≤ 30000):

| m | k | s | w | h | \|B\| | p | h(\|B\|−h) | (h−1)(\|B\|−1−h) | p−1 |
|---|---|---|---|---|---|---|---|---|---|
| 15 | 7 | 5 | 2 | 6 | 10 | 17 | 24 | **15** | 16 |
| 16 | 8 | 5 | 2 | 7 | 11 | 17 | 28 | 18 | 16 |
| 17 | 8 | 5 | 2 | 7 | 12 | 19 | 35 | 24 | 18 |
| 18 | 9 | 6 | 3 | 7 | 12 | 19 | 35 | 24 | 18 |
| 19 | 9 | 6 | 3 | 7 | 13 | 23 | 42 | 30 | 22 |
| 20 | 10 | 6 | 3 | 8 | 14 | 23 | 48 | 35 | 22 |
| 21 | 10 | 7 | 3 | 8 | 14 | 23 | 48 | 35 | 22 |
| 22 | 11 | 7 | 3 | 9 | 15 | 23 | 54 | 40 | 22 |
| 23 | 11 | 7 | 3 | 9 | 16 | 29 | 63 | 48 | 28 |
| 24 | 12 | 8 | 4 | 9 | 16 | 29 | 63 | 48 | 28 |
| 25 | 12 | 8 | 4 | 9 | 17 | 29 | 72 | 56 | 28 |
| 26 | 13 | 8 | 4 | 10 | 18 | 29 | 80 | 63 | 28 |
| 27 | 13 | 9 | 4 | 10 | 18 | 29 | 80 | 63 | 28 |
| 28 | 14 | 9 | 4 | 11 | 19 | 29 | 88 | 70 | 28 |

For m ≤ 15 the Δ ≠ 0 condition fails (the Δ = 0 one still holds for 10 ≤ m ≤ 15). This only limits the
proof: numerically the distinctness of the R_α holds for m = 12..15 as well (proof-critic, exhaustive
over all A; `experiments/check_gm_lemma3_exhaustive.py`; evidence only). ∎

**Theorem.** min_π OBDD_π(G_m) ≤ OBDD_{π0}(G_m) = O(m³) = poly(n), while
min_σ OBDD_σ(χ(PI(G_m))) ≥ 2^{m/3 − O(log m)} = 2^{Ω(n)}. So Q-best (hence Q-same) has answer **no**.
Same for ZDDs, by the following direct argument (no BDD/ZDD conversion factor needed).
*ZDD version of Lemma 2:* in a σ-ZDD, redirect each edge into a y-node to that node's y*-child; an edge
that skips some y_i with y*_i = 1 is redirected to ⊥ (in a ZDD a skipped variable must be 0). Skipped
a-variables keep their meaning, so the result is a (possibly unreduced) σ|a-ZDD of R with no more nodes.
*ZDD version of Lemma 3:* after fixing the first s variables of τ to α, the node (or terminal) reached
determines R_α, because every B-variable skipped above it must be 0; hence distinct R_α again give
distinct nodes. The upper bound transfers since ZDD ≤ O(n)·OBDD. Corollary (size only): any algorithm whose output is
the OBDD/ZDD of PI(f) (e.g. PRIME-POSITIVE) needs exponential time on G_m for any order, simply because
the output is exponential. This says nothing about *output-sensitive* running time, which remains a
separate open (time) question.

**Relation to known lower bounds.** On the slice |a| = k+1, R is a shifted, negated slice version of
the weighted-sum function WS(x) = x_{Σ i·x_i mod p} of P. Savický, S. Žák, "A read-once lower bound and
a (1,+k)-hierarchy for branching programs", Theoret. Comput. Sci. 238 (2000) 347–362 (read-once BP
lower bound 2^{n−O(√n)}). Lemma 3 is a self-contained slice variant; the new ingredient is the
monotone-slice embedding that makes χPI of a small-OBDD monotone function restrict to a WS-type function.

## Small-m evidence (not proof)

Scratch brute force (2026-12-16 main session; 2026-12-17 proof-critic, independent code): G_m monotone and
Lemma 1 hold for m = 3..11. Number of distinct subfunctions at the a|y cut of π0, m = 3..11:
f: 6, 8, 10, 10, 14, 14, 14, 14, 16 (≤ p+3); χPI: 8, 11, 19, 24, 48, 69, 139, 223, 477.
Exact min over all orders of OBDD(R_0) (subset DP): m = 4..12 → 9, 13, 16, 30, 40, 70, 119, 187, 287.

## Remaining points

- The exponent constant 1/3 is not optimised.
- Literature check for an identical construction: none found so far (Phase 0A; proof-critic quick
  searches in both review rounds). Rauzy 2001 and Puhr-Westerheide 2004 were screened (they cite
  Hayase–Imai and do not resolve Q). Still unchecked: Rauzy 1993 and Nikolskaia 2001 (paywalled).
  Folklore cannot be ruled out.

## Open points given to the round-1 review (all resolved, see review files)

1. Dias da Silva–Hamidoune statement and hypotheses (exact form, h ≤ |X|, p prime) — verify source.
2. Lemma 2: correct handling when σ interleaves y- and a-variables.
3. Lemma 3: subfunction counting — subfunctions after fixing the first s variables in τ may be
   represented by nodes on deeper levels; distinctness still gives distinct nodes. Check.
4. Is the construction already in the literature (Phase 0 scouts are checking)?
