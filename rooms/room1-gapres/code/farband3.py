import sys, time
from ladderprover import Config
from farband import band_config, theta
from seeds2 import rich_seeds
from ladder2 import prove2
from farband2 import anchor_close
from lazy import solve
K=int(sys.argv[1]); r0=float(sys.argv[2]); w=float(sys.argv[3]); c=float(sys.argv[4]); keep=[int(x) for x in sys.argv[5].split(',')]; span=int(sys.argv[6])
cum,L=theta(); full=band_config(cum,L,K,r0,w,c=c)
cfg=Config([full.I[i] for i in keep])
print('sub-config:',[(lo[0],hi[0]) for lo,hi in cfg.I],flush=True)
for N in (16,24):
    P=sorted(set(x for lo,hi in cfg.I for x in range(-(-lo[0]*N//1600), hi[0]*N//1600+1)))
    print(f' concrete N={N} |P|={len(P)}','SAT' if solve(P)[0] else 'UNSAT',flush=True)
sd=rich_seeds(cfg,span)
if len(sys.argv)>7: sd=anchor_close(cfg,sd,1)
t0=time.time(); sat,st,u0=prove2(cfg,sd,0)
print(f'pts={len(sd)} {st} {time.time()-t0:.1f}s ->','not proved' if sat else f'PROVED for u >= {u0}',flush=True)
