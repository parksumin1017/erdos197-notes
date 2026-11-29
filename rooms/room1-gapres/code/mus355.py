from fractions import Fraction as F
from arcs import Col
from fixgad import build
from pysat.solvers import Cadical153
import random
arcs=[float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
col=Col(arcs,0.3141); f,q=35928587425,101065292
C=[i for i in range(2,451) if col(f+q*i)==0]
cl,sel=build(C); s=Cadical153(bootstrap_with=cl); del cl
best=None
for trial in range(3):
    cur=C[:]; random.Random(trial).shuffle(cur)
    assert not s.solve(assumptions=[sel[x] for x in cur])
    core=set(abs(l) for l in s.get_core()); cur=[x for x in cur if sel[x] in core]
    i=0
    while i<len(cur):
        tr=cur[:i]+cur[i+1:]
        if s.solve(assumptions=[sel[x] for x in tr]): i+=1
        else:
            core=set(abs(l) for l in s.get_core()); cur=[x for x in tr if sel[x] in core]
    print('MUS',len(cur),sorted(cur),flush=True)
