# XAI direction: what G_m says about explanations of monotone classifiers

Status: **draft (2026-12-18, main session)**. The corollaries in §3 are short reductions to the reviewed
G_m theorem (`proofs/slice-weighted-sum.md`), but they have **not** been reviewed by proof-critic yet.
Literature statements below rely on `docs/lit-novelty.md` §4 (keyword scan + targeted passages, not full reads).

## 1. Dictionary

Classifier: a Boolean function f on features x_1..x_n, here **monotone** and given as an OBDD.
Instance: a point x ∈ {0,1}^n with decision f(x).

| XAI notion | Source | For monotone f |
|---|---|---|
| PI-explanation of instance x | Shih–Choi–Darwiche, IJCAI 2018 | minimal term t ⊆ literals of x with t ⊨ f (or ⊨ ¬f) |
| sufficient reason of x | Darwiche–Hirth 2020/2022 | same object as PI-explanation |
| abductive explanation (AXp) | Ignatiev / Marques-Silva line | same object (minimal set of features fixed to their values in x that guarantees the prediction) |
| contrastive explanation (CXp) | same line | minimal set of features whose change can flip the prediction; CXps and AXps of x are minimal hitting sets of each other |
| complete reason of x | Darwiche–Hirth | the disjunction of all sufficient reasons of x, as a Boolean function (a linear-size monotone NNF circuit) |

**Lemma A (reduction to minimal true points).** Let f be monotone and f(x) = 1, S = supp(x). A term t consistent with x
entails f iff f(1_P) = 1, where P is the set of its positive literals. Its weakest consistent assignment is 1_P, and f is monotone.
Hence negative literals are never needed. The sufficient reasons of x are exactly the terms ∧_{i∈T} x_i with T a minimal true
point of f and T ⊆ S, that is PI(f|_{x_i=0, i∉S}). Dually, for f(x) = 0 they are ∧_{i∈N} ¬x_i with N ⊆ [n]∖S minimal such that
f(1 − 1_N) = 0, that is the prime implicants of the dual f^d restricted to [n]∖S.

Special case x = 1^n: the sufficient reasons of the all-ones instance are **all of PI(f)**. Its CXps are the minimal N with
f(1 − 1_N) = 0, that is PI(f^d), the minimal transversals of PI(f).

**Representations of the set of reasons.** Shih–Choi–Darwiche compile the PI-explanations into an ODD with three values per
variable (absent / positive / negative). For monotone f and a positive instance every reason uses only {absent, positive}, so
fixing the negative branch to 0 turns this ODD, node for node, into an OBDD of χ(reasons) for the same order. Therefore
OBDD_σ(χ(reasons)) ≤ ODD_σ size. A ZDD of the family of reasons is within a factor O(n) of either.

## 2. The point to keep straight

Two different objects:
- **the complete reason** (a Boolean function). For x = 1^n it is f itself, the disjunction of all PIs, so its OBDD is as small as f's.
- **the set of reasons** (a family of terms), i.e. χ(PI(f)). The G_m result is about this object.

So "the reason circuit is linear-size" (Darwiche–Hirth) and "the reason family has no small OBDD/ZDD" (below) are compatible.
The blow-up hits exactly the representations used for **counting reasons, enumerating them with small delay, and
querying the reason family** (e.g. "does feature i occur in some reason / in every reason?").

## 3. Corollaries of the G_m theorem (draft, to be reviewed)

Recall: n = m + O(log m); OBDD_{π0}(G_m) = O(m³); OBDD_σ(χ(PI(G_m))) ≥ 2^{m/3−O(log m)} for every order σ (m ≥ 16).

**Corollary 1 (single decision).** There are monotone classifiers G_m with an O(m³)-node OBDD such that, for the single
positive instance x = 1^n, the family of all sufficient reasons (PI-/AXp-explanations) of the decision has OBDD and ZDD size
2^{Ω(m)} **under every variable order**. *Proof:* Lemma A with x = 1^n gives reasons = PI(G_m); apply the theorem (ZDD version:
Lemmas 2–3 of the proof are already stated for ZDDs).

**Corollary 2 (global).** The same holds for the family of all sufficient reasons of all positive decisions, ∪_{x: f(x)=1}
reasons(x) = PI(f). By Lemma A every element is a minimal true point, and each minimal true point T is a reason of x = 1_T.

**Corollary 3 (symbolic explanation compilers).** The Coudert–Madre-style compilation of Shih–Choi–Darwiche 2018 (OBDD
classifier → ODD of PI-explanations) has output of size 2^{Ω(m)} on G_m for every order, even though the input OBDD has O(m³)
nodes under π0. The same holds for the MIN step of Toda's BDD-based dualization (Toda–Minato JSAI 2013, Thm 2:
O(|q|·L(q)²), where L(q) is at least the output size). *Proof:* the representation remark in §1.

Contrast (opposite direction, Hayase–Imai 1996/98): there are monotone f with exponential OBDD (all orders, e.g. via the mesh
independent-set function) but a small PI family. So "hard to compile the classifier" and "hard to represent its explanations"
are independent in both directions.

## 4. Evidence on the contrastive side (experiment, NOT proof)

Computed 2026-12-18 under π0 (`experiments/dual_gm.py` → `results/gm_dual_pi0.csv`, m = 3..16; sizes include both terminals):

| m | n | OBDD f | OBDD χPI(f) (AXps of 1^n) | OBDD χPI(f^d) (CXps of 1^n) | #AXps | #CXps |
|---|---|---|---|---|---|---|
| 8 | 14 | 144 | 399 | 170 | 938 | 1106 |
| 10 | 16 | 236 | 1173 | 263 | 3312 | 4116 |
| 12 | 18 | 386 | 3761 | 416 | 11715 | 15444 |
| 14 | 20 | 638 | 12698 | 674 | 41470 | 58344 |
| 16 | 22 | 880 | 45125 | 917 | 146718 | 221650 |

Observation: under π0 the CXp family of 1^n stays about as small as f (917 vs 880 at m = 16), although it has more members
than the AXp family. The AXp family grows roughly ×1.9 per step of m. **Conjecture (open):** OBDD_{π0}(χPI(G_m^d)) = poly(m).
If it holds, G_m separates the two explanation types: the contrastive family is compact and the abductive family is not
(every order for the latter).

## 5. Open questions / next steps

1. proof-critic review of Lemma A and Corollaries 1–3 (short; fresh context).
2. Prove or refute the conjecture in §4 (CXp side small under π0). Mechanism: by Lemma A, PI(f^d) corresponds to complements of
   maximal false points; for G_m the maximal false points sit at weights k and k+1 with simple y-structure.
3. Is there a monotone f where **both** AXp and CXp families of 1^n blow up (Q for f and f^d simultaneously)?
4. Beyond OBDD/ZDD: does PI(G_m) have a small d-DNNF / SDD? Our lower bound is only for ordered diagrams. Counting reasons
   from a d-DNNF would still be easy if it exists.
5. Literature still unchecked for this framing: Huang–Izza–Ignatiev–Marques-Silva 2021 (graph-based classifiers, incl. OBDDs);
   any XAI paper that stores explanations in ZDDs.
6. Write-up use: one paragraph of motivation plus Corollaries 1 and 3 in the paper. The XAI audience reads "the explanation
   set of one decision of a small monotone OBDD classifier can be exponentially large to represent, for every order".
