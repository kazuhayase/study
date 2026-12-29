# Background (verified 2026-12-16)

## Papers

- K. Hayase, "On Relationship Between a Monotone Function and the Set of its Prime Implicants in
  OBDD Size", RIMS Kôkyûroku 950 (1996).
  https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/94bfb5ee-813f-4a87-a6a8-ca3af7ef9737/content
- K. Hayase, H. Imai, "OBDDs of a Monotone Function and of Its Prime Implicants", ISAAC'96,
  LNCS 1178, pp. 136–145; journal version Theory Comput. Systems 31 (1998) 579–591,
  doi:10.1007/s002240000104.
- K. Hayase, Master's thesis, Univ. of Tokyo, 1996 (complexity of constructing OBDDs of a monotone
  function and of its prime implicants).
- O. Coudert, "Doing two-level logic minimization 100 times faster", SODA 1995 — source of the open
  questions.

## Coudert's questions (two of five)

- (a) Relation between SOP size and BDD size of the function. Coudert *conjectured* functions with
  O(n) SOP but non-polynomial BDD for all orders exist.
- (b) Relation between the BDD size of f and the size of the CS (combinational set, a ZDD-like
  OBDD) of PI(f).

## What the 1996 paper proved

- Theorem 3.3: f = ¬χ(IS(M_k)) (negated independent-set function of the k×k mesh, n = k²) is
  monotone, has an O(n) DNF (one term per edge), exponential OBDD lower bound **for every order**,
  while χ(PI(f)) (= the edge set) has polynomial OBDD for every order.
- Proves Coudert's conjecture (a) even within monotone functions.
- Settles one direction of (b): BDD(f) can be exponentially larger than CS(PI(f)).
- Exponent: the paper only says "exponential". Lemma 3.2 gives a path collection of size Ω(√n),
  so the width bound reads as 2^Ω(√n) (our inference); mesh pathwidth √n gives 2^O(√n) upper bound.
- Note: CS(PI(f)) being small is nearly automatic (monotone PIs = irredundant DNF terms); the
  content is the all-orders OBDD lower bound.

## What is left open ("still left open partially")

The paper's future-work list: find a converse example to ¬χ(IS(M_k)), or show OBDD(χ(PI(f))) is
polynomially bounded by OBDD(f); relatedly, prove an exponential lower bound on PRIME-POSITIVE's
running time (DIFF can create nodes outside the operand OBDD, so only "indirect evidence" was given).

## Related later work

- I. Razgon, "Classification of OBDD size for monotone 2-CNFs" (arXiv:2103.09115, 2021):
  2^{lu(G)} ≤ min OBDD ≤ n^{O(lu(G))} with lu = linear upper maximum induced matching width.
  Applies to ¬χ(IS(G)) (negation preserves OBDD size) — generalizes the mesh lower bound.
- K. Nakamura, M. Nishino, S. Denzumi, "Single family algebra operation on BDDs and ZDDs leads to
  exponential blow-up" (arXiv:2403.05074, ISAAC-style). Theorem 11: for maximal/minimal operations
  there are families F_m on O(m²) elements with Z(F_m) = O(m⁴) and Z(Min F_m) = Ω(2^m/poly(m)),
  for any order (Sec. 3.3), also for BDDs (Sec. 3.5).
  **Not directly our question:** F_m is neither upward- nor downward-closed. Cites Coudert 1997
  (ZBDD graph optimization) for the Min/Max operations; does not cite Hayase–Imai.
  - Unverified quick analysis: if the 2m groups of Y are rows+columns of an m×m grid, the upward
    closure of F_m restricted to w=0, all x=1 is "|A|≥m and A is not a permutation matrix", which
    has exponential OBDD for all orders — so monotonizing that construction blows up the input too.
    **To be checked against the paper.**
- Existing formal BDD libraries (correctness only, no size lower bounds): Lean 4 (E. Yaron, MSc
  thesis, ILLC 2025), Isabelle/HOL AFP "Algorithms for ROBDDs" (Michaelis et al. 2016).

## Useful identities

- For monotone f: χ(PI(f))(x) = f(x) ∧ ⋀_i (¬x_i ∨ ¬f(x − e_i)). Each conjunct has small OBDD when
  f does (restriction + negation), but the n-fold conjunction may blow up — candidate source of a
  counterexample, or the obstacle a positive proof must handle.
- OBDD width at level i = number of distinct subfunctions after fixing the first i variables that
  depend essentially on x_{i+1} (Sieling–Wegener). Prefer this counting definition for proofs and
  for Lean (avoids graph data structures).
