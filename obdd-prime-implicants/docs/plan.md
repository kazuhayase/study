# Plan

## Phase 0 — Literature closure (literature-scout)
- Check papers citing Hayase–Imai (ISAAC'96 / TOCS'98) and Coudert SODA'95 / ED&TC'97.
- Read Nakamura–Nishino–Denzumi Thm 11 in full; confirm or refute the "monotonization blows up"
  analysis in `background.md`.
- Search knowledge-compilation literature (Darwiche–Marquis map, Wegener's BDD book, Bollig,
  Sieling) for OBDD → ZDD(Min) on monotone / up-closed families.
- Exit: a short `docs/notes.md` entry stating whether Q is known (with theorem refs).

## Phase 1 — Experiments (experimenter, log-summarizer)
1. Exhaustive: all monotone functions for n ≤ 6 (Dedekind numbers: n=6 → 7,828,354; n=7 is
   ~2.4e12, infeasible exhaustively). For each, compute OBDD size of f and of χ(PI(f)) over all
   orders (or best/worst), record max ratio. Use C for the enumeration loop.
2. Structured families for growing n: thresholds, read-once, graph functions (IS, dominating sets,
   matchings), monotonized versions of known hard functions (PERM, hidden weighted bit, ISA),
   up-closures of the Nakamura et al. families.
3. Search: SAT/ILP or local search for monotone f with small OBDD_π(f) maximizing OBDD_π(PI(f)).
- Exit: either a candidate family with growing ratio, or evidence for a polynomial bound.

## Phase 2 — Conjecture and proof (main session, Opus high/xhigh)
- Negative direction: prove poly upper bound for OBDD(f_n) and superpoly lower bound for
  OBDD(PI(f_n)) via subfunction counting / fooling sets, for the stated ordering regime.
- Positive direction: bound subfunctions of χ(PI(f)) by those of f (use the identity in
  background.md); aim also for a time bound for PRIME-POSITIVE.

## Phase 3 — Independent review (proof-critic)
- Fresh-context review of every proof and counterexample; check definitions/order regime match Q.

## Phase 4 — Formalization (lean-formalizer), optional
- Lean 4 + Mathlib; define OBDD width via distinct subfunctions; formalize the main theorem.
- Kazu reviews the Lean *statements* (correct-statement risk is the human's job).

## Phase 5 — Write-up
- Note / arXiv preprint; cite Hayase–Imai, Coudert, Nakamura et al., Razgon.

## Follow-up directions noted 2026-12-17
- Explainable AI: for monotone classifiers compiled to OBDD, sufficient reasons (PI-explanations,
  Shih–Choi–Darwiche line) are minimal true points; G_m (slice) suggests the set of all explanations
  can be exponential for every order even when the classifier OBDD is small. Check the XAI
  literature (sufficient reasons / prime-implicant explanations of OBDD classifiers, monotone
  classifiers) for whether this is known and how to phrase it as a motivation/corollary.
- Fault-tree analysis: minimal cut sets of coherent structure functions = PI(f) (Rauzy line).
