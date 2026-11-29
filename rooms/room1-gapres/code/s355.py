from fractions import Fraction as F
from arcs import Col
from fixgad import build
from pysat.solvers import Cadical153
arcs=[float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
col=Col(arcs,0.3141); f,q=35928587425,101065292
for X in (450,600):
    C=[i for i in range(2,X+1) if col(f+q*i)==0]
    runs=[];
    for i in C:
        if runs and i==runs[-1][1]+1: runs[-1][1]=i
        else: runs.append([i,i])
    cl,sel=build(C); s=Cadical153(bootstrap_with=cl)
    print(X,len(C),'runs',runs,'SAT' if s.solve(assumptions=[sel[x] for x in C]) else 'UNSAT',flush=True)
