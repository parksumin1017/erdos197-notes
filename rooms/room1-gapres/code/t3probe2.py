import time, sys
from towerprove import tower_cfg
from seeds2 import rich_seeds
from ladderprover import build_points, prove, u0_of
d,m,p,k,r=map(int,sys.argv[1:6]); span=int(sys.argv[6]) if len(sys.argv)>6 else 6
cfg=tower_cfg(m,r,p,k,d); sd=rich_seeds(cfg,span)
t0=time.time(); sat,st,it=prove(cfg,sd)
print(f'd={d} A={m}u+{r} l={p}u+{k} seeds={len(sd)} {time.time()-t0:.1f}s ->','SAT(not proved)' if sat else f'PROVED u0={u0_of(cfg,sd)}',flush=True)
if sat:
    pts=build_points(cfg,sd,rounds=1,cap=500); t0=time.time(); sat,st,it=prove(cfg,pts)
    print(f'   +1 round |pts|={len(pts)} {time.time()-t0:.1f}s ->','SAT(not proved)' if sat else f'PROVED u0={u0_of(cfg,pts)}',flush=True)
