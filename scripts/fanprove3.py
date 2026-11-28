"""Three parameters t=(u,v,w): M=8u+rM, N=16u+2rM+15; q=8v+rq; g=8w+rg (rg odd); p=q+g.
Cone: q/N in [a,b], g/N in [c,d]  -> 4 rays in (u,v,w): v/u=2*q/N, w/u=2*g/N."""
import sys, time
from fractions import Fraction as Fr
from ladder3 import Region, prove3, add, sub, smul
def run(rM,rq,rg,a,b,c,d,span=2,scale=100,freeg=False,evenN=False):
    if freeg:   # q/N in [a,b] large rays with g=0 direction; free rays add g up to d*N
        rays=[(scale,round(2*scale*x),0) for x in (a,b)]+[(scale,round(2*scale*x),round(2*scale*d)) for x in (a,b)]
        reg=Region(rays,free=(2,3))
    else:
        rays=[(scale,round(2*scale*x),round(2*scale*y)) for x in (a,b) for y in (c,d)]
        reg=Region(rays)
    N=((2*rM) if evenN else (2*rM+15),16,0,0); one=(1,0,0,0)
    NC=N[0]; q=(rq,0,8,0); p=(rq+rg,0,8,8); g=(rg,0,0,8)
    W=(one,N); anchors=[smul(-1,q),smul(-1,p)]
    base=set()
    for al in [Fr(k,8) for k in range(0,9)]:
        for be in (Fr(-1),Fr(-1,2),Fr(0),Fr(1,2),Fr(1)):
            for ga in (Fr(-1),Fr(0),Fr(1),Fr(2)):
                lin=(al*16,be*8,ga*8)
                if any(x.denominator!=1 for x in lin): continue
                c0=al*NC+be*rq+ga*rg
                for s in range(-span,span+1):
                    base.add((int(c0)+s,int(lin[0]),int(lin[1]),int(lin[2])))
    new=set()
    for x in base:
        for r in (q,p):
            new.add(add(smul(2,x),r)); dd=sub(x,r)
            if all(t%2==0 for t in dd): new.add(tuple(t//2 for t in dd))
    pts=list(base|new); t0=time.time()
    sat,st,S,n=prove3(reg,W,anchors,pts)
    return (not sat),S,n,st,time.time()-t0
if __name__=='__main__':
    rM,rq,rg=map(int,sys.argv[1:4]); a,b,c,d=map(float,sys.argv[4:8])
    ok,S,n,st,t=run(rM,rq,rg,a,b,c,d)
    print(f'M=8u+{rM} q=8v+{rq} g=8w+{rg}  q/N in [{a},{b}] g/N in [{c},{d}] pts={n} {t:.1f}s ->', f'PROVED (s>={S})' if ok else 'not proved', st)
