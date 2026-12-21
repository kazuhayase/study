# Author's review of the technical note (in progress, 2026-12-20)

Questions and requests from the author while reading `docs/technote/note.html`.
Planned fixes are applied together once the review is finished (then rebuild PDF, update pinned commit).

## Requests
- Figures:
  - §2: characteristic function of PI(f) (minimal true points on a small cube)
  - Lemma C: ZDD relabelled x_i -> x_i^+, x_i^- levels skipped (read as 0)
  - §2 bound Z <= sum|S| + 2: zero-suppressed decision tree, internal node = (S ∩ prefix, sigma_i)
  - §3: weight layers of the a-cube with the four cases of G_m (slice picture)
  - §4: OBDD of the a-block as a grid of states (weight, L mod p); small example m=4, p=5
  - Draw our own figures (no copying from Minato/Knuth etc.)

## Clarifications to add to the text
- §3 p < 2m: Bertrand's postulate (Chebyshev); cite it.
- §3 Z_p: integers mod p; only addition is used, primality is needed for the additive theorem in Lemma 3.
- §3 code: any injective weight-t map works; fix a concrete one (lexicographic order of t-subsets of [r]) and give the m=4 example
  (k=2, p=5, r=4, t=2, codes 1100,1010,1001,0110,0101). Say what is used: weight exactly t, and injectivity
  (distinct codewords of equal weight are incomparable).
- §3 "injective" = one-to-one (not many-to-one).
- §3 define supp(a) = {j : a_j = 1}; notation clash between [m] = {1..m} and Iverson bracket [P] -> change one of them.
- §3 explain the slice-function trick in a paragraph (any values on one weight layer keep the function monotone;
  why the third level |a| = k+1 is where the exponential PI family lives).
- §4 explain (k+1)p+2: states (w, L mod p) for w = 0..k, plus "w = k+1" and "w >= k+2" (L irrelevant there); not terminals.
- §4 split the count: a-block m levels x O(mp) = O(m^2 p); y-block only p+3 subfunctions at the cut
  (p conjunctions of t variables: <= pr nodes; threshold [|y|>=t]: O(r^2)); so O(m^2 p + pr + r^2), not (m+r)((k+1)p+2).

## Round 2 (2026-12-20)
- Wants a figure for the level-(k+1) prime implicants: for |a| = k+1, (a, y) is a PI iff |y| = t and y not in C_a.
  Use the m=4 worked example (k=2, p=5, r=4, t=2, codes 1100,1010,1001,0110,0101):
  | a | L(a) | C_a (j -> code(L-j)) | PI y |
  |---|---|---|---|
  | {1,2,3} | 1 | 1->1100, 2->0101, 3->0110 | 1010, 1001, 0011 |
  | {1,2,4} | 2 | 1->1010, 2->1100, 4->0110 | 1001, 0101, 0011 |
  | {1,3,4} | 3 | 1->1001, 3->1100, 4->0101 | 1010, 0110, 0011 |
  | {2,3,4} | 4 | 2->1001, 3->1010, 4->1100 | 0110, 0101, 0011 |
  Explain why y in C_a fails (dropping a_j lands on |a|=k with L-j and y >= code(L-j) -> still true, not minimal),
  and that 0011 (a non-codeword of weight t) is always allowed.
- Make explicit: C_a is a SET of k+1 codewords (not a bitwise union); a has weight k+1 (not t).
- Make explicit: the exponential lower bound comes from the number of DISTINCT sets C_a (>= C(m,k+1)/p),
  i.e. distinct subfunctions after the a-block, not from the number of PIs (a large PI count alone does not force a large ZDD).
- §4: [y >= code(l)] is the AND of the t variables y_i with code(l)_i = 1 (e.g. code = 1100 -> y1 AND y2), a chain of t nodes;
  C(r, t) is the number of candidate codewords, not the size of one function.
- Notation trap found by the author: L(a) = sum_j j*a_j was read with a_j as the index value (1+4+9).
  Write L(a) = sum_{j in supp(a)} j mod p, with a worked value (L({1,2,3}) = 6 = 1 mod 5),
  and write C_a = { code(L(a - e_j)) : j in supp(a) }, noting L(a - e_j) = L(a) - j (drop bit j -> subtract its index j, not 1).
- Prop. D proof: "(c(a_P), L(a_P) mod p, y_Q)" -> drop the redundant "mod p" (L is already defined mod p in §3).
  Keep the reduction in L(a) = L(a_P) + L(a_{P'}) (sum in Z_p). Author confirms the rest of Prop. D is clear.
- §5.1: "code(L(a)-j)" (line 1) vs "code(L(a)-j mod p)" (line 2) is an inconsistency, no intended difference.
  Fix: state once in §3 that arithmetic on L-values is in Z_p (j in [m] read as a residue; distinct since p > m),
  and write code(L(a - e_j)) everywhere.
- §5.1 "at most p vectors a share a set": expand. Define T_a = {L(a) - j : j in supp(a)} subset of Z_p; C_a determines T_a
  (code injective); (T_a, v = L(a)) determines supp(a) = v - T_a; v has p values -> at most p vectors per set.
  Not every v is consistent (upper bound only). Example m=4: a={1,2,3}, T={0,4,3}; v=1 gives {1,2,3};
  v=2 gives {2,3,4} but L({2,3,4}) = 4 != 2, so it is not a second preimage.
- §5.2 Lemma 1: add the m=4 worked table (l=4, y*=0101: R=1 exactly for {1,2,4}, {2,3,4}, {1,3}), note iota is read "iota",
  note y* in C_a <=> iota(a) in supp(a), and that iota = 0 or > m is automatically outside supp(a).
- §5.2 Lemma 2: figure of the edge redirection (y-nodes bypassed to their y*-child; ZDD: skipped y_i with y*_i = 1 -> 0-terminal),
  plus one sentence on why it is needed (orders may interleave a and y).
- §5.2 Lemma 3: add a roadmap paragraph before the proof (fooling-set argument at the cut after s variables; both alpha of
  weight w so (alpha, beta) lands on slice k+1; case Delta = 0 = same sum but different set, case Delta != 0 = shift by Delta;
  existence of beta from the Dias da Silva–Hamidoune bound). Also spell out how (h-1)(|U|-1-h) >= p-1 comes from
  min(p, h'|X| - h'^2 + 1) with h' = h-1, |X| >= |U|-2.
- Lemma 3 proof: show the computation |X| >= |U|-2 (equality when b' in U; |U|-1 when b' outside U), then
  h'|X| - h'^2 + 1 >= (h-1)(|U|-2) - (h-1)^2 + 1 = (h-1)(|U|-1-h) + 1 (increasing in |X|).
- Theorem A proof is one line ("§4 and Lemmas 1–3"): expand to the chain
  any sigma: Lemma 2 -> R's diagram (order sigma|a) -> Lemma 3 (uses Lemma 1's form) -> >= C(s,w); w = floor(m/6);
  then 2^{Omega(n)} since n = m + O(log m). Note that the upper bound only needs pi_0 (Prop. D gives every order).
- After Theorem A: define the ZDD Min operation (Min(F) = inclusion-minimal members of F) and say that for an
  upward-closed F (true points of monotone f) Min(F) = PI(f); Nakamura et al.'s blow-up families are not upward closed.
- Theorem B: author has read it; consider a one-line reading guide ((i) = BDD large / CS small, (ii) = reverse; both every order).
- Comparison with Nakamura–Nishino–Denzumi Thm 11 (Min blow-up) — candidate selling point, NOT yet in the note:
  the true-point family of G_m satisfies their hypotheses (ZDD poly under every order, via Prop. D and the O(n) ZDD/OBDD factor)
  and Min of it = PI(G_m) is 2^{Omega(n)} under every order (Theorem A). Theirs: non-upward-closed input, 2^{Omega(sqrt n)}
  (n = O(m^2) ground elements); they remark that a stronger, closer-to-2^{Omega(n)} example is open.
  So for Min, ours implies theirs as an existence statement and improves the exponent; not an inclusion of theorems
  (they cover other operations). Max via the dual of G_m is plausible but UNVERIFIED.
  Before writing: re-read their paper's remark and send the claim through proof-critic.
- §7: author has read it; Lemma F table (three types of maximal false points) would help as a figure/table.
- §8 Table 2: add a ratio column chi-PI(G_m)/G_m (growth ~1.7-2x per step vs proven 2^{1/3}), explain the columns in the
  caption (all are OBDD sizes, not ZDD), and say explicitly that the table uses pi_0 only (no evidence for "every order").

## Status (2026-12-20)
Applied in commits fba0f69 and 30107a4 (all items above except the Nakamura comparison, which waits for
re-reading their paper and a proof-critic check). Revision reviewed: technote-revision-2026-12-20.md
(accept with fixes; fixes applied). PDF (12 pages) uploaded to Drive folder "BDD" as
Hayase_Coudert_q3_proof_note_draft_20261220.pdf; link in the note pinned to 30107a4e5b8e.

## Second round (2026-12-20, after reading the 20261220 PDF)
Author comments:
- Fig. 3 looked like a BDD/ZDD.
- Fig. 4 and Fig. 5 should be linked: the y sub-BDD hangs below Fig. 4.
- Tr and HIT were not explained.
- The main text should keep only asymptotic results, with the small-n computations in an appendix.

Applied in dbdf32f:
- Fig. 3 is redrawn as a labelled Hasse diagram, with the edges kept clear of the annotations.
- The y sub-OBDDs (the conjunction and the threshold) are drawn at the bottom of Fig. 4. The old Fig. 5 is removed, and the old Fig. 6 is now Fig. 5.
- Tr and the transversal/f^d facts are defined in §7, and HIT/MIN are described in the Toda–Minato paragraph.
- The old §8 is now Appendix A (Table A.1), and the old §9 is now §8.

Reviewed in technote-revision2-2026-12-20.md: accept with fixes, all nits applied. The link is pinned to dbdf32f93df4. The new PDF is in Drive "BDD" as Hayase_Coudert_q3_proof_note_draft_20261220b.pdf.

Open: check the HIT step against the JSAI 2013 text (notes.md records only the MIN step as read).
