# Notes (append-only)

## 2026-12-16
- Project set up. See docs/background.md for the verified state of knowledge.

## 2026-12-16 — Phase 0A: citation search (literature-scout)

Verdict: **Q remains open** — no paper found (citing Hayase–Imai 1998, citing Coudert SODA'95/
ED&TC'97, or surfaced by targeted search) proves or disproves OBDD(χ(PI(f))) ≤ poly(n,OBDD(f))
for monotone f, in either Q-same or Q-best regime. Details and full citation list in
`docs/lit-citations.md`.

Key findings:
- Hayase–Imai (TCS 1998) has only 4 known citations (Semantic Scholar), mostly applied
  fault-tree/reliability papers (Rauzy 2001, Puhr-Westerheide 2004) or unverified (Nikolskaia 2001
  "Size of OBDD representation of 2-level redundancies functions" — title-only, not read; worth
  a follow-up). None resolve Q.
- Nakamura, Nishino, Denzumi, "Single Family Algebra Operation on BDDs and ZDDs Leads to
  Exponential Blow-Up" (arXiv:2403.05074, ISAAC 2024, LIPIcs 322:52), **Theorem 11 verified in
  text**: all-orders exponential blow-up (Z(ℱ_m)=O(m⁴) vs Z(Min/Max ℱ_m)=Ω(2^m/poly(m))) for the
  abstract Min/Max set-family operator — but **ℱ_m is confirmed NOT upward- or downward-closed**
  (verified by reading the construction), so it does not apply to monotone f / Q directly. Paper
  cites Coudert for terminology only, does not cite Hayase–Imai, draws no monotone-function
  connection. Confirms (now as verified fact, not just background.md's "unverified quick
  analysis") that a monotonized version of this gadget is still an open task for this project,
  not something already done in the literature.
- Coudert SODA'95 / ED&TC'97 "cited by" lists could NOT be obtained this pass (no working
  Semantic Scholar/OpenAlex paper ID found in time; one OpenAlex ID guess was wrong/unrelated) —
  **gap, needs a follow-up pass** with DBLP or a working Scholar/OpenAlex lookup.
- Knowledge Compilation Map (Darwiche–Marquis 2002) PI-transformation table: **not verified** —
  PDF fetch failed to yield readable table content from two mirrors. Gap for follow-up.
- Wegener's BDD book / Bollig–Sieling–Wegener monotone-BDD papers: **not located/read this
  pass** — gap for follow-up.
- Checked and ruled out as irrelevant (verified): "The Compilability Thresholds of 2-CNF to OBDD"
  (arXiv:2603.15463, no PI/Min/monotone discussion, no Coudert/Hayase citation); "Implicit
  Computation of Filtered Prime Implicants" (arXiv:2608.05943, algorithmic PI-computation paper,
  extends Coudert–Madre, not a size-bound result, no Hayase–Imai citation).
- No "monotone slice" + weighted-sum/hidden-weighted-bit construction found anywhere in this
  search.

## 2026-12-16 — Phase 0B: Nakamura–Nishino–Denzumi Thm 11 (literature-scout)

Full paper read (PDF text-extracted, not just abstract). Citation: K. Nakamura, M. Nishino,
S. Denzumi, "Single Family Algebra Operation on BDDs and ZDDs Leads To Exponential Blow-Up",
arXiv:2403.05074v2, 2024. Details, definitions, and full derivations in `docs/lit-nakamura2024.md`.

- **Theorem 11** (verified, p.11–12, ground set `{w}∪X∪Y`, `|X|=2m`, `|Y|=m²`, fixed order
  `w,x_1..x_{2m},y_1..y_{m²}`, upgraded to all-orders in §3.3 via Lemma 14): two *different*
  non-monotone families `F_m^{(max)}`, `F_m^{(min)}` with `Z(F_m)=O(m^4)` but
  `Z(F_m^↑)` resp. `Z(F_m^↓) = Ω(2^m/poly(m))` for every order. (Paper's `↑`/`↓` = max/min-*of-F*
  operators, i.e. exactly our Min/PI operator — not up/down-closure.)
- **Confirmed `F_m` is neither up- nor down-closed** (background.md's expectation), so Thm 11 is
  not directly an instance of question (Q).
- **New general lemma (proved by us, reusable)**: for ANY family `F`, `Min(F) = Min(↑F)` (↑F =
  upward closure). Clean 1-paragraph proof in lit-nakamura2024.md §5.1. Means monotonizing the
  input never changes what Min computes as a *set* — only `Z(↑F)` size matters for (Q).
- **§5.2 (derived, not in paper): `↑F_m^{(max)} = {S : |S∩Y|≥m}` exactly** — a trivial
  threshold/symmetric function on the `Y`-block with `w,X` as don't-cares, `Z = O(m^4)` **for
  every order** (symmetric functions are poly-size BDD for every order — standard folklore
  argument, not needing a citation). So monotonizing `F_m^{(max)}` does NOT blow up, and
  `Min(F_m^{(max)}) = Min(↑F_m^{(max)}) = C_m` (poly, `Z(C_m)=O(m^3)` per paper). **No exponential
  gap survives for this construction** — this formally refutes background.md's "unverified quick
  analysis" (which guessed a different, exponential, non-permutation-matrix upward closure; the
  real one is this trivial threshold function, and it's small). Dead end, now proven not just
  suspected.
- **§5.4 (our work, inconclusive): `↑F_m^{(min)}` is NOT a simple threshold** — its defining
  condition (`S∩Y` contains an m-subset violating a row/col-k "exactly one" constraint) is
  structurally close to what makes `P_m` itself hard. Brute-forced exact OBDD size (natural
  order, small Python script in scratchpad, not committed) for m=2 (max width 9, total 38 nodes)
  and m=3 (max width 78, total 388 nodes) — growth far too fast for low-degree poly in m,
  suggestive (NOT proof — only 2 data points, 1 order, per project rules on small-n evidence) of
  exponential blow-up surviving monotonization here too. **Flagged as the single most promising
  open thread from this paper**: if `Z(↑F_m^{(min)})` is ever shown polynomial for every order,
  then since `Min(↑F_m^{(min)}) = Min(F_m^{(min)}) = Ω(2^m/poly(m))` (all orders, by Thm 11 +
  Lemma 14 + our general lemma), that is immediately a genuine counterexample to (Q). If it's
  shown exponential instead, this avenue closes.
- **Reusable technique (§6)**: Lemma 8 (ZDD-difference submultiplicativity: `F⊇G`, `Z(F)` small,
  `Z(G)` large ⟹ `Z(F\G)` large) and Lemma 14/Def. 13 (conditioning transports an all-orders
  lower bound on a restriction to an all-orders lower bound on the original family, since
  conditioning never increases ZDD size, for any order) — both generic, could streamline our own
  future exponential-lower-bound arguments on monotone constructions.
- Hard primitives used: hidden weighted bit function `H_m` (all-orders `Ω(2^{m/5})` BDD, cited to
  Bollig 2014 / Yoshinaka et al. IPL) and permutation function `P_m` (all-orders `Ω(m·2^m)` BDD,
  cited to Knuth TAOCP 4A Theorem K) — both classical "hard for every order" witnesses, in
  principle reusable building blocks.

## 2026-12-16 — Main session: correction to Phase 0B §5.2 (pairing of closure and operator)

Status: main-session argument, not yet independently reviewed.

- Phase 0B §5.2 shows ↑F_m^(max) = {S : |S∩Y| ≥ m} (poly). That is correct but **irrelevant**:
  F_m^(max) is the family for the *Max* operator. For Max the meaningful monotonization is the
  **downward** closure (Max(F) = Max(↓F); complementing all variables maps down-closed/Max to
  up-closed/Min = our Q, OBDD size preserved for the same order). So "no gap survives" in §5.2 is
  not a conclusion about Q.
- ↓F_m^(max) restricted to w=1, X=∅ is {A ⊆ Y : A ⊆ T for some k, T ∈ T_{m,k} = C_m \ Q_{m,k}}
  = [|A| ≤ m−1] ∨ [|A| = m ∧ A ∉ P_m] (m ≥ 2: every A with |A| < m extends to an m-set violating
  some line constraint; Q_{m,k} definition: paper p.~6, "exactly one element in row k / column k−m").
  OBDD(P_m) ≤ OBDD(this)·OBDD([|A| = m]) by apply, so it is exponential for **every** order
  (P_m: all-orders lower bound, Nakamura et al. Thm 6 / Knuth). Hence ↓F_m^(max) blows up too.
- ↑F_m^(min) restricted to w=0, X all present is [|A| ≥ m] ∧ [A ∉ P_m] (any A with |A| ≥ m+1
  contains a non-permutation m-subset). Same apply argument ⇒ exponential for every order.
  This **confirms** the "unverified quick analysis" in background.md (its description of the
  restriction was right), and turns Phase 0B §5.4's small-m evidence into an argument.
- Conclusion: neither closure of Nakamura et al.'s Thm 11 families gives a counterexample to Q;
  the monotone analogue needs a different construction (cf. proofs/slice-weighted-sum.md).
- Name clash: Nakamura et al. use G_m for their auxiliary family; our candidate family in
  proofs/slice-weighted-sum.md is also called G_m. Refer to ours as "G_m (slice)" in notes.

## 2026-12-16 — Main session: candidate counterexample G_m (slice) reviewed

- proofs/slice-weighted-sum.md: monotone G_m (slice) on n = m + O(log m) variables,
  OBDD_{π0}(G_m) = O(m³) for π0 = (a, y), but OBDD_σ(χPI(G_m)) ≥ C(⌊m/3⌋, ⌊m/6⌋) = 2^{m/3−O(log m)}
  for EVERY order σ (m ≥ 16) ⇒ Q-best and Q-same both answered "no" (exponential gap in n).
- proof-critic (fresh context): accept with fixes, no mathematical error found
  (proofs/reviews/slice-weighted-sum-2026-12-16.md). Fixes applied same day; not re-reviewed.
- Literature used:
  - Dias da Silva & Hamidoune, Bull. London Math. Soc. 26(2) (1994) 140–146 — restricted h-fold
    sumset in Z_p has size ≥ min(p, h|X| − h² + 1) (p prime, X ≠ ∅, h ≥ 1). Used in Lemma 3.
    Independent proof: Alon–Nathanson–Ruzsa, J. Number Theory 56 (1996) 404–417.
  - Savický & Žák, Theoret. Comput. Sci. 238 (2000) 347–362 — weighted-sum function, read-once BP
    lower bound 2^{n−O(√n)}. Our restriction R is a slice variant of it; cite as related.
- Only the SIZE question is settled by this. Output-sensitive TIME of PRIME-POSITIVE stays open.
- Small-m data (evidence only): see proof file and results/ from the experimenter.

## 2026-12-16 — Phase 0A follow-up: closing the Coudert-citation gap (literature-scout)

Updated verdict: **Q still remains open** after closing the gaps flagged earlier today. Full
details appended to `docs/lit-citations.md` (Section 4).

What changed:
- Got correct Coudert paper IDs via OpenAlex title search (SODA'95 = W2056040613, ED&TC'97 =
  W4254910020; DBLP API was blocked by Anubis anti-bot on every attempt, Semantic Scholar 429'd
  repeatedly — OpenAlex was the only API that worked). Fetched and screened the **full** citation
  lists: 49 citations of SODA'95, 40 of ED&TC'97. No new paper resolves Q. Two on-topic finds:
  - Denzumi, Nishino, Yasuda, "Generalization of Family Operations on ZDDs" (IEICE Trans. Inf.
    Syst., 2025, DOI 10.1587/transinf.2025EDP7062) — **read in full** (open-access PDF). An
    algorithm-template paper for designing new ZDD family-algebra operations (incl.
    Minimal/Maximal); cites Nakamura et al. 2024 for the exponential-blowup fact but adds no new
    bound and never discusses monotone functions. Not relevant to Q.
  - Hayase, Sadakane, Tani, "Output-size sensitiveness of OBDD construction through maximal
    independent set problem" (COCOON 1995) — this is the project's own author's earlier/companion
    paper, not independent validation.
- **Nikolskaia 2001** ("Size of OBDD representation of 2-level redundancies functions", TCS 255,
  DOI 10.1016/S0304-3975(00)00368-6): **still unverified** — abstract is elided by the publisher
  everywhere (ScienceDirect 403, Crossref/Semantic Scholar both return null abstract), no OA copy
  found. Genuine remaining gap; title suggests Coudert-tradition two-level-redundancy OBDD-size
  work but content is unconfirmed — do not cite any claim about its content.
- **Darwiche–Marquis Knowledge Compilation Map: now verified in text** (downloaded arXiv:1106.1819
  as a real PDF, extracted with pdftotext). Table 13 (their succinctness table): row OBDD, column
  IP (= prime implicants in their notation) is "6≤" — OBDD→prime-implicants is **not** polynomial
  in general, justified via Wegener 1987 Theorem 6.2 (p. 436), an n-vertex-digraph/k-clique
  construction. Confirmed by a full-text search for "monoton*" that **the KC map does not address
  the monotone-restricted case at all** — this result is about general (non-monotone) functions
  only, so it has no direct bearing on Q.
- D.R. Morrison, E.C. Sewell, S.H. Jacobson, "Characteristics of the maximal independent set ZDD"
  (J. Comb. Optim. 2014) surfaced as topically adjacent (direct top-down construction + Fibonacci
  width bound for the MIS-ZDD of a graph) but full text is paywalled and inaccessible; not
  verified, and even at face value it does not compare input-family ZDD size to output ZDD size,
  so unlikely to bear on Q regardless.

Bottom line: the Coudert-citation gap is now closed (both full lists screened), and the KC-map gap
is closed (verified general-case "no", confirmed silent on monotone case). The only remaining gaps
are Nikolskaia 2001 (paywalled, unverifiable this pass) and Wegener/Bollig's book treatment (not
pursued, out of scope for this follow-up). No literature result resolves Q.

## 2026-12-16 — Phase 1 preparation (experimenter) — evidence only, not proof

- Tooling: experiments/obddpi.py (Python 3.13, dd==0.6.0 autoref; sizes include both terminals).
  dd.autoref uses complemented edges; naive node counting undercounts (regression test added).
- Cross-check: all monotone f on n ≤ 4 × all orders: dd sizes of f and χPI == subfunction counting,
  PI == brute force (pytest 7 passed). n = 5 (7581 f × 120 orders) ratio scan: max ratio is the
  trivial constant-1 function ((n+2)/2); largest difference size_f = 6, size_χPI = 13.
- ¬χ(IS(M_k)), k = 2..7 (results/is_mesh.csv): row-major f = 8, 31, 92, 243, 584, 1322 vs
  χPI = 11, 35, 79, 149, 251, 391; sifted at k = 7: f 968, χPI 348; a random order at k = 7:
  f 351145 vs χPI 727. Direction consistent with Hayase 1996 Thm 3.3 (f large, PI small).
- G_m (slice), m = 3..20 (results/family_gm.csv), order π0: size_f = 19 … 1827,
  size_χPI = 32 … 678068; subfunctions of χPI at the a|y cut = 8, 11, 19, 24, 48, 69, 139, 223,
  477, 807, … 167985 (m = 20), above the predicted C(m,k+1)/p. These cut counts agree with two
  independent scratch implementations (main session, proof-critic).

## 2026-12-17 — Formulation confirmed by the user

- Bounds are stated as poly(n, OBDD(f)), not poly(OBDD(f)): f = x1 has OBDD size 3 but
  χ(PI(f)) = x1 ∧ ¬x2 ∧ … ∧ ¬xn has size n+2 (trivial blow-up). Unnecessary for ZDDs; BDD/ZDD
  differ by O(n), so with n in the bound the answer is representation-robust.
- (Q-same) ∀π: OBDD_π(χPI(f)) ≤ poly(n, OBDD_π(f)).
  (Q-best) min_π OBDD_π(χPI(f)) ≤ poly(n, min_π OBDD_π(f)).
  Q-same yes ⇒ Q-best yes (use an optimal order π* for f); contrapositive: Q-best no ⇒ Q-same no.
  The converses do not hold in general.
- G_m: n = poly(m), so adding n to the bound does not affect the claimed refutation.
- Second-round proof-critic review of proofs/slice-weighted-sum.md (fresh context): **accept with
  fixes (minor / presentation only), no mathematical error** (proofs/reviews/slice-weighted-sum-2026-12-17.md).
  Fixes applied: direct ZDD versions of Lemmas 2–3 (no conversion-factor citation needed), explicit
  table for 16 ≤ m ≤ 28, t ≥ 2 justified, Berkowitz slice citation, stale UNVERIFIED banners removed.
  Reviewer evidence (not proof): Lemma 3 distinctness holds function-level for m = 12..15 too, so
  m ≥ 16 is an artifact of the DdS–H condition. Status → reviewed (round 2). Novelty still unconfirmed
  (Rauzy 1993, Nikolskaia 2001 unchecked; folklore possible).

## 2026-12-17 — Novelty check (literature-scout)

Verdict: **nothing found** — no prior art for G_m or for the monotone-Min blow-up (details: `docs/lit-novelty.md`).
- Nakamura–Nishino–Denzumi: arXiv has only v1/v2; no citing paper found (S2: 0, OpenAlex: 0); closest related is Emoto–Iwamasa–Minato
  (TCS 2026, arXiv:2404.14670) Thm 3.5: for matroids ZDD(bases) = ZDD(independent sets) — a contrast case, not prior art (verified in text).
- XAI/KC (Shih et al. 2018, Darwiche–Hirth, de Colnet–Marquis 2022, Marques-Silva 2021, Audemard 2021): verified by text scan; none gives a
  DD-size bound for the PI/sufficient-reason family (only counts / enumeration time).
- Nikolskaia 2001: verified (user's PDF): OBDD size of one monotone "2-level redundancy" function; no PI/Min/ZDD. Not prior art.
- Remaining gaps (paywalled, not verified): Rauzy 1993 & 2001, Rauzy–Dutuit 1997, Toda SEA 2013, Wegener book, Knuth 7.1.4 ex. 236–237,
  Hayase–Imai abstract wording, Huang et al. 2021. Absence of evidence only; list with DOIs in `docs/lit-novelty.md` section 8.

## 2026-12-18 — Toda's MIN step (verified, Japanese version) and Hayase–Imai recollection

- T. Toda, S. Minato, "Dualizing large-scale hypergraphs with binary decision diagrams and its
  applications", JSAI 2013 (open PDF, ai-gakkai.or.jp/jsai2013/webprogram/2013/pdf/771.pdf), read in
  text; same algorithm as Toda SEA 2013 (that chapter itself still not read). Algorithm 2 (MIN): given
  a BDD q whose set family S(q) is upward-closed, compute the ZDD of its minimal sets via Knuth TAOCP 4A
  p. 256 recursion (137) (= prime implicants of the monotone f_q). **Theorem 2: time
  O(|q| · L(q)²), L(q) := max{|MIN(q')| : q' sub-BDD of q}** — an output-sensitive upper bound only;
  no lower bound, no claim that L(q) is polynomial in |q|. Consequence of G_m: L(q) ≥ |MIN(q)| can be
  2^{Ω(m)} while |q| = O(m³) under some order, and for every order the MIN output itself is
  exponential — so this step is not polynomial in |q| in the worst case. Not prior art; a direct
  application/corollary to mention in the write-up.
- Knuth TAOCP 4A p. 256, (137): the ZDD recursion for all prime implicants of a monotone function
  (via Toda–Minato's citation). Whether Knuth states a size bound/exercise there: **not verified**.
- Hayase–Imai TOCS 1998 "not output-size-sensitive" remark: the author (user) recalls it meant the
  pipeline "build OBDD(f) first, then OBDD(PI(f))" cannot be output-size-sensitive because OBDD(f) can
  be exponentially larger than OBDD(PI(f)) (the paper's own direction). Author's recollection, not
  re-read; it is a statement about the opposite direction / that pipeline, not a size result of the
  G_m kind. No overlap.

## 2026-12-18 — XAI direction organised (main session) — `docs/xai.md`

- Lemma A: for monotone f, sufficient reasons / PI-explanations / AXps of a positive instance x are the minimal true points
  inside supp(x); for x = 1^n they are all of PI(f); CXps of 1^n are PI(f^d). Shih–Choi–Darwiche's three-valued ODD of
  explanations restricts node by node to an OBDD of χ(reasons), so lower bounds transfer.
- Corollaries (draft, not yet proof-critic reviewed): a single decision (x = 1^n) of the O(m³)-node OBDD classifier G_m has
  a family of sufficient reasons with no subexponential OBDD/ZDD under any order; same for the global family; Shih et al.'s
  compiler and Toda's MIN step output 2^{Ω(m)} on G_m.
- Distinguish the complete reason (a Boolean function; for 1^n it equals f, so it is small) from the reason family χ(PI(f)).
- Evidence (not proof, π0, m ≤ 16, results/gm_dual_pi0.csv): the CXp family of 1^n stays about the size of f (917 vs 880 at
  m = 16), while the AXp family grows about ×1.9 per step of m → conjecture: G_m separates compact CXps from non-compact AXps.

## 2026-12-18 — proof-critic review of docs/xai.md §1–§3

- Verdict **accept with fixes** (`proofs/reviews/xai-2026-12-18.md`); all 10 fixes applied; §1–§3 status → reviewed.
- One real error fixed: §2 claimed per-feature queries ("i in some / every reason") are hit by the blow-up; they are linear-time
  on the OBDD (relevance of x_i in the restriction; f(x − e_i) = 0, Darwiche–Hirth Prop. 4). The theorem rules out only the
  OBDD/ZDD route to counting/enumeration, not those tasks.
- Toda: no end-to-end dualization claim (inside the pipeline the input would be ZDD(PI(G_m^d)), conjecturally small).
- Reviewer evidence (not proof): Shih Alg. 5 simulated under π0, m = 3..7 — reduced ternary ODD size = OBDD(χ) size.

## 2026-12-18 — Coudert SODA'95 open questions re-checked against the source (user-supplied PDF, not committed)

- Five questions, numbered (1)–(5) in Coudert's conclusion: (1) average complexity of binary BDD operations; (2) SOP size vs
  BDD size (project's (a)); (3) "What is the relation between the size of a BDD and the size of the CS of the set of its prime
  implicants?" (project's (b)); (4) a function polynomially minimizable by ESPRESSO-SIGNATURE (poly |max σ(f)|) but with
  non-poly BDD for any order; (5) average gain of the limit lower bound in the search tree. User: (1), (4), (5) later.
- Setting of (b) in the source: f arbitrary (not only monotone); CS = ZDD over the 2n literal-variables x⁺/x⁻ (Appendix B,
  citing Minato's ZBDD paper); no variable order specified, CS order not tied to BDD order; footnote 6: CS of m products on
  n variables is O(n·m) for any order (so a large CS of PI(f) needs exponentially many PIs).
- Consequence: the project's monotone Q is a restriction of (b); a monotone counterexample answers (b) for general f too.
  For positive families the x⁻ variables are free under zero-suppression (Lemma C), so CS(PI(f)) = ZDD(PI(f)) in the induced
  order. Written up as proofs/coudert-b.md (Theorem B: with Hayase 1996, neither size is polynomially bounded by the other,
  even for monotone f and independent best orders). Status: draft, proof-critic review running.
- Open novelty point: whether a non-monotone "small BDD, large CS of PIs" example was already known (not checked).
- proof-critic review of proofs/coudert-b.md: **accept with fixes**, all applied (proofs/reviews/coudert-b-2026-12-18.md);
  §1–§4 → reviewed. Source facts recorded there: Coudert's "left hand side branch is 0" is a slip for the 1-branch (Fig. 3 is
  exactly Minato's ZDD); Hayase 1996 (RIMS 950) Thm 3.3 + Lemmas 3.2–3.4 give 2^{Ω(√n)} for every order (TOCS'98 theorem
  numbering unchecked). New: Proposition D (G_m has poly OBDD under every order, O(n·m³ log m)), draft.
- Proposition D (G_m has OBDD size O(n·m³ log m) under **every** order) reviewed by a second fresh proof-critic: accept with
  fixes, applied (proofs/reviews/coudert-b-propD-2026-12-18.md). proofs/coudert-b.md is now fully **reviewed**; Theorem B(ii)
  upgraded: G_m is poly-size for every order, PI(G_m) exponential for every order — the strongest ordering separation, mirror
  of Hayase 1996's mesh example. Reviewer's check scripts committed as experiments/check_propd_{orders,climb}.py.

## 2026-12-18 — Novelty check, non-monotone version of Coudert's (3) (literature-scout)

- Verdict: **nothing found** (no prior example of small OBDD(f) with superpolynomial ZDD/CS/meta-product/TDD of PI(f), monotone or not; no claim that
  it is open other than Hayase 1996, no polynomial-bound claim). Details: docs/lit-novelty.md section 10.
- Read in text: Minato IEICE 1993 and STTT 2001, Mishchenko ZDD tutorial, Liem–Dubslaff arXiv:2608.05943, Simon–del Val IJCAI 2001, Iguchi–Sasao–Matsuura
  ASP-DAC 1997, Knuth bdd15.w (no "prime"): none has a worst-case size result for the set of all primes vs BDD(f).
- Gaps (paywalled/blocked): Coudert–Madre DAC'92 / Kluwer'93 / RAMS'93, Coudert Integration 1994, Sasao TDD chapter body, Hachtel–Somenzi 1996,
  Knuth TAOCP 4A 7.1.4 exercises, Marquis IJCAI'95 (only second-hand abstract).

## 2026-12-18 — CXp conjecture proved (draft): proofs/xai-cxp.md

- Lemma F: maximal false points of G_m are exactly three types (|a| = k+1, |y| = t−1; |a| = k, y = [r]∖{j0}, j0 ∈ code(L(a));
  |a| = k−1, y = [r]); closed-form count of PI(G_m^d) matches computation (m = 3..16).
- Proposition E: χ(PI(G_m^d)) (CXps of 1^n) has OBDD/ZDD size poly(n) under **every** order (same triple-state argument as
  Proposition D); O(m³) under π0.
- Corollary: for one decision of G_m, AXp family exponential for every order, CXp family poly for every order. Equivalently,
  minimal-transversal (dualization) can blow a ZDD up exponentially for every order, with input ZDD and the intermediate
  hitting-set BDD (= G_m) both poly for every order — settles the end-to-end Toda–Minato case left open in docs/xai.md §3.
- Evidence: experiments/check_cxp_gm.py → results/gm_cxp_check.csv (m ≤ 12, characterisation equal, per-level bound ratio ≤ 0.57).
- Status: draft, proof-critic review pending.
- proof-critic review of proofs/xai-cxp.md: **accept with fixes**, applied (proofs/reviews/xai-cxp-2026-12-18.md) → reviewed.
  Corrected: output-polynomial dualization is open (not known), Toda–Minato claim restricted to the ZDD→ZDD part (steps 2–3;
  N(p) of their Thm 1 not claimed). Open literature check: is the dualization ZDD blow-up (with the poly-OBDD clause) known?

## 2026-12-18 — Denial version reviewed; insurance examples

- docs/xai.md §5 item 7 (approval classifier G_m^d, rejected applicant 0^n: AXp family exponential for every order, CXp family
  poly for every order) reviewed: accept with fixes, applied (proofs/reviews/xai-denial-2026-12-18.md). Key additions: the
  symmetry (κ, x) ↔ (κ^d, ¬x); the **mirror case** (classifier G_m, applicant 0^n: AXps poly, CXps exponential), so neither
  explanation type is compact in general; "incompressible" wording replaced (complete reason stays small).
- User suggested life-insurance underwriting and claims assessment as further monotone, accountability-driven examples;
  recorded in docs/plan.md with the conditions under which monotonicity holds (orientation of variables, U-shaped factors).

## 2026-12-18 — Literature check: dualization blow-up (see docs/lit-novelty.md §11)

- Verdict: weak variant (poly-ZDD hypergraph H, Tr(H) exponential ZDD for every order, no OBDD clause) is **known**: Nakamura–Nishino–Denzumi,
  ISAAC 2024 / arXiv:2403.05074, **Theorem 12** (minimal hitting set; F_m = rows+columns of an m x m grid, Z(F_m)=O(m^2), F_m^sharp = permutation matrices,
  Z = Omega(2^m/m)); every-order statement in their Sec. 3.3. Verified in text. Fixed-order variant a fortiori known.
- The strong claim (poly OBDD of f_H under every order) was **not found** in the literature; it is equivalent to the G_m result (OBDD(f^d)=OBDD(f), Tr(H)=PI(f^d)),
  so wording for the paper: credit Thm 12 for the weak blow-up, claim only the poly-OBDD strengthening.
- Their grid example does not satisfy the OBDD clause (inferred, not computed). Toda SEA 2013/2016, Hayase–Imai 1998, Knuth Ex. 236 not readable: "not verified".
