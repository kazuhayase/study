#!/usr/bin/env python
"""ratio_summary.py -- for ALL monotone Boolean functions on n variables
(n ranging over --min-n..--max-n) and ALL n! variable orders, compute
size_pi(f) and size_pi(chi(PI(f))) (same order pi for both, per project
convention), and report:

  - max over (f, pi) of size_pi(chi(PI(f))) / size_pi(f), with argmax.
  - max over (f, pi) of size_pi(chi(PI(f))) - size_pi(f), with argmax.

This is purely exhaustive brute-force enumeration (via the recursive
Dedekind-number construction in obddpi.monotone_functions); there is no
randomness, so no seed is needed, but one is accepted for interface
consistency with other scripts in this project (unused).

n=5 means 7581 monotone functions x 120 orders = 909,720 (f, pi) pairs;
on this machine this script's sizing-only pass (no independent
cross-check, no PI extraction -- those exhaustive correctness checks are
done separately and only up to n=4 in test_obddpi.py) took about
2.5-4 minutes. n=6 (Dedekind number 7,828,354) is NOT attempted here --
7,828,354 x 720 orders is far outside "a few minutes".

Writes results/n4_n5_ratio_summary.csv (and a .json with the same data
plus a metadata header: parameters, orders are implicitly "all n!
orders", and the git commit hash).

NOTE (per project convention): this is EXHAUSTIVE SMALL-n DATA. It is
evidence about these specific small n, not a proof of any asymptotic
(polynomial / exponential) statement about larger n. Do not draw
asymptotic conclusions from this table.
"""

import argparse
import itertools
import json
import os
import time

import obddpi as o


def ratio_and_diff_summary(n):
    names = o.var_names(n)
    orders = list(itertools.permutations(range(n)))
    functions = o.monotone_functions(n)

    best_ratio = None
    best_ratio_info = None
    best_diff = None
    best_diff_info = None

    n_checked = 0
    for table in functions:
        for order_idx in orders:
            order = [names[i] for i in order_idx]
            b = o.make_manager(order)
            f = o.from_truth_table(b, names, table)
            sf = o.size(f)
            chi = o.chi_pi(b, f, names)
            sc = o.size(chi)
            n_checked += 1

            ratio = sc / sf
            diff = sc - sf
            if best_ratio is None or ratio > best_ratio:
                best_ratio = ratio
                best_ratio_info = {
                    "n": n, "table": table, "order": order,
                    "size_f": sf, "size_chi": sc, "ratio": ratio,
                }
            if best_diff is None or diff > best_diff:
                best_diff = diff
                best_diff_info = {
                    "n": n, "table": table, "order": order,
                    "size_f": sf, "size_chi": sc, "diff": diff,
                }

    return {
        "n": n,
        "n_functions": len(functions),
        "n_orders": len(orders),
        "n_checked": n_checked,
        "max_ratio": best_ratio,
        "max_ratio_argmax": best_ratio_info,
        "max_diff": best_diff,
        "max_diff_argmax": best_diff_info,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                  formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--min-n", type=int, default=1)
    ap.add_argument("--max-n", type=int, default=5)
    ap.add_argument("--seed", type=int, default=0,
                     help="unused: this script is fully deterministic/exhaustive")
    ap.add_argument("--out-prefix", default=None,
                     help="output path prefix (default: results/n4_n5_ratio_summary)")
    args = ap.parse_args()

    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    commit = o.git_commit_hash(repo_root)
    out_prefix = args.out_prefix or os.path.join(repo_root, "results", "n4_n5_ratio_summary")
    os.makedirs(os.path.dirname(out_prefix), exist_ok=True)

    results = []
    for n in range(args.min_n, args.max_n + 1):
        t0 = time.time()
        res = ratio_and_diff_summary(n)
        res["wall_seconds"] = time.time() - t0
        results.append(res)
        print(f"n={n}: functions={res['n_functions']} orders={res['n_orders']} "
              f"checked={res['n_checked']} max_ratio={res['max_ratio']:.4f} "
              f"max_diff={res['max_diff']} wall={res['wall_seconds']:.1f}s")

    metadata = {
        "script": "experiments/ratio_summary.py",
        "parameters": {"min_n": args.min_n, "max_n": args.max_n, "seed": args.seed},
        "git_commit": commit,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "note": ("Same variable order pi used for f and chi(PI(f)) (Q-same "
                 "regime). ALL n! orders and ALL monotone functions on n "
                 "variables enumerated exhaustively (no sampling). Small-n "
                 "exhaustive data is evidence, not proof, of any asymptotic "
                 "statement."),
    }

    json_path = out_prefix + ".json"
    with open(json_path, "w") as f:
        json.dump({"metadata": metadata, "results": results}, f, indent=2)
    print(f"wrote {json_path}")

    csv_path = out_prefix + ".csv"
    with open(csv_path, "w") as f:
        f.write(f"# script=experiments/ratio_summary.py\n")
        f.write(f"# parameters=min_n={args.min_n},max_n={args.max_n},seed={args.seed}\n")
        f.write(f"# git_commit={commit}\n")
        f.write(f"# timestamp={metadata['timestamp']}\n")
        f.write(f"# note={metadata['note']}\n")
        f.write("n,n_functions,n_orders,n_checked,max_ratio,"
                "max_ratio_table,max_ratio_order,max_ratio_size_f,max_ratio_size_chi,"
                "max_diff,max_diff_table,max_diff_order,max_diff_size_f,max_diff_size_chi,"
                "wall_seconds\n")
        for res in results:
            ra = res["max_ratio_argmax"]
            da = res["max_diff_argmax"]
            f.write(",".join(str(x) for x in [
                res["n"], res["n_functions"], res["n_orders"], res["n_checked"],
                res["max_ratio"],
                "".join(str(b) for b in ra["table"]), "|".join(ra["order"]),
                ra["size_f"], ra["size_chi"],
                res["max_diff"],
                "".join(str(b) for b in da["table"]), "|".join(da["order"]),
                da["size_f"], da["size_chi"],
                f"{res['wall_seconds']:.2f}",
            ]) + "\n")
    print(f"wrote {csv_path}")


if __name__ == "__main__":
    main()
