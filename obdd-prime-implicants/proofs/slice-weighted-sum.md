# Candidate counterexample: monotone slice + weighted-sum index

**Status: draft** (written by the main session 2026-12-16; NOT reviewed by proof-critic yet).

Claim, if correct: answers **both** Q-same and Q-best negatively, with an exponential gap:
a monotone family G_m on n = m + O(log m) variables with OBDD_{π0}(G_m) = O(m³) for an explicit
order π0, but OBDD_σ(χ(PI(G_m))) ≥ 2^{m/3 − O(log m)} for **every** order σ.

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
(the "monotone slice" trick: only the weight-k slice carries the non-monotone mod-p information).

## (i) Small OBDD for G_m under π0 = (a_1,…,a_m, y_1,…,y_r)

After reading a prefix of a, it suffices to remember (weight w capped at k+2, and L mod p while
w ≤ k): at most (k+1)p + 2 nodes per level, O(m²p) in the a-block. Subfunctions at the cut are
{0, 1, [|y|≥t], g_ℓ = [y ≥ code(ℓ)] (ℓ ∈ Z_p)}; each g_ℓ is a conjunction of t variables
(O(r) nodes), the threshold O(rt). Total O(m²p + pr + r²) = O(m³).

## (ii) Exponential width of χ(PI(G_m)) at the cut of π0

For monotone f: χ(PI(f))(x) = f(x) ∧ ⋀_{i: x_i=1} ¬f(x − e_i).

For |a| = k+1: f(a,·) = [|y|≥t]; f(a−e_j, y) = [y ≥ code(L(a) − j)]. Hence

    χPI(a, y) = [|y| = t] ∧ y ∉ C_a,   C_a := { code(L(a) − j mod p) : j ∈ supp(a) }.

Since p > m, |C_a| = k+1 and distinct C_a give distinct subfunctions of y. Given the set
T = {L(a) − j}, each value s = L(a) ∈ Z_p determines supp(a) = s − T, so at most p vectors a
share a set. Therefore the number of distinct subfunctions after fixing the a-block is
≥ C(m, k+1)/p = 2^{m − O(log m)}, and OBDD_{π0}(χPI(G_m)) ≥ 2^{m−O(log m)}.

This alone refutes **Q-same** (one order per n suffices).

## (iii) Every order: restriction to a fixed y

Fix ℓ ∈ Z_p and y* = code(ℓ). Let R(a) := χPI(G_m)(a, y*), and ι(a) := (L(a) − ℓ) mod p ∈ {0,…,p−1}.

**Lemma 1.** R(a) = [ι(a) ∉ supp(a)] if |a| = k+1; R(a) = [L(a) = ℓ] if |a| = k; R(a) = 0 otherwise.

*Proof.* |a| = k+1: f(a,y*) = 1; removing a y-bit gives weight t−1 < t, so f = 0; removing a_j gives
[y* ≥ code(L(a)−j)] = [ℓ = L(a) − j] (equal weights), i.e. [j = ι(a)]. So R = 1 iff ι(a) ∉ supp(a).
|a| = k: f(a,y*) = [L(a) = ℓ]; removing a_j gives weight k−1, f = 0; removing a y-bit leaves
weight t−1, not ≥ any code. |a| ≥ k+2: f(a, y*−e_i) = 1 for any i ∈ supp(y*) (t ≥ 1). |a| < k: f = 0. ∎

**Lemma 2 (restriction).** For every order σ on all n variables,
OBDD_σ(χPI(G_m)) ≥ OBDD_{σ|a}(R). (Fixing variables in an OBDD yields an OBDD of the restriction in
the induced order, without increasing size.) Standard.

**Lemma 3.** Let s = ⌊m/3⌋, w = ⌊s/2⌋, h = k+1−w. For m ≥ m₀ and every order τ of a_1..a_m,
OBDD_τ(R) ≥ C(s, w) = 2^{m/3 − O(log m)}.

*Proof.* Let A ⊆ [m] be the first s variables of τ, B = [m] ∖ A (|B| = m − s ≥ 2|A|). For
α ∈ {0,1}^A with |α| = w let R_α(β) = R(α,β), β ∈ {0,1}^B. Distinct subfunctions after fixing the
first s variables correspond to distinct nodes, so it suffices to show R_α ≠ R_{α'} for α ≠ α'
(both weight w). We always pick β with |β| = h, so (α,β) lies on the slice |a| = k+1.
Write L_A(α) = Σ_{j∈A} j α_j, Δ := L_A(α') − L_A(α) mod p.

Additive tool (Dias da Silva–Hamidoune 1994, Erdős–Heilbronn generalisation): for p prime and
X ⊆ Z_p, the set h^∧X of sums of h *distinct* elements of X has |h^∧X| ≥ min(p, h|X| − h² + 1).
Elements of [m] are distinct residues mod p since p > m.

- Case Δ = 0. Pick i ∈ A with α_i = 1, α'_i = 0 (exists: equal weights, α ≠ α'). Choose β ⊆ B,
  |β| = h, L(β) ≡ i + ℓ − L_A(α). Then ι(α,β) = ι(α',β) = i. R(α,β) = 0 (i ∈ supp α), R(α',β) = 1
  (α'_i = 0, i ∉ B). Existence needs h(|B| − h) ≥ p − 1.
- Case Δ ≠ 0. b ↦ b + Δ mod p is injective and |B| > |A|, so some b ∈ B has b' := b + Δ ∉ A
  (b' ∈ B ∖ {b}, or b' ∉ [m]). Choose β = {b} ∪ γ with γ ⊆ B ∖ {b, b'}, |γ| = h − 1,
  L(γ) ≡ b + ℓ − L_A(α) − b. Then ι(α,β) = b ∈ supp β ⇒ R(α,β) = 0; ι(α',β) = b' ∉ supp(α',β)
  ⇒ R(α',β) = 1. Existence needs (h−1)(|B| − 2 − h + 1) ≥ p − 1.

With h ≈ m/3, |B| ≈ 2m/3, both products are ≈ m²/9 ≥ 2m > p − 1 for m large enough (e.g. m = 30:
k+1 = 16, s = 10, w = 5, h = 11, |B| = 20, p = 31: 11·9 = 99 and 10·8 = 80, both ≥ 30). ∎

**Theorem (draft).** min_π OBDD_π(G_m) ≤ OBDD_{π0}(G_m) = O(m³) = poly(n), while
min_σ OBDD_σ(χ(PI(G_m))) ≥ 2^{m/3 − O(log m)} = 2^{Ω(n)}. So Q-best (hence Q-same) has answer **no**.
Same for ZDDs (BDD/ZDD sizes differ by ≤ O(n) factor). Corollary: any algorithm producing the
OBDD/ZDD of PI(f) from that of f (e.g. PRIME-POSITIVE) needs exponential time on G_m, for any order.

## Small-m evidence (not proof)

Scratch brute force (2026-12-16, main session): G_m monotone and Lemma 1 hold for m = 3..11;
cut width at π0: f stays at p+3 (6…16), χPI grows 8, 11, 19, 24, 48, 69, 139, 223, 477.
Exact min over all orders of OBDD(R_0) (subset DP): m = 4..10 → 9, 13, 16, 30, 40, 70, 119.

## Open points for the review

1. Dias da Silva–Hamidoune statement and hypotheses (exact form, h ≤ |X|, p prime) — verify source.
2. Lemma 2: correct handling when σ interleaves y- and a-variables.
3. Lemma 3: subfunction counting — subfunctions after fixing the first s variables in τ may be
   represented by nodes on deeper levels; distinctness still gives distinct nodes. Check.
4. Is the construction already in the literature (Phase 0 scouts are checking)?
