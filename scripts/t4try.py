import sys, time
from towerprove import tower_cfg
from seeds2 import rich_seeds
from farband2 import anchor_close
from ladder2 import prove2
d,m,p,k,r,span=map(int,sys.argv[1:7])
cfg=tower_cfg(m,r,p,k,d); sd=anchor_close(cfg,rich_seeds(cfg,span),1)
t0=time.time(); sat,st,u0=prove2(cfg,sd,0)
print(f'd={d} A={m}u+{r} l={p}u+{k} pts={len(sd)} {st} {time.time()-t0:.1f}s ->','not proved' if sat else f'PROVED u0={u0}',flush=True)
