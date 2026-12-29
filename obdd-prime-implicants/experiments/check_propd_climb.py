"""Proposition D check: adversarial swap hill-climb maximising OBDD size of G_m; evidence only. Written by the proof-critic reviewer 2026-12-18."""
import sys, random
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_propd_orders import truth_table, level_counts
import family_gm as F
for m in map(int, sys.argv[1:]):
    P = F.gm_params(m); k,p,r = P["k"],P["p"],P["r"]; n=m+r
    T = truth_table(P); rng = random.Random(7)
    best_overall=(0,None)
    for restart in range(3):
        od = list(range(n)); rng.shuffle(od)
        cur = sum(level_counts(T, od))+2
        for it in range(400 if n<=18 else 150):
            i,j = rng.sample(range(n),2); od2=od[:]; od2[i],od2[j]=od2[j],od2[i]
            s = sum(level_counts(T, od2))+2
            if s >= cur: od, cur = od2, s
        if cur>best_overall[0]: best_overall=(cur, od)
    c = level_counts(T, best_overall[1]); q=0; ok=True
    for i,v in enumerate(c):
        if v > min((k+3)*p*2**q, 2**i): ok=False
        if best_overall[1][i]>=m: q+=1
    pat = "".join("y" if v>=m else "a" for v in best_overall[1])
    print(f"m={m} hill-climb max size={best_overall[0]} pattern={pat} levels={c} per-level-bound-ok={ok}")
