import sys, time, math
from towerprove import tower_cfg
from seeds2 import rich_seeds
from farband2 import anchor_close
from ladder2 import prove2
d=int(sys.argv[1]); m=int(sys.argv[2]); p=int(sys.argv[3]); a,b=int(sys.argv[4]),int(sys.argv[5])
for r in range(a,b):
    k=math.ceil(p*r/m)+3
    cfg=tower_cfg(m,r,p,k,d); t0=time.time(); res=None
    for span in (3,4):
        sd=anchor_close(cfg,rich_seeds(cfg,span),1)
        sat,st,u0=prove2(cfg,sd,0)
        if not sat: res=u0; break
    print(f'd={d} r={r} k={k}: '+(f'PROVED u0={res} (A>={m*res+r})' if res else 'NOT PROVED')+f' {time.time()-t0:.1f}s',flush=True)
