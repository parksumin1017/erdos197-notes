from ladderprover import Config
from ladder2 import prove2
from lazy import solve
K=3  # parameter: M = 8u + r
for w in (6,5):
    row=[]
    for r in range(8):
        cfg=Config([((8,r),(16,2*r+w))])
        pts=[(a,b) for a in (8,12,16) for b in range(-12,30) if cfg.where((a,b)) is not None]
        sat,st,u0=prove2(cfg,pts,K)
        row.append(f'r{r}:{"PROVED(u0="+str(u0)+")" if not sat else "--"}')
    print(f'[M,2M+{w}]',' '.join(row),flush=True)
