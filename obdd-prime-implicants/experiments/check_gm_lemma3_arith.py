"""Arithmetic hypotheses of Lemma 3 (proofs/slice-weighted-sum.md): both DdS-H conditions hold for 16 <= m <= 30000; analytic tail from m >= 29. Written by proof-critic, round-2 review 2026-12-17."""
from math import comb, isqrt
def isprime(x):
    if x<2: return False
    for d in range(2,isqrt(x)+1):
        if x%d==0: return False
    return True
def nextprime(m):
    p=m+1
    while not isprime(p): p+=1
    return p
bad=[]; first_only=[]
for m in range(3,30001):
    k=m//2; p=nextprime(m); s=m//3; w=s//2; h=k+1-w; B=m-s
    c0 = h>=1 and h<=B and h*(B-h)>=p-1
    c1 = h-1>=1 and h-1<=B-2 and (h-1)*(B-1-h)>=p-1
    if not (c0 and c1): bad.append(m)
    if c0 and not c1: first_only.append(m)
    # analytic bounds
    assert h >= m/3+0.5-1e-9 and h <= m/3+2+1e-9 and B>=2*m/3-1e-9, m
    assert w>=1 or m<6
print("fail m:",bad)
print("Delta=0 cond holds but Delta!=0 fails:",first_only)
# analytic tail
for m in range(29,30001):
    assert (m/3-0.5)*(m/3-3) >= 2*m-2
print("analytic tail ok from 29; check m=28:",(28/3-0.5)*(28/3-3), 2*28-2)
