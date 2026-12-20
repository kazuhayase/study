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
