import math, time
from arcs import Col
from lazy import solve
arcs=[0.057, 0.062, 0.029, 0.312, 0.345, 0.272, 0.102, 0.308]  # rounded as printed; re-derive structure
L=sum(arcs); cum=[0]
for a in arcs: cum.append(cum[-1]+a/L)
K=0; j=0; q=10**9+7
for s in (120,):
  for t in (1.3,3.0):
    f=s*q; psi=cum[j+1]-math.log2(1+t/s)/L; col=Col(arcs,(psi-math.log2(f)/L)%1.0)
    assert col(f)==K and col(f+q)==K
    for X in (200,400,600,900,1200):
        C=[i for i in range(2,X+1) if col(f+q*i)==K]
        runs=[]
        for i in C:
            if runs and i==runs[-1][1]+1: runs[-1][1]=i
            else: runs.append([i,i])
        t0=time.time(); r,_=solve(C)
        print(f't={t} X={X} |C|={len(C)} runs={runs} ->', 'SAT' if r else 'UNSAT', f'{time.time()-t0:.0f}s',flush=True)
        if not r or len(C)>480: break
