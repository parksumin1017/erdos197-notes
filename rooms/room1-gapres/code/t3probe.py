import time, sys
from towerprove import tower_cfg, seeds_for
from ladderprover import build_points, prove, u0_of
d,m,p,k,r=map(int,sys.argv[1:6])
cfg=tower_cfg(m,r,p,k,d); sd=seeds_for(cfg)
for rd,cap in ((1,400),(2,250)):
    t0=time.time(); pts=build_points(cfg,sd,rounds=rd,cap=cap); t1=time.time()
    sat,st,it=prove(cfg,pts)
    print(f'rounds={rd} |pts|={len(pts)} build {t1-t0:.1f}s solve {time.time()-t1:.1f}s iters={it} ->', 'SAT(not proved)' if sat else f'PROVED u0={u0_of(cfg,pts)}', flush=True)
    if not sat: break
