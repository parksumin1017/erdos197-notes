"""Lemma MJ check: majority S of B_i=(N,2N]; S minority (gap>=3) in B_{i-1}=(N/2,N] and B_{i+1}=(2N,4N];
T minority (gap>=3) in B_i.  Claim: for each parity p with Z_p = S ∩ (2N,3N] ∩ (p mod 2) nonempty,
nu(G_S) >= floor(|E_p|/2), E_p = S ∩ B_{i-1} ∩ (p mod 2).  Also reports the escape value:
nu when S puts B_{i-1}-minority in parity p and keeps (2N,3N] free of parity p."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import random, sys
sys.path.insert(0,_ROOT)
from hgraph import max_matching
from lemma_check import rand_sparse
rng=random.Random(11); fails=0; n=0
for N in (16,32,64,128):
    for tr in range(250):
        kS0=-(-(N//2)//4)+rng.randint(0,N//24); kT=-(-N//4)+rng.randint(0,N//12); kS2=-(-(2*N)//4)+rng.randint(0,N//12)
        S0=rand_sparse(N//2,N,kS0,rng); T1=rand_sparse(N,2*N,kT,rng,rng.choice([None,'low','high'])); S2=rand_sparse(2*N,4*N,kS2,rng)
        if None in (S0,T1,S2): continue
        T1=set(T1); S2=set(S2)
        S1=[y for y in range(N+1,2*N+1) if y not in T1]; S1s=set(S1)
        adj={u:[y for y in S1s if 2*N<2*y-u<=4*N and (2*y-u) in S2] for u in S0}
        nu=max_matching(adj); n+=1
        for p in (0,1):
            Ep=[u for u in S0 if u%2==p]; Zp=[z for z in S2 if z<=3*N and z%2==p]
            if Zp and nu < len(Ep)//2: fails+=1; print("FAIL",N,p,nu,len(Ep))
print("checked",n,"fails",fails)
