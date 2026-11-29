import sys, time
from towerprove import tower_cfg
from seeds2 import rich_seeds
from ladder2 import prove2
from lazy import solve
from kappa import tower
d,m,p,k,span=map(int,sys.argv[1:6]); rs=range(m) if len(sys.argv)<7 else [int(x) for x in sys.argv[6].split(',')]
for r in rs:
    cfg=tower_cfg(m,r,p,k,d); sd=rich_seeds(cfg,span); t0=time.time()
    sat,st,u0=prove2(cfg,sd,0)
    if sat: print(f'r={r}: not proved ({time.time()-t0:.1f}s)',flush=True); continue
    exc=[]
    for u in range(1,u0):
        A=m*u+r; l=p*u+k
        if A>=8 and len(tower(A,l,d))<=760 and solve(tower(A,l,d))[0]: exc.append(A)
        elif A>=8 and len(tower(A,l,d))>760: exc.append(f'{A}?')
    print(f'r={r}: PROVED for u>={u0} (A>={m*u0+r}); below threshold SAT exceptions/unchecked: {exc} ({time.time()-t0:.1f}s)',flush=True)
