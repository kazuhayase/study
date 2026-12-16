#!/usr/bin/env python
"""family_gm.py -- candidate family G_m (UNVERIFIED candidate construction
from the main session; not yet proven monotone or correct in general --
only checked by brute force for small m, see below. Treat ALL results
from this script as DATA ONLY, not as evidence toward any proof.)

Parameters, for integer m >= 3:
  k = floor(m/2)
  p = smallest prime > m
  r = minimal integer with C(r, floor(r/2)) >= p
  t = floor(r/2)
  code: Z_p -> {0,1}^r, ell -> the ell-th weight-t subset of {0..r-1} in
        lexicographic order (0-indexed; itertools.combinations(range(r),t)
        already enumerates in lexicographic order), as a length-r 0/1
        vector with 1s at the chosen positions.

Variables: a_1..a_m ("a" block), y_1..y_r ("y" block); n = m + r.
L(a) = (sum_{j: a_j=1} j) mod p  (j = 1..m, 1-indexed).

G_m(a, y) =
  0                              if |a| < k
  [y >= code(L(a))] componentwise   if |a| = k   (y's support superset of
                                                   code(L(a))'s support)
  [|y| >= t]                     if |a| = k+1
  1                               if |a| >= k+2

CONSTRUCTION METHOD (direct BDD construction, NOT truth tables): G_m is
built as a finite-state automaton over a_1..a_m (state = either "still
below k" with the running (count, weighted-sum mod p), or the two
collapsed post-k states "exactly k+1" / ">= k+2" that no longer need the
weighted sum), compiled directly into a BDD bottom-up (ite at each a_i
level). The number of DISTINCT STATES is only (k+1)*p + 2, independent of
n, so this compiles in well under a second even at m=20 (see
--self-test timings below) -- a full truth table (2^n for n up to ~27)
is NOT built at any point for the main m=18..20 runs (only for the
monotonicity check and the small-m cross-check, both n <= ~16).

For each m this script:
  1. (m = 3..8) Asserts G_m is monotone by brute force on the FULL truth
     table (independent of the BDD construction -- this checks the
     MATHEMATICAL DEFINITION above, implemented as a plain Python
     predicate, not the BDD construction).
  2. (m = 3..~14, n <= 14) Cross-checks the direct BDD construction's
     truth table against the same independent predicate, and the dd size
     against obddpi.independent_size_from_truth_table.
  3. For m up to --max-m (default 20): builds f = G_m directly as a BDD,
     and chi(PI(f)) via the Hayase identity, and measures sizes under:
       pi0 = (a_1..a_m, y_1..y_r)
       pi1 = (y_1..y_r, a_1..a_m)
       2 random orders (fixed seed)
       a sifting-optimized order, found SEPARATELY for f and for
       chi(PI(f)) (each in ITS OWN fresh, single-function BDD manager --
       sifting a manager holding both f and chi(PI(f)) simultaneously was
       found during development to be drastically slower and to reach a
       worse local optimum for each function individually, apparently
       because dd's reorder() optimizes some combination of all live
       roots in the manager rather than each root separately; using one
       manager per function avoids this).
     IMPORTANT PERFORMANCE NOTE: each (order, function) measurement is
     done in a FRESH manager declared with that exact order (rather than
     mutating one shared manager via repeated reorder() calls) -- this
     was also necessary: reordering one manager that held large f AND
     chi(PI(f)) roots simultaneously was observed to hang (>120s, killed)
     at m=20, whereas building fresh in the target order, or reordering
     a SINGLE function alone, each took well under a minute.
  4. Records cutwidth_PI_after_a = obddpi.cut_width(chi, m) under pi0
     (the width of chi(PI(f)) at the cut immediately after reading all of
     a_1..a_m, before any y variable), and bound_Cmk1_over_p =
     C(m, k+1) / p, a predicted lower bound supplied by the main session.
     This script only reports the RATIO; it does not interpret it.

Writes results/family_gm.csv with a metadata header.
"""

import argparse
import gc
import itertools
import os
import random
import time
from math import comb

import obddpi as o


# --------------------------------------------------------------------------
# Parameters
# --------------------------------------------------------------------------

def is_prime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def smallest_prime_gt(m):
    x = m + 1
    while not is_prime(x):
        x += 1
    return x


def minimal_r(p):
    r = 1
    while comb(r, r // 2) < p:
        r += 1
    return r


def gm_params(m):
    k = m // 2
    p = smallest_prime_gt(m)
    r = minimal_r(p)
    t = r // 2
    codewords = list(itertools.islice(itertools.combinations(range(r), t), p))
    code = {}
    for ell, combo in enumerate(codewords):
        bits = [0] * r
        for idx in combo:
            bits[idx] = 1
        code[ell] = tuple(bits)
    return dict(m=m, k=k, p=p, r=r, t=t, code=code)


# --------------------------------------------------------------------------
# Reference predicate (direct translation of the mathematical definition;
# used ONLY for the monotonicity check and small-n cross-checks, NEVER for
# the main m=18..20 construction -- that uses the automaton-to-BDD compiler
# below, which never materializes a truth table).
# --------------------------------------------------------------------------

def G_predicate(params):
    m, k, p, r, t, code = (params["m"], params["k"], params["p"], params["r"],
                            params["t"], params["code"])

    def pred(bits):
        a = bits[:m]
        y = bits[m:]
        weight = sum(a)
        if weight < k:
            return False
        L = sum((j + 1) for j in range(m) if a[j]) % p
        if weight == k:
            codebits = code[L]
            return all(y[i] >= codebits[i] for i in range(r))
        if weight == k + 1:
            return sum(y) >= t
        return True

    return pred


# --------------------------------------------------------------------------
# Direct BDD construction (automaton-to-BDD compiler)
# --------------------------------------------------------------------------

def _build_threshold_ge(b, names, thr):
    """BDD for (number of TRUE names) >= thr, via a small automaton DP."""
    r = len(names)
    if thr <= 0:
        return b.true
    if thr > r:
        return b.false
    bdd_after = {s: (b.true if s == thr else b.false) for s in range(thr + 1)}
    for i in range(r - 1, -1, -1):
        name = names[i]
        new_bdd_after = {}
        for s in range(thr + 1):
            low = bdd_after[s]
            high = bdd_after[thr] if s == thr else bdd_after[s + 1]
            new_bdd_after[s] = b.ite(b.var(name), high, low)
        bdd_after = new_bdd_after
    return bdd_after[0]


def _build_dominates(b, names, codebits):
    """BDD for AND of `names[i]` over all i with codebits[i] == 1
    ("y's support is a superset of codebits' support")."""
    u = b.true
    for name, bit in zip(names, codebits):
        if bit:
            u = u & b.var(name)
    return u


def build_gm_bdd(b, params, a_names, y_names):
    """Direct (non-truth-table) BDD construction of G_m, via compiling the
    (count, weighted-sum-mod-p) automaton over a_1..a_m bottom-up. State
    space size is (k+1)*p + 2, independent of n; see module docstring."""
    m, k, p, r, t, code = (params["m"], params["k"], params["p"], params["r"],
                            params["t"], params["code"])

    reject = b.false
    accept = b.true
    k1_pred = _build_threshold_ge(b, y_names, t)
    eqk_preds = {ell: _build_dominates(b, y_names, code[ell]) for ell in range(p)}

    def init_state():
        return ("W", 0, 0)

    def trans(state, bit, pos):
        if state[0] == "ACC":
            return state
        if state[0] == "K1":
            return ("ACC",) if bit else state
        _, cnt, wsum = state
        if not bit:
            return state
        newcnt = cnt + 1
        newwsum = (wsum + pos) % p
        if newcnt <= k:
            return ("W", newcnt, newwsum)
        if newcnt == k + 1:
            return ("K1",)
        return ("ACC",)

    states_at_level = [set() for _ in range(m + 1)]
    states_at_level[0].add(init_state())
    for i in range(1, m + 1):
        prev = states_at_level[i - 1]
        cur = set()
        for s in prev:
            cur.add(trans(s, 0, i))
            cur.add(trans(s, 1, i))
        states_at_level[i] = cur

    def leaf_bdd(state):
        if state[0] == "ACC":
            return accept
        if state[0] == "K1":
            return k1_pred
        _, cnt, wsum = state
        if cnt < k:
            return reject
        return eqk_preds[wsum]

    bdd_after = {s: leaf_bdd(s) for s in states_at_level[m]}
    for i in range(m, 0, -1):
        name = a_names[i - 1]
        new_bdd_after = {}
        for s in states_at_level[i - 1]:
            s0 = trans(s, 0, i)
            s1 = trans(s, 1, i)
            new_bdd_after[s] = b.ite(b.var(name), bdd_after[s1], bdd_after[s0])
        bdd_after = new_bdd_after

    return bdd_after[init_state()]


# --------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------

def check_monotone_small_m(min_m=3, max_m=8):
    results = []
    for m in range(min_m, max_m + 1):
        params = gm_params(m)
        n = params["m"] + params["r"]
        pred = G_predicate(params)
        ok = o.is_monotone_predicate(n, pred)
        results.append((m, n, ok))
        print(f"monotonicity check m={m} n={n}: {'PASS' if ok else 'FAIL'}")
    return results


def check_bdd_matches_predicate(m, params):
    """Cross-check the direct BDD construction against the independent
    truth-table predicate (only feasible while n is small)."""
    a_names = [f"a{i}" for i in range(1, params["m"] + 1)]
    y_names = [f"y{i}" for i in range(1, params["r"] + 1)]
    order = a_names + y_names
    n = params["m"] + params["r"]
    b = o.make_manager(order)
    f = build_gm_bdd(b, params, a_names, y_names)
    pred = G_predicate(params)

    table = []
    mismatches = 0
    for bits in itertools.product((0, 1), repeat=n):
        expected = pred(bits)
        table.append(1 if expected else 0)
        assignment = {order[i]: bool(bits[i]) for i in range(n)}
        got = b.let(assignment, f) == b.true
        if got != expected:
            mismatches += 1

    dd_sz = o.size(f)
    indep_sz = o.independent_size_from_truth_table(n, list(range(n)), table)
    return mismatches, dd_sz, indep_sz


# --------------------------------------------------------------------------
# Main sweep
# --------------------------------------------------------------------------

def sizes_under_order(params, a_names, y_names, order):
    """Fresh manager declared in `order`; build f and chi(PI(f)) in it;
    return (size_f, size_chi, cutwidth_after_a_or_None)."""
    b = o.make_manager(order)
    f = build_gm_bdd(b, params, a_names, y_names)
    sf = o.size(f)
    chi = o.chi_pi(b, f, a_names + y_names)
    sc = o.size(chi)
    return sf, sc, b, f, chi


def sifted_size_f(params, a_names, y_names, base_order):
    b = o.make_manager(base_order)
    f = build_gm_bdd(b, params, a_names, y_names)
    b.reorder()
    sf = o.size(f)
    order_f = [b.var_at_level(lvl) for lvl in range(len(base_order))]
    return sf, order_f


def sifted_size_chi(params, a_names, y_names, base_order):
    b = o.make_manager(base_order)
    f = build_gm_bdd(b, params, a_names, y_names)
    chi = o.chi_pi(b, f, base_order)
    del f
    gc.collect()
    b.collect_garbage()
    b.reorder()
    sc = o.size(chi)
    order_chi = [b.var_at_level(lvl) for lvl in range(len(base_order))]
    return sc, order_chi


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                  formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--min-m", type=int, default=3)
    ap.add_argument("--max-m", type=int, default=20)
    ap.add_argument("--full-order-sweep-max-m", type=int, default=20,
                     help="above this m, only pi0 sizes + cutwidth are "
                          "computed (order sweep / sifting skipped for time)")
    ap.add_argument("--cross-check-max-n", type=int, default=16,
                     help="independent truth-table cross-check only for n <= this")
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    commit = o.git_commit_hash(repo_root)
    out_path = args.out or os.path.join(repo_root, "results", "family_gm.csv")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    print("=" * 70)
    print("UNVERIFIED CANDIDATE FAMILY G_m -- all results below are DATA "
          "ONLY, not yet proven monotone or correct beyond the brute-force "
          "checks performed here.")
    print("=" * 70)

    mono_results = check_monotone_small_m(3, 8)
    if not all(ok for _, _, ok in mono_results):
        print("WARNING: monotonicity FAILED for some small m -- "
              "stopping, since the rest of this script assumes monotonicity.")
        return

    rng = random.Random(args.seed)
    rows = []

    for m in range(args.min_m, args.max_m + 1):
        params = gm_params(m)
        k, p, r, t = params["k"], params["p"], params["r"], params["t"]
        n = m + r
        a_names = [f"a{i}" for i in range(1, m + 1)]
        y_names = [f"y{i}" for i in range(1, r + 1)]
        pi0 = a_names + y_names
        pi1 = y_names + a_names

        bound = comb(m, k + 1) / p

        if n <= args.cross_check_max_n:
            mism, dd_sz, indep_sz = check_bdd_matches_predicate(m, params)
            print(f"m={m} n={n}: cross-check mismatches={mism} "
                  f"dd_size_f={dd_sz} indep_size_f={indep_sz}")
            assert mism == 0, f"m={m}: BDD construction disagrees with G_m predicate!"
            assert dd_sz == indep_sz, f"m={m}: dd size != independent size!"

        t0 = time.time()
        sf0, sc0, b0, f0, chi0 = sizes_under_order(params, a_names, y_names, pi0)
        cutwidth = o.cut_width(chi0, m)
        print(f"m={m} n={n} r={r} p={p} k={k} t={t} pi0: size_f={sf0} "
              f"size_chi={sc0} cutwidth_after_a={cutwidth} "
              f"C(m,k+1)/p={bound:.2f} ratio={cutwidth / bound:.3f} "
              f"({time.time() - t0:.2f}s)")
        rows.append(dict(m=m, n=n, r=r, p=p, k=k, t=t, order_name="pi0",
                          size_f=sf0, size_PI=sc0, cutwidth_PI_after_a=cutwidth,
                          bound_Cmk1_over_p=bound, order_details="a_then_y"))
        del b0, f0, chi0
        gc.collect()

        if m > args.full_order_sweep_max_m:
            print(f"m={m}: skipping order sweep / sifting (> "
                  f"--full-order-sweep-max-m={args.full_order_sweep_max_m})")
            continue

        t0 = time.time()
        sf1, sc1, b1, f1, chi1 = sizes_under_order(params, a_names, y_names, pi1)
        print(f"m={m} pi1: size_f={sf1} size_chi={sc1} ({time.time() - t0:.2f}s)")
        rows.append(dict(m=m, n=n, r=r, p=p, k=k, t=t, order_name="pi1",
                          size_f=sf1, size_PI=sc1, cutwidth_PI_after_a="",
                          bound_Cmk1_over_p="", order_details="y_then_a"))
        del b1, f1, chi1
        gc.collect()

        for rep in range(2):
            perm = pi0[:]
            rng.shuffle(perm)
            t0 = time.time()
            sfr, scr, br, fr, chir = sizes_under_order(params, a_names, y_names, perm)
            print(f"m={m} random_{rep}: size_f={sfr} size_chi={scr} "
                  f"({time.time() - t0:.2f}s)")
            rows.append(dict(m=m, n=n, r=r, p=p, k=k, t=t,
                              order_name=f"random_{rep}_seed_{args.seed}",
                              size_f=sfr, size_PI=scr, cutwidth_PI_after_a="",
                              bound_Cmk1_over_p="", order_details="|".join(perm)))
            del br, fr, chir
            gc.collect()

        t0 = time.time()
        sf_sift, order_f_sift = sifted_size_f(params, a_names, y_names, pi0)
        print(f"m={m} sifted(f): size_f={sf_sift} ({time.time() - t0:.2f}s)")
        rows.append(dict(m=m, n=n, r=r, p=p, k=k, t=t, order_name="sifted_f",
                          size_f=sf_sift, size_PI="", cutwidth_PI_after_a="",
                          bound_Cmk1_over_p="", order_details="|".join(order_f_sift)))

        t0 = time.time()
        sc_sift, order_chi_sift = sifted_size_chi(params, a_names, y_names, pi0)
        print(f"m={m} sifted(chi): size_chi={sc_sift} ({time.time() - t0:.2f}s)")
        rows.append(dict(m=m, n=n, r=r, p=p, k=k, t=t, order_name="sifted_chi",
                          size_f="", size_PI=sc_sift, cutwidth_PI_after_a="",
                          bound_Cmk1_over_p="", order_details="|".join(order_chi_sift)))

    with open(out_path, "w") as fh:
        fh.write("# script=experiments/family_gm.py\n")
        fh.write("# UNVERIFIED candidate family: G_m is NOT proven monotone or "
                 "correct in general. Monotonicity brute-force checked only for "
                 "m=3..8. Treat all rows as data, not evidence toward any proof.\n")
        fh.write(f"# parameters=min_m={args.min_m},max_m={args.max_m},"
                 f"full_order_sweep_max_m={args.full_order_sweep_max_m},"
                 f"cross_check_max_n={args.cross_check_max_n},seed={args.seed}\n")
        fh.write(f"# git_commit={commit}\n")
        fh.write(f"# timestamp={time.strftime('%Y-%m-%dT%H:%M:%S%z')}\n")
        fh.write("# monotonicity_checks: " +
                 ";".join(f"m={m}:n={n}:{'PASS' if ok else 'FAIL'}"
                          for m, n, ok in mono_results) + "\n")
        fh.write("m,n,r,p,k,t,order_name,size_f,size_PI,cutwidth_PI_after_a,"
                 "bound_Cmk1_over_p,order_details\n")
        for row in rows:
            fh.write(",".join(str(row[c]) for c in [
                "m", "n", "r", "p", "k", "t", "order_name", "size_f", "size_PI",
                "cutwidth_PI_after_a", "bound_Cmk1_over_p", "order_details",
            ]) + "\n")
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
