# Literature note: Nakamura, Nishino, Denzumi (2024), arXiv:2403.05074

**Status:** verified against the actual paper text (PDF downloaded and extracted with
`pdftotext -layout`; all quotes/claims below checked against the extracted text unless marked
"inferred by us").

## 0. Citation

Kengo Nakamura, Masaaki Nishino, Shuhei Denzumi, "Single Family Algebra Operation on BDDs and
ZDDs Leads To Exponential Blow-Up", arXiv:2403.05074v2 [cs.DS], 30 Sep 2024.
https://arxiv.org/abs/2403.05074 (PDF: https://arxiv.org/pdf/2403.05074). Affiliation: NTT
Communication Science Laboratories, Kyoto, Japan. (LIPIcs-style formatting — looks like an
ISAAC/MFCS-family submission, but no venue/DOI is printed in this arXiv version; references
17 numbered citations, ends with "4 Conclusion", no appendix.)

Downloaded PDF and `pdftotext -layout` output are in the scratchpad
(`/private/tmp/.../scratchpad/nakamura2024.pdf`, `.txt`) — not committed (per instructions, use
scratchpad for temp files).

## 1. Setting and notation (Section 2, verified)

- ZDD (zero-suppressed BDD) represents a **family of subsets** of a ground set; semantics via
  Definition 1 (standard: node `n` represents `F_lo(n) ∪ ({label(n)} ⊔ F_hi(n))`).
- `Z_<(F)` = size of the reduced ZDD for family `F` under element order `<`; `B_<(F)` = reduced
  BDD size (BDD here represents the *characteristic Boolean function* of F in the usual sense).
- **Lemma 2** (cited to Knuth, TAOCP 4A, Eq. 126): for any family F of subsets of an n-element
  set and any order `<`: `B_<(F) = O(n·Z_<(F))` and `Z_<(F) = O(n·B_<(F))`. (This is exactly the
  "BDD vs ZDD differ by factor O(n)" fact already used in our `background.md`.)
- "Family algebra operations" taken from Knuth §7.1.4: join `⊔`, disjoint join, joint join,
  meet `⊓`, delta `⊞`, quotient `/`, remainder `%`, restrict `△`, permit `⊘`, nonsuperset `↘`,
  nonsubset `↗`, **maximal `↑`**, **minimal `↓`**, minimal hitting set `♯`, closure `∩^(something)`.
  `F^↑ := {F∈F | ∀F'∈F: F⊆F' ⇒ F=F'}` (maximal *elements of F itself*, not "upward closure").
  `F^↓ := {F∈F | ∀F'∈F: F'⊆F ⇒ F=F'}` (minimal elements of F itself). **This is important: the
  paper's `↑`/`↓` operators are the Min/Max-of-a-family operators we care about (our "PI"
  operator when F happens to be upward-closed), not the up/down-closure operators.** Our task's
  "upward closure of F_m" (`↑F_m` in our sense) is a *different, unstudied-by-the-paper* object —
  see §4 below, which is our own analysis, not the paper's.

## 2. Two building-block hard families (Section 3.1, verified)

- **Definition 3 / Theorem 4** (hidden weighted bit function): `H_m := {S⊆{y_1,...,y_m} :
  y_{|S|} ∈ S}`. Decomposes as `H_m = ⋃_{k=1}^m E_{m,k}`, `E_{m,k} := {S⊆{y_1,...,y_m} : |S|=k,
  y_k∈S}`, each `Z(E_{m,k})=O(m^2)` for **any** order (proved in §3.4 via a "linear network"/ROBP
  argument). But `B_<(H_m) = Ω(2^{m/5})` for **any** order `<` (Theorem 4, cited to Bollig
  [1]/Yoshinaka et al. [20] — the long-standing counterexample to the old "Bryant apply conjecture"),
  hence `Z_<(H_m) = Ω(2^{m/5}/m)` by Lemma 2.
- **Definition 5 / Theorem 6** (permutation function): ground set `Y = {y_1,...,y_{m^2}}` viewed
  as an `m×m` 0/1 matrix (`y_{m(i-1)+j}` = entry `(i,j)`). `P_m := {S⊆Y : associated matrix is a
  permutation matrix}` — i.e. **exactly one 1 per row and exactly one 1 per column**, so every
  member of `P_m` has cardinality exactly `m`. Decomposes as `P_m = ⋂_{k=1}^{2m} Q_{m,k}`, where
  `Q_{m,k}` (k≤m) = "exactly one element among row k", `Q_{m,k}` (k>m) = "exactly one element
  among column k−m"; each `Z(Q_{m,k}) = O(m^2)` for any order, but `B_<(P_m) = Ω(m·2^m)` for any
  order `<` (Theorem 6, cited to Knuth [13, Theorem K]), hence `Z_<(P_m) = Ω(2^m/m)`.
- **`C_m := {S⊆Y : |S|=m}`** — *all* `m`-subsets of Y (not just permutation matrices). Proved in
  §3.4 that `Z(C_m) = O(m^3)` for any order (it's a symmetric/threshold-type counting family: a
  "linear network"/counter automaton with `O(log m)` bits of state per level gives this bound
  uniformly in the order). `C_m ⊃ P_m` (every permutation matrix is an m-subset).
- **Lemma 8** (a general composition lemma used throughout): if `Z(F)=O(f(m))`, `Z(G)=Ω(g(m))`,
  `F⊇G`, then `Z(F\G) = Ω(g(m)/f(m))`. (Proof: `Z(G)=O(Z(F)·Z(F\G))` since ZDD difference size is
  bounded by the product of operand sizes, rearrange.) This, plus `C_m \ P_m` type identities, is
  the main engine for converting "`Z(C_m)` small, `Z(P_m)` large" into "`Z(C_m \ P_m)` large."

## 3. Theorem 11 (maximal/minimal) — verbatim transcription

> **Theorem 11.** Let `⋄` be a unary operator chosen from maximal (`↑`) and minimal (`↓`). Then
> there exists a sequence of families `F_m` such that (i) `F_m` is a family of subsets of a set
> of `O(m^2)` elements, (ii) `Z(F_m) = O(m^4)`, and (iii) `Z(F_m^⋄) = Ω(2^m/poly(m))`.

(This is stated and then proved for a **fixed specific order** in §3.2.4, p.11–12 of the PDF;
§3.3 then upgrades the lower bound in (iii) to hold for **every** order, see below.)

**Ground set and fixed order used in the §3.2 proof:** `{w} ∪ X ∪ Y`, `X := {x_1,...,x_{2m}}`,
`Y := {y_1,...,y_{m^2}}` (so `|{w}∪X∪Y| = 1+2m+m^2 = O(m^2)`, matching (i)). **The order used is
`w, x_1,...,x_{2m}, y_1,...,y_{m^2}`** (w first, then all of X, then all of Y) — exactly as
stated at the top of the §3.2.4 proof.

**Two different `F_m` are used — one for `↑` (maximal), one for `↓` (minimal):**

- For **maximal**: `G_m := ⋃_{k=1}^{2m} ({{x_k}} ⊔ T_{m,k})` where `T_{m,k} := C_m \ Q_{m,k}` (this
  `G_m` is *literally the same family* as the one used in Theorem 10's proof for permit/nonsubset).
  `Z(T_{m,k}) = O(m^3)` (§3.4), so `Z(G_m) = O(m^4)`.
  `F_m^{(max)} := C_m ∪ [{{w}} ⊔ G_m]`. `Z(F_m^{(max)}) = O(Z(C_m)+Z(G_m)) = O(m^4)`.
  Elements of `C_m` have size `m` (no `w`, no `x`); elements of `{{w}}⊔G_m` have size `m+2`
  (contain `w`, exactly one `x_k`, and an `m`-element subset of Y from `T_{m,k}`). Hence every
  `{w}⊔G_m`-element is automatically maximal (nothing in `F_m` properly contains it, since those
  would need ≥ m+3 elements and none exist), while a `C_m`-element is maximal iff it is not a
  proper subset of some `{w}⊔G_m` element, i.e. iff it survives `C_m ↗ G_m` (nonsubset, from
  Theorem 10's machinery) `= C_m \ (C_m ⊘ G_m) = C_m \ (C_m\P_m) = P_m` (using the Theorem-10
  identity `C_m⊘G_m = C_m\P_m`). So
  `F_m^{(max)↑} = P_m ∪ [{{w}}⊔G_m]`, and since `Z(P_m)` alone is `Ω(2^m/m)`,
  `Z(F_m^{(max)↑}) ≥ Z(P_m) = Ω(2^m/m)`.

- For **minimal**: same `G_m` as above. `F_m^{(min)} := G_m ∪ [{{w}} ⊔ {X} ⊔ C_m]` (the second
  part: every element is `{w}∪X∪T` for `T∈C_m`, i.e. contains *all* of `w` and *all* of `X`, plus
  an `m`-subset of Y). `Z(F_m^{(min)}) = O(m^4)` again. `G_m`-elements have size `m+1`;
  `{w}∪X∪C_m`-elements have size `1+2m+m = 3m+1`. By the symmetric argument (now using Theorem
  10's restrict/nonsuperset identity `({X}⊔C_m) ↘ G_m = {X}⊔P_m`),
  `F_m^{(min)↓} = G_m ∪ [{{w}} ⊔ {X} ⊔ P_m]`, so `Z(F_m^{(min)↓}) ≥ Z(P_m) = Ω(2^m/m)`.

**Upgrading to "for any order" (Section 3.3, verified):**
- **Definition 13** (conditioning/restriction `F|_{Y,Y'}`, Y,Y' disjoint subsets of the ground
  set): `F|_{Y,Y'} := {S ⊆ X\(Y∪Y') : S∪Y ∈ F}` — fix the Y-variables to 1, the Y'-variables to 0,
  and read off the remaining family.
- **Lemma 14:** if `F` is a family over an `O(f(m))`-element ground set and there exist `Y,Y'`
  with `Z_<(F|_{Y,Y'}) = Ω(g(m))` for *every* order `<`, then `Z_<(F) = Ω(g(m)/f(m))` for *every*
  order `<`. (Proved via: conditioning can be realized as an intersection with an `O(f(m))`-size
  "selector" ZDD `G` followed by node-elimination that never increases size, so
  `Z_<(F|_{Y,Y'}) = O(Z_<(F)·f(m))` for every order `<`; contrapositive gives the lemma.) This
  crucially uses that the ground set size is itself only `O(f(m))`, i.e., it is specific to these
  polynomial-ground-set constructions, not a universal fact about conditioning.
- Applied to our case (listed explicitly in §3.3, p.14): **`F_m^{(max)↑}|_{∅,{w}∪X} = P_m`** and
  **`F_m^{(min)↓}|_{{w}∪X,∅} = P_m`** (condition on `w`,X absent resp. `w`,X all present, strip
  them, and what's left is exactly `P_m`, by construction). Since `Z_<(P_m)=Ω(2^m/m)` for *every*
  order (Theorem 6 is already an all-orders bound), Lemma 14 gives `Z_<(F_m^{(max)↑})` and
  `Z_<(F_m^{(min)↓}) = Ω(2^m/poly(m))` **for every order `<`**, matching Theorem 11(iii) in full
  generality (not just the one fixed order of §3.2).

**Section 3.5 (discussion, verified):**
- Because `B_<(F)=O(n·Z_<(F))` and `Z_<(F)=O(n·B_<(F))` (Lemma 2) hold **for every order**, all
  of Theorem 11's (and Theorems 7–12's) conclusions transfer to BDDs verbatim: input BDD size
  `O(poly(m))`, output BDD size `Ω(2^m/poly(m))`, for every order.
- The paper explicitly flags a **limitation**: "the permutation function is not such a
  'devilish' example" — `P_m` lives on `O(m^2)` ground elements and only achieves
  `Ω(2^m/poly(m))`, "far from" the information-theoretic ceiling `2^{Ω(m^2)}` for families on
  `m^2` elements. They leave open whether a *stronger* (closer to `2^{Ω(n)}`) example exists for
  these operations.
- Conclusion / future work: only a **lower bound** on the cost of *one* operation is shown;
  upper bounds, and whether "double recursion" (§2.2) always forces exponential worst case, are
  left open.

## 4. Is `F_m` upward/downward-closed? (verified — confirms `background.md`'s guess)

**No**, neither `F_m^{(max)}` nor `F_m^{(min)}` is upward- or downward-closed, and this is
immediate from the construction: `F_m^{(max)} = C_m ∪ [{w}⊔G_m]` mixes elements of size exactly
`m` (from `C_m`) with elements of size exactly `m+2` (from `{w}⊔G_m`) that are *not* supersets of
arbitrary `C_m` elements (only of the specific `T∈T_{m,k}⊆C_m`, and only after removing `w,x_k`).
A family with members of two different fixed sizes, where the larger ones are not simply "all
supersets of the smaller ones," cannot be up-closed (a strict subset of a member, e.g. remove
one element from a `C_m`-member, is not in `F_m`) nor down-closed (same argument upward). Same
argument for `F_m^{(min)}` (sizes `m+1` vs `3m+1`). The paper itself never claims or needs
monotonicity — it only uses conditioning and the subfamily relations `C_m⊘G_m`, etc. Confirmed:
**`F_m` is genuinely non-monotone input**, so Theorem 11 is **not directly an instance of our
question (Q)**, which is exactly what `background.md` already said.

## 5. Our own analysis: the upward closure `↑F_m` (NOT verified in the paper — this is our work)

Notation: for a family `F` over ground set `U`, `↑F := {S⊆U : ∃T∈F, T⊆S}` (the smallest
upward-closed/monotone family containing `F`; this is what "monotonizing the input" means). This
is a *different* operator from the paper's `F^↑` (max-of-F). We use `↑F` only in this section.

### 5.1 A general fact, proved here: `Min(F) = Min(↑F)` for *any* family `F`

Define `Min(G) := {S∈G : no proper subset of S is in G}` (this is exactly the paper's `G^↓`
operator, and also exactly "PI" when `G` happens to already be upward-closed).

**Claim.** For any family `F` of subsets of `U`, `Min(F) = Min(↑F)`.

**Proof.**
(⊆) Let `S∈Min(F)`. Then `S∈F⊆↑F`. Suppose some `S'∈↑F` with `S'⊊S`. By definition of `↑F`
there is `T∈F` with `T⊆S'⊊S`, so `T⊊S`, `T∈F`, contradicting `S∈Min(F)`. Hence no such `S'`
exists, so `S∈Min(↑F)`.
(⊇) Let `S∈Min(↑F)`. Since `S∈↑F`, there is `T∈F⊆↑F` with `T⊆S`; minimality of `S` in `↑F` forces
`T=S`, i.e. `S∈F`. If some `T'∈F` had `T'⊊S`, then `T'∈↑F` too, contradicting `S`'s minimality in
`↑F`. Hence `S∈Min(F)`. ∎

**Consequence for our project:** taking `Min` of a family and taking `Min` of its upward closure
*always* give the same answer as a *set*. So "monotonizing the input first" never changes what
the Min operation computes semantically — the only question that matters for (Q) is whether
`Z(↑F)` stays polynomial when `Z(F)` is polynomial. If it does, Theorem 11 *would* immediately
transfer into a genuine counterexample to (Q)-type statements (polynomial-size monotone input,
exponential-size PI/Min output). If `Z(↑F)` blows up too, there is no contradiction and no
counterexample from this construction.

### 5.2 `↑F_m^{(max)}` is polynomial-size for **every** order (derived by us, not in the paper)

> **Correction (main session, 2026-12-16):** the closure paired with the Max operator should be the
> *downward* closure, not ↑. ↓F_m^(max) and ↑F_m^(min) are both exponential for every order (they restrict
> to [|A|≤m−1]∨[|A|=m ∧ A∉P_m] and [|A|≥m]∧[A∉P_m] respectively). See docs/notes.md, entry
> "correction to Phase 0B §5.2". The computation below is correct but does not bear on Q.


`F_m^{(max)} = C_m ∪ [{w}⊔G_m]`, with `C_m = \{S⊆Y : |S|=m\}` and `G_m = ⋃_k(\{x_k\}⊔T_{m,k})`,
`T_{m,k}⊆C_m`.

`↑C_m = \{S⊆\{w\}∪X∪Y : |S∩Y|≥m\}` (any superset of some `m`-subset of `Y` just needs
`|S∩Y|≥m`, since *every* `m`-subset of `Y` is already in `C_m` — the "exists an `m`-subset `T⊆S∩Y`
with `T∈C_m`" condition is vacuous once `|S∩Y|≥m`, no further structure required; `w,X` are free).

`↑[\{w\}⊔G_m] = \{S : w∈S, ∃k\ x_k∈S ∧ T⊆S∩Y\ \text{for some}\ T∈T_{m,k}\}`. But every `T∈T_{m,k}`
is in particular in `C_m` (since `T_{m,k}=C_m\setminus Q_{m,k}⊆C_m`), so
`\{w,x_k\}∪T ⊇ T ∈ C_m`, hence `\{w,x_k\}∪T ∈ ↑C_m` already (as `|T|=m=|S∩Y|` trivially satisfies
the threshold). **So `↑[\{w\}⊔G_m] ⊆ ↑C_m`**, and therefore

> `↑F_m^{(max)} = ↑C_m = \{S⊆\{w\}∪X∪Y : |S∩Y| ≥ m\}`.

This is nothing more than a **threshold/counting function on the `Y`-block** (`|S∩Y|≥m` out of
`m^2` `Y`-variables), with `w` and all of `X` as pure "don't care" variables. Threshold
(more generally, *symmetric*) Boolean functions on `n` variables have `O(n^2)` BDD/ZDD size **for
every variable order**: after fixing any `i` of the `n` symmetric variables (in any order), the
residual function depends only on `i` and on how many of those `i` were set to 1 — at most `i+1`
distinct residual functions at that level, giving total size `O(n^2)` summed over levels. This is
a standard/folklore fact (this argument itself is ours; we did not find it needing a paper
citation — it is the same style of "linear network"/counter argument the authors themselves use
in their own §3.4 for `C_m`/`Q_{m,k}`, just specialized to a single threshold instead of exact
cardinality `m`). Combining with `O(m)` don't-care nodes for `w,X`: **`Z(↑F_m^{(max)}) = O(m^4)`
for every order** — i.e. monotonizing `F_m^{(max)}` does **not** blow it up; if anything it stays
in the same polynomial regime as the original `Z(F_m^{(max)})=O(m^4)`.

Combined with §5.1: `Min(↑F_m^{(max)})=Min(F_m^{(max)})`. We checked directly (see §5.3) that this
common value equals `C_m`, which has `Z(C_m)=O(m^3)` (paper, §3.4) — polynomial. **So for the
"maximal" construction there is no size gap at all**: both the monotonized input and its Min are
polynomial. This cleanly **refutes** `background.md`'s "unverified quick analysis" (which guessed
the upward closure would be an exponential "non-permutation-matrix" family) — the real upward
closure is a trivial threshold function, not that guessed construction, and it is small, not
exponential, for every order. (The guess also got the ground-set structure wrong: the paper's `Y`
is a flat `m×m` grid used to define row/column "exactly-one" constraints for `P_m`/`Q_{m,k}`,
*not* 2m groups of rows+columns layered differently as the guess assumed; and the `w,x` padding
around `C_m`/`G_m` is what actually drives the construction, not a grid restriction at `w=0,x=1`.)

### 5.3 `Min(F_m^{(max)})` computed directly, confirming §5.1+§5.2 (derived by us)

Direct computation (not needed given §5.1, but a useful consistency check / we did this before
realizing the general lemma): elements of `C_m` all have the same size `m`, so none is a proper
subset of another `C_m`-element; also no `C_m`-element (size `m`) can be a proper superset of a
`{w}⊔G_m`-element (size `m+2`). So **all** of `C_m` survives into `Min(F_m^{(max)})`. Conversely,
every `{w,x_k}∪T ∈ {w}⊔G_m` strictly contains `T`, and `T∈C_m` (trivially, as above) — so **every**
`{w}⊔G_m`-element is eliminated. Hence `Min(F_m^{(max)}) = C_m` exactly, matching the general
lemma's prediction `Min(F_m^{(max)}) = Min(↑F_m^{(max)}) = Min(\{S:|S∩Y|≥m\}) = C_m` (the minimal
sets satisfying a "count ≥ m" threshold, with free padding variables, are exactly the exact-`m`
subsets of `Y` with no padding — i.e. `C_m`). Both derivations agree.

### 5.4 `↑F_m^{(min)}` — inconclusive; brute-force evidence suggests it is likely **exponential too** (our work, NOT a proof)

`F_m^{(min)} = G_m ∪ [\{w\}∪X∪C_m]`. Unlike the maximal case, `↑G_m` does **not** reduce to a
simple threshold: `↑[\{x_k\}⊔T_{m,k}]` requires `x_k∈S` **and** `S∩Y` to contain *some*
`m`-subset `T` that is **not** in `Q_{m,k}` (i.e., not "exactly one element in row/column k"), a
condition that depends on the fine structure of `S∩Y` relative to group `k`, not just `|S∩Y|`.
This is structurally the same kind of "exactly-one-per-group" condition that makes `P_m` itself
hard (Theorem 6), so there is no obvious symmetric-function shortcut here, and we did **not**
find a clean closed form for `↑F_m^{(min)}`.

We wrote a small brute-force script (Python, in the scratchpad —
`scratchpad/bf/check.py`, `scratchpad/bf/check2.py`, **not committed to the repo**) that:
1. builds `F_m^{(min)}` exactly as in the proof, for small `m`;
2. confirms `Min(F_m) = Min(↑F_m)` by brute force for `m=2` (10 = 10 elements, exact set
   equality) — a direct numerical check of the general lemma in §5.1 (not needed as a proof, the
   lemma above is a full proof, but it's a nice sanity check);
3. computes the *exact reduced OBDD size* of the characteristic function of `↑F_m^{(min)}` via
   full truth-table enumeration, for the natural order `w,x_1,...,x_{2m},y_1,...,y_{m^2}`, for
   `m=2` (9 ground variables, `2^9` truth table) and `m=3` (16 ground variables, `2^16` truth
   table — this is already close to the practical brute-force ceiling).

Results: per-level OBDD widths (natural order) were `[1,2,3,3,5,5,9,6,3]` (max width 9, total
size 38) for `m=2`, and `[1,2,3,5,6,11,21,26,51,78,58,56,43,17,6,3]` (max width 78, total size
388) for `m=3`. The growth from `m=2` to `m=3` (max width 9→78, ≈8.7×, for one unit increase in
`m`) is far too fast to be explained by a low-degree polynomial in `m`, and is at least
suggestive of the same kind of combinatorial blow-up that drives `Z(P_m)=Ω(2^m/m)` — plausibly
because `↑G_m`'s defining condition ("`S∩Y` contains an `m`-subset violating the row/column-`k`
constraint") is close in spirit to the complement of the permutation-matrix condition that makes
`P_m` hard in the first place.

**This is only `m∈\{2,3\}` — two data points, one order. Per project rules this is evidence, not
proof, in either direction**, and we explicitly did **not** attempt an analytic exponential lower
bound or a proof that it stays polynomial. **This is the single most important open thread to
hand off**: if `Z(↑F_m^{(min)})` turns out to be polynomial for every order (which our limited
evidence argues against, but does not rule out), then by §5.1 (`Min(↑F_m^{(min)}) =
Min(F_m^{(min)}) = Ω(2^m/poly(m))`, directly inherited from Theorem 11) **this would immediately
be a genuine counterexample to (Q)** — a monotone family with poly-size OBDD whose Min/PI blows
up exponentially, for every order (since Theorem 11's lower bound on `Min(F_m^{(min)})` already
holds for every order, via Lemma 14). Conversely, if someone can show `Z(↑F_m^{(min)})` is itself
exponential for every order, this avenue is closed and the "monotonizing blows up the input too"
story (as `background.md` originally speculated, albeit for the wrong construction) would be
confirmed here as well.

## 6. The paper's lower-bound technique, for reuse (verified)

Two generic lemmas carry essentially the whole paper and look directly reusable for our
project's own exponential-OBDD arguments:

- **Lemma 8** ("fooling via set difference under containment"): if `F⊇G`, `Z(F)` small, `Z(G)`
  large, then `Z(F\G)` must itself be large (`Ω(Z(G)/Z(F))`), because ZDD difference size is
  submultiplicative (`Z(G) = Z(F\(F\G)) = O(Z(F)·Z(F\G))`). This is a clean way to "transport"
  known hardness of `P_m`/`H_m` into hardness of a *derived* family, without re-doing a fooling-set
  argument from scratch — useful whenever we can exhibit our target family as `(\text{something
  small}) \setminus (\text{something small})` that happens to equal a known-hard family.
- **Lemma 14 / Definition 13** ("conditioning transports all-orders lower bounds"): if a
  restriction (fixing some variables to 1, others to 0, on an `O(f(m))`-element ground set) of a
  target family equals a family with a known `Ω(g(m))` all-orders lower bound, then the target
  itself has an `Ω(g(m)/f(m))` all-orders lower bound. Mechanically: conditioning is realized as
  `F ∩ G` (`G` = a size-`O(f(m))` "selector" family forcing the fixed values) followed by a
  size-non-increasing node-elimination step — this works for ZDDs just as it does for BDDs
  (citing Darwiche–Marquis [6] for the BDD case), and is order-independent, which is exactly why
  it upgrades a single-order bound to an all-orders bound. **Directly reusable**: our mesh-based
  all-orders bound (Hayase–Imai 1996, Theorem 3.3) and Razgon's induced-matching-width bound both
  already work "for every order" at the base case; Lemma 14 would let us extend such base-case
  hardness through a derived construction (e.g., a monotonized/padded version of a hard family)
  the same way the paper extends `P_m`'s hardness through `F_m^{(max)↑}`/`F_m^{(min)↓}`.
- The underlying hard primitives themselves — `H_m` (hidden weighted bit function, all-orders
  `Ω(2^{m/5})` BDD bound, via Bollig/Yoshinaka et al.) and `P_m` (permutation function, all-orders
  `Ω(m·2^m)` BDD bound, via Knuth) — are themselves candidates worth knowing about independent of
  this paper's constructions, since both are classical "hard for every order" witnesses that
  could be reused as a building block in a *monotone* family (e.g. as the base of a monotone
  "existence of a system of distinct representatives / perfect matching"-type construction) if we
  can monotonize them without the blow-up risk flagged in §5.4.

## 7. Direct relevance to our project (our own assessment)

- Theorem 11 **does not, by itself, answer (Q)** — confirmed: `F_m` is not monotone (§4).
- Our own §5 analysis gives a mixed, partially negative result for trying to use it anyway:
  - "Maximal" construction: monotonizing collapses everything to a trivial poly-size threshold
    family; no exponential gap survives. **Dead end**, with the dead end now proven, not just
    suspected.
  - "Minimal" construction: still open, and is the most promising unexplored angle from this
    paper — flagged above (§5.4) as the thing to attack next.
- Reusable machinery regardless of the above: Lemma 8 and Lemma 14 (§6) are generic and might
  streamline a from-scratch counterexample construction (or a from-scratch proof attempt) in our
  own project, not just this paper's.
