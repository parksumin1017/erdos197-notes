import sys, time, math
from ladderprover import Config, prove, u0_of
from seeds2 import rich_seeds
from thetalimit import limit_intervals
j=int(sys.argv[1]); D=int(sys.argv[2]); marg=float(sys.argv[3]); span=int(sys.argv[4])
ivs=[]
for a,b in limit_intervals(j):
    lo=math.ceil((a+marg)*D); hi=math.floor((b-marg)*D)
    if hi>lo: ivs.append(((lo,0),(hi,0)))
cfg=Config(ivs); sd=rich_seeds(cfg,span)
for gs,hs in (((1,2,3,4,5,6,7,8),(1,2,3,4,5,6)),((1,2,3,4,5,6,7,8,9,10,12,16),(1,2,3,4,5,6,7,8))):
    t0=time.time(); sat,st,it=prove(cfg,sd,gs=gs,hs=hs)
    print(f'span={span} seeds={len(sd)} gs={len(gs)} hs={len(hs)} {st} {time.time()-t0:.1f}s ->','not proved' if sat else 'PROVED',flush=True)
    if not sat: break
