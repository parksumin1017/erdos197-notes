import sys, time, math
from ladderprover import Config, build_points
from seeds2 import rich_seeds
from thetalimit import limit_intervals
from ladder2 import prove2
j=int(sys.argv[1]); D=int(sys.argv[2]); marg=float(sys.argv[3]); span=int(sys.argv[4]); Q=int(sys.argv[5]) if len(sys.argv)>5 else 16
ivs=[]
for a,b in limit_intervals(j):
    lo=Q*math.ceil((a+marg)*D/Q); hi=Q*math.floor((b-marg)*D/Q)
    if hi>lo: ivs.append(((lo,0),(hi,0)))
print('config (s=%du):'%D,[(lo[0],hi[0]) for lo,hi in ivs],flush=True)
cfg=Config(ivs); sd=rich_seeds(cfg,span)
t0=time.time(); sat,st,u0=prove2(cfg,sd,0)
print(f'pts={len(sd)} {st} {time.time()-t0:.1f}s ->','not proved' if sat else f'PROVED u0={u0}',flush=True)
if sat:
    pts=build_points(cfg,sd,rounds=1,cap=420); t0=time.time(); sat,st,u0=prove2(cfg,pts,0)
    print(f' +closure pts={len(pts)} {st} {time.time()-t0:.1f}s ->','not proved' if sat else f'PROVED u0={u0}',flush=True)
