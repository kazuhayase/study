# CLAUDE.md — obdd-prime-implicants

Research project: resolve the part of Coudert's second open question that Hayase's 1996 paper
left "open partially". Start Claude Code **from this directory** (`cd obdd-prime-implicants && claude`)
so that the sub-agents in `.claude/agents/` are loaded.

The repository-wide rules in `../CLAUDE.md` still apply (Japanese replies, English code/commits,
memory in `../.claude-memory/`, commit-and-push convention). The repository is **public**.

## The question (precise form)

For a monotone Boolean function f on n variables, PI(f) = Min(f^{-1}(1)) (minimal true points).

> **Q.** Is OBDD(χ(PI(f))) bounded by a polynomial in OBDD(f)?
> Equivalently: is the *Min* operation polynomial on BDDs/ZDDs **when the input family is upward-closed**?

Always state which ordering regime is meant:
- (Q-same) same variable order π for both: OBDD_π(χ(PI(f))) ≤ poly(OBDD_π(f)) for every π?
- (Q-best) best orders independently: min_π OBDD_π(χ(PI(f))) ≤ poly(min_π OBDD_π(f))?

A "no" answer = an explicit family of monotone f_n with poly-size OBDD (some/all orders) but
superpolynomial OBDD/ZDD for PI(f_n) (for the corresponding orders). A "yes" answer = a proof
(ideally also an algorithm, cf. PRIME-POSITIVE time bound).

BDD vs ZDD size differ by at most a factor O(n), so poly/exp statements are representation-robust.
For monotone f, PI(f) lives on the same n variables (no 2n-variable meta-product encoding needed).

Background, verified facts and literature: `docs/background.md`. Work plan: `docs/plan.md`.

## Directory layout

| Path | Content |
|---|---|
| `docs/` | background, plan, running notes (`docs/notes.md`, append-only log of conjectures/findings) |
| `experiments/` | code (Python + `dd` / CUDD; C for hot loops) |
| `results/` | CSV / JSON outputs, small enough to commit; large raw output goes in `results/raw/` (gitignored) |
| `proofs/` | Markdown/LaTeX proof drafts; each claim gets a status line: `draft` / `reviewed` / `formalized` |
| `lean/` | Lean 4 project (phase 4 only) |

## Sub-agents and model policy

| Agent | Model | Use for |
|---|---|---|
| main session | Opus, effort high (xhigh at proof-critical steps) | planning, conjectures, proof strategy |
| `literature-scout` | Sonnet | finding / reading papers, checking if a result is already known |
| `experimenter` | Sonnet | writing and running enumeration / search code |
| `log-summarizer` | Haiku | condensing long logs and result tables |
| `proof-critic` | Opus | independent adversarial review of any proof or claimed counterexample |
| `lean-formalizer` | Opus | phase 4 formalization |

Rules:
- A proof is not `reviewed` until `proof-critic` has examined it **in a fresh context** (it must not
  be the agent that wrote it).
- Small-n computation is evidence, never proof of an asymptotic statement. Say so when reporting.
- When a literature claim is used, record the source (paper + theorem number) in `docs/notes.md`.
- Distinguish **size** questions (OBDD of PI(f)) from **time** questions (PRIME-POSITIVE / DIFF blow-up).
