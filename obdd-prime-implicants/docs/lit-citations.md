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

## Summary verdict

**Q is not resolved by anything found in this search.** No paper — citing Hayase–Imai, citing
Coudert, or surfaced by targeted search — proves or disproves "OBDD(χ(PI(f))) ≤ poly(n, OBDD(f))
for monotone f" in either the Q-same or Q-best order regime. The most relevant nearby result
(Nakamura–Nishino–Denzumi, ISAAC 2024, Theorem 11) proves an all-orders exponential blow-up for
the abstract Min/Max set-family operator, but for a family that is demonstrably **not**
upward-closed, so it is evidence about the operator's *worst-case* behavior on general families,
not a resolution of Q, and the authors draw no connection to the monotone-function / Hayase–Imai
framing. Two leads remain unverified due to tool/access limits this pass: (1) the Knowledge
Compilation Map's exact PI-transformation table entry, and (2) Wegener/Bollig's treatment of
monotone BDDs — both worth a focused follow-up.
