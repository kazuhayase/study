# Review: proofs/slice-weighted-sum.md (draft of 2026-12-16)

Reviewer: proof-critic (fresh context; did not write the proof). Date: 2026-12-16.

**Verdict: accept with fixes.** I found no mathematical error. The statement answers both Q-same
and Q-best negatively, with an exponential gap in n. The fixes below are about missing explicit
constants, one typo, citations, and exposition. None of them changes the claim. Once they are made,
the status can move to `reviewed`.

## 1. Does the statement answer Q?

- f = G_m is monotone (checked below). PI(f) = Min f^{-1}(1) uses the same n = m + r variables, with
  r = log2 p + O(log log p) = O(log m). So n = m + O(log m), and Θ(m) = Θ(n).
- **Q-same** (one bad order π per n is enough): (i) + (ii) give OBDD_{π0}(G_m) = O(m^3) = O(n^3)
  and OBDD_{π0}(χPI) ≥ C(m,k+1)/p = 2^{n−O(log n)}.
- **Q-best**: (iii) gives OBDD_σ(χPI(G_m)) ≥ C(⌊m/3⌋, ⌊m/6⌋) = 2^{n/3 − O(log n)} for **every**
  order σ of all n variables, including orders that interleave a and y. Together with
  min_π OBDD_π(G_m) ≤ O(n^3), any polynomial P has P(min_π OBDD_π(G_m)) ≤ poly(n) <
  min_σ OBDD_σ(χPI) for large m. The quantifiers are right: the lower bound is "for all σ", the
  upper bound is "there exists π0", and the parameter is n, not √n.
- The family covers only n ∈ {m + r(m)}. That is enough to refute a polynomial bound, and dummy
  variables could pad it to every n anyway.
- **ZDD**: the transfer via the O(n)-factor relation between BDD and ZDD sizes is fine. Give a
  precise source for that relation (e.g. Knuth, TAOCP 4A, §7.1.4) instead of only asserting it.

## 2. Step-by-step check

- **Monotonicity of G_m.** Correct. Within each weight case G is monotone in y. Raising an a-bit
  goes 0 → [y ≥ code] → [|y| ≥ t] → 1, and each step is pointwise ≥ because every code word has
  weight exactly t. Monotone in every coordinate implies monotone. Verified by brute force for
  m = 3..12.
- **Identity** χPI(f)(x) = f(x) ∧ ⋀_{i: x_i=1} ¬f(x−e_i) for monotone f: correct. A true point is
  minimal iff every one-bit decrease is false; monotonicity lets single-bit decreases suffice.
- **(i) Upper bound O(m^3).** Correct.
  - a-block states: (weight ≤ k, L mod p), plus "weight = k+1" and "weight ≥ k+2". That is at most
    (k+1)p + 2 per level over m levels, so O(m^2 p) = O(m^3).
  - y-block: at most p conjunctions of t literals (≤ r nodes each) plus one threshold (O(rt)).
  - Measured sizes under π0: 19, 29, 45, 64, 107, 144, 185, 236, 313, 386 for m = 3..12, all < m^3.
- **(ii) Counting.** Correct.
  - For |a| = k+1, adding the y-bit conjuncts forces |y| = t. On weight-t vectors,
    y ≥ code(·) ⟺ y = code(·). So χPI(a,·) = [|y| = t] ∧ y ∉ C_a.
  - |C_a| = k+1 because j ↦ L(a) − j is injective mod p (since p > m) and code is injective.
  - The subfunction determines C_a, which determines T. Given T, each choice of s = L(a) determines
    supp(a) = s − T, so at most p vectors a share a subfunction. Hence ≥ C(m,k+1)/p distinct nodes.
  - Brute-force counts of distinct subfunctions at the cut (8, 11, 19, 24, 48, 69, 139, 223, 477,
    807 for m = 3..12) agree with the draft's numbers and exceed the bound.
- **Lemma 1.** Correct in all four weight cases. Independently verified for every ℓ ∈ Z_p and
  m = 3..12.
  - The |a| ≥ k+2 case needs t ≥ 1. This holds since p ≥ 5 forces r ≥ 4, so t ≥ 2. State it.
  - When ι(a) = 0 or ι(a) ∈ (m, p−1], the index is outside supp(a), so R = 1. The formula already
    covers this; no problem.
- **Lemma 2.** Correct, including interleaved σ.
  - Proof: in the σ-OBDD, redirect every edge into a y_i-node to that node's y*_i-child. The result
    is an OBDD for σ|a computing R with no more nodes. The reduced OBDD is the minimum for that
    order.
  - Sanity check for m = 9, 10, 11 with random fully interleaved σ: OBDD_σ(χPI) (700–2500) ≥
    max_ℓ OBDD_{σ|a}(R_ℓ) (85–221) in every case.
- **Lemma 3.** Correct for every m ≥ 16. The details:
  - **Node counting** (draft's open point 3). Follow the path of each assignment to the first s
    variables of τ. The node reached computes exactly the subfunction R_α, whatever its level, and
    can be a sink. Distinct subfunctions therefore reach distinct nodes, so size ≥ #distinct R_α ≥
    C(s,w). Valid.
  - **Case Δ = 0.** Pick i ∈ α∖α' and β ⊆ B with |β| = h and L(β) ≡ i + ℓ − L_A(α). Then
    ι(α,β) = ι(α',β) = i ∈ A. Hence R(α,β) = 0 and R(α',β) = 1 (i ∉ α' and i ∉ β ⊆ B). Correct.
  - **Case Δ ≠ 0.** The map b ↦ b + Δ is injective on residues, so at most |A| images land in A.
    Since |B| = m − ⌊m/3⌋ > ⌊m/3⌋ = |A|, some b ∈ B has b' := (b + Δ mod p) ∉ A, and b' ≠ b. Then
    ι(α,β) = b ∈ β gives R(α,β) = 0. Also ι(α',β) = ι(α,β) + Δ = b'. Since b' ∉ A, b' ∉ γ and
    b' ≠ b, we get b' ∉ supp(α',β) and R(α',β) = 1. This holds whether b' ∈ B∖{b}, b' = 0, or
    b' ∈ (m, p−1]. Correct.
  - **Residue 0 and indices outside [m].** These cause no problem. X ⊆ [m] ⊂ {1..p−1} consists of
    distinct nonzero residues; X never needs to contain 0. Targets may be any residue, 0 included.
  - **Dias da Silva–Hamidoune.** The theorem is stated correctly; see issue 2 for the exact citation.
  - Checks:
    - The proof's case construction found a correct witness in every one of 400 random and
      structured (A, α, α', ℓ) samples per m, for m ∈ {12, 14, 15, 16, 18, 20, 24, 30, 36}.
    - It never produced a wrong witness. Below m = 16 the required subset sometimes does not
      exist, as predicted.
    - For m = 16, 17, 18 and **every** A, the needed subset sums cover all of Z_p in both cases.
    - At function level, for m = 16, 18, 20 and random τ, ℓ: #distinct R_α equals C(s,w) exactly.
- **Small-m evidence.** I independently recomputed the exact min-order OBDD(R_0) with a
  subset-order DP: 9, 13, 16, 30, 40, 70, 119 for m = 4..10. This matches the draft. As always,
  small-m data is evidence, not proof.

## 3. Issues, ranked by severity

No critical or major issues.

1. **(Moderate) m₀ in Lemma 3 is not given, and the inequality is only shown for m = 30.** The
   proof says "for m large enough" and gives one example. Replace this with an explicit statement.
   - Both existence conditions,
     - h(|B|−h) ≥ p−1 and
     - (h−1)(|B|−1−h) ≥ p−1, with 1 ≤ h−1 ≤ |B|−2,

     hold for **all m ≥ 16** and fail for m ≤ 15. I checked this numerically for 16 ≤ m ≤ 20000.
   - Analytic bound for the tail:
     - h ≥ m/3 + 1/2,
     - h ≤ m/3 + 2,
     - |B| ≥ 2m/3, so |B| − 1 − h ≥ m/3 − 3,
     - p < 2m (Bertrand).

     Then (h−1)(|B|−1−h) ≥ (m/3 − 1/2)(m/3 − 3) ≥ 2m whenever m² − 28.5m + 13.5 ≥ 0, i.e. m ≥ 29.
     The Δ = 0 condition is weaker. So: analytic proof for m ≥ 29, finite check for 16 ≤ m ≤ 28.
2. **(Moderate, citation) Pin down the additive-combinatorics theorem.** J. A. Dias da Silva,
   Y. O. Hamidoune, "Cyclic spaces for Grassmann derivatives and additive theory", Bull. London
   Math. Soc. 26(2) (1994) 140–146.
   - Statement: for p prime, nonempty A ⊆ Z/pZ and integer h ≥ 1,
     |h^∧A| ≥ min{p, h|A| − h² + 1}, where h^∧A is the set of sums of h distinct elements of A.
     The original is stated for any field, with p replaced by the characteristic (∞ in char 0).
   - No hypothesis h ≤ |A| is needed: otherwise the right side is ≤ 0. In our use h ≤ |X| holds
     anyway.
   - Independent proof: Alon–Nathanson–Ruzsa, "The polynomial method and restricted sums of
     congruence classes", J. Number Theory 56 (1996) 404–417.
   - Per project rules, record this in docs/notes.md.
3. **(Minor) Typo in Case Δ ≠ 0.** "L(γ) ≡ b + ℓ − L_A(α) − b" should read L(γ) ≡ ℓ − L_A(α),
   equivalently L(β) ≡ b + ℓ − L_A(α). Also write ι(α',β) ≡ ι(α,β) + Δ explicitly, which is the
   step the case depends on.
4. **(Minor) Spell out the small facts Lemma 3 uses.**
   - |B| > |A| (m − ⌊m/3⌋ > ⌊m/3⌋).
   - b' ≠ b because Δ ≠ 0.
   - b' denotes the representative in {0..p−1}.
   - In Case Δ = 0, i ∉ β because β ⊆ B and i ∈ A.
5. **(Minor) Terminology in (ii).** The heading says "width at the cut", but the argument counts
   *all* distinct subfunctions after the a-block. That is not the Sieling–Wegener width, which
   requires dependence on the next variable. As a size lower bound it is correct; rename it
   "number of distinct subfunctions at the cut".
6. **(Minor) Lemma 2 is only called "standard".** Add the one-line proof from §2. It is short and
   settles the interleaving question.
7. **(Minor) Lemma 1 hypotheses.** State t ≥ 1 (indeed t ≥ 2 since p ≥ 5) and that |y*| = t exactly
   is what kills the y-bit removals.
8. **(Minor) The PRIME-POSITIVE corollary is weaker than it may sound.** Exponential time on G_m
   follows trivially from output size, and holds in every order, since the output is in the input's
   order. It says nothing about *output-sensitive* running time, i.e. DIFF blow-up relative to
   |input| + |output|. That is the other time question in Hayase–Imai and remains open. Per
   CLAUDE.md, keep the size and time questions separate.
9. **(Cosmetic) The constant 1/3 in the exponent is not optimised.** Choosing s = cm with c tuned
   against the subset-sum condition improves it. This is irrelevant to the claim.

## 4. Literature (brief check; not exhaustive, the Phase-0 scouts should continue)

- **Core lower bound is a known function on a slice.** On the slice |a| = k+1, R(a) =
  ¬a_{ι(a)} with ι(a) = Σ j a_j − ℓ mod p. This is a shifted, negated, slice-restricted version of
  the Savický–Žák **weighted sum function** WS_n(x) = x_{s(x)}, s(x) = Σ i x_i mod p (p the next
  prime after n). Source: P. Savický, S. Žák, "A read-once lower bound and a (1,+k)-hierarchy for
  branching programs", TCS 238 (2000) 347–362, which gives a read-once BP lower bound
  2^{n−O(√n)}.
  - Lemma 3 is therefore an all-orders OBDD bound for a slice variant of WS. Cite WS and
    Savický–Žák's technique (partial weighted sums equidistribute); their bound may even give a
    better exponent.
  - The new ingredient is the embedding. The monotone slice (Berkowitz-style slice functions), plus
    a y-block whose code words are blocked one per removable a-bit, makes χPI equal a WS-type
    function while f itself stays a modular counter.
- **Nakamura–Nishino–Denzumi** (arXiv:2403.05074, Thm 11) prove Min/Max blow-up for ZDDs using the
  permutation function on a family that is **not** upward-closed. Their paper does not mention
  monotone/upward-closed families, prime implicants, Coudert or Hayase, and does not use weighted
  sums for Min. They do use the HWB family for other operations. Related in spirit, but not this
  construction.
- **Lead to check:** the fault-tree literature on coherent (= monotone) structure functions and
  their minimal cutsets (= PI). Examples: Rauzy, "New algorithms for fault trees analysis" (1993);
  "Mathematical foundation of minimal cutsets", IEEE Trans. Reliability (2001). These compute
  minimal-cutset ZBDDs from BDDs. I did not find a stated separation there, but it is the most
  likely place for a prior example of exactly this kind (BDD of a coherent function vs ZBDD of its
  minimal cutsets).
- I found no prior paper with this construction (monotone slice + weighted-sum index applied to
  minimal true points / PI of a monotone function). This is a quick search, not a proof of novelty.

## 5. Reproducibility

The scripts were scratch files, not committed:
- common.py: builds G_m, computes PI and OBDD sizes.
- t1.py: monotonicity, Lemma 1, sizes under π0.
- t2.py: Lemma 3 inequalities for m ≤ 20000.
- t3.py: case-analysis witnesses on random and structured cases.
- t4.py: exhaustive subset-sum coverage for m = 16..18.
- t5.py: Lemma 2 check and function-level Lemma 3 check.
- t6.py: exact min-order OBDD of R_0.

They ran with numpy from experiments/.venv. If this evidence should be kept, move them to
experiments/.
