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

## 10. Non-monotone check (2026-12-18)

Question: was any example (monotone or not) already published with small OBDD of f but superpolynomial ZDD / CS /
meta-product BDD / TDD of the set of prime implicants (Coudert SODA'95 open question (3), f arbitrary)?
Labels: **verified** = read in text; **abstract-only**; **not verified**. Texts fetched to a scratch dir, not committed.

### Verdict: NOTHING FOUND (no prior art, and no statement that the direction is open or polynomially bounded). Not a proof of absence.
Most of the primary Coudert–Madre/Coudert/Sasao items are paywalled or bot-blocked, so the verdict rests on the items below
plus the earlier sections. The one residual risk is a worst-case remark inside Coudert 1994 / Coudert–Madre 1992–93 / Sasao's TDD chapter.

### 10.1 Read in text (open access), no relevant statement
- Minato, "Fast generation of prime-irredundant covers from BDDs", IEICE Trans. E76-A(6):967 (1993) (Hokkaido eprint PDF): **verified**.
  Produces ONE irredundant prime cover (ISOP), not the set of all PIs. Only size remark: random functions, BDD and cube set both grow
  exponentially (empirical, Table 3). No worst-case comparison of BDD(f) vs diagram of PIs.
- Minato, "Zero-suppressed BDDs and their applications", STTT 3(2):156–170 (2001), DOI 10.1007/s100090100038 (Hokkaido eprint PDF): **verified**
  (keyword scan of whole text + the prime passages). Only says ZBDD beats OBDD by at most a factor n; discusses ISOP and unate cube set algebra;
  no all-primes size bound, no lower bound.
- Mishchenko, "An Introduction to Zero-Suppressed BDDs" (tutorial, 2001; U. Toronto copy): **verified** (keyword scan + Sec. 7.1). Describes the
  Coudert–Madre/Morreale recursion Primes(F) (3 recursive calls on F0, F1, F0&F1) and Cudd_zddPrimes; reports speed on Espresso benchmarks; no size bound.
- Liem–Dubslaff, "Implicit Computation of Filtered Prime Implicants", arXiv:2608.05943v2 (Sept. 2026): **verified** (keyword scan + Sec. 2). Uses
  Coudert–Madre meta-product BDDs with order o1<s1<x1<...; says only "a Boolean function may possess exponentially many PIs [3]" (3 = Chandra–Markowsky-type
  count reference). No worst-case meta-product size result. Not prior art.
- Simon–del Val, "Efficient Consequence Finding", IJCAI 2001 (labri.fr PDF): **verified** (keyword scan). ZBDD prime IMPLICATES from a CNF input;
  only remarks that some theories with exponentially many clauses have poly-size ZBDDs (the opposite, benign direction). Not prior art.
- Iguchi–Sasao–Matsuura, "On Properties of Kleene TDDs", ASP-DAC 1997: **verified** (keyword scan). Only compares node counts of BDD vs Kleene-TDD of the
  SAME function f (N(BDD) <= N(TDD)); nothing about PI-set diagrams.
- Mishchenko-style/ISOP literature and Hayase 1996 itself (RIMS Kokyuroku 950, **verified**, already in background.md): abstract frames the result as
  solving questions in [3]; direction = monotone f with O(n) DNF and exponential OBDD (large BDD(f), small PI-set OBDD side). Opposite direction to G_m.

### 10.2 Abstract / secondary only
- Sasao, "Ternary decision diagrams and their applications" (book chapter, Springer; springerprofessional.de abstract page, **abstract-only**):
  defines ROATDD / PTDD whose 1-paths are implicants / prime implicants; states TDD upper bounds O(3^n/n) (arbitrary) and O(n^3) (symmetric) [exponent
  restored by me from garbled text]; reports a fast all-primes generator. NO PTDD-vs-BDD comparison visible in the abstract. Chapter body **not verified**.
- Marquis, "Knowledge compilation using theory prime implicates", IJCAI 1995: only seen through a ResearchGate abstract snippet (second hand): says a BDD
  compilation can be exponentially smaller than the prime-implicate compilation. That is about the explicit CNF set of prime implicates (count of PIs),
  not a ZDD of the set: it would be the "exponentially many PIs" statement, NOT prior art. **not verified**.
- Remenyte-Prescott & Andrews, "Analysis of non-coherent fault trees using ternary decision diagrams", Proc. IMechE O 222(2) (2008): PDF came back as HTML,
  **not verified**. Fault-tree TDD work; claims, if any, are empirical.

### 10.3 Not obtainable (paywalled or bot-challenged) (user to fetch)
Coudert–Madre DAC 1992 (10.1109/DAC.1992.227866); Coudert–Madre in Sasao (ed.), Logic Synthesis and Optimization, Kluwer 1993 (10.1007/978-1-4615-3154-8_2);
Coudert–Madre RAMS 1993 (10.1109/RAMS.1993.296849); Coudert, Integration 17(2):97–140 (1994) (10.1016/0167-9260(94)00007-7); Sasao TDD chapter body;
Kettle–King–Strzemecki, "Widening ROBDDs with prime implicants", TACAS 2006 (10.1007/11691372_7; Springer served an auth redirect, not followed;
abstract level: uses PIs to widen ROBDDs, no lower-bound claim known); Yasuoka thesis, Kyoto 1997 (repository page returns only a header, JS gate);
core.ac.uk and Kyoto RIMS 876 items returned a Cloudflare / HTML gate (not evaded). Hachtel–Somenzi book, Villa–Brayton–Sangiovanni-Vincentelli: no OA text,
no search hit mentioning a lower bound. Knuth TAOCP 4A 7.1.4: book not available; Knuth's own bdd15.w (ZDD program, cs.stanford.edu) fetched and has NO
"prime" occurrences (**verified** by grep), so no prime-implicant routine/remark there; exercise statements not verified.

### 10.4 Targeted searches
Web + OpenAlex + Semantic Scholar queries combining "prime implicants" with ZBDD/ZDD/meta-product/ternary DD and exponential/lower bound/size: results
only Hayase 1996 (opposite direction), the engineering papers above, a patent remark (US 5434794 snippet, second hand: meta-product size is unrelated
to the cube count; for sparse networks meta-products can get large) and Nakamura et al. 2024 (non-monotone Min/Max on family ZDDs, already screened;
it concerns operations on ZDD inputs, not the PI set of a BDD). No explicit claim that (3) is open beyond Hayase 1996, none of a polynomial bound.

## 11. Dualization blow-up (2026-12-18)

Question: is it known that there are hypergraphs H whose ZDD is poly under every order and whose upward closure f_H has poly OBDD
under every order, yet Tr(H) (minimal transversals = minimal hitting sets) needs 2^{Omega(n)} ZDD size under every order?
Labels: **verified** = read in text (PDF fetched to a scratch dir, not committed); **abstract-only**; **not verified**.

### Verdict
- **Weak variant (a) (no poly-OBDD clause), ZDD input small for every order, Tr(H) exponential for every order: KNOWN**
  = Nakamura–Nishino–Denzumi, Theorem 12 (minimal hitting set part), plus Sec. 3.3 (all orders). **Verified in text.**
- **Fixed-order variant (b): KNOWN a fortiori** (same theorem; they first prove it for one fixed order, Sec. 3.2).
- **Strong claim (with poly OBDD of the upward closure for every order): NOT FOUND.** Not covered by their Theorem 12, and I found no
  other paper. Not a proof of absence (Toda 2013 / Toda 2016 / Hayase–Imai 1998 / Knuth 4A exercises not readable, see below).
- The strong claim is **equivalent to the project's own result** (not an independent new statement), see 11.3.

### 11.1 Closest prior result, verified in text
K. Nakamura, M. Nishino, S. Denzumi, "Single Family Algebra Operation on BDDs and ZDDs Leads To Exponential Blow-Up",
ISAAC 2024, LIPIcs 322, art. 52, DOI 10.4230/LIPIcs.ISAAC.2024.52, arXiv:2403.05074v2. Read the PDF text (pdftotext).
- **Theorem 12 (first half)**: unary operator "minimal hitting set" (their F^sharp = {S : S meets every F in F, S inclusion-minimal}).
  There are families F_m over a ground set Y of m^2 elements with Z(F_m) = O(m^2) (even O(m^4) in the statement) and
  Z(F_m^sharp) = Omega(2^m / poly(m)).
- Construction (verified): Y = m x m grid, F_m = {S_1,...,S_2m} = the m rows and m columns, as sets. Z(F_m) <= sum |S_i| = O(m^2)
  for every order (citing [16], ZDD size bounded by total cardinality). Minimal hitting sets of rows+columns = exactly the permutation
  matrices P_m, so F_m^sharp = P_m, Z(P_m) = Omega(2^m/m) (their Thm 6, from Knuth Thm K).
- **Order regime** (Sec. 3.3, verified): they state "Minimal hitting set: F_m^sharp = P_m", and Z(P_m) = Omega(2^m/m) for every order, hence
  every-order lower bound; the input bound Z(F_m) = O(m^2) is order-free. So variant (a) holds for every order (BDD too, their Sec. 3.5, not re-read by me).
- The same paper's Theorem 11 (maximal/minimal) was already recorded (docs/lit-citations.md 3c). Relation: Thm 11's input family is neither
  upward- nor downward-closed. Thm 12 sharp = "Min applied to the up-closed family Hit(F)" but the paper does NOT state or bound the size of
  Hit(F_m) (the OBDD/ZDD of the up-closed hitting-set family), so it says nothing about Q.
- Their Table 1 lists the Knuth TAOCP 7.1.4 Ex. 203/204/236/243 operations (minimal hitting set is one of them); the paper treats worst-case
  size of one operation, not any structure of upward-closed input. Conclusion lists no monotone/upward-closed restriction.

### 11.2 Other items checked
- Denzumi, Nishino, Yasuda, "Generalization of Family Operations on ZDDs", IEICE Trans. Inf. Syst. 2025, DOI 10.1587/transinf.2025EDP7062 (OA J-STAGE PDF):
  **verified** (keyword scan). Cites Nakamura et al. [11] for the exponential-time lower bounds; gives a template (GenFA) for family algebra incl.
  K-hitting sets. No new size lower bound, no monotone-input statement.
- T. Toda, "Hypergraph Transversal Computation with Binary Decision Diagrams", SEA 2013, LNCS 7933:91-102, DOI 10.1007/978-3-642-38527-8_10:
  Springer PDF returned an HTML gate, **not verified** (S2: CLOSED). Second hand (Gainer-Dewar & Vera-Licona, SIDMA 2017, arXiv:1601.02939, Sec. on Toda,
  **verified** that passage): complexity bounds are in terms of intermediate BDD/ZDD sizes, "incommensurable" with FK bounds; no output-size lower bound mentioned.
  Already covered via Toda–Minato JSAI 2013 (Sec. 9).
- T. Toda, "Dualization of Boolean functions using ternary decision diagrams", Ann. Math. Artif. Intell. 2017 (online 2016), DOI 10.1007/s10472-016-9520-z:
  closed access, abstract level only (TDD to represent sets of products, DB-TDD tool). **not verified**; nothing on worst-case output size seen.
- Hayase–Imai, "OBDDs of a monotone function and its prime implicants", Theory Comput. Syst. 31 (1998) 579-591 (DOI 10.1007/s002240000104): closed, **not re-read**.
  Per Sec. 9 / background.md its direction is the opposite one (large OBDD(f), small PI-set OBDD).
- Gainer-Dewar & Vera-Licona, "The minimal hitting set generation problem: algorithms and computation", SIAM J. Discrete Math. 31(1) (2017), arXiv:1601.02939:
  survey/experiments; **verified** keyword scan: no ZDD size lower bound. Not prior art.
- Emoto, Iwamasa, Minato, "On the sizes of BDDs and ZDDs representing matroids", Theor. Comput. Sci. 2025, DOI 10.1016/j.tcs.2025.115591: **abstract-only**
  (sizes of BDD/ZDD of matroids, upper bounds via minors/pathwidth). Not about dualization of arbitrary monotone families; could contain a remark on dual matroids: not verified.
- Moreno-Resa, Saenz-de-Cabezon, "A BDD-Engine for Computations on Monomial Ideals", ISSAC-type 2026, DOI 10.1145/3815436.3815467: abstract only (ACM served HTML).
  Monotone-function/BDD representation of square-free monomial ideals incl. Alexander dual (= transversal hypergraph); experiments, no lower bound claimed in abstract. **not verified**.
- Horiyama–Ibaraki, "Translation among CNFs, characteristic models and OBDDs", IPL 2003, DOI 10.1016/S0020-0190(02)00374-5: cites Fredman–Khachiyan; no abstract available. **not verified**, Horn-oriented.
- Knuth, TAOCP 4A 7.1.4 (Ex. 236 minimal hitting set, Ex. 243 closure): book not available; prefascicle 1b (2008 PS) fetched but searching for "hitting" found nothing (the exercise
  is not in that draft or is encoded away). Exercise answers **not verified**.
- Citation graphs: Toda SEA 2013 (Semantic Scholar, 33 citing items) and Fredman–Khachiyan 1996 (1000+ citing, filtered by titles with decision diagram/BDD/ZDD/OBDD/symbolic: 5 items:
  Moreno-Resa 2026, Scenario Aggregation with BDDs 2017, Toda 2013, Horiyama–Ibaraki 2003, Gonzalez-Guevara 2019): none states a ZDD/OBDD size blow-up for Tr(H).
  Nakamura 2024 has no citing items in Semantic Scholar yet. Darwiche–Marquis map: no dualization/Tr query (prime implicate statements only, covered Sec. 10).

### 11.3 Relation of the strong claim to Q (our own derivation, **inferred**, no new literature)
With f_H = OR_{S in H} AND_{i in S} x_i (upward closure of H) and f_H^d(x) = NOT f_H(NOT x) = AND_S OR_{i in S} x_i = indicator of Hit(H):
(i) OBDD_pi(f^d) = OBDD_pi(f) for every order (swap inputs and output); (ii) Tr(H) = Min(Hit(H)) = PI(f_H^d).
So "OBDD(f_H) poly for every order, ZDD(Tr(H)) exponential for every order" says exactly: monotone g = f_H^d with poly OBDD under every order and
exponential PI-set ZDD under every order, i.e. the Q-same/Q-best denial for g. It is the G_m statement. Nakamura's grid example (rows+columns) is NOT such an example:
its f_H = "some row or some column is all ones" and f^d = "every row and column has a one"; I expect OBDD(f^d) to be exponential for the natural orders
(only inferred, not computed; one would need an all-orders argument). So the literature gives the weak variant only; the poly-OBDD clause is where our result adds content.

### 11.4 Net effect on novelty
Safe wording: "Nakamura–Nishino–Denzumi (Thm 12) show that minimal hitting sets of a poly-ZDD hypergraph can need exponential ZDD size for every order; we show this persists
even when the hypergraph's up-closure (equivalently the dual monotone function) has poly OBDD for every order." The weaker blow-up itself must not be claimed as new.
