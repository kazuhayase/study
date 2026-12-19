# Review of Proposition D, §5 of proofs/coudert-b.md (proof-critic, fresh context, 2026-12-18)

Reviewer: a second proof-critic sub-agent (neither wrote Proposition D's text nor reviewed §1–§4). Recorded in substance by
the main session.

**Verdict: accept with fixes** (presentation, plus one minor gap where a standard step was unstated). No mathematical error;
the per-level bound and O(n·m³ log m) = poly(n) hold for every order π and every m ≥ 3.

## Checked
1. G_m = H(c(a), L(a), y), c(a) = min(|a|, k+2); after any prefix fixing a_P, y_Q the subfunction is determined by
   (c(a_P), L(a_P) mod p, y_Q), whatever the interleaving; counts k+3, p, 2^{q_i}.
2. Arithmetic: r minimal with C(r, ⌊r/2⌋) ≥ p (as in the construction and gm_params), central binomial ≥ 2^N/(N+1), so
   2^r < 2rp; edge cases m = 3 (p = 5, r = 4) and m = 16 (p = 17, r = 6); checked for all m = 3..20000 (in fact 2^r < rp).
   Optional tightening via 2^N/√(2N) not needed.
3. n = Θ(m), total O(n⁴ log n).
4. The Corollary and Theorem B(ii)'s original form do not depend on D; only Remark 1's conditional part did.

## Computation (evidence only)
experiments/check_propd_orders.py (independent numpy truth table, seed 1; agrees exactly with obddpi.size where both computed)
and experiments/check_propd_climb.py (swap hill-climb): m = 3..16, random + 9 structured orders, 0 violations of
nodes ≤ min((k+3)·p·2^{q_i}, 2^i); worst sizes 178, 543, 1382, 2910, 5680, 8375 (m = 6..16); hill-climb 181, 631, 1736, 3467
(m = 6..12).

## Issues (all applied 2026-12-18)
1. [presentation] "both are additive" false for the capped weight → exact composition rules written.
2. [gap, minor] link from #subfunctions after a prefix to #nodes per level → sentence added.
3. [presentation] H written explicitly.
4. [presentation] final count and n-dependence explicit (r = O(log m), O(n⁴ log n), every m ≥ 3).
5. [presentation] status line / Remark 1 sentence count; exponent caveat in "strongest possible".
6. [optional] after review: remove the conditional, upgrade Theorem B(ii), add the "max_π B_π" Corollary line → done.
7. [presentation] numerical evidence made reproducible → reviewer's scripts committed under experiments/.
