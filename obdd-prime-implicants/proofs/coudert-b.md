# Answer to Coudert's question (b) in its original form

**Status: reviewed (2026-12-18).** §1–§4 (Lemma C, Theorem B, Corollary): proof-critic (fresh context) *accept with fixes*,
fixes applied (`proofs/reviews/coudert-b-2026-12-18.md`). §5 (Proposition D, proposed by that reviewer): a second fresh
proof-critic *accept with fixes* (presentation plus one minor gap), fixes applied (`proofs/reviews/coudert-b-propD-2026-12-18.md`).

## 1. The question as stated (verified against the source)

O. Coudert, "Doing two-level logic minimization 100 times faster", SODA 1995. Its §4 (Conclusion) lists five open questions,
numbered (1)–(5). Read in the PDF the user supplied (2026-12-18):

> (3) What is the relation between the size of a BDD and the size of the CS of the set of its prime implicants?

In this project it is called **(b)** (docs/background.md; (a) is Coudert's (2), SOP size vs BDD size). The setting, from the
same paper:
- **f is an arbitrary Boolean function**, not necessarily monotone; its prime implicants are products of literals.
- **CS (combinational set), Appendix B:** a set of products is a family of subsets of the 2n literal-variables
  L = {x_1⁺, x_1⁻, …, x_n⁺, x_n⁻}. Its CS is "another compacted representation of f's Shannon tree", obtained by "sharing all
  isomorphic graphs, and eliminating vertices whose left hand side branch is 0", citing Minato's ZBDD paper [21]. Read
  literally with Fig. 2's convention (left = 0-branch), this is not Minato's rule. Figure 3 shows that the 1-branch is meant
  (checked by the reviewer on the rendered page and by computation):
  - The dotted path for b¬d goes left at a⁺ and a⁻ and right at b⁺ and d⁻, so left = 0 in Fig. 3 too.
  - Five of the eight internal nodes keep a 0-branch to terminal 0, while none has a 1-branch to 0.
  - One node (printed "b+", evidently b⁻) has both branches to c⁻, which BDD reduction would remove.
  - The figure is exactly the Minato ZDD of P in the order a⁺<a⁻<…<d⁻ (8 internal nodes).

  So a CS is the ZDD of the family over L, in some order of L. Under the literal reading, the diagram would be the ZDD of
  {L∖p : p ∈ P}. Its size is within a poly(n) factor of the ZDD of P: both are within O(n) of the OBDD of χ_P over L, and
  negating the variables does not change OBDD size. So Theorem B and the Corollary do not depend on the reading; only the
  exact equality in Lemma C does. "Attributed edges" for the empty set are mentioned as an option. They change sizes by at
  most a factor 2, or by an additive O(n).
- **No variable order is specified** for either diagram, and nothing ties the CS order to the BDD order.
- Footnote 6 (attached to question (4)): for any set of m products on n variables, "the size of its CS is bound by
  O(n × m)", for any variable ordering. So a large CS of PI(f) needs many prime implicants. (Proved independently in §4, proof of (i).)

**Reading of "relation".** Coudert uses "relation" for size bounds. §1 says "there is no relation between the size of a BDD
or a CS and the number of elements of the set they represent", and in (2) he conjectures a non-polynomial gap "for all
variable orderings". Hayase 1996 read (3) the same way, including "arbitrary different variable orderings", and left it
"open partially". We therefore ask whether either size is bounded by a polynomial in n and the other size. This is the
poly(n, ·) form fixed in docs/notes.md (2026-12-17, "Formulation confirmed"). **The answer below is "neither, even for monotone
f, and even when each diagram uses its own best order".**

## 2. Notation

For a family F ⊆ 2^{[n]} and an order σ of [n], Z_σ(F) is the size of the reduced ZDD of F, and B_σ(f) the size of the
reduced OBDD of f (both counting terminals; ±O(1) conventions do not matter). For an order τ of the 2n-element set L,
CS_τ(P) is the size of the reduced ZDD over L of a set of products P.

For monotone f, PI(f) consists of positive products; identify each with its set of variables, a minimal true point.

## 3. Lemma C (CS of a positive family = ZDD over the n variables)

Let F ⊆ 2^{[n]}, viewed as the set of positive products P_F = {∧_{i∈S} x_i : S ∈ F}, i.e. a family over L in which no x_i⁻
ever occurs. For every order τ of L, CS_τ(P_F) = Z_σ(F), where σ is the order of [n] induced by τ on x_1⁺, …, x_n⁺.

*Proof.* Take the reduced ZDD D of F in order σ and relabel each node x_i as x_i⁺. The paths of D respect τ, because σ is the
order τ induces on the x⁺. Read in order τ, D is therefore an ordered diagram over L. A path skips every x_j⁻, so x_j⁻ is
read as 0 (absent). This is correct because no member of P_F contains x_j⁻. Skipped x_j⁺ are read as 0 exactly as in D. So D
represents P_F over L. D is reduced as a ZDD: no node has a 1-edge to the 0-terminal, and no two nodes are isomorphic, because
the relabelling is injective. By canonicity of reduced ZDDs for a fixed order, D is the CS of P_F in order τ. The cases F = ∅
(0-terminal) and ∅ ∈ F (empty product) are covered, since the relabelling leaves terminals and edge structure unchanged. ∎

(Remark: zero-suppression makes the x⁻ variables free. This is why the "BDD vs CS" comparison for monotone f is exactly the
project's "OBDD(f) vs ZDD(PI(f))" comparison. Lemma C was also checked by computation on 300 random families, n ≤ 7, with
random orders τ of all 2n literal-variables.)

## 4. Theorem B

**(i) [Hayase 1996, RIMS Kôkyûroku 950, Thm 3.3 with Lemmas 3.2–3.4; journal version Hayase–Imai, Theory Comput. Systems 31
(1998), theorem number there not checked].** For f_k = ¬χ(IS(M_k)) on the k×k mesh (n = k²), f_k is monotone, B_π(f_k) =
2^{Ω(√n)} **for every order π**, and CS_τ(PI(f_k)) < 4n + 2 **for every order τ of L**.

**(ii) [this project, proofs/slice-weighted-sum.md, status reviewed round 2].** For m ≥ 16, G_m is monotone on
n = m + O(log m) variables, B_{π0}(G_m) = O(m³) = O(n³) for the explicit order π0, B_π(G_m) = poly(n) for **every**
order π (Proposition D, §5), and CS_τ(PI(G_m)) ≥ C(⌊m/3⌋, ⌊m/6⌋) = 2^{Ω(n)} **for every order τ of L**.

**Corollary (answer to (b)).** Neither size is bounded by a polynomial in n and the other size, even restricted to monotone
functions and even when each diagram uses its own best order:
- min_π B_π(f) ≤ poly(n, min_τ CS_τ(PI(f))) fails by (i);
- min_τ CS_τ(PI(f)) ≤ poly(n, min_π B_π(f)) fails by (ii), and even min_τ CS_τ(PI(f)) ≤ poly(n, max_π B_π(f)) fails
  (Proposition D).

A fortiori both fail under any coupling of the two orders. For definiteness, call an order τ of L and an order π of [n]
*coupled* if π is the order τ induces on x_1⁺, …, x_n⁺. For monotone f, the coupled statement is the project's Q-same with n
in the bound, by Lemma C and because ZDD and OBDD sizes differ by a factor O(n). In (i) both bounds hold for every order. In
(ii) the CS lower bound holds for every τ, in particular for every τ coupled to π0. Since monotone functions are a special
case, both inequalities also fail for arbitrary f.

### Proof

(ii) PI(G_m) is a family of positive products. By Lemma C, CS_τ(PI(G_m)) = Z_σ(PI(G_m)) for the induced order σ of [n].
The ZDD form of the lower bound in proofs/slice-weighted-sum.md (the ZDD versions of Lemmas 2–3, given right after the
Theorem) gives Z_σ(PI(G_m)) ≥ C(⌊m/3⌋, ⌊m/6⌋) for every σ, m ≥ 16. Hence the bound holds for every τ. The upper bound
B_{π0}(G_m) = O(m³) is part (i) of that file. n = m + O(log m) gives 2^{Ω(m)} = 2^{Ω(n)} and O(m³) = O(n³).

(i) The OBDD lower bound for every order is Hayase 1996, Thm 3.3 (cited, not re-proved here). The exponent 2^{Ω(√n)}: Lemma 3.2
gives a path collection on ≥ 3k/640 vertices, and Lemmas 3.3–3.4 give middle-level width ≥ φ^{3k/640} (reviewer's reading of
the OCR-degraded open-access text; path-collection properties not re-checked in detail).

f_k(x) = 1 iff the vertex set x contains both ends of some edge of M_k, so PI(f_k) = E(M_k), viewed as 2-element sets. By
Lemma C, CS_τ(PI(f_k)) = Z_σ(E(M_k)). In the zero-suppressed decision tree of a family F in order σ, every internal node has
the form (S ∩ {σ_1..σ_{i−1}}, σ_i) for some S ∈ F with σ_i ∈ S. The reduced ZDD is a quotient of this tree, so
Z_σ(F) ≤ Σ_{S∈F}|S| + 2. This also proves Coudert's footnote 6, so the argument does not rest on his "we can easily show".
For F = E(M_k), Z_σ ≤ 2|E| + 2 = 4k(k−1) + 2 < 4n + 2 for every σ. ∎

(Computed by the reviewer, k = 2..8, 50 random orders plus row-major: maxima 8, 20, 38, 62, 92, 128, 170, all ≤ 2|E| + 2.)

## 5. Proposition D (G_m has a polynomial OBDD under every order) — reviewed

Proposed by the reviewer of §1–§4; reviewed separately (fresh context).

**Proposition D.** For every m ≥ 3 and every order π of the n = m + r variables of G_m, B_π(G_m) = O(n · m³ log m) =
O(n⁴ log n) = poly(n).

*Proof.* From the four cases of the definition, G_m(a, y) = H(c(a), L(a), y) with c(a) := min(|a|, k+2), where H = 0 for
c < k, H = [y ≥ code(L)] for c = k, H = [|y| ≥ t] for c = k+1, and H = 1 for c = k+2. Only the case c = k uses L. For a
partition of the a-variables into a read part P and an unread part P′, L(a) = L(a_P) + L(a_{P′}) mod p and
c(a) = min(c(a_P) + |a_{P′}|, k+2). So after any prefix of π that fixes a_P and y_Q, the subfunction is
(a_{P′}, y_{Q′}) ↦ H(min(c(a_P) + |a_{P′}|, k+2), L(a_P) + L(a_{P′}) mod p, y_Q ∪ y_{Q′}). It is determined by the triple
(c(a_P), L(a_P) mod p, y_Q), whatever the interleaving: y's read before some a's are carried along unchanged. The triple takes
at most (k+3) · p · 2^{q_i} values, where q_i is the number of y-variables among π_1, …, π_{i−1}.

In the reduced OBDD for π, every node labelled π_i represents a subfunction G_m|_ρ for some assignment ρ to π_1, …, π_{i−1}
(take a root-to-node path; variables it skips do not affect the subfunction). Distinct nodes represent distinct functions. So
level i has at most (k+3) · p · 2^{q_i} ≤ (k+3) · p · 2^r nodes.

By minimality of r, C(r−1, ⌊(r−1)/2⌋) < p. Since C(N, ⌊N/2⌋) ≥ 2^N/(N+1) (it is the largest of N+1 coefficients summing to
2^N), with N = r−1 we get 2^{r−1} < rp, so 2^r < 2rp and r = O(log m). Each level thus has < (k+3) · 2rp² = O(m³ log m)
nodes. There are n levels, so B_π(G_m) ≤ n · (k+3) · 2rp² + 2 = O(n · m³ log m). As m ≤ n ≤ m + r, this is
O(n⁴ log n) = poly(n), for every m ≥ 3. ∎

Numerical evidence (not proof; reviewer's scripts `experiments/check_propd_orders.py` (seed 1) and
`experiments/check_propd_climb.py`, which count per-level nodes from an independent numpy truth table and agree exactly with
`obddpi.size` wherever both were computed):
- m = 3..16, 30 or 15 random orders plus 9 structured ones (y first, a reversed, y interleaved, …): every level obeys
  nodes ≤ min((k+3)·p·2^{q_i}, 2^i), with 0 violations.
- Worst sizes found: 178, 543, 1382, 2910, 5680, 8375 at m = 6, 8, 10, 12, 14, 16 (π0: 64, 144, 236, 386, 638, 880). An
  adversarial swap hill-climb reached 181, 631, 1736, 3467 at m = 6, 8, 10, 12. The proven bound is far above (e.g. 839258 at
  m = 16).
- The arithmetic 2^r < 2rp was checked for all m = 3..20000 (in fact 2^r < rp there).

## 6. Remarks

1. In (ii) the BDD of f is polynomial for **every** order (Proposition D), while the CS of PI(f) is exponential for **every**
   order of L, so no clever, possibly unrelated, CS order helps. Symmetrically, in (i) the BDD is exponential for every order
   while the CS is small for every order. In ordering terms both separations are the strongest possible (the exponents
   differ: 2^{Ω(√n)} in (i), 2^{Ω(n)} in (ii)).
2. By the bound Z_σ(F) ≤ Σ|S| + 2 ≤ n|F| + 2, (ii) forces |PI(G_m)| ≥ (CS − 2)/n = 2^{Ω(n)}. This agrees with the counts in
   results/gm_dual_pi0.csv (evidence only; m ≤ 16 is at or below the proven range m ≥ 16).
3. Representation robustness: BDDs with complemented edges change B by at most a factor 2. Attributed ∅-edges change CS by at
   most a factor 2 (flag on every edge) or by O(n) nodes (flag at the root only). Neither affects the Corollary.
4. Novelty status: see docs/lit-novelty.md (nothing found; Rauzy 2001 unread). Hayase 1996 explicitly left (3) "open
   partially" in exactly this sense, and Theorem B(ii) is the missing half. We did not check whether a *non-monotone* example
   of the "CS large" direction was already known. The Corollary does not depend on it, but the write-up should claim novelty
   only after that check.
