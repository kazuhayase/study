"""check_cxp_gm.py -- evidence for Proposition E (proofs/xai-cxp.md).

For G_m, checks that chi(PI(G_m^d)) (the CXp family of the all-ones instance) equals the explicit three-type
characterisation of the complements of maximal false points, checks the closed-form count, and records OBDD sizes of
chi(PI(G_m^d)) under pi0 and under random / structured orders against the per-level bound.
Evidence only (small m). Usage: .venv/bin/python check_cxp_gm.py <max_m> [n_random_orders] [seed]
"""
import os
import random
import sys
from math import comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import obddpi as o  # noqa: E402
from family_gm import gm_params, build_gm_bdd  # noqa: E402


def cxp_predicate(P):
    """Explicit characterisation: N = (A, Y), A subset of a-indices, Y subset of y-indices (bits = 1 means 'in N')."""
    m, k, p, r, t, code = (P[x] for x in "m k p r t code".split())
    total_L = sum(range(1, m + 1)) % p

    def pred(bits):
        A = bits[:m]
        Y = bits[m:]
        sa, sy = sum(A), sum(Y)
        if sa == m - k - 1:                      # type 1: |a| = k+1, |y| = t-1
            return sy == r - t + 1
        if sa == m - k:                          # type 2: |a| = k, y = [r] minus {j0}, j0 in code(L(a))
            if sy != 1:
                return False
            j0 = Y.index(1)
            L_a = (total_L - sum(j + 1 for j in range(m) if A[j])) % p
            return code[L_a][j0] == 1
        if sa == m - k + 1:                      # type 3: |a| = k-1, y = [r]
            return sy == 0
        return False

    return pred


def main():
    max_m = int(sys.argv[1])
    nrand = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    print("m,n,equal,count,closed_form,size_pi0,max_size_over_orders,max_level_ratio")
    for m in range(3, max_m + 1):
        P = gm_params(m)
        k, p, r, t = P["k"], P["p"], P["r"], P["t"]
        a = [f"a{i}" for i in range(1, m + 1)]
        y = [f"y{i}" for i in range(1, r + 1)]
        names = a + y
        n = len(names)
        b = o.make_manager(names)
        f = build_gm_bdd(b, P, a, y)
        fd = ~b.let({v: ~b.var(v) for v in names}, f)
        chid = o.chi_pi(b, fd, names)
        expl = o.from_predicate(b, names, cxp_predicate(P))
        equal = chid == expl
        count = int(b.count(chid, nvars=n))
        closed = comb(m, k + 1) * comb(r, t - 1) + comb(m, k) * t + comb(m, k - 1)
        size0 = o.size(chid)
        orders = [names, y + a, y + a[::-1], a[::-1] + y]
        orders += [rng.sample(names, n) for _ in range(nrand)]
        worst, worst_ratio = 0, 0.0
        for order in orders:
            o.set_order(b, order)
            prof = o.width_profile(chid, order)
            worst = max(worst, o.size(chid))
            q = 0
            for v in order:
                bound = (m - k + 3) * p * 2 ** q        # per-level bound of Proposition E
                worst_ratio = max(worst_ratio, prof.get(v, 0) / bound)
                if v.startswith("y"):
                    q += 1
        o.set_order(b, names)
        print(f"{m},{n},{equal},{count},{closed},{size0},{worst},{worst_ratio:.3f}", flush=True)


if __name__ == "__main__":
    main()
