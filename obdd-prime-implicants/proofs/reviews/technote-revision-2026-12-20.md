# Review: docs/technote/note.html, expository revision of 20 December 2026

Reviewer: proof-critic (fresh context; did not write the note or the revision).
Date: 2026-12-20.
Scope: every new or changed statement in the diff against the version reviewed in
`proofs/reviews/technote-2026-12-18.md`; all m = 4 examples; the ratio column of §8; the six figures
produced by `docs/technote/make_figs.py`.

## Verdict: **accept with fixes**

No mathematical error was found in the new material. All m = 4 numbers are correct (brute force over
all 2^8 points). The proof chain of Theorem A and the Lemma 3 existence computations are correct. One
new sentence in §8 compares the data with the wrong proven rate (finding 1). Everything else is wording.

Must fix: 1. Recommended: 2–4. Optional: 5–9.

## What was checked and found correct

Brute force (scratch script, all points of {0,1}^n for m = 3, 4, 5, using the lexicographic `code`)
gave these results.

- **Parameters for m = 4:** k = 2, p = 5, r = 4 (C(3,1) = 3 < 5 ≤ C(4,2) = 6), t = 2,
  code(0..4) = 1100, 1010, 1001, 0110, 0101, n = 8. L(1110) = 6 ≡ 1.
  `experiments/family_gm.py` uses the same lexicographic code
  (`itertools.combinations(range(r), t)`), so Table 5 is consistent with the "for definiteness" choice.
- **Table 1:** all four L(a) values, all twelve entries j ↦ code(L(a) − j), and all four PI y-lists match
  the enumeration. The four C_a are pairwise distinct. 0011 is never excluded.
- **T_a example:** T_{123} = {0, 4, 3}. v = 1 recovers {1,2,3}. v = 2 gives {2,3,4}, whose L is 4 ≠ 2.
- **Table 2:** ι values 2, 3, 4, 0 are correct. The enumeration gives R = 1 exactly on {1,2,4}, {2,3,4}
  and {1,3}. Among the 2-subsets only {1,3} has L = 4.
- **Figure 3:** the six (L, codeword) annotations are correct:
  {1,2}: 3/0110, {1,3}: 4/0101, {1,4}: 0/1100, {2,3}: 0/1100, {2,4}: 1/1010, {3,4}: 2/1001.
- **Table 4:** the three examples are maximal false points, verified by enumeration. (1100, 1011) has
  L = 3, code 0110, and j_0 = 2 ∈ code. G_4 has 32 maximal false points, which equals |PI(G_4^d)| in
  Table 5.
- **Figure 4:** the state automaton gives level sizes 1, 2, 4, 8 at a1..a4, each ≤ (k+1)p + 2 = 17. The
  cut has exactly 8 = p + 3 distinct subfunctions of y; the enumeration over all a confirms 8. I traced
  every edge out of level a4 in the rendered figure against the transition (w, L) → (w+1, L+j), and
  each one ends at the correct box.
- **Figure 5:** [y ≥ code(0)] = [y ≥ 1100] = y1 ∧ y2.
- **Table 5 for m = 3, 4, 5** (independent reduced-OBDD count under π0, terminals counted):
  - m = 3: 19 / 32 / 27, |PI| = 16 / 19.
  - m = 4: 29 / 44 / 39, |PI| = 19 / 32.
  - m = 5: 45 / 87 / 60, |PI| = 85 / 75.

  All match.
- **Ratio column:** all 14 values round correctly (e.g. 45125/880 = 51.28, 25657/751 = 34.16). The step
  factors from m = 12 to 16 are 1.45, 1.41, 1.72 and 1.50, so "about 1.4–1.7" is right.
- **Table 3:** all entries were recomputed and match. h(|U| − h) − (h−1)(|U|−1−h) = |U| − 1 holds
  identically. The m ≥ 29 bounds h − 1 ≥ m/3 − 1/2, |U| − 1 − h ≥ m/3 − 3 and w ≥ m/6 − 5/6 were
  checked for 29 ≤ m < 3000. The inequality (m/3 − 1/2)(m/3 − 3) ≥ 2m − 2 was checked for
  29 ≤ m < 10^5, and it also follows analytically: the difference is 5.1 at m = 29 and increasing for
  m > 14.25.
- **§4 count:**
  - The (k+1)p pairs plus 2 capped states are a valid state set.
  - The cut functions are 0, 1, [|y| ≥ t] and p distinct conjunctions, so p + 3.
  - The conjunctions take ≤ pt ≤ pr nodes and the threshold O(rt) = O(r²) nodes.
  - B_{π0} = O(m²p + pr + r²) = O(m³) with p < 2m and r = O(log m).
- **§5.1:**
  - The derivation of C_a = {code(L(a − e_j))} is correct.
  - The k+1 residues are distinct (p > m), and C_a determines T_a (code is injective).
  - Given T_a and v, supp(a) is determined, so ≤ p vectors share a set.
  - This gives ≥ C(m, k+1)/p subfunctions. Nothing here needs m ≥ 16.
- **Lemma 1 for all m ≥ 3:** the proof uses only k ≥ 1, t ≥ 1, p > m and injectivity of code, all valid
  for m ≥ 3.
- **Lemma 3 Δ = 0:** ι(α, β) = ι(α', β) = i, and the existence condition h(|U| − h) ≥ p − 1 is exactly
  the tool's bound with X = U.
- **Lemma 3 Δ ≠ 0:**
  - ι(α, β) = b and ι(α', β) = b + Δ = b'.
  - |X| = |U| − 2 if b' ∈ U, otherwise |U| − 1.
  - h'|X| − h'² + 1 is increasing in |X| for h' ≥ 1, and h' = k − w ≥ 1 throughout m ≥ 16.
  - Substituting |X| = |U| − 2 gives (h−1)(|U|−1−h) + 1.
- **Theorem A proof chain:** Lemma 2, then Lemma 3 (which uses Lemma 1), then C(s, ⌊s/2⌋) ≥ 2^s/(s+1),
  then n = m + O(log m). Quantifiers are correct: σ is arbitrary, so the bound holds for the minimum.
- **Min definition:** Min(f^{-1}(1)) = PI(f) for monotone f. Correct.
- **Bertrand:** the smallest prime above m is < 2m for m ≥ 2. Correct.
- **Figures and make_figs.py:** the committed SVGs are byte-identical to a fresh run of make_figs.py.
  - Fig. 1: true points and the two minimal true points are correct.
  - Fig. 2(a): the ZDD of {{1,2},{3}} under order 1, 2, 3 is correct. x2 is skipped on the 0-branch
    of x1. The x2 and x3 nodes are not merged because their labels differ. The node labels
    (∅, 1), ({1}, 2), (∅, 3) are correct, and 3 ≤ 2 + 1.
  - Fig. 2(b): matches Lemma C.
  - Fig. 6: (a) redirects to the y*-child (y*_j = 1, so the 1-child); (b) redirects an edge skipping
    y_i with y*_i = 1 to the 0-terminal. This matches Lemma 2's proof.

## Findings

### 1. [misleading comparison] §8, caption of Table 5: "faster than the proven rate 2^{1/3} ≈ 1.26"

Table 5 is under the single order π0. For π0 the note proves a much faster rate in §5.1: at least
C(m, k+1)/p distinct subfunctions, i.e. 2^{m − O(log m)}, about a factor 2 per step. The rate 2^{1/3}
is the rate of the *every-order* bound C(⌊m/3⌋, ⌊m/6⌋) of Theorem A, which does not concern π0.
The data are therefore *slower* than the proven π0 rate, not faster. The ratio column also divides by
B_{π0}(G_m) = Θ(poly), which slows its growth further. For comparison:

- B_{π0}(χPI(G_m)) alone grows about 1.86× per step from m = 12 to 16 (3761 → 45125).
- The §5.1 lower bound C(m, k+1)/p grows about 1.82× per step over the same range (61 → 673).

As written, a reader is invited to conclude that the proof is far from tight under π0, which is the
opposite of the truth.

Fix: replace the sentence with, e.g.,

> From m = 12 to m = 16 the ratio grows by a factor of about 1.4–1.7 per step. Under π0, §5.1 gives at
> least C(m,k+1)/p subfunctions, about a factor 2 per step (B_{π0}(χPI(G_m)) itself grows about 1.9× per
> step here). The every-order bound of Theorem A has the weaker rate 2^{1/3} ≈ 1.26, which is not
> optimised.

Alternatively, drop the comparison.

### 2. [gap made visible] §5.1, first paragraph: points with |y| > t

The new text says "A true point (a, y) with |y| = t is minimal iff …". The displayed formula
1[|y| = t] ∧ … also asserts that no point with |y| > t is a prime implicant, and that is never argued.
It is trivial, but the rewritten paragraph now argues every other case.

Fix: add "If |y| > t, removing a y-bit keeps |y| ≥ t, so the point is not minimal."

### 3. [imprecise] §4, "(the final value is then 1[|y| ≥ t] or 1, whatever the remaining a-bits)"

This can be read as "independent of the remaining a-bits". That is false for the state w = k+1: the
value is 1 if a further a-bit is set and 1[|y| ≥ t] otherwise.

Fix: "(the final value is then 1[|y| ≥ t] or 1, according to whether a further a-bit is 1; L no longer
matters)".

### 4. [wording] §5.2, after Lemma 1: "it agrees with the column of 0101 in Table 1"

Table 1 has no column per y. 0101 appears in the PI lists of the rows {1,2,4} and {2,3,4}.

Fix: "it agrees with Table 1, where 0101 occurs exactly in the rows {1,2,4} and {2,3,4}".

### 5. [nit] Lemma 3, case Δ ≠ 0: "(|X| = |U| − 1 when b' ∉ U, e.g. b' = 0 or b' > m)"

Since b' ∉ A by the choice of b, b' ∉ U holds exactly when b' ∉ [m]. Replace "e.g." with "i.e.".

### 6. [nit] §3, slice-function paragraph: "the y-parts of the prime implicants above a"

"Above a" suggests a' ≥ a. Meant: "the prime implicants whose a-part is a".

### 7. [nit] Figure 6 is never cited in the text

Lemma 2's proof could end with "(Fig. 6)", as Figs. 1–5 are cited.

### 8. [nit] §1, "Fig. 3 there shows that the 1-branch is meant"

This refers to Coudert's Fig. 3, and the note now has its own Figure 3. Write "Coudert's Fig. 3" to
avoid confusion.

### 9. [nit] Figure 4 caption

It could add that the a4 row shows the 8 states before a4 is read, while the 12 states after it are
merged into the p + 3 = 8 boxes. Otherwise a reader comparing with "at most (k+1)p + 2 per level" may
look for a 12-node row. The figure itself is correct.

## Not an issue (checked)

- **Status box, "the statements are unchanged":** true. code became a fixed choice "for definiteness"
  with "any such map works" kept, and all lemma and theorem statements are textually unchanged up to
  notation (1[·] for [·]).
- **"Only addition is used; primality matters only for the additive tool":** correct. Injectivity of
  j ↦ j mod p needs only p > m.
- **Table renumbering (Tables 1–5):** all internal references point to the right tables. Lemma 3 cites
  Table 3 and §8 is Table 5.
