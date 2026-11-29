import sys, math, random
from fractions import Fraction as F
from arcs import Col
from fixgad import build
from pysat.solvers import Cadical153
arcs=[float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
col=Col(arcs,0.3141); K=0
fails=[(835052350886,838827497),(35928587425,101065292),(323390578,761175663),(81560528415,289670334),(1527434234,558426437),
(681111150445,615048370),(13986486,94202778),(2429491564476,332708071),(870399670,171508172),(691054128,541984311),(234439042930,453175827),
(4569520,233394182),(8463030330,644274348),(413842576,530626091),(332697730,762364351)]
X=int(sys.argv[1])
for f,q in fails:
    C=[i for i in range(2,X+1) if col(f+q*i)==K]
    cl,sel=build(C); s=Cadical153(bootstrap_with=cl)
    r=s.solve(assumptions=[sel[x] for x in C])
    print(f's={f/q:9.2f} psi={(math.log2(f)/col.L+col.phi)%1:.4f} |C|={len(C)} X={X}', 'SAT' if r else 'UNSAT', flush=True)
