"""Proposition D check (proofs/coudert-b.md section 5): per-level node counts of G_m from an independent numpy truth table, many orders; evidence only. Written by the proof-critic reviewer 2026-12-18."""
import sys, random, itertools
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from math import comb
import family_gm as F
import obddpi as o

def truth_table(params):
    m, k, p, r, t, code = (params[x] for x in "m k p r t code".split())
    n = m + r
    # axis j = variable j (0..m-1 a_1..a_m, m..n-1 y_1..y_r); index bit order: var 0 is most significant
    idx = np.arange(2**n, dtype=np.int64)
    bits = [(idx >> (n-1-j)) & 1 for j in range(n)]
    w = sum(bits[:m])
    L = sum((j+1)*bits[j] for j in range(m)) % p
    ysum = sum(bits[m:])
    codearr = np.array([code[l] for l in range(p)], dtype=np.int64)  # p x r
    dom = np.ones(2**n, dtype=bool)
    for i in range(r):
        dom &= ~((codearr[L, i] == 1) & (bits[m+i] == 0))
    f = np.where(w < k, False, np.where(w == k, dom, np.where(w == k+1, ysum >= t, True)))
    return f.reshape((2,)*n)

def level_counts(T, order):
    n = T.ndim
    A = np.transpose(T, order).reshape(-1)
    counts = []
    for i in range(n):
        rows = A.reshape(2**i, 2**(n-i))
        half = 2**(n-i-1)
        dep = np.any(rows[:, :half] != rows[:, half:], axis=1)
        sub = rows[dep]
        if sub.shape[0] == 0:
            counts.append(0); continue
        pk = np.packbits(sub, axis=1)
        u = np.unique(pk.view(np.dtype((np.void, pk.shape[1]))))
        counts.append(len(u))
    return counts

def dd_size(params, order_names):
    m, r = params["m"], params["r"]
    a = [f"a{i}" for i in range(1, m+1)]; y = [f"y{i}" for i in range(1, r+1)]
    b = o.make_manager(order_names)
    f = F.build_gm_bdd(b, params, a, y)
    return o.size(f)

def run(m, nrand, seed=1):
    P = F.gm_params(m); k, p, r = P["k"], P["p"], P["r"]; n = m + r
    T = truth_table(P)
    names = [f"a{i}" for i in range(1, m+1)] + [f"y{i}" for i in range(1, r+1)]
    A = list(range(m)); Y = list(range(m, n))
    orders = {"pi0": A+Y, "yfirst": Y+A, "a_rev_y_first": Y+A[::-1], "a_rev": A[::-1]+Y}
    # interleave y evenly
    def interleave(As, Ys):
        out=[]; step = max(1, len(As)//(len(Ys)+1))
        ai=0
        for yv in Ys:
            out += As[ai:ai+step]; ai+=step; out.append(yv)
        return out + As[ai:]
    orders["y_interleaved"] = interleave(A, Y)
    orders["y_interleaved_arev"] = interleave(A[::-1], Y)
    orders["alt_ends"] = [A[i//2] if i%2==0 else A[m-1-i//2] for i in range(m)]
    orders["alt_ends"] = list(dict.fromkeys(orders["alt_ends"]))+Y
    orders["y_mid"] = A[:m//2]+Y+A[m//2:]
    orders["odd_even_yfirst"] = Y + A[0::2] + A[1::2]
    rng = random.Random(seed)
    for j in range(nrand):
        pm = list(range(n)); rng.shuffle(pm); orders[f"rand{j}"] = pm
    bound_total = n*(k+3)*p*2*r*p + 2
    worst = (0, None); viol = 0; mism = 0
    for name, od in orders.items():
        assert sorted(od) == list(range(n)), name
        c = level_counts(T, od)
        tot = sum(c) + 2
        ds = dd_size(P, [names[i] for i in od]) if n <= 18 or name in ("pi0","yfirst") else None
        if ds is not None and ds != tot: mism += 1; print("MISMATCH", name, tot, ds)
        q = 0
        for i, v in enumerate(c):
            b = min((k+3)*p*2**q, 2**i)
            if v > b: viol += 1; print("VIOL", name, i, v, b)
            if od[i] >= m: q += 1
        if tot > worst[0]: worst = (tot, name)
        if not name.startswith("rand"): print(f"  m={m} {name}: size={tot} dd={ds} levels={c}")
    print(f"m={m} n={n} k={k} p={p} r={r} 2^r={2**r} 2rp={2*r*p} orders={len(orders)} worst={worst} "
          f"proven_total_bound={bound_total} per-level-viol={viol} dd-mismatch={mism}")

if __name__ == "__main__":
    for m in map(int, sys.argv[2:]):
        run(m, int(sys.argv[1]))
