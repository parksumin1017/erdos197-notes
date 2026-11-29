import sys, time
from fractions import Fraction as Fr
from fanprove import run
g=int(sys.argv[1]); lo,hi=float(sys.argv[2]),float(sys.argv[3])
def ray(a):  # q/N = a  ->  v/u = 2a ; integer ray (100, round(200a))
    return (100, round(200*a))
r1,r2=ray(lo),ray(hi)
fails=[]; maxS=0; t0=time.time()
for rM in range(8):
    for rq in range(8):
        ok,S,n,st,t=run(rM,rq,g,r1,r2)
        if ok: maxS=max(maxS,S)
        else: fails.append((rM,rq))
print(f'g={g} cone q/N in [{lo},{hi}]: proved {64-len(fails)}/64, max S={maxS}, fails={fails} ({time.time()-t0:.0f}s)',flush=True)
