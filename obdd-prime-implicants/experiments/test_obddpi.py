"""test_obddpi.py -- exhaustive correctness tests for obddpi.py.

For ALL monotone Boolean functions on n <= 4 variables (168 functions for
n=4, Dedekind number M(4)) and ALL n! variable orders, checks:

  (1) dd-computed OBDD size of f == independent (truth-table subfunction
      counting) size of f.
  (2) dd-computed OBDD size of chi(PI(f)) (built via the Hayase identity)
      == independent size of chi(PI(f)), where chi(PI(f))'s truth table is
      derived from the BRUTE-FORCE minimal-true-point computation (an
      independent source, not read off the dd BDD).
  (3) PI(f) extracted from the dd-built chi(PI(f)) BDD's satisfying
      assignments == brute-force PI(f) computed directly from f's truth
      table.

Run with: experiments/.venv/bin/python -m pytest experiments/test_obddpi.py -v
"""

import itertools

import pytest

import obddpi as o


def _chi_table_from_pi(n, pi_points):
    pi_set = set(pi_points)
    table = []
    for bits in itertools.product((0, 1), repeat=n):
        table.append(1 if bits in pi_set else 0)
    return table


def _run_for_n(n):
    names = o.var_names(n)
    orders = list(itertools.permutations(range(n)))
    functions = o.monotone_functions(n)

    n_checks = 0
    failures = []

    for table in functions:
        pi_points = o.pi_from_truth_table(n, table)
        chi_table = _chi_table_from_pi(n, pi_points)

        for order_idx in orders:
            order = [names[i] for i in order_idx]
            b = o.make_manager(order)
            f = o.from_truth_table(b, names, table)
            chi = o.chi_pi(b, f, names)

            dd_size_f = o.size(f)
            indep_size_f = o.independent_size_from_truth_table(n, list(order_idx), table)

            dd_size_chi = o.size(chi)
            indep_size_chi = o.independent_size_from_truth_table(n, list(order_idx), chi_table)

            pi_bdd = o.pi_from_bdd(b, chi, names)
            pi_bf = sorted(pi_points)

            n_checks += 1
            ok = (dd_size_f == indep_size_f
                  and dd_size_chi == indep_size_chi
                  and pi_bdd == pi_bf)
            if not ok:
                failures.append({
                    "n": n,
                    "table": table,
                    "order": order,
                    "dd_size_f": dd_size_f,
                    "indep_size_f": indep_size_f,
                    "dd_size_chi": dd_size_chi,
                    "indep_size_chi": indep_size_chi,
                    "pi_bdd": pi_bdd,
                    "pi_bf": pi_bf,
                })

    return n_checks, len(functions), len(orders), failures


@pytest.mark.parametrize("n", [1, 2, 3, 4])
def test_exhaustive_small_n(n):
    n_checks, n_functions, n_orders, failures = _run_for_n(n)
    n_pass = n_checks - len(failures)
    print(f"\nn={n}: {n_functions} monotone functions x {n_orders} orders "
          f"= {n_checks} (f, order) checks: {n_pass} pass, {len(failures)} fail")
    if failures:
        example = failures[0]
        msg = (f"n={n}: {len(failures)}/{n_checks} checks FAILED. "
               f"Minimal failing example: table={example['table']} "
               f"order={example['order']} "
               f"dd_size_f={example['dd_size_f']} indep_size_f={example['indep_size_f']} "
               f"dd_size_chi={example['dd_size_chi']} indep_size_chi={example['indep_size_chi']} "
               f"pi_bdd={example['pi_bdd']} pi_bf={example['pi_bf']}")
        pytest.fail(msg)


def test_monotone_function_counts_match_dedekind_numbers():
    expected = {0: 2, 1: 3, 2: 6, 3: 20, 4: 168, 5: 7581}
    for n, exp in expected.items():
        got = len(o.monotone_functions(n))
        assert got == exp, f"n={n}: expected {exp} monotone functions, got {got}"


def test_constant_function_size_is_two():
    b = o.make_manager(["v0", "v1", "v2"])
    assert o.size(b.true) == 2
    assert o.size(b.false) == 2
    assert o.independent_size_from_truth_table(3, [0, 1, 2], [0] * 8) == 2
    assert o.independent_size_from_truth_table(3, [0, 1, 2], [1] * 8) == 2


def test_complemented_edge_sharing_does_not_undercount():
    # Regression test for the complemented-edge bug found during development:
    # f = "exactly two of v0,v1,v2 are 1" has a true reduced-OBDD size of 7
    # under order (v0,v1,v2), but naive dedup by abs(node id) (ignoring dd's
    # complemented edges) would undercount it as 6, because the v2-node and
    # the ~v2-node share one physical node in dd's complemented-edge
    # representation.
    n = 3
    table = [0, 0, 0, 1, 0, 1, 1, 0]
    names = o.var_names(n)
    b = o.make_manager(names)
    u = o.from_truth_table(b, names, table)
    assert o.size(u) == 7
    assert o.independent_size_from_truth_table(n, [0, 1, 2], table) == 7
