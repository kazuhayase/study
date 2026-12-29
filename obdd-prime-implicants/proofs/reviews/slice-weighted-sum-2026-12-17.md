# Review (round 2): proofs/slice-weighted-sum.md (fixed text after the 2026-12-16 review)

Reviewer: proof-critic, working in a fresh context. It did not write the proof or the first review. Date: 2026-12-17.
Saved verbatim by the main session. The reviewer's check scripts were copied to `experiments/`
(`gm_params.py`, `check_gm_lemma3_arith.py`, `check_gm_lemma3_exhaustive.py`). The main session
independently re-derived the table in issue C.2.

## Verdict: **accept with fixes (minor / presentation only)**

The reviewer re-derived the whole argument from scratch and found **no mathematical error**. None of
the remaining issues affects correctness. The claim holds as stated under the agreed formulation:
- **Q-same is refuted.** Fix π0. Then OBDD_{π0}(G_m) = O(m³), while OBDD_{π0}(χPI) ≥ C(m,k+1)/p = 2^{m−O(log m)}.
- **Q-best is refuted.** min_π OBDD_π(G_m) = O(m³), while OBDD_σ(χPI) ≥ C(⌊m/3⌋,⌊m/6⌋) for **every** σ and every m ≥ 16.
- **Allowing n in the bound does not help.** n = m + r with r = O(log m), so poly(n, OBDD(f)) = poly(m), against a lower bound of 2^{m/3−O(log m)} = 2^{Ω(n)}.

## A. Status of the first-review issues

| # (first review) | Issue | Verdict | Notes |
|---|---|---|---|
| 1 | Explicit m₀ in Lemma 3 | resolved (nit) | m ≥ 16 with an analytic tail for m ≥ 29: (h−1)(\|B\|−1−h) ≥ (m/3−1/2)(m/3−3) ≥ 2m−2 ≥ p−1 (holds even at m = 28). Numerically the pair holds for 16 ≤ m ≤ 30000 and fails for m ≤ 15. Nit: "both fail for m ≤ 15" is inaccurate; for m = 10..15 only the Δ≠0 one fails (issue C.4). |
| 2 | Dias da Silva–Hamidoune citation | resolved | Correct statement and hypotheses; recorded in notes.md. Applications use sets of distinct nonzero residues of size ≥ 9 for m ≥ 16. |
| 3 | Typo in the Δ≠0 case | resolved | |
| 4 | \|B\|>\|A\|, b′≠b, representative of b′, i∉β | resolved | |
| 5 | "width at the cut" terminology | partially resolved | (ii) fixed; the small-m evidence line still says "cut width", and "p+3" is wrong at m = 3 (issue C.5). |
| 6 | One-line proof of Lemma 2 | resolved | Could add: the redirected diagram may be unreduced; reducing only shrinks it. |
| 7 | Lemma 1 hypotheses | mostly resolved | "(in fact t ≥ 2)" unjustified (issue C.3). |
| 8 | PRIME-POSITIVE corollary is size-only | resolved | |
| 9 | Exponent constant | resolved | |
| §1 | Source for BDD/ZDD O(n) factor | not resolved | issue C.1 |
| §4 | Cite weighted-sum function | resolved | Savický–Žák, TCS 238 (2000). |
| §5 | Commit check scripts | not resolved | issue C.2 |

No fix introduced a new mathematical problem.

## B. Independent re-check from scratch (summary)

1. **Answers Q.** PI(f) on the same n = m + r variables, r = O(log m). Q-same needs one bad order per n (π0); Q-best needs "∃π small f, ∀σ large χPI" — given by (i) + Lemmas 2, 3.
2. **Monotonicity.** Case-by-case pointwise ≥ when raising an a-bit (code words have weight t). Brute-force monotone for m = 3..10 (own numpy code).
3. **PI identity** χPI(x) = f(x) ∧ ⋀_{x_i=1} ¬f(x−e_i) for monotone f: correct; spot-checked against full-subset definition.
4. **Upper bound (i).** ≤ (k+1)p + 2 states per a-level → O(m³); y-block O(r(p+t)). Independent π0 sizes 19, 29, 45, 64, 107, 144, 185, 236 (m = 3..10) match results/family_gm.csv; m = 20: 1827 < m³.
5. **(ii) at π0.** For |a| = k+1, χPI = [|y| = t] ∧ y ∉ C_a, |C_a| = k+1 (p > m); C_a determines T; ≤ p vectors share a T. Cut counts 8, 11, 19, 24, 48, 69, 139, 223, 477 (m = 3..11) match.
6. **Lemma 1.** All four weight cases verified by hand; brute force for every ℓ, m = 3..10.
7. **Lemma 2.** Correct. Random interleaved σ (m = 3..10): OBDD_σ(χPI) ≥ max_ℓ OBDD_{σ|a}(R_ℓ) always (e.g. m = 10: (1180,132), (1105,132), (1201,126)).
8. **Lemma 3, attacked.** Node counting valid (deeper nodes / sinks fine). Δ = 0 and Δ ≠ 0 cases correct incl. boundary residues b′ ∈ {0} ∪ (m, p−1]. Function level, exhaustive over all A: #distinct R_α = C(s,w) for m = 16 (all ℓ), 17 (ℓ ∈ {0,5,18}), 18 (ℓ ∈ {0,7}), and also m = 12..15 (ℓ = 0) — so m ≥ 16 is an artifact of the sufficient arithmetic condition (evidence only). Constants: C(s,⌊s/2⌋) ≥ 2^s/(s+1), s ≥ m/3 − 1. Exact min-order OBDD(R_0) via Friedman–Supowit DP: 9, 13, 16, 30, 40, 70, 119, 187, 287 (m = 4..12).
9. **BDD vs ZDD.** Transfer valid but unsourced; Lemmas 2 and 3 go through directly for ZDDs.
10. **Literature (cheap).** No prior statement of this separation found in two quick searches. Nakamura–Nishino–Denzumi 2024 Thm 11 remains closest (non-upward-closed). Rauzy 1993, Nikolskaia 2001 unchecked. Folklore cannot be ruled out.

## C. Issues, ranked (no fatal or major issues)

1. **(minor) ZDD transfer unsourced** (l. 101). Fix (b, preferred): remark that the lower bound holds verbatim for ZDDs — Lemma 2: redirect y-edges to the y*-child; an edge skipping y_i with y*_i = 1 goes to ⊥. Lemma 3: R_α is determined by the node reached, since skipped B-variables above it must be 0.
2. **(minor) Reproducibility of 16 ≤ m ≤ 28** (l. 95–96). Replace appeal to scratch runs with an explicit table; optionally commit the check script.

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

3. **(minor) Justify t ≥ 2** (l. 59): m ≥ 3 gives p ≥ 5 > C(3,1), so r ≥ 4. Only t ≥ 1 is used.
4. **(presentation) Wording of m ≥ 16** (l. 95): for m ≤ 15 the Δ≠0 condition fails (Δ=0 holds for 10 ≤ m ≤ 15); this only limits the proof. Add "(m ≥ 16)" to the headline claim.
5. **(presentation) Small-m evidence line** (l. 115): drop "cut width"; f counts are 6, 8, 10, 10, 14, 14, 14, 14, 16 (≤ p+3; m = 3 gives p+1).
6. **(presentation) Status/label inconsistent** (l. 3–5, l. 99): update status to reviewed (round 2) and drop "(draft)".
7. **(presentation) Symbol s used twice** (l. 46 vs Lemma 3): rename the one at l. 46.
8. **(presentation) Slice trick uncited** (l. 28): cite Berkowitz 1982 (Toronto tech. report) / Wegener's book; note this is a three-level variant.
9. **(presentation) "Remaining points" stale** (l. 121–122): Rauzy 2001 and Puhr-Westerheide 2004 screened; Rauzy 1993 and Nikolskaia 2001 still unchecked.
10. **(presentation, outside proof file) Stale "UNVERIFIED" banners** in experiments/README.md, family_gm.py, results/family_gm.csv: reword to "data only; correctness proved in proofs/slice-weighted-sum.md".

## D. Reproducibility

Reviewer scripts (independent of family_gm.py/obddpi.py, numpy only). Committed:
`experiments/gm_params.py`, `experiments/check_gm_lemma3_arith.py`,
`experiments/check_gm_lemma3_exhaustive.py`. Not committed (scratch): brute-force monotonicity/PI/Lemma 1/Lemma 2,
min-order DP, cut counts. All small-m results are evidence, not proof.

Sources (literature check): Hayase, RIMS Kôkyûroku 950 (1996); Hayase–Imai, Theory Comput. Syst. 31
(1998); Nakamura–Nishino–Denzumi, arXiv:2403.05074.
