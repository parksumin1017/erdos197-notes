import random, time
from lazy import solve
from fixgad import build
from pysat.solvers import Cadical153
rng=random.Random(2); agree=0
for t in range(150):
    M=rng.choice([8,16,24]); P=sorted(rng.sample(range(M,4*M+8),rng.randint(5,min(60,3*M))))
    cl,sel=build(P); s=Cadical153(bootstrap_with=cl); a=s.solve(assumptions=[sel[x] for x in P])
    b,_=solve(P); agree+=(a==b)
    if a!=b: print('DISAGREE',P,a,b)
print('agree',agree,'/150')
from fractions import Fraction as F
from arcs import Col
arcs=[float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
col=Col(arcs,0.3141); f,q=35928587425,101065292
for X in (450,600,800):
    C=[i for i in range(2,X+1) if col(f+q*i)==0]; t0=time.time()
    r,it=solve(C); print(X,len(C),'SAT' if r else 'UNSAT','iters',it,'%.1fs'%(time.time()-t0),flush=True)
