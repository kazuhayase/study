# Novelty check for G_m (three-level slice) — 2026-12-17 (literature-scout)

Claim checked: monotone G_m, n = m + O(log m), OBDD O(m^3) under one order, but OBDD/ZDD of
chi(PI(G_m)) >= 2^{m/3 - O(log m)} under EVERY order (Q-same and Q-best both "no").
Labels: **verified** = read in text; **abstract-only**; **not verified**.

## Verdict: NOTHING FOUND (no prior art for the result or its construction). Not a proof of absence.

No paper found that (a) gives a monotone/upward-closed family with small OBDD/ZDD/FBDD/d-DNNF but
large OBDD/ZDD of its minimal true points, (b) states Min on upward-closed ZDDs is exponential,
or (c) uses slice function + modular weighted-sum index + code for this purpose.
Remaining gaps are paywalled/unreadable items in section 3.

## 1. Papers citing Nakamura–Nishino–Denzumi (arXiv:2403.05074 / ISAAC 2024, LIPIcs 322:52)
- arXiv has only v1, v2 (v3 returns 404; submission history lists v1,v2 only) — **verified**. No
  monotone case added there.
- Semantic Scholar citations endpoint: 0 results; OpenAlex cites filter on W4392678234: 0 results
  (**verified, but indexes lag**). Title-search surfaced these that cite/relate:
  - Denzumi–Nishino–Yasuda, IEICE 2025 — already DONE (no new bound).
  - Emoto–Iwamasa–Minato, "On the sizes of BDDs and ZDDs representing matroids", TCS 2026 (online 2025),
    DOI 10.1016/j.tcs.2025.115591, arXiv:2404.14670 — **read (arXiv text)**. Relevant CONTRAST, not prior art:
    Thm 3.5 (and statement after it): for a matroid, ZDD of the bases (= Max of the downward-closed
    independence family) has exactly the same size as the ZDD of the independent sets, same order
    (obtained by redirecting 0-arcs to 0-terminal). So for matroids Min/Max is size-preserving; for
    general clutters they show a counterexample to that transformation (Fig. 3.1). Says nothing about
    general monotone families. Good "related work" sentence: our blow-up must exploit non-matroid structure.
- No journal/follow-up by Nakamura et al. on upward-closed families found (abstract-level search only).

## 2. Fault-tree / Rauzy line
- A. Rauzy, "New algorithms for fault trees analysis", Reliab. Eng. Syst. Saf. 59(2):203–211, 1993,
  DOI 10.1016/0951-8320(93)90060-C (519 cites in S2): closed access, **not verified**. Only known from citing
  papers/abstract: BDD-based minimal-cutset extraction via a "minimization" of the BDD. I did NOT see any
  statement about worst-case size of the minimal-solution diagram. USER TO FETCH.
- A. Rauzy, "Mathematical foundations of minimal cutsets", IEEE Trans. Reliab. 50(4):389–396, 2001, DOI
  10.1109/24.983400: closed, **not verified**; IEEE abstract (via search snippet) says minimal cutsets differ from
  prime implicants; no size bound mentioned in the abstract. USER TO FETCH.
- Rauzy–Dutuit 1997 (Aralia, prime implicants of coherent/non-coherent fault trees): no OA copy; **not verified**.
- Open-access fault-tree papers checked and found to contain NO lower bound on size of the minimal-cutset diagram:
  Banov–Šimić, "On Minimal Cut Sets Representation with BDDs", J. Energy 71(4), 2022 (empirical, **read by keyword scan**);
  Fast-MCS (arXiv:2602.16686, keyword scan: no worst-case/blow-up discussion, cites Rauzy 2001 only);
  Yang–Rauzy MDPI Information 10(12):368 (2019) "Decision Diagram Algorithms to Extract Minimal Cutsets of Finite
  Degradation Models" (**abstract only**; PDF blocked by the publisher).
- Hayase–Imai TOCS 1998 itself is cited by Rauzy 2001 (already known). Web-summary snippet of the Hayase–Imai abstract says the
  prime-implicant OBDD "cannot be obtained output-size-sensitively" in the worst case — that is a TIME statement (PRIME-POSITIVE),
  consistent with background.md ("indirect evidence"); **abstract not retrievable by API (elided), not verified**.

## 3. Books
- Wegener, *Branching Programs and BDDs* (SIAM 2000): no full text; no table of contents obtained. **Not verified.** The only
  Wegener result used elsewhere in this project is Wegener 1987 Thm 6.2 (via the KC map). USER may check the index for
  "prime implicant", "monotone".
- Knuth TAOCP 4A §7.1.4: not available. Verified indirectly (via Nakamura et al., read earlier and Gainer-Dewar–Vera-Licona,
  arXiv:1601.02939 §4.2.5, **read**): Knuth ex. 236–237 ask for minimal-hitting-set via BDD operations and Knuth states worst-case runtime
  unknown; Nakamura et al. say they resolve the open problem for family-algebra ops. Nothing found stating a monotone-input
  Min bound. **Exercise text not verified.**

## 4. XAI / knowledge compilation (all open-access, **read by keyword scan + targeted passages**)
- Shih–Choi–Darwiche, IJCAI 2018 (ijcai.org/proceedings/2018/0708): PI-explanations of an OBDD classifier via Coudert–Madre
  recursion (Alg. 4 pi-cover, Alg. 5 pi-inst), output is a 3-valued ODD. Only says "a function may have exponentially many
  prime implicants"; reports sizes empirically (Table: ODD sizes on 4 datasets). Thm 4: for monotone classifiers, MC- and PI-explanations
  relate. NO worst-case ODD-size bound. Not prior art.
- Darwiche–Hirth, "On the (Complete) Reasons Behind Decisions" (arXiv:2002.09284, JoLLI 2022): reason circuit is a monotone NNF of
  linear size whose PIs are the sufficient reasons; says number of reasons can be exponential. This is compatible with our result:
  they never claim the PI family itself has a small diagram. Not prior art.
- de Colnet–Marquis, "On the Complexity of Enumerating Prime Implicants from Decision-DNNF Circuits" (IJCAI 2022, arXiv:2301.13328):
  Enum-IP from dec-DNNF is in IncP (so output-polynomial TIME in the number of PIs); Prop. 16: Enum-SR from OBDD in OutputP implies
  hypergraph-transversal enumeration in OutputP. Concerns enumeration time / explicit PI count, not DD size of PI family. Related to
  the time question, not prior art. (Also notes: deciding if k sufficient reasons exist is NP-hard even for monotone f, citing Marques-Silva 2021 Thm 3.)
- Marques-Silva et al., ICML 2021 "Explanations for monotonic classifiers" (arXiv:2106.00154) and Audemard et al., KR 2021 "On the
  computational intelligibility of Boolean classifiers" (arXiv:2104.06172): no mention of OBDD/ZDD size of the explanation family
  (keyword scan: no OBDD/ZDD hits in either; "exponential" refers to number of explanations / running time). Not prior art.
- Huang–Izza–Ignatiev–Marques-Silva 2021 (graph-based classifiers): **not checked** (not fetched).
- KC map (Darwiche–Marquis) Table 13: DONE earlier — general case only, silent on monotone.

## 5. Hypergraph transversal / Minato–Toda
- Toda, "Hypergraph Transversal Computation with BDDs", SEA 2013 (DOI 10.1007/978-3-642-38527-8_10): no OA text; **not verified**.
  Per Gainer-Dewar–Vera-Licona (read): bounds are expressed via sizes of intermediate BDD/ZDD, "incommensurable" with FK bounds; no
  lower bound claimed there. Knuth/Toda algorithms use a Min step on an upward-closed (hitting set) BDD — exactly our Min on monotone
  input — so a blow-up of Min on upward-closed ZDDs is directly relevant to them; no lower bound found in the literature I could read.

## 6. Nikolskaia 2001 — **verified (read in text, by the user's download; summary supplied by the main session)**
M. Nikolskaia, L. Nikolskaia, "Size of OBDD representation of 2-level redundancies functions", TCS 255 (2001) 615–625,
DOI 10.1016/S0304-3975(00)00368-6. Studies OBDD size of ONE explicit monotone function f = AND_{s in [i]} OR_{t in [j]} (x_t AND y_{s,t}),
n = (i+1)j variables (reliability/cascade redundancy). Upper bound 2^{O(i(j - 2 log i))}; best-order size between Omega(2^{min(i/2, j/2)})
and O(2^{min(i,j)}); polynomial when i or j constant; method: subfunction counting. Cites Hayase–Imai only for "width = number of
distinct subfunctions" (Prop. 4). Does NOT treat prime implicants / minimal cutsets, chi(PI(f)), ZDDs or Min. Not prior art.
(Coudert–Madre cited only as BDD-in-reliability background.)

## 7. Targeted searches (OpenAlex title search + web search)
"slice function"+OBDD+prime implicants; "minimal true points"; "upward closed" ZDD minimal exponential; monotone + all-orders + PI diagram:
no hit beyond Hayase 1996 / Hayase–Imai 1998 (opposite direction, already known) and Nakamura et al. 2024 (non-monotone input). Search engines
and APIs are incomplete for pre-2000 papers and for Japanese-language/RIMS items.

## 8. Items for the user to fetch (paywalled)
1. Rauzy 1993 RESS 59(2):203–211, DOI 10.1016/0951-8320(93)90060-C — look for: statements on the size of the minimal-solution BDD/ZBDD vs
   the BDD of the coherent function; any "worst case" or counter-example.
2. Rauzy 2001 IEEE TR 50(4):389–396, DOI 10.1109/24.983400 — same; plus its use of Hayase–Imai (what claim is cited).
3. Toda SEA 2013, DOI 10.1007/978-3-642-38527-8_10 — complexity analysis of the Min step on upward-closed BDD; any size lower bound.
4. Hayase–Imai TOCS 31 (1998), DOI 10.1007/s002240000104 — re-read abstract/intro for what the authors say about the PRIME-POSITIVE
   worst case ("cannot be output-size-sensitive") to cite accurately.
5. Wegener 2000 SIAM book — index entries "prime implicant", "monotone", "slice"; Knuth TAOCP 4A §7.1.4 ex. 236–237 and any exercise on Min of monotone families.
6. Optional: Rauzy–Dutuit 1997 (Aralia, RESS?) and Yang–Rauzy 2019 (MDPI PDF blocked to scripts; open in a browser).

## 9. Addendum 2026-12-18
- Toda–Minato JSAI 2013 (open Japanese version of Toda SEA 2013's algorithm) **verified in text**: MIN on an
  upward-closed BDD runs in O(|q|·L(q)²), L(q) = max output ZDD size over sub-BDDs (Thm 2); no lower bound.
  G_m shows L(q) can be exponential in |q|. Not prior art. SEA 2013 chapter itself still not read.
- Hayase–Imai wording: per the author's recollection, the remark concerns the "OBDD(f) first" pipeline (opposite
  direction). See notes.md 2026-12-18.
