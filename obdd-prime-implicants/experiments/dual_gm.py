"""dual_gm.py -- sizes under pi0 of G_m, its dual, chi(PI(G_m)) (AXps of the all-ones instance) and chi(PI(G_m^d)) (CXps of it). Evidence only; see docs/xai.md section 4.
Usage: .venv/bin/python dual_gm.py <experiments_dir> <max_m>   (prints CSV)"""
import sys, time
sys.path.insert(0, sys.argv[1])
import obddpi as o
from family_gm import gm_params, build_gm_bdd
print("m,n,size_f,size_fdual,size_chi,size_chi_dual,count_axp,count_cxp")
for m in range(3, int(sys.argv[2]) + 1):
    P = gm_params(m)
    a = [f"a{i}" for i in range(1, m + 1)]; y = [f"y{i}" for i in range(1, P["r"] + 1)]
    names = a + y
    b = o.make_manager(names)
    f = build_gm_bdd(b, P, a, y)
    neg = {v: ~b.var(v) for v in names}
    fd = ~b.let(neg, f)                       # dual f^d(x) = not f(not x)
    chi = o.chi_pi(b, f, names); chid = o.chi_pi(b, fd, names)
    # minimal sets N such that f(1 - N) = 0 = PI(f^d) (CXps of the all-ones instance)
    print(",".join(map(str, (m, len(names), o.size(f), o.size(fd), o.size(chi), o.size(chid),
          int(b.count(chi, nvars=len(names))), int(b.count(chid, nvars=len(names)))))), flush=True)
