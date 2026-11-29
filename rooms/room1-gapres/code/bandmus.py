import sys, random
from farband import band_config, theta
from fixgad import build
from pysat.solvers import Cadical153
K=int(sys.argv[1]); r0=float(sys.argv[2]); w=float(sys.argv[3]); c=float(sys.argv[4]); N=int(sys.argv[5])
cum,L=theta(); cfg=band_config(cum,L,K,r0,w,c=c)
ivN=[(-(-lo[0]*N//1600), hi[0]*N//1600) for lo,hi in cfg.I]
P=sorted(set(x for a,b in ivN for x in range(a,b+1)))
cl,sel=build(P); s=Cadical153(bootstrap_with=cl)
best=None
for t in range(4):
    cur=P[:]; random.Random(t).shuffle(cur)
    assert not s.solve(assumptions=[sel[x] for x in cur])
    core=set(abs(l) for l in s.get_core()); cur=[x for x in cur if sel[x] in core]; i=0
    while i<len(cur):
        tr=cur[:i]+cur[i+1:]
        if s.solve(assumptions=[sel[x] for x in tr]): i+=1
        else: core=set(abs(l) for l in s.get_core()); cur=[x for x in tr if sel[x] in core]
    if best is None or len(cur)<len(best): best=sorted(cur)
use=[sum(1 for x in best if a<=x<=b) for a,b in ivN]
print('intervals at N:',ivN); print('MUS size',len(best),'points per interval:',use)
