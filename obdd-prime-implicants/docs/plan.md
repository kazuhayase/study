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
  has an OBDD/ZDD that can be exponential for every order even when the classifier OBDD is small. Check the XAI
  literature (sufficient reasons / prime-implicant explanations of OBDD classifiers, monotone
  classifiers) for whether this is known and how to phrase it as a motivation/corollary.
- Fault-tree analysis: minimal cut sets of coherent structure functions = PI(f) (Rauzy line).

## Write-up framing (decided with the user 2026-12-18)

- Two application motivations, both stated in the paper: (1) fault-tree analysis (coherent structure functions are monotone
  by definition; minimal cut sets = PI(f), minimal path sets = PI(f^d)); (2) XAI for accountability-driven domains such as
  finance (credit decisions), where monotonicity constraints are common in practice and customer-facing use of AI is limited
  by the need to explain decisions.
- User's view (2026-12-18): customer-facing AI is hard to deploy in finance and similar industries precisely because
  accountability cannot be met; so the XAI angle should be framed around that need, not only as a theoretical corollary.
- Honest scope to keep in the text: G_m is a worst-case construction; one explanation of a monotone classifier is cheap,
  and per-feature queries are linear on the OBDD (docs/xai.md §2). What can fail, in the worst case (one explicit family,
  every variable order), is *compiling the whole explanation set* into an OBDD/ZDD (the "compile once, answer many queries"
  approach, Shih–Choi–Darwiche), even for monotone classifiers with polynomial-size OBDDs under every order. This concerns the
  OBDD/ZDD representation of the family only; the complete reason stays as small as the classifier, and no lower bound is
  known for other representations (d-DNNF, SDD). The contrastive family can stay compact while the abductive one blows up
  (proofs/xai-cxp.md), and vice versa (swap f and f^d, or the instances 1^n and 0^n; docs/xai.md §5 item 7).
- Regulatory context to cite only after checking primary sources (not yet verified in this project): US ECOA / Regulation B
  adverse-action reasons; EU GDPR Art. 22 and Arts. 13–15 ("meaningful information about the logic involved"); EU AI Act
  Annex III (creditworthiness assessment as high-risk); Japanese FSA guidance on AI, if any.
- Further accountability-driven examples suggested by the user (2026-12-18): life-insurance **underwriting** (risk factors as
  0/1 indicators → decline / rated decisions are monotone; U-shaped factors such as BMI need two indicators; multi-level
  outcomes become a chain of monotone threshold functions; numerical rating systems are weighted thresholds) and **claims
  assessment** (payment requirements, defences and re-defences become monotone once every fact is oriented in the claimant's
  favourable direction; a fact favourable in one requirement and unfavourable in another must be split into two variables).
  Use them as motivation only; do not claim real rule sets look like G_m. Japanese supervisory guidance on claims-payment
  explanation to be checked in primary sources before citing.
