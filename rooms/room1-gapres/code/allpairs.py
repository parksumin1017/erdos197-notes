"""forall-pair criterion test: sample pairs f<g in class K (s=f/q log-uniform), check whether some window
[N,4N] of the chart set C(f,g) is unsat."""
import sys, math, random
from fractions import Fraction as F
from arcs import Col, Tester
arcs=[float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
K=int(sys.argv[1]); npairs=int(sys.argv[2]); Ns=[int(x) for x in sys.argv[3].split(',')]
col=Col(arcs,0.3141)
testers=[(N,Tester(N,4)) for N in Ns]
rng=random.Random(11); fails=[]; byN={N:0 for N in Ns}
for t in range(npairs):
    while True:
        s=10**rng.uniform(-3,4); q=rng.randint(10**3,10**9); f=max(1,int(s*q))
        if col(f)==K and col(f+q)==K: break
    hit=None
    for N,T in testers:
        C=[i for i in T.U if col(f+q*i)==K]
        if T.unsat(C): hit=N; break
    if hit: byN[hit]+=1
    else: fails.append((f,q,round(f/q,4)))
print('class',K,'pairs',npairs,'first unsat window N:',byN,'no-window:',len(fails))
for x in fails[:15]: print('  fail',x, 'psi_f=%.4f'%((math.log2(x[0])/col.L+col.phi)%1))
