"""Function-level Lemma 3 check: #distinct R_alpha == C(s,w) for every A (m = 12..18). Evidence only, not proof. Written by proof-critic, round-2 review 2026-12-17."""
import numpy as np, itertools, sys, time
from math import comb
from gm_params import params
def check(m, ells):
    k,p,r,t,codes=params(m); s=m//3; w=s//2
    worst=None; t0=time.time()
    for ell in ells:
        for A in itertools.combinations(range(1,m+1),s):
            B=[j for j in range(1,m+1) if j not in A]
            nb=len(B)
            Bi=np.arange(1<<nb)
            bb=((Bi[:,None]>>np.arange(nb))&1)
            wB=bb.sum(1); LB=(bb*np.array(B)).sum(1)
            # membership table: for residue v in 0..p-1, is v in supp(beta)
            memB=np.zeros((p,1<<nb),dtype=bool)
            for idx,j in enumerate(B): memB[j]=bb[:,idx]==1
            subs=set()
            nal=0
            for al in itertools.combinations(A,w):
                LA=sum(al); nal+=1
                iota=(LA+LB-ell)%p
                inA=np.zeros(p,dtype=bool); inA[list(al)]=True
                ins=inA[iota] | memB[iota,Bi]
                tot=w+wB
                R=np.where(tot==k+1,~ins,np.where(tot==k,(LA+LB)%p==ell,False))
                subs.add(np.packbits(R).tobytes())
            if worst is None or len(subs)<worst: worst=len(subs)
            assert len(subs)==nal==comb(s,w),(m,ell,A,len(subs))
    print(f"m={m} ells={ells} all A: distinct R_alpha == C({s},{w})={comb(s,w)}  ({time.time()-t0:.0f}s)",flush=True)
check(16,list(range(17)))
check(17,[0,5,18])
check(18,[0,7])
# below threshold, does the lemma still hold function-level?
for m in (12,13,14,15):
    try: check(m,[0]); 
    except AssertionError as e: print("m",m,"FAILS function-level for some A:",e.args[0][:3],e.args[0][3])
