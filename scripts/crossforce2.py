import random, sys
from fixgad import build
from pysat.solvers import Cadical153
N=int(sys.argv[1])
def iv(a,b): return list(range(a*N//16,b*N//16+1))
I2,I3,I4=iv(145,152),iv(184,201),iv(215,256)
P=sorted(set(I2+I3+I4)); n=len(P); idx={x:i for i,x in enumerate(P)}; S=set(P)
cl,sel=build(P); s=Cadical153(bootstrap_with=cl+[[sel[x]] for x in P])
pv={}; c=n
for i in range(n):
    for j in range(i+1,n): c+=1; pv[(i,j)]=c
def lt(x,y):
    i,j=idx[x],idx[y]; return pv[(i,j)] if i<j else -pv[(j,i)]
pairs=[(b,cc) for b in I3[2:-2] for cc in I4[2:-2] if (2*b-cc) in S and I2[0]+2<=2*b-cc<=I2[-1]-2]
rng=random.Random(3); rng.shuffle(pairs); ce=0; t=0
for b,cc in pairs[:40]:
    for (x,y) in ((b,cc),(cc,b)):   # x early, y late, y<x ?
        t+=1
        if s.solve(assumptions=[lt(x,x+1),lt(x,x-1),lt(y+1,y),lt(y-1,y),lt(y,x)]): ce+=1
print(f'N={N}: linked AP pairs (a in I2, b in I3, c in I4): tested {t} directions, counterexamples {ce}')
