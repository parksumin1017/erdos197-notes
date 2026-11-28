import random, sys
from fixgad import build
from pysat.solvers import Cadical153
N=int(sys.argv[1]) if len(sys.argv)>1 else 40
def iv(a,b): return list(range(a*N//16,b*N//16+1))
I2,I3,I4=iv(145,152),iv(184,201),iv(215,256)
P=sorted(set(I2+I3+I4)); n=len(P); idx={x:i for i,x in enumerate(P)}
cl,sel=build(P); s=Cadical153(bootstrap_with=cl+[[sel[x]] for x in P])
pv={}; c=n
for i in range(n):
    for j in range(i+1,n): c+=1; pv[(i,j)]=c
def lt(x,y):
    i,j=idx[x],idx[y]; return pv[(i,j)] if i<j else -pv[(j,i)]
rng=random.Random(2); found=0; tested=0
names={'I2':I2,'I3':I3,'I4':I4}
for n1,J1 in names.items():
    for n2,J2 in names.items():
        if n1==n2: continue
        for t in range(12):
            b=rng.choice(J1[2:-2]); cc=rng.choice(J2[2:-2])
            if (b-cc)%2==0: continue
            # b early: b<b+1 and b<b-1 ; cc late: cc+1<cc and cc-1<cc ; and cc<b
            assum=[lt(b,b+1),lt(b,b-1),lt(cc+1,cc),lt(cc-1,cc),lt(cc,b)]
            tested+=1
            if s.solve(assumptions=assum): found+=1; print('COUNTEREXAMPLE',n1,b,n2,cc)
print(f'N={N} tested {tested} pairs (b early, c late, c<b): counterexamples {found}')
