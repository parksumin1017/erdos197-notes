import sys, time, math
from ladderprover import Config, build_points, prove, u0_of
from seeds2 import rich_seeds
from thetalimit import limit_intervals
from lazy import solve
j=int(sys.argv[1]); D=int(sys.argv[2]); marg=float(sys.argv[3]); nint=int(sys.argv[4]) if len(sys.argv)>4 else 9
ivs=[]
for a,b in limit_intervals(j)[:nint]:
    lo=math.ceil((a+marg)*D); hi=math.floor((b-marg)*D)
    if hi>lo: ivs.append(((lo,0),(hi,0)))
print('config (s = %d u):'%D, [(lo[0],hi[0]) for lo,hi in ivs])
cfg=Config(ivs)
# concrete sanity first: is the concrete union unsat at a moderate u?
for u in (2,3):
    P=sorted(set(i for lo,hi in ivs for i in range(lo[0]*u,hi[0]*u+1)))
    if len(P)<=450: print(' concrete u=%d |P|=%d'%(u,len(P)),'SAT' if solve(P)[0] else 'UNSAT',flush=True)
sd=rich_seeds(cfg,6); t0=time.time(); sat,st,it=prove(cfg,sd)
print(f'seeds={len(sd)} {time.time()-t0:.1f}s ->','not proved' if sat else f'PROVED u0={u0_of(cfg,sd)}',flush=True)
if sat:
    pts=build_points(cfg,sd,rounds=1,cap=500); t0=time.time(); sat,st,it=prove(cfg,pts)
    print(f' +1 round |pts|={len(pts)} {time.time()-t0:.1f}s ->','not proved' if sat else f'PROVED u0={u0_of(cfg,pts)}',flush=True)
