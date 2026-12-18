# Review of docs/xai.md §5 item 7 "Denial version" (proof-critic, fresh context, 2026-12-18)

Reviewer: proof-critic sub-agent (did not write the reviewed text). Recorded in substance by the main session.

**Verdict: accept with fixes.** No mathematical error. One small gap (identification of reasons with sets) and overclaiming
finance-facing wording; the mirror case was missing.

## Checked
1. Lemma A dual case directly: with x = 0^n, ∧_{i∈N}¬x_i ⊨ ¬g iff g(1 − 1_N) = 0 iff G_m(1_N) = 1, so minimal N = PI(G_m);
   (g^d) = G_m. AXps (eq. (1)) are feature sets, so the AXp family is literally PI(G_m). Shih et al.'s negative instances run
   Alg. 5 on ¬g; ternary ODD restricts to an OBDD of χ(PI(G_m)) with the 0-valued edge in place of the 1-valued edge.
   Complement encoding [n]∖N: same OBDD size, ZDD within O(n); 2n-variable literal encoding also transfers the bound.
2. CXps (eq. (2)): Y is a CXp iff g(1_Y) = 1 (monotone), minimal Y = PI(g) = PI(G_m^d); consistent with Tr(PI(G_m)) = PI(G_m^d).
3. B_π(g) = B_π(G_m) (lo/hi + terminal swap is a bijection of reduced OBDDs); g(0^n) = 0.
4. Quantifiers: every order, m ≥ 16 for the lower bound, m ≥ 3 for Proposition E; poly(n).

## Computation (independent numpy implementation, no dd/obddpi; evidence only)
m = 3..8 with three code maps (lex, revlex, random), m = 10, 12 with lex; orders π0, reversed, y-first, interleaved, random.
g, G_m monotone; (g^d) = G_m; g(0^n) = 0; brute-force AXps (eq. (1), no monotonicity shortcut) = PI(G_m); brute-force CXps
(eq. (2)) = PI(G_m^d); duality holds; B_π(g) = B_π(G_m); mirror case confirmed (m = 10, 12); π0 numbers match docs/xai.md §4
exactly. Caution: at small m and non-π0 orders the AXp family is sometimes smaller than B(g) (m = 12 reversed: 1696 vs 2056).

## Issues (all applied 2026-12-18)
1. [gap] identification of reasons (feature sets vs terms, encodings) stated explicitly.
2. [presentation] symmetry (κ, x) ↔ (κ^d, ¬x) with one-line proof; item 7 = xai-cxp §3 Corollary transported.
3. [error, wording] "incompressible" false as written (complete reason ¬g is small; one reason cheap; per-feature queries
   linear; no d-DNNF/SDD bound) → precise wording.
4. [gap, framing] mirror case added (classifier G_m, applicant 0^n: AXps poly, CXps exponential) — neither explanation type is
   compact in general.
5. [presentation] not the regulatory "principal reasons"; "minimal" = inclusion-minimal; "improvement" = raising features to 1.
6. [presentation] docs/plan.md framing bullet and 2026-12-17 follow-up note (cardinality vs size) corrected.
7. [optional] Corollary 3 now also cites Proposition D (input OBDD poly under every order).
