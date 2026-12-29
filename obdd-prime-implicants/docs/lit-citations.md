# Literature citation search — Phase 0, Task A (2026-12-16)

Scope: determine whether Q (OBDD(χ(PI(f))) ≤ poly(n, OBDD(f)) for monotone f, in Q-same and
Q-best order regimes) is already resolved. Search tools used: Semantic Scholar Graph API,
OpenAlex API (attempted — wrong work ID, abandoned), general web search, direct PDF/HTML fetch
of arXiv papers. Google Scholar "cited by" was not directly reachable by these tools; Semantic
Scholar's citation list was used as the substitute.

## 1. Papers citing Hayase–Imai (TCS 1998 / ISAAC'96)

Queried `api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s002240000104/citations`.
**Verified in text (citation list itself; abstracts of citing papers were NOT fully read)**:
only 4 citations returned by Semantic Scholar:

1. A. Rauzy, "Mathematical foundations of minimal cutsets", IEEE Trans. Reliability 50(4) (2001),
   389–396. Fault-tree / reliability-engineering paper. Clarifies that *minimal cutsets* (used in
   fault-tree analysis) are a distinct notion from prime implicants, and discusses BDD algorithms
   for assessing Boolean models. **Inferred from abstract/search snippets only — full text not
   read.** No indication it addresses the OBDD-size question Q; it is about terminology/semantics
   of minimal cutsets vs. prime implicants in reliability theory, not a complexity bound.
2. M. Nikolskaia, "Size of OBDD representation of 2-level redundancies functions", Theoretical
   Computer Science (2001). Could not retrieve the paper or a usable abstract/summary beyond the
   title. **Not verified** — flagged for a follow-up pass if this project needs it; title suggests
   it studies OBDD size for a specific function class ("2-level redundancies"), not general
   monotone PI.
3. H. Imai, "Computing the invariant polynomials of graphs, networks and matroids" (2000). Title
   only; unrelated-looking (matroid/graph polynomials). **Not verified, likely irrelevant.**
4. P. Puhr-Westerheide, "A Method for Finding Prime Implicants in Incoherent Fault Trees..."
   (2004). Fault-tree engineering application paper. **Not verified beyond title** — likely cites
   Hayase–Imai only for background on BDD-based prime-implicant computation, not for a size bound
   on monotone Min.

**Conclusion for this branch: no citing paper found that proves or refutes Q.** The citation
count is small (4) and the citing works are mostly applied reliability-engineering papers, not
complexity-theory papers.

## 2. Papers citing Coudert SODA'95 / Coudert ED&TC'97

Could not get a working Semantic Scholar/OpenAlex paperId for either Coudert paper in the time
available (one OpenAlex ID guess (W2041268855) resolved to an unrelated aerospace-sensor paper;
abandoned after that false lead). Fell back to web search. **No systematic "cited by" list was
obtained** — this is a gap, not a completed check. Web search turned up only general secondary
mentions (survey articles, implementation papers referencing the BDD/ZDD-based two-level
minimization approach) with no new complexity result on monotone Min/PI. Recommend a follow-up
with a working DBLP/Scholar scrape if Phase 0 needs exhaustiveness here.

## 3. Targeted searches

### 3a. "prime implicants" OBDD size monotone / Min operation / ZDD minimal sets, upward-closed

Found, via web search, two new (to this project) candidate papers, both read in more detail
below:
- "Connecting Width and Structure in Knowledge Compilation" (arXiv:1709.06188) — about pathwidth
  characterizing OBDD size for *bounded-arity* monotone CNF/DNF formulas. **Not about Min/PI at
  all** — it is about the OBDD size of the formula itself (f), not of PI(f) or any Min operation.
  Not directly relevant to Q. (Inferred from search-result snippet; full text not read.)
- "The Compilability Thresholds of 2-CNF to OBDD" (arXiv:2603.15463) — **verified by fetching the
  PDF**: does not discuss prime implicants, Min operation, or monotone functions at all, and does
  not cite Hayase–Imai or Coudert. Irrelevant to Q.
- A Knowledge Compilation Map (Darwiche & Marquis 2002, arXiv:1106.1819) — **attempted but not
  verified**: the arXiv PDF fetch failed to extract readable table content, and the
  cs.ucla.edu mirror 404'd after a redirect. I could not confirm the exact table row / theorem
  number for the OBDD→PI (prime implicates/implicants) transformation complexity, or whether it
  distinguishes the monotone case. What I can report is **inferred, not verified**: the
  general folklore in that line of work is that compiling PI from OBDD/FBDD is exponential in the
  worst case for general (non-monotone) functions; I found no passage confirming or denying a
  monotone-specific polynomial bound. Flagging this as unresolved — worth a dedicated re-fetch
  attempt (e.g. via a different mirror or by downloading and reading the PDF with the Read tool
  rather than WebFetch) in a follow-up task.

### 3b. Minimal hitting sets / dualization — distinct question, recorded for completeness

Not pursued in depth this pass beyond noting (per the task's own caveat) that hitting-set
dualization is a *different* question from Q (it's about transforming between two different
monotone functions — f and its dual — not about Min of a single upward-closed family) and should
not be conflated with Q. No specific paper checked.

### 3c. Knuth / "Single family algebra operation on BDDs and ZDDs leads to exponential blow-up"
(Nakamura, Nishino, Denzumi; arXiv:2403.05074; ISAAC 2024 / LIPIcs vol. 322, article 52)

**Verified in text** (fetched arXiv HTML v2 directly and read the relevant section):

- Full citation: K. Nakamura, M. Nishino, S. Denzumi, "Single Family Algebra Operation on BDDs
  and ZDDs Leads to Exponential Blow-Up", ISAAC 2024, LIPIcs vol. 322, article 52. arXiv:2403.05074.
- **Theorem 11** (their numbering): addresses the unary **maximal (↑)** and **minimal (↓)**
  family operators (the "Min"/"Max" operation of the project's Q). States: there is a sequence of
  families ℱ_m of subsets of an O(m²)-element ground set with Z(ℱ_m) = O(m⁴) (ZDD size) but
  Z(ℱ_m^⋄) = Ω(2^m / poly(m)) for ⋄ ∈ {↑, ↓} (ZDD size of the maximal/minimal elements of ℱ_m).
  Construction: ℱ_m = 𝒞_m ∪ ({w} ⊔ 𝒢_m), where 𝒞_m is all m-element subsets of a ground set Y, and
  𝒢_m is built from "permutation function" gadgets (𝒬_{m,k}, 𝒯_{m,k} = 𝒞_m ∖ 𝒬_{m,k}) whose
  minimal/maximal sub-structure encodes an m×m permutation matrix (known to need Ω(2^m/m) ZDD
  size, their Theorem 6).
- **Order regime**: holds for *every* variable order (proved via a conditioning/restriction
  argument, their Def. 13 / Lemma 14 / Sec. 3.3) — i.e., an "all-orders" (Q-same-style, and a
  fortiori Q-best-style) lower bound for the *Min*/*Max* operator on this particular family. Also
  shown to transfer to BDDs (their Sec. 3.5), confirming the BDD/ZDD factor-O(n) equivalence noted
  in this project's background.
- **Monotonicity check — the key caveat (verified by construction, not by an explicit statement
  in the paper)**: ℱ_m itself is **neither upward-closed nor downward-closed**. It is a union of
  "all m-subsets" (not upward/downward-closed by itself unless m=0 or m=|Y|) with a second
  component {w} ⊔ 𙶲_m, which also mixes set sizes. So **this theorem does NOT directly answer Q**:
  Q restricts to upward-closed input families (χ(f) for f monotone), and ℱ_m is not of that form.
  This matches and confirms what `docs/background.md` already flagged as an "unverified quick
  analysis" — I can now confirm **as verified fact** that ℱ_m is not upward/downward-closed, but
  whether some monotonization of the construction preserves the blow-up (the background.md
  speculation about an m×m grid / "|A|≥m and not a permutation matrix" construction) is still
  **unverified, not addressed in the paper, and remains this project's own open task**, not a
  literature result.
- **Citations**: the paper cites Coudert for the origin of the "maximal/minimal" operation
  terminology (Sec. 1.1) but does **not** cite Hayase–Imai, and does not discuss monotone Boolean
  functions or OBDD(f) vs. OBDD(PI(f)) at all — its framing is purely about families of sets /
  ZDD operations in the abstract, with no connection drawn to the monotone-function framing of
  Coudert's second open question.
- No "monotone slice" / hidden-weighted-bit-style construction was found in this paper (task
  item 3) — its gadget is the permutation-matrix encoding, not a weight-slice construction.

### 3d. Other papers surfaced, briefly checked

- Razgon, "Classification of OBDD size for monotone 2-CNFs" (arXiv:2103.09115) — already recorded
  in `docs/background.md`; re-confirmed as the known generalization of the Hayase–Imai mesh
  example (¬χ(IS(G))), not a treatment of Q itself.
- "Implicit Computation of Filtered Prime Implicants" (arXiv:2608.05943, 2026) — **verified via
  abstract fetch**: an algorithms paper extending the Coudert–Madre BDD/ZDD-based PI-computation
  method with side constraints and implicit filtering. It is about scalable *algorithms*, not
  about worst-case OBDD-size bounds for monotone Min, and does not mention Hayase–Imai. Not
  relevant to settling Q, though possibly relevant later as a source of practical PRIME-POSITIVE-
  style algorithms (the project's companion *time*-complexity question).
- Wegener's BDD book (2000) and Bollig/Sieling/Wegener monotone-function papers — **not located
  or read this pass**; only indirect mentions surfaced (e.g., NP-completeness of OBDD minimization
  for monotone functions, attributed to Bollig & Wegener, found via a secondary web snippet, not
  verified against the primary source). This is a gap — a dedicated pass against Wegener's book
  table of contents / Bollig's publication list would be needed to close it properly.

## 4. Follow-up pass (2026-12-16, same day) — closing the Coudert-citation gap

Requested by the coordinator after the initial pass flagged (a) no working Coudert citation list,
(b) Nikolskaia 2001 unchecked, (c) Darwiche–Marquis KC map table unverified. DBLP's own API was
unreachable (blocked by an Anubis anti-bot challenge, both via WebFetch and via `curl` with a
custom User-Agent — confirmed by inspecting the raw HTML challenge page). Semantic Scholar's API
also 429'd repeatedly even after retries with delays. **OpenAlex worked** once the correct work
IDs were found by title search (the earlier session's ID guess, W2041268855, was wrong/unrelated —
confirmed again this pass): Coudert SODA'95 = `W2056040613`, Coudert ED&TC'97 = `W4254910020` (DOI
10.1109/edtc.1997.582363, matching the earlier search result — **ID correctness verified**).

### 4a. Coudert SODA'95 citations (49 total, full list fetched via
`api.openalex.org/works?filter=cites:W2056040613&per_page=100`)

Screened all 49 titles for BDD/ZDD size of prime implicants, minimal/maximal elements, Min/Max
operators, monotone functions. Only a handful are plausibly on-topic; the rest are two-level-logic-
minimization tool/application papers (FC-Min, DRedSOP, SOP minimizers, LUT synthesis, etc.),
unrelated BDD application papers (topological sorting, graph algorithms, points-to analysis,
machine learning), or the project's own known papers (Hayase 1996 RIMS, Hayase–Imai 1996/1998 —
already in `docs/background.md`). On-topic candidates, checked individually:

- **K. Hayase, K. Sadakane, S. Tani, "Output-size sensitiveness of OBDD construction through
  maximal independent set problem", COCOON 1995** (OpenAlex W2170207422, DOI 10.1007/BFb0030837).
  **Verified via title/venue lookup (DBLP record found through web search), full text not read**:
  this is the project's *own author's* earlier/companion paper (Hayase, Sadakane, Tani), about
  OBDD construction cost for the maximal-independent-set problem — not an independent external
  validation or refutation of Q. Flagging it for completeness, but it does not close the gap: it
  predates and is by the same author as the Hayase–Imai result already in background.md.
- **D.R. Morrison, E.C. Sewell, S.H. Jacobson, "Characteristics of the maximal independent set
  ZDD", J. Combinatorial Optimization 28(1) (2014), 121–139** (OpenAlex W2074844633, DOI
  10.1007/s10878-014-9722-4). **Not verified — full text paywalled, PDF fetch attempts failed**
  (WebFetch returned unreadable binary; no open-access copy found). From search-result summaries
  only (**inferred, not verified**): the paper gives a *direct top-down* ZDD construction for the
  set of maximal independent sets of a graph, with a vertex-ordering-dependent Fibonacci-number
  bound on ZDD width. This is topically adjacent to Q (independent sets of a graph form a
  downward-closed family; maximal independent sets are the "Max" of that family, dual to our
  "Min" on upward-closed families) but **does not appear to compare the ZDD size of the full
  independent-set family against the ZDD size of its maximal elements** — it only bounds the
  output ZDD's own width directly, not as a function of an input OBDD/ZDD size. So even at face
  value it would not resolve Q; worth a dedicated re-check with full-text access if this project
  ever needs a MIS-specific angle.
- Everything else in the 49 (e.g., "Randomized OBDD-Based Graph Algorithms", "OBDDs and (Almost)
  k-wise Independent Random Variables", "A canonical generalization of OBDD" via later searches,
  "On a new Boolean function with applications") was screened by title/abstract and judged
  off-topic for Q (different problems: random self-reducibility, pseudoproduct synthesis, general
  BDD algorithm engineering). Not read in full.

**Conclusion for 4a: closing the gap did not surface any new paper that resolves Q.** The citation
list is dominated by applied logic-synthesis tooling papers, as expected for a widely-used
practical algorithm paper.

### 4b. Coudert ED&TC'97 ("Solving graph optimization problems with ZBDDs") citations (40 total,
full list fetched via `api.openalex.org/works?filter=cites:W4254910020&per_page=100`)

Screened all 40 titles. Most are ZDD/family-algebra survey or application papers from the
Minato/NTT/Hokkaido school (VSOP calculator, hypergraph transversal, frequent-pattern mining,
points-to analysis, graph-counting competitions, etc.) — expected, since this is the paper that
introduced the "maximal/minimal/nonsuperset/nonsubset" family-algebra operations that later authors
build on. On-topic candidates, checked:

- **Nakamura, Nishino, Denzumi, arXiv:2403.05074 (ISAAC 2024)** — already covered in depth in
  Section 3c above (Theorem 11, verified in text). Appears here too since it cites both Coudert
  papers.
- **S. Denzumi, M. Nishino, N. Yasuda, "Generalization of Family Operations on ZDDs", IEICE
  Trans. Information and Systems, 2025** (OpenAlex W4415715434, DOI
  10.1587/transinf.2025EDP7062). **Verified in full text** (downloaded the open-access J-STAGE PDF
  directly and read it end to end). This paper proposes a generic algorithm *template* (filter /
  generator / collector) that reproduces existing ZDD family-algebra operations — including
  Minimal (F^↓) and Maximal (F^↑), per their Table 2 — without new worst-case complexity analysis
  of its own. It explicitly **cites Nakamura et al. [11] (arXiv:2403.05074) for the fact that
  "many known family-algebra operations require exponential time in the worst case"** (Sec. 2,
  "Related Work") but does not add a new bound and does **not** mention monotone functions,
  upward-closed families, or Hayase–Imai anywhere. Not relevant to resolving Q — it is a software-
  engineering / algorithm-design paper, not a complexity paper.
- **"A General Framework for Parallel Unary Operations on ZDDs"** (2014, LNCS, OpenAlex
  W588649876, DOI 10.1007/978-3-319-13186-3_44). **Not verified** — only the Springer landing page
  (not the paper) could be fetched; paywalled. By title, this is about *parallelizing* existing
  unary ZDD operations (which include Min/Max) for performance, not about worst-case size bounds.
  **Inferred only, not read.**
- Everything else in the 40 was screened by title and judged off-topic (graph coloring pricing,
  bytecode analysis, reconfiguration problems, resolution proof complexity, etc.). Not read in
  full.

**Conclusion for 4b: no new paper resolving Q.** The one complexity result among these 40+49
citations remains Nakamura–Nishino–Denzumi (already fully analyzed in Section 3c), which does not
apply to monotone/upward-closed families.

### 4c. Nikolskaia 2001, "Size of OBDD representation of 2-level redundancies functions" (TCS 255
(2001), 615–625, DOI 10.1016/S0304-3975(00)00368-6, authors M. Nikolskaïa and L.G. Nikolskaïa)

**Could not obtain the full text or even the abstract** — ScienceDirect returned HTTP 403, Crossref
and Semantic Scholar both return `abstract: null` (Semantic Scholar explicitly flags: "the
following paper fields have been elided by the publisher: {'abstract'}"), and no open-access
mirror or preprint was found. **This item remains unverified**, title-only. Per the task's own
note (not fetched, just reasoning from the title in good faith): "2-level redundancies" functions
most plausibly refers to the two-level-logic redundant-term notion from Coudert's own SOP-
minimization line of work (a redundant prime implicant/term, cf. Section 2.1 of Coudert's SODA'95
paper) — i.e., this is very plausibly a logic-synthesis OBDD-size paper in the Coudert tradition,
**but I cannot confirm it says anything about the monotone/upward-closed Min operation or about
Q**, and I am not willing to assert a content claim about a paper I could not read even partially.
Flagging as a genuine, still-open gap: if this project needs it closed, the next step would be
inter-library loan / institutional access to Theoretical Computer Science vol. 255, or contacting
the authors.

### 4d. Darwiche–Marquis "A Knowledge Compilation Map" (JAIR 17 (2002), 229–264) — PI
transformation table, re-attempted

**Resolved this pass — verified in text.** Downloaded the arXiv preprint (arXiv:1106.1819, a later
self-archived copy of the same map/survey content) as a real PDF (36 pages) and extracted text
with `pdftotext`. Found the master succinctness/compactness table (captioned "Table 13" in this
version, with legend: PI = Prime Implicates, IP = Prime Implicants — note the paper's naming is
the reverse of this project's informal usage, so their "IP" is our "prime implicants"). **Verified
entry: row OBDD, column IP = "6≤"** (a "6≤" entry means "OBDD is NOT polynomially translatable
into IP", i.e., there exist OBDD-representable functions whose prime-implicant form provably
cannot be produced with only polynomial size increase). The justification given (Table 13's proof,
citing **Wegener 1987, Theorem 6.2, p. 436**) uses a family of n²-variable functions encoding
n-vertex digraphs with a k-clique-detection property: for suitable k, every FBDD (hence OBDD) is
polynomial, but the function has only a cubic number of prime implicants/implicates, and the
argument shows FBDD 6≤ IP and (via negation-closure of FBDD) FBDD 6≤ PI, extended to OBDD via
FBDD ≤ OBDD ≤ OBDD<. **This is a general (non-monotone) result** — I searched the whole paper text
for "monoton" and found exactly one unrelated occurrence (a remark about "monotone Krom formulas"
in a #P-completeness discussion elsewhere, Proposition/Lemma unrelated to this table). **The KC
map does not discuss the monotone-restricted version of Q at all**, and does not cite Hayase–Imai
or Coudert's open question by name (it cites Coudert only via the general two-level-minimization
literature, not checked exhaustively this pass). So: this closes the "is OBDD→PI transformation
polynomial in general" question (no, it's not, citably via Wegener 1987 as relayed by Darwiche–
Marquis 2002 Table 13) but, as already suspected, **says nothing about the monotone/upward-closed
case that is this project's actual Q**.

## Summary verdict (updated 2026-12-16, after the follow-up pass)

**Q remains unresolved by everything found across both passes.** No paper — citing Hayase–Imai,
citing either Coudert paper (now confirmed via a full, correctly-identified citation list: 49
citations of SODA'95, 40 of ED&TC'97), or surfaced by targeted search — proves or disproves
"OBDD(χ(PI(f))) ≤ poly(n, OBDD(f)) for monotone f" in either the Q-same or Q-best order regime.

What the follow-up pass added:
- **The Coudert citation-list gap is now closed**: both full lists (49 + 40 works, correct OpenAlex
  IDs W2056040613 / W4254910020) were fetched and screened by title; only two papers were on-topic
  enough to read further (Nakamura–Nishino–Denzumi, already known from pass 1, and Denzumi–
  Nishino–Yasuda 2025's "Generalization of Family Operations on ZDDs", newly found and read in
  full — an algorithm-template paper with no new complexity bound, no monotone discussion). No
  resolution of Q found among either list.
- **The Darwiche–Marquis Knowledge Compilation Map gap is now closed**: verified in text (Table
  13, row OBDD / column IP = "6≤", justified via Wegener 1987 Thm 6.2) that OBDD→prime-implicants
  translation is *not* polynomial **in general** — but the map does not address the monotone-
  restricted case at all (confirmed by a full-text search for "monoton*" turning up only one
  unrelated passage). So this is a genuine, citable "no" for the unrestricted question, with **no
  bearing on Q**, which is specifically about monotone/upward-closed inputs.
- **Nikolskaia 2001 (TCS) remains unverified** — full text/abstract inaccessible (paywalled,
  Crossref/Semantic Scholar/ScienceDirect all returned nothing usable). Title suggests a two-level-
  redundancy OBDD-size result in the Coudert tradition, but this is not confirmed and no claim
  about its content should be relied on. Genuine remaining gap if exhaustiveness is required.
- Wegener/Bollig's book-length treatment of monotone BDDs was **not** pursued further this pass
  (out of scope for the specific coordinator ask); still an open follow-up if needed.

The most relevant nearby result remains Nakamura–Nishino–Denzumi (ISAAC 2024, Theorem 11): an
all-orders exponential blow-up for the abstract Min/Max set-family operator, but for a family
that is demonstrably **not** upward-closed — evidence about the operator's worst-case behavior on
general families, not a resolution of Q. No paper found in either pass connects the Min/Max-
operator complexity line of work (Coudert → Knuth → Nakamura et al. → Denzumi et al.) to the
monotone-function / Hayase–Imai line of work; they appear to be two disconnected literatures as of
this search.
