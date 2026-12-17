# experiments/

Phase 1 experiments for the obdd-prime-implicants project (see `../CLAUDE.md`,
`../docs/background.md`, `../docs/plan.md`).

## Setup

```bash
cd obdd-prime-implicants/experiments
uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python -r requirements.txt
source .venv/bin/activate
```

Backend: `dd.autoref` (pure-Python BDD package; no CUDD build required). `dd.cudd`
was not attempted -- autoref is fast enough for everything here (see timings
below), and the task instructions said not to sink time into getting CUDD
working.

## OBDD size convention (see `obddpi.py` module docstring for full detail)

`size(u)` = number of nodes of the REDUCED OBDD, INCLUDING the two terminal
nodes, regardless of whether both are reachable (a constant function has
size 2). `dd.autoref` uses CUDD-style COMPLEMENTED EDGES (one physical
terminal node, negation on edges), which do NOT match this convention
directly -- in particular, naively deduplicating nodes by `abs(node.node)`
UNDER-COUNTS whenever a subfunction `g` and its negation `NOT(g)` share one
physical node. `obddpi.py`'s `_internal_nodes` / `size` / `width_profile` /
`cut_width` correct for this by (a) using the SIGNED `node.node` id (which
already distinguishes a node from its negation) as the dedup key, and (b)
computing each node's TRUE low/high cofactors via `_actual_low`/`_actual_high`,
which XOR in the node's own `.negated` flag (dd's raw `node.low`/`node.high`
attributes do NOT do this automatically -- verified empirically, see the
module docstring and `test_complemented_edge_sharing_does_not_undercount` in
`test_obddpi.py`, a regression test for exactly this bug found during
development).

## Files

- `obddpi.py` -- the library (building monotone functions from DNF /
  predicates / truth tables / direct BDD construction; `chi_pi` via the
  Hayase identity; `size`, `width_profile`, `cut_width` (dd-based, with the
  complemented-edge correction above); `independent_size_from_truth_table`
  (independent cross-check, no dd); `pi_from_truth_table` / `pi_from_bdd`;
  `monotone_functions(n)` (exhaustive enumeration of all monotone Boolean
  functions on n variables via the standard Dedekind-number recursion);
  `is_monotone_predicate`; `git_commit_hash`.

- `test_obddpi.py` -- pytest suite. Exhaustively checks, for ALL monotone
  functions on n <= 4 variables and ALL n! orders, that (1) dd size of f ==
  independent size of f, (2) dd size of chi(PI(f)) == independent size of
  chi(PI(f)) (independent truth table derived from brute-force PI, not from
  the BDD), (3) PI extracted from the dd BDD == brute-force PI. Run:
  ```
  .venv/bin/python -m pytest test_obddpi.py -v -s
  ```
  All 4032 (f, order) checks at n=4 pass (0 failures), plus 3 (n=1), 12
  (n=2), 120 (n=3). ~1 second total.

- `ratio_summary.py` -- for ALL monotone functions and ALL orders at n =
  1..5 (exhaustive; 909,720 (f, order) pairs at n=5, ~5.8 minutes on this
  machine), computes max ratio and max absolute difference of
  size(chi(PI(f))) vs size(f) (same order for both), with argmax. Writes
  `../results/n4_n5_ratio_summary.{csv,json}`. Run:
  ```
  .venv/bin/python ratio_summary.py --min-n 1 --max-n 5
  ```
  n=6 (Dedekind number 7,828,354) is NOT attempted (far beyond "a few
  minutes").

- `is_mesh.py` -- Hayase 1996 example family f_k = NOT chi(IS(M_k)) on the
  k x k grid graph. Sanity-checks PI(f_k) == edge set for small k, then
  reports size(f_k) and size(chi(PI(f_k))) for k = 2..7 under row-major,
  column-major, one random order (seed 12345), and dd's sifting (Rudell's
  algorithm via `BDD.reorder()` with no argument), applied separately to
  f and to chi(PI(f)). Writes `../results/is_mesh.csv`. Run:
  ```
  .venv/bin/python is_mesh.py --min-k 2 --max-k 7 --try-k6
  ```
  k=8 (n=64) was attempted and did NOT finish within a 120s budget (killed;
  most likely the RANDOM order, which already blows up badly by k=7 --
  size_f=351145 at k=7 under the random seed used here -- rather than the
  row/col-major or sifted orders, which stay small). This is itself
  consistent with the paper's all-orders exponential lower bound for f_k,
  but is NOT independent proof of anything beyond k=7: it is evidence, not
  proof, about these specific small k.

- `family_gm.py` -- family G_m supplied by the main session. Monotonicity
  and the size bounds are proved in `proofs/slice-weighted-sum.md`
  (reviewed, round 2, 2026-12-17); this script's output is data only
  (small-m evidence, not proof). Checks this script performs (monotonicity checked by truth table for
  m=3..8; the direct BDD construction is cross-checked against an
  independent truth-table predicate for every m with n <= 16). Builds f =
  G_m DIRECTLY as a BDD via an automaton-to-BDD compiler (state space
  (k+1)*p + 2, independent of n -- NOT a truth table; truth tables are only
  used for the m <= ~8-10 checks). Reports size(f), size(chi(PI(f))), and
  the cutwidth of chi(PI(f)) right after the a-block vs. the predicted
  bound C(m, k+1)/p, under several orders. Writes `../results/family_gm.csv`.
  Run:
  ```
  .venv/bin/python family_gm.py --min-m 3 --max-m 20
  ```
  See the script's module docstring and the final report for timing /
  scaling notes (in particular: ALWAYS measure each (order, function) pair
  in a FRESH, single-function manager -- reordering one manager holding
  both f and chi(PI(f)) simultaneously was found during development to be
  drastically slower, and to reach a much worse local optimum under
  sifting, than keeping f and chi(PI(f)) in separate managers).

## General conventions followed by every script here

- Deterministic: any randomness uses a fixed `--seed` (default given in
  each script); the exhaustive scripts (`ratio_summary.py`, the m<=8
  monotonicity check in `family_gm.py`) use no randomness at all.
- CLI via `argparse`.
- Every results file has a metadata header (as CSV `#`-comment lines, plus
  a `.json` sidecar where applicable) recording: parameters used, variable
  order(s), and `git rev-parse HEAD` at run time (never hardcoded; see
  `obddpi.git_commit_hash`).
- Small-n / small-m data here is EVIDENCE, not PROOF, of any asymptotic
  (polynomial / exponential) statement. No script in this directory draws
  such a conclusion; that is left to the main session / `proofs/`.

- `gm_params.py`, `check_gm_lemma3_arith.py`, `check_gm_lemma3_exhaustive.py`
  -- written by proof-critic during the round-2 review (2026-12-17).
  `check_gm_lemma3_arith.py` verifies the Dias da Silva–Hamidoune hypotheses
  of Lemma 3 for 16 <= m <= 30000 (arithmetic, exact). The exhaustive script
  checks #distinct R_alpha == C(s,w) over all A for m = 12..18 (slow; evidence only).
