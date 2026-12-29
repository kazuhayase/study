"""Parameters (k, p, r, t, codes) of the G_m family, as in proofs/slice-weighted-sum.md."""
import itertools
from math import comb, isqrt
def isprime(x):
    return x>=2 and all(x%d for d in range(2,isqrt(x)+1))
def params(m):
    k=m//2; p=m+1
    while not isprime(p): p+=1
    r=1
    while comb(r,r//2)<p: r+=1
    t=r//2
    codes=[]
    for c in itertools.combinations(range(r),t):
        codes.append([1 if i in c else 0 for i in range(r)])
        if len(codes)==p: break
    return k,p,r,t,codes
