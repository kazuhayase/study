"""obddpi.py -- library for building monotone Boolean functions, computing
chi(PI(f)) (the characteristic function of the set of prime implicants) via
the Hayase identity, and computing / cross-checking reduced OBDD sizes.

Backend: `dd.autoref` (pure-Python BDD package, no CUDD dependency required).
Pinned version: see experiments/requirements.txt.

OBDD SIZE CONVENTION (fixed for the whole obdd-prime-implicants project):

    size(u) = number of nodes of the REDUCED OBDD, INCLUDING THE TWO
    TERMINAL NODES (the 0-terminal and the 1-terminal), regardless of
    whether both terminals are actually reachable from the root.

    In particular a CONSTANT function's OBDD has size 2 (0 internal
    decision nodes + 2 terminals), even though only one terminal is
    "used" by the constant. This is a deliberate convention choice so
    that every OBDD in this project is compared on the same basis.

CONVERSION FROM dd's OWN NODE COUNTING:

    `dd.autoref` (like CUDD) uses COMPLEMENTED EDGES: there is only ONE
    physical terminal node in the shared manager (the 1-terminal; the
    0-terminal is represented as a complemented/negated reference to it).
    `u.dag_size` therefore counts internal nodes + 1 physical terminal,
    which is NOT the convention above.

    We do NOT use `u.dag_size`. Instead we walk the diagram ourselves (see
    `_internal_nodes`), count the number of DISTINCT INTERNAL (non-terminal)
    nodes reachable from u, where a node and its negation (sharing one
    physical dd node via a complemented edge) are counted as TWO DISTINCT
    nodes -- using the SIGNED `node.node` id as the identity key, not
    `abs(node.node)` (an earlier version of this code used `abs(...)` and
    silently UNDER-COUNTED nodes whenever a subfunction g and NOT(g) were
    both used in the diagram and happened to share one physical dd node;
    see the regression test `test_complemented_edge_sharing_does_not_undercount`
    in test_obddpi.py). We define

        size(u) = (# distinct internal nodes reachable from u) + 2

    unconditionally (so the constant-function edge case above falls out
    automatically: 0 internal nodes + 2 = 2).

VARIABLE ORDER:

    A BDD manager (`dd.autoref.BDD` instance) has a current variable
    order recorded in `b.var_levels` (var name -> level, 0 = top/root
    level, read first). We set the INITIAL order via `b.declare(*order)`
    (declares variables in that order, giving them levels 0..n-1 in
    sequence), and we can CHANGE the order on an existing manager (and
    all nodes built in it) via `b.reorder(level_dict)`, which performs
    in-place variable swaps that preserve the represented Boolean
    function of every live node while reshaping the diagram for the new
    order. This has been verified empirically (see experiments/README.md)
    to both (a) preserve the function and (b) change the node count as
    expected when size is order-sensitive.

    Because reorder() mutates the shared manager, when comparing sizes
    of f and chi(PI(f)) "under order pi" in the SAME manager, make sure
    you set the order immediately before each measurement (or use
    independent managers per order if you need concurrent access to
    several orders).
"""

from __future__ import annotations

import itertools
from collections import defaultdict
from typing import Callable, Dict, Iterable, List, Sequence, Tuple

from dd import autoref as _autoref


BDD = _autoref.BDD  # re-exported so callers can type-hint / construct directly


# --------------------------------------------------------------------------
# Manager construction
# --------------------------------------------------------------------------

def make_manager(order: Sequence[str]) -> _autoref.BDD:
    """Create a fresh BDD manager with variables declared in `order`
    (order[0] is the top / first-read variable, level 0)."""
    b = _autoref.BDD()
    b.declare(*order)
    return b


def set_order(b: _autoref.BDD, order: Sequence[str]) -> None:
    """Reorder the manager in place to `order` (order[0] -> level 0, ...).
    Preserves the Boolean function represented by every live node."""
    levels = {name: i for i, name in enumerate(order)}
    b.reorder(levels)


def var_name(i: int) -> str:
    """Canonical variable name for original-index i (0-indexed): 'v0', 'v1', ..."""
    return f"v{i}"


def var_names(n: int) -> List[str]:
    return [var_name(i) for i in range(n)]


# --------------------------------------------------------------------------
# Building functions
# --------------------------------------------------------------------------

def from_dnf_positive(b: _autoref.BDD, terms: Iterable[Iterable[str]]):
    """Build f = OR of AND-terms, each term a set of POSITIVE literals
    (variable names that must be 1). This only ever constructs MONOTONE
    functions (an OR of ANDs of positive literals is monotone)."""
    u = b.false
    for term in terms:
        t = b.true
        for name in term:
            t = t & b.var(name)
        u = u | t
    return u


def from_predicate(b: _autoref.BDD, names: Sequence[str],
                    predicate: Callable[[Tuple[int, ...]], bool]):
    """Build f via brute-force enumeration of all 2^n assignments for
    small n. `names[i]` is the BDD variable corresponding to bit i of the
    tuples passed to `predicate`. predicate(bits) -> bool, bits a tuple
    of 0/1 of length len(names), bits[i] corresponding to names[i].

    Only feasible for small n (used for n <= ~20 at most; truth-table
    based scripts should use n <= 14 or so)."""
    n = len(names)
    u = b.false
    for bits in itertools.product((0, 1), repeat=n):
        if predicate(bits):
            m = b.true
            for i, name in enumerate(names):
                lit = b.var(name) if bits[i] else ~b.var(name)
                m = m & lit
            u = u | m
    return u


def from_truth_table(b: _autoref.BDD, names: Sequence[str],
                      table: Sequence[int]):
    """table: sequence of length 2^n, table[idx] is the value of f at the
    assignment whose bits are the binary digits of idx with names[0] as
    the MOST SIGNIFICANT bit (i.e. idx = sum_i bits[i] * 2**(n-1-i)),
    matching itertools.product((0,1), repeat=n) enumeration order."""
    n = len(names)

    def predicate(bits):
        idx = 0
        for bit in bits:
            idx = idx * 2 + bit
        return bool(table[idx])

    return from_predicate(b, names, predicate)


# --------------------------------------------------------------------------
# chi(PI(f)) via the Hayase identity
# --------------------------------------------------------------------------

def chi_pi(b: _autoref.BDD, f, names: Sequence[str]):
    """chi(PI(f))(x) = f(x) AND_i (NOT x_i OR NOT f(x with x_i := 0))
                     = f(x) AND_i NOT( x_i AND f|_{x_i=0} )

    f must be MONOTONE for this identity to compute chi(PI(f)); the
    identity is from docs/background.md ("Useful identities"), originally
    from Hayase 1996 / Hayase-Imai 1996/1998.
    """
    conj = f
    for name in names:
        f0 = b.let({name: False}, f)  # cofactor x_i := 0
        term = ~(b.var(name) & f0)
        conj = conj & term
    return conj


# --------------------------------------------------------------------------
# Node counting (project convention) via dd, and width profile
# --------------------------------------------------------------------------

def _actual_low(node):
    """The TRUE low-cofactor of `node`, correcting for dd's complemented
    edges. dd's `node.low`/`node.high` attributes are the RAW pointers
    stored in the (sign-independent) physical node table; they do NOT
    account for whether `node` itself is a complemented reference to that
    physical node. If `node.negated` is True, the actual low/high
    cofactors of the function `node` represents are the NEGATIONS of the
    raw pointers (cofactoring commutes with global negation). Verified
    empirically: for u = ~(x & y), u.low as given by dd equals the RAW
    child of the (x&y) node (unnegated low = False), but the correct
    cofactor of u at x=0 is True = NOT(False). Without this correction,
    node counting silently conflates a subfunction g with its negation
    NOT(g) whenever dd's complemented-edge sharing lets them share one
    physical node -- which under-counts nodes relative to the project's
    STANDARD (non-complemented-edge) reduced-OBDD convention."""
    return ~node.low if node.negated else node.low


def _actual_high(node):
    return ~node.high if node.negated else node.high


def _internal_nodes(u) -> set:
    """Set of signed ids (`node.node`, which already encodes physical id
    + sign) of distinct INTERNAL (non-terminal) nodes reachable from u,
    where a node and its negation count as TWO DISTINCT standard-OBDD
    nodes (see `_actual_low`/`_actual_high` docstring: dd's complemented
    edges let one physical node serve both a subfunction g and NOT(g),
    but a standard reduced OBDD -- the convention used throughout this
    project -- needs a separate node for each polarity actually used)."""
    seen = set()
    stack = [u]
    while stack:
        node = stack.pop()
        if node.var is None:
            continue  # terminal
        key = node.node  # signed: distinguishes node from its negation
        if key in seen:
            continue
        seen.add(key)
        stack.append(_actual_low(node))
        stack.append(_actual_high(node))
    return seen


def size(u) -> int:
    """Reduced OBDD size under the manager's CURRENT variable order,
    per the project convention: (# distinct internal nodes) + 2."""
    return len(_internal_nodes(u)) + 2


def cut_width(u, cut_level: int) -> int:
    """Width of the reduced OBDD containing `u` at the cut immediately
    BEFORE level `cut_level` (0-indexed; cut_level == n means "after all
    variables", cut_level == 0 means "before any variable"), i.e. the
    number of DISTINCT subfunctions obtainable by fixing the first
    `cut_level` variables (in the manager's CURRENT order) to any
    assignment -- the standard Sieling-Wegener "level width" definition.

    This is NOT simply `len(width_profile(u, order)[name_at(cut_level)])`:
    a reduced OBDD can have edges that SKIP over a level entirely (when a
    node's function does not depend on the variable at that level along
    some branch), so the number of physical dd-nodes whose own `.var`
    equals the variable at `cut_level` can UNDER-count the true width at
    that cut. This function instead does a frontier search: walk every
    node with level < cut_level (there can be no skip TO such a node from
    below, only FROM one, so this set is well-defined), and collect into
    the frontier every (sign-corrected) child reference that lands at
    level >= cut_level (whether that child's own level equals cut_level
    exactly, skips further ahead, or is a terminal -- terminals have
    level == n by dd's convention, so cut_level <= n always classifies
    them correctly as "at or past the cut")."""
    seen_above: set = set()
    frontier: set = set()
    stack = [u]
    while stack:
        node = stack.pop()
        if node.level >= cut_level:
            frontier.add(node.node)
            continue
        key = node.node
        if key in seen_above:
            continue
        seen_above.add(key)
        stack.append(_actual_low(node))
        stack.append(_actual_high(node))
    return len(frontier)


def width_profile(u, order: Sequence[str]) -> Dict[str, int]:
    """Per-level width: number of distinct internal nodes whose variable
    is `name`, for each name in `order`. (Levels with 0 nodes, e.g. a
    variable f does not depend on at this point, simply get 0.)"""
    by_var: Dict[str, set] = defaultdict(set)
    seen = set()
    stack = [u]
    while stack:
        node = stack.pop()
        if node.var is None:
            continue
        key = node.node
        if key in seen:
            continue
        seen.add(key)
        by_var[node.var].add(key)
        stack.append(_actual_low(node))
        stack.append(_actual_high(node))
    return {name: len(by_var.get(name, ())) for name in order}


# --------------------------------------------------------------------------
# Independent checker: reduced OBDD size by subfunction counting on a
# truth table (Sieling-Wegener style level-width definition). Does NOT use
# dd at all.
# --------------------------------------------------------------------------

def independent_size_from_truth_table(n: int, order_idx: Sequence[int],
                                       table: Sequence[int]) -> int:
    """Independent cross-check of reduced-OBDD size, computed directly
    from a truth table, NOT using dd's internal structures.

    n: number of variables.
    order_idx: permutation of range(n); order_idx[i] is the ORIGINAL
        variable index read at level i (order_idx[0] read first / top).
    table: truth table of length 2^n; table[idx] is f's value at the
        assignment whose bits are the binary digits of idx with
        ORIGINAL variable 0 as the MOST SIGNIFICANT bit (same convention
        as `from_truth_table`).

    Returns the reduced OBDD size (internal nodes at every level,
    counted as the number of distinct subfunctions-after-fixing-the-
    first-i-variables that depend essentially on variable
    order_idx[i], SUMMED over all levels i) + 2 terminals.

    Edge case: if f is a CONSTANT function, there are 0 internal nodes
    at every level (no subfunction ever depends on the next variable),
    so this naturally returns 2, matching the documented convention.
    """
    assert len(table) == 2 ** n
    assert sorted(order_idx) == list(range(n))

    if n == 0:
        return 2

    # values[bits] = f(bits), bits a tuple of 0/1 of length n in ORIGINAL
    # variable-index order (bits[0] = original var 0, etc).
    def value(bits):
        idx = 0
        for bit in bits:
            idx = idx * 2 + bit
        return table[idx]

    total_internal = 0
    for i in range(n):
        fixed = order_idx[:i]
        remaining = order_idx[i:]
        subfuncs = set()
        for fixed_bits in itertools.product((0, 1), repeat=len(fixed)):
            fixed_assign = dict(zip(fixed, fixed_bits))
            sub_table = []
            for rem_bits in itertools.product((0, 1), repeat=len(remaining)):
                full = [0] * n
                for idx_, val in fixed_assign.items():
                    full[idx_] = val
                for idx_, val in zip(remaining, rem_bits):
                    full[idx_] = val
                sub_table.append(value(tuple(full)))
            sub_table = tuple(sub_table)
            # Does this subfunction depend essentially on remaining[0]
            # (= order_idx[i], the next variable to be read)?
            half = len(sub_table) // 2
            if half == 0:
                continue
            if sub_table[:half] != sub_table[half:]:
                subfuncs.add(sub_table)
        total_internal += len(subfuncs)

    return total_internal + 2


# --------------------------------------------------------------------------
# Brute-force PI(f) from a truth table
# --------------------------------------------------------------------------

def pi_from_truth_table(n: int, table: Sequence[int]) -> List[Tuple[int, ...]]:
    """All MINIMAL true points of f (f given as a truth table of length
    2^n, same bit convention as from_truth_table / independent_size_...).
    Brute force: O(m^2 n) in the number m of true points."""
    true_points = []
    for bits in itertools.product((0, 1), repeat=n):
        idx = 0
        for bit in bits:
            idx = idx * 2 + bit
        if table[idx]:
            true_points.append(bits)

    def leq(p, q):
        return all(pi <= qi for pi, qi in zip(p, q))

    minimal = []
    for p in true_points:
        if not any(q != p and leq(q, p) for q in true_points):
            minimal.append(p)
    return minimal


def pi_from_bdd(b: _autoref.BDD, u, names: Sequence[str]) -> List[Tuple[int, ...]]:
    """Enumerate all satisfying assignments of a BDD node `u` (assumed to
    be chi(PI(f)) or similar small/sparse function) as tuples of 0/1 in
    the ORIGINAL variable-index order given by `names` (names[i] = 'vi').
    Returns a sorted list of tuples for easy comparison with
    pi_from_truth_table."""
    n = len(names)
    points = []
    for assignment in b.pick_iter(u, care_vars=set(names)):
        bits = [0] * n
        for name, val in assignment.items():
            idx = int(name[1:])
            bits[idx] = 1 if val else 0
        points.append(tuple(bits))
    return sorted(points)


# --------------------------------------------------------------------------
# Enumeration of ALL monotone Boolean functions on n variables
# --------------------------------------------------------------------------

def monotone_functions(n: int) -> List[Tuple[int, ...]]:
    """All monotone Boolean functions on n variables, as truth tables
    (tuples of 0/1 of length 2^n, same bit convention as
    from_truth_table: index = bits read with var 0 as MSB).

    Recursive construction (standard Dedekind-number recursion): a
    function on n vars is monotone iff it is built from a pair (f0, f1)
    of monotone functions on n-1 vars with f0 <= f1 POINTWISE (f0 is the
    cofactor at x_0=0, f1 at x_0=1; monotonicity in x_0 requires
    f0(y) <= f1(y) for all y). The resulting table is f0's table
    followed by f1's table (x_0 as the MSB).

    |monotone_functions(n)| is the Dedekind number M(n):
    M(0)=2, M(1)=3, M(2)=6, M(3)=20, M(4)=168, M(5)=7581, M(6)=7828354.
    """
    if n == 0:
        return [(0,), (1,)]
    prev = monotone_functions(n - 1)
    result = []
    for f0 in prev:
        for f1 in prev:
            if all(a <= bb for a, bb in zip(f0, f1)):
                result.append(f0 + f1)
    return result


# --------------------------------------------------------------------------
# Misc helpers
# --------------------------------------------------------------------------

def is_monotone_predicate(n: int, predicate: Callable[[Tuple[int, ...]], bool]) -> bool:
    """Brute-force check (O(n * 2^n)) that `predicate`, as a function of n
    bits, is monotone: flipping any single bit from 0 to 1 never decreases
    the value. Only feasible for small n (used for n <= ~20)."""
    for bits in itertools.product((0, 1), repeat=n):
        v0 = predicate(bits)
        for i in range(n):
            if bits[i] == 0:
                bits2 = list(bits)
                bits2[i] = 1
                v1 = predicate(tuple(bits2))
                if v0 and not v1:
                    return False
    return True


def git_commit_hash(cwd: str = ".") -> str:
    import subprocess
    out = subprocess.run(["git", "rev-parse", "HEAD"], cwd=cwd,
                          capture_output=True, text=True, check=True)
    return out.stdout.strip()
