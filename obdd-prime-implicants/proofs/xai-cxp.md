# The contrastive side of G_m is small: Proposition E

**Status: reviewed (2026-12-18)** — proof-critic (fresh context) *accept with fixes*, all fixes applied
(`proofs/reviews/xai-cxp-2026-12-18.md`). Resolves the conjecture of docs/xai.md §4, for every order.

Setting and notation as in proofs/slice-weighted-sum.md ("Construction"): variables a = (a_1..a_m), y = (y_1..y_r),
k = ⌊m/2⌋, p the smallest prime > m, r minimal with C(r, ⌊r/2⌋) ≥ p, t = ⌊r/2⌋, code: Z_p → {0,1}^r injective with every
code(ℓ) of weight t, L(a) = Σ_j j·a_j mod p, n = m + r. Sets and 0/1-vectors are identified; "j0 ∈ code(ℓ)" means j0 ∈ supp(code(ℓ)). B_π, Z_π as in
proofs/coudert-b.md §2.

For a monotone f, the dual is f^d(z) = ¬f(¬z). PI(f^d) is the family of minimal N ⊆ [n] with f(1 − 1_N) = 0, i.e. the
complements of the maximal false points of f. By docs/xai.md Lemma A (reviewed), PI(f^d) is the family of CXps of the
all-ones instance, and the minimal transversals of PI(f).

## 1. Lemma F (maximal false points of G_m)

z = (a, y) is a maximal false point of G_m iff exactly one of the following holds:
1. |a| = k+1 and |y| = t−1;
2. |a| = k and y = [r] ∖ {j0} for some j0 ∈ code(L(a));
3. |a| = k−1 and y = [r].

*Proof.* Recall G_m(a, y) = 0 for |a| < k, [y ≥ code(L(a))] for |a| = k, [|y| ≥ t] for |a| = k+1, and 1 for |a| ≥ k+2. A
point z is a maximal false point iff G_m(z) = 0 and G_m(z + e_v) = 1 for every coordinate v with z_v = 0. Split by |a|.

- |a| ≥ k+2: G_m(z) = 1, so z is not false.
- |a| = k+1: z is false iff |y| < t. Adding any a_i gives |a| = k+2, value 1. Adding a y_j gives value [|y|+1 ≥ t]. Some
  y_j is addable because |y| < t ≤ r, so maximality holds iff |y| = t−1. This is type 1.
- |a| = k: write c = code(L(a)). z is false iff y ⊉ c. Adding y_j (j ∉ y) gives [y ∪ {j} ⊇ c]. Since y ⊉ c, the set c ∖ y is nonempty. Every addable j must
  satisfy c ∖ y ⊆ {j}, so c ∖ y = {j} for every j ∉ y. Hence [r] ∖ y is a single element j0 ∈ c. Conversely, if
  y = [r] ∖ {j0} with j0 ∈ c, then z is false. Adding y_{j0} gives y = [r] ⊇ c, value 1. Some a_i is addable, since
  k < m, and adding any a_i gives |a| = k+1 and value [|y| ≥ t] = [r − 1 ≥ t] = 1, because t = ⌊r/2⌋ ≤ r − 1 for r ≥ 2.
  This is type 2.
- |a| = k−1: z is false. Adding a y_j keeps |a| < k and value 0, so maximality forces y = [r]. Then adding any a_i gives
  |a| = k and value [[r] ⊇ code(·)] = 1. This is type 3. (k ≥ 1 holds for m ≥ 2.)
- |a| ≤ k−2: adding any a_i (one exists) gives |a| ≤ k−1, value 0, so z is not maximal. ∎

Note: for m ≥ 3, p ≥ 5 > C(3, 1), so r ≥ 4 and t ≥ 2 (type 1 is nonempty, and t ≤ r − 1); also k ≥ 1 and k + 1 < m.

**Corollary (CXps of 1^n).** Writing N = (A, Y) with A = [m] ∖ a and Y = [r] ∖ y, PI(G_m^d) consists of
1. |A| = m−k−1 and |Y| = r−t+1;
2. |A| = m−k and Y = {j0} with j0 ∈ code(L([m] ∖ A));
3. |A| = m−k+1 and Y = ∅.

Hence |PI(G_m^d)| = C(m, k+1)·C(r, t−1) + C(m, k)·t + C(m, k−1). (Checked against the computed counts for m = 3..12 in
results/gm_cxp_check.csv, and m = 3..16 in results/gm_dual_pi0.csv; e.g. m = 8: 840 + 210 + 56 = 1106.)

## 2. Proposition E (CXp family: polynomial for every order)

**Proposition E.** For every m ≥ 3 and every order π of the n variables, B_π(χ(PI(G_m^d))) = O(n · m³ log m) = poly(n). The
same holds for Z_π(PI(G_m^d)), with the same bound.

*Proof.* By the Corollary, χ := χ(PI(G_m^d)) depends on A only through s(A) := min(|A|, m−k+2) and L([m] ∖ A) =
L([m]) − L(A) mod p, and on Y arbitrarily: types 1 and 3 use only s(A) and Y, type 2 uses s(A), L(A) mod p and Y, and
s(A) = m−k+2 means |A| ≥ m−k+2, where χ = 0. For a read part P and unread part P′ of the a-block, L(A) = L(A_P) + L(A_{P′})
mod p and s(A) = min(s(A_P) + |A_{P′}|, m−k+2). So after any prefix of π fixing A_P and Y_Q, the subfunction is determined
by the triple (s(A_P), L(A_P) mod p, Y_Q). The triple takes at most (m−k+3) · p · 2^{q_i} values, where q_i is the number of
y-variables among π_1, …, π_{i−1}.

Every node of the reduced OBDD labelled π_i represents a subfunction χ|_ρ for an assignment ρ to π_1, …, π_{i−1} (variables
skipped on a root-to-node path do not affect it), and distinct nodes represent distinct functions. So level i has at most
(m−k+3) · p · 2^r nodes. As in proofs/coudert-b.md Proposition D, minimality of r gives 2^r < 2rp and r = O(log m). So each
level has O(m · m · m log m) = O(m³ log m) nodes and B_π(χ) ≤ n · (m−k+3) · 2rp² + 2 = O(n · m³ log m) = poly(n).

For the ZDD: a ZDD node labelled π_i represents the restriction χ|_ρ for the assignment ρ to π_1..π_{i−1} along any path
reaching it (skipped variables read as 0), viewed as a family on π_i..π_n. Distinct nodes at level i represent distinct
families. So level i has at most (m−k+3)·p·2^{q_i} ZDD nodes, and Z_π(PI(G_m^d)) obeys the same bound n·(m−k+3)·2rp² + 2.
(Alternatively, Z_π(F) ≤ n·B_π(χ_F) + 2: map a ZDD node at level i to the pair (OBDD node of the same function, i).) ∎

Under π0 = (a_1..a_m, y_1..y_r) the bound is better: in the a-block O(m · p) nodes per level, and at the cut the residual
functions of Y are [|Y| = r−t+1], [Y = ∅], and the p functions [Y is a singleton inside code(ℓ)]. Total O(m²p + pr + r²) =
O(m³).

## 3. Corollary (abductive vs contrastive separation)

For m ≥ 16 and the single positive instance x = 1^n of the monotone classifier G_m (OBDD poly(n) under every order,
Proposition D):
- the family of its **abductive** explanations (sufficient reasons, AXps) = PI(G_m) has OBDD and ZDD size
  ≥ C(⌊m/3⌋, ⌊m/6⌋) = 2^{Ω(n)} under **every** order (docs/xai.md Corollary 1);
- the family of its **contrastive** explanations (CXps) = PI(G_m^d) has OBDD and ZDD size poly(n) under **every** order
  (Proposition E).

Both families are exponentially large as sets (|PI(G_m)| ≥ 2^{Ω(n)}/n by the footnote-6 bound; |PI(G_m^d)| ≥ C(m, k+1)).
So the gap is in compressibility, not in cardinality. Since CXps and AXps of x are minimal hitting sets of each other,
this also shows (m ≥ 16): **taking minimal transversals (dualization) can blow up a ZDD exponentially under every order,
even when the input family has a poly-size ZDD under every order and comes with a poly-size OBDD of the monotone function it
generates.** (Input: PI(G_m^d), poly ZDD for every order. Output: PI(G_m) = Tr(PI(G_m^d)), exponential ZDD for every order.)
Here "the monotone function it generates" is the upward closure of PI(G_m^d), i.e. G_m^d. B_π(G_m^d) = B_π(G_m) for every π,
because complementing all inputs and the output preserves reduced OBDD size, so it is poly(n) for every order by
Proposition D. The hitting-set function of the input, ∧_{N∈PI(G_m^d)} ∨_{i∈N} x_i = G_m, is poly for every order as well.

## 4. Evidence (not proof)

`experiments/check_cxp_gm.py` (seed 1) → `results/gm_cxp_check.csv`, m = 3..12:
- χ(PI(G_m^d)) computed from G_m with the Hayase identity equals the explicit three-type characterisation (all True);
- the closed-form count matches;
- under π0, 4 structured orders and 10 random orders, every level obeys the Proposition E bound (m−k+3)·p·2^{q_i}, with
  maximum ratio 0.57 (m = 12).

## 5. Remarks

1. The dualization statement in §3 is about ZDD **size**. It does not contradict output-sensitive dualization algorithms
   (Fredman–Khachiyan 1996: time N^{o(log N)} with N = |H| + |Tr(H)| given explicitly; whether an output-polynomial algorithm
   exists is open, as Toda–Minato note on p. 1). Those bounds are relative to explicit input and output sizes, and here both
   families are exponentially large explicitly (|PI(G_m^d)| ≥ C(m, k+1)). Nor does it rule out an algorithm running in time
   poly(Z(H), Z(Tr H)); on this instance any such algorithm is exponential only because its output is.
2. Toda–Minato's BDD-based dualization (JSAI 2013, §3 steps 2–3: Alg. 1 HIT, then Alg. 2 MIN, all in one order σ) maps the
   ZDD p of H to the BDD q = HIT(p) of all hitting sets, then to the ZDD MIN(q) of Tr(H). With H = PI(G_m^d), p has poly(n)
   size for every σ (Proposition E). The returned q is exactly BDD_σ(G_m), since the hitting sets of PI(G_m^d) are the
   supersets of Tr(PI(G_m^d)) = PI(G_m); it is poly for every σ (Proposition D). For m ≥ 16 the output MIN(q) =
   ZDD_σ(PI(G_m)) is 2^{Ω(n)} for every σ. So the ZDD→ZDD part of the pipeline has polynomial input and exponential output.
   This settles the case left open in docs/xai.md §3. (Not claimed: a bound on N(p) of their Thm 1, i.e. on HIT(p′) for all
   sub-ZDDs p′. HIT(LO(p′)) is a cofactor, but HIT(HI(p′)) need not be. Numerically N(p) = B_σ(G_m) for m ≤ 11 under 5
   orders, by the reviewer's simulation; evidence only. The explicit-input steps 1 and 4 are exponential trivially, because
   |H| ≥ C(m, k+1).)
3. Prior work (checked 2026-12-18, docs/lit-novelty.md §11). Without the poly-OBDD clause the blow-up is **known**:
   Nakamura–Nishino–Denzumi, ISAAC 2024 (LIPIcs 322:52, arXiv:2403.05074), Thm 12: the rows and columns of an m×m grid
   have a poly ZDD for every order, while their minimal hitting sets (the permutation matrices) need 2^{Ω(m)}/m ZDD nodes for
   every order. Only the strengthening of §3 (the generated monotone function, equivalently its dual, also has poly OBDD for
   every order) is not found; it is equivalent to the G_m result itself. Credit Thm 12 for the blow-up and claim only the
   strengthening.
4. Reviewer's side observation (curiosity, not a claim): Z_{π0}(PI(G_m^d)) = B_{π0}(G_m) exactly for m = 3..13; this identity
   fails for random monotone functions.
