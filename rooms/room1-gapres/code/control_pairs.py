import random, math
from ctrlset import inS
from fixgad import build
from pysat.solvers import Cadical153
rng=random.Random(5); sat=0; un=0; ex=[]
for t in range(60):
    while True:
        s=10**rng.uniform(-3,4); q=rng.randint(10**3,10**7); f=max(1,int(s*q))
        if inS(f) and inS(f+q): break
    C=[i for i in range(2,151) if inS(f+q*i)]
    if not C: sat+=1; continue
    cl,sel=build(C); so=Cadical153(bootstrap_with=cl)
    if so.solve(assumptions=[sel[x] for x in C]): sat+=1; ex.append((round(s,3),len(C)))
    else: un+=1
print('control pairs: SAT',sat,'UNSAT',un,'examples SAT (s,|C|):',ex[:10])
