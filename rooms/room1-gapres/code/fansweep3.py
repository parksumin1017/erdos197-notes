import sys, time
from fanprove3 import run
a,b,c,d=map(float,sys.argv[1:5]); scale=int(sys.argv[5]) if len(sys.argv)>5 else 100
fails=[]; maxS=0; t0=time.time()
for rM in range(8):
    for rq in range(8):
        for rg in (1,3,5,7):
            ok,S,n,st,t=run(rM,rq,rg,a,b,c,d,scale=scale)
            if ok: maxS=max(maxS,S)
            else: fails.append((rM,rq,rg))
print(f'q/N [{a},{b}] g/N [{c},{d}] scale={scale}: proved {256-len(fails)}/256 maxS={maxS} fails={fails[:12]}{"..." if len(fails)>12 else ""} ({time.time()-t0:.0f}s)',flush=True)
