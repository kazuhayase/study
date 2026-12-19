#!/usr/bin/env python
"""is_mesh.py -- Hayase 1996 example family: f_k = NOT chi(IS(M_k)), the
"has at least one edge" function on the k x k grid graph M_k.

n = k^2 Boolean variables, one per grid vertex (i, j), 0 <= i, j < k.
f_k(x) = 1 iff the chosen vertex set contains at least one grid edge, i.e.
f_k = OR over edges {u, v} of M_k of (x_u AND x_v). This is monotone (OR of
ANDs of positive literals) and has an O(n) DNF (one term per edge, and
there are 2k(k-1) edges in the k x k grid).

PI(f_k) sanity check (per docs/background.md, Theorem 3.3 of Hayase 1996):
the minimal true points of f_k are EXACTLY the edges of M_k themselves
(each edge-term {x_u, x_v} is already minimal and irredundant, since no
single vertex alone forces f_k=1 and every edge's 2-point assignment with
both endpoints 1 and everything else 0 is a true point not dominated by
any smaller true point). We verify this explicitly against brute force
for small k below, before reporting sizes.

For k = 2..5 (k=6 attempted too, skipped if it does not finish quickly),
computes size_pi(f_k) and size_pi(chi(PI(f_k))) for:
  (i)   row-major order:    (0,0),(0,1),...,(0,k-1),(1,0),...
  (ii)  column-major order: (0,0),(1,0),...,(k-1,0),(0,1),...
  (iii) one random order, fixed seed
  (iv)  dd's sifting/reordering (dd.autoref's BDD.reorder() with no
        argument applies Rudell's sifting), applied independently to f_k
        and to chi(PI(f_k)) each (since the "reordering optimized order"
        is naturally function-specific)

Expected direction (sanity check ONLY, not re-derived here, per
docs/background.md): f_k should show OBDD size growing fast (the 1996
paper proves an all-orders exponential-in-sqrt(n) lower bound) while
chi(PI(f_k)) stays polynomial-looking (small) for every order tried. If
the numbers contradict this sharply, that is more likely a bug in this
script than a disproof of the 1996 theorem -- said explicitly below.

Writes results/is_mesh.csv with a metadata header (parameters, git commit,
orders used).
"""

import argparse
import itertools
import os
import random
import time

import obddpi as o


def grid_edges(k):
    """Edges of the k x k grid graph, vertex (i,j) named by index i*k+j."""
    edges = []
    for i in range(k):
        for j in range(k):
            v = i * k + j
            if j + 1 < k:
                edges.append((v, v + 1))
            if i + 1 < k:
                edges.append((v, v + k))
    return edges


def row_major_order(k):
    return [i * k + j for i in range(k) for j in range(k)]


def col_major_order(k):
    return [i * k + j for j in range(k) for i in range(k)]


def check_pi_is_edge_set(k):
    """Brute-force sanity check for small k: PI(f_k) == grid_edges(k)
    (as unordered pairs), via truth table + obddpi.pi_from_truth_table."""
    n = k * k
    edges = grid_edges(k)
    names = o.var_names(n)
    edge_terms = [(names[u], names[v]) for u, v in edges]

    order = names  # arbitrary, only used to build + check via truth table
    b = o.make_manager(order)
    f = o.from_dnf_positive(b, edge_terms)

    # materialize truth table (only for small n, used for this check only)
    table = []
    for bits in itertools.product((0, 1), repeat=n):
        assignment = {names[i]: bool(bits[i]) for i in range(n)}
        val = b.let(assignment, f)
        table.append(1 if val == b.true else 0)

    pi_bf = sorted(o.pi_from_truth_table(n, table))

    expected = []
    for u, v in edges:
        bits = [0] * n
        bits[u] = 1
        bits[v] = 1
        expected.append(tuple(bits))
    expected = sorted(expected)

    return pi_bf == expected, pi_bf, expected


def run_one(n, edge_terms, order, order_name, sift_separately):
    names = o.var_names(n)
    b = o.make_manager(order)
    f = o.from_dnf_positive(b, edge_terms)
    if sift_separately:
        b.reorder()
    size_f = o.size(f)
    order_f = [b.var_at_level(lvl) for lvl in range(n)] if sift_separately else order

    chi = o.chi_pi(b, f, names)
    if sift_separately:
        b.reorder()
    size_chi = o.size(chi)
    order_chi = [b.var_at_level(lvl) for lvl in range(n)] if sift_separately else order

    return size_f, size_chi, order_f, order_chi


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                  formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--min-k", type=int, default=2)
    ap.add_argument("--max-k", type=int, default=5)
    ap.add_argument("--try-k6", action="store_true",
                     help="also attempt k=6, skipped if it exceeds --k6-timeout")
    ap.add_argument("--k6-timeout", type=float, default=180.0)
    ap.add_argument("--seed", type=int, default=12345)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    commit = o.git_commit_hash(repo_root)
    out_path = args.out or os.path.join(repo_root, "results", "is_mesh.csv")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    # Sanity check first, for small k.
    sanity_results = []
    for k in range(2, min(args.max_k, 4) + 1):
        ok, pi_bf, expected = check_pi_is_edge_set(k)
        sanity_results.append((k, ok))
        print(f"sanity check k={k}: PI(f_k) == edge set? {ok}")
        if not ok:
            print(f"  MISMATCH: pi_bf={pi_bf}")
            print(f"            expected={expected}")

    rows = []
    ks = list(range(args.min_k, args.max_k + 1))
    if args.try_k6 and 6 not in ks:
        ks.append(6)

    rng = random.Random(args.seed)

    for k in ks:
        n = k * k
        edges = grid_edges(k)
        names = o.var_names(n)
        edge_terms = [(names[u], names[v]) for u, v in edges]

        t_start = time.time()
        if k == 6 and args.try_k6:
            print(f"k=6 (n=36): attempting with timeout budget "
                  f"{args.k6_timeout}s (wall-clock check only, not preemptive)")

        orders = {}
        orders["row_major"] = [names[i] for i in row_major_order(k)]
        orders["col_major"] = [names[i] for i in col_major_order(k)]
        rand_perm = list(range(n))
        rng.shuffle(rand_perm)
        orders["random_seed_%d" % args.seed] = [names[i] for i in rand_perm]

        for order_name, order in orders.items():
            t0 = time.time()
            size_f, size_chi, _, _ = run_one(n, edge_terms, order, order_name,
                                              sift_separately=False)
            dt = time.time() - t0
            rows.append({
                "k": k, "n": n, "order_name": order_name,
                "size_f": size_f, "size_PI": size_chi, "wall_seconds": dt,
            })
            print(f"k={k} n={n} order={order_name}: size_f={size_f} "
                  f"size_chi(PI)={size_chi} ({dt:.2f}s)")

        # (iv) dd sifting, applied separately to f and to chi(PI(f))
        t0 = time.time()
        size_f, size_chi, order_f, order_chi = run_one(
            n, edge_terms, orders["row_major"], "sifted", sift_separately=True)
        dt = time.time() - t0
        rows.append({
            "k": k, "n": n, "order_name": "sifted",
            "size_f": size_f, "size_PI": size_chi, "wall_seconds": dt,
            "order_f_detail": "|".join(order_f), "order_chi_detail": "|".join(order_chi),
        })
        print(f"k={k} n={n} order=sifted: size_f={size_f} (own sifted order) "
              f"size_chi(PI)={size_chi} (own sifted order) ({dt:.2f}s)")

        k_wall = time.time() - t_start
        if k == 6 and args.try_k6 and k_wall > args.k6_timeout:
            print(f"k=6 took {k_wall:.1f}s > budget {args.k6_timeout}s "
                  f"(completed anyway; flagging for the record)")

    with open(out_path, "w") as f:
        f.write("# script=experiments/is_mesh.py\n")
        f.write(f"# parameters=min_k={args.min_k},max_k={args.max_k},"
                f"try_k6={args.try_k6},seed={args.seed}\n")
        f.write(f"# git_commit={commit}\n")
        f.write(f"# timestamp={time.strftime('%Y-%m-%dT%H:%M:%S%z')}\n")
        f.write("# orders: row_major, col_major, random_seed_<seed>, sifted "
                "(dd Rudell sifting, applied separately to f and to "
                "chi(PI(f)) under 'sifted')\n")
        f.write("# sanity_check_PI_equals_edge_set: " +
                ";".join(f"k={k}:{ok}" for k, ok in sanity_results) + "\n")
        f.write("k,n,order_name,size_f,size_PI,wall_seconds\n")
        for r in rows:
            f.write(f"{r['k']},{r['n']},{r['order_name']},{r['size_f']},"
                    f"{r['size_PI']},{r['wall_seconds']:.3f}\n")
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
