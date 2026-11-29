import sys, random
from fixgad import build
from pysat.solvers import Cadical153
M=int(sys.argv[1]); c=float(sys.argv[2]); trials=int(sys.argv[3]); dens=float(sys.argv[4]) if len(sys.argv)>4 else 0.5
U=list(range(M,int(c*M)+1)); cl,sel=build(U); s=Cadical153(bootstrap_with=cl)
rng=random.Random(M); un=0
for t in range(trials):
    P=[x for x in U if rng.random()<dens]
    if not s.solve(assumptions=[sel[x] for x in P]): un+=1
print(f"M={M} window=[{M},{int(c*M)}] dens={dens} unsat {un}/{trials}",flush=True)
