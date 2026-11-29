"""Parametric ODD-KILL attempt for Kasel's double-fan theory in a cone of (M, q).
Params t=(u,v): M = 8u + rM, N = 2M+15 = 16u + 2rM + 15; q = 8v + rq; p = q + g (g odd constant).
Cone: q/N in [alpha, beta]  <=>  rays (1, 2*alpha) .. (1, 2*beta) in (u,v) (scaled to integers)."""
import sys, time, itertools
from fractions import Fraction as Fr
from ladder3 import Region, prove3, add, sub, smul
def run(rM, rq, g, ray1, ray2, span=3, fracs=None, close=True):
    reg=Region([ray1, ray2])
    N=(2*rM+15,16,0); one=(1,0,0); q=(rq,0,8); p=(rq+g,0,8)
    W=(one,N); anchors=[smul(-1,q),smul(-1,p)]
    fr=fracs or [Fr(k,8) for k in range(0,9)]
    base=[]
    for a in fr:
        for b in (Fr(-2),Fr(-1),Fr(-1,2),Fr(0),Fr(1,2),Fr(1),Fr(2)):
            lin=(a*16, b*8)   # coefficient of u from a*N, of v from b*q
            c0=a*(2*rM+15)+b*rq
            if lin[0].denominator!=1 or lin[1].denominator!=1: continue
            for gam in range(-span,span+1):
                f=c0+gam
                if f.denominator!=1: 
                    f=Fr(int(f)) ; 
                base.append((int(f),int(lin[0]),int(lin[1])))
    pts=set(base)
    if close:
        new=set()
        for x in pts:
            for r in (q,p):
                new.add(add(smul(2,x),r))         # 2x + r  (y = 2x - (-r))
                d=sub(x,r)
                if all(t%2==0 for t in d): new.add(tuple(t//2 for t in d))
        pts|=new
    t0=time.time(); sat,st,S,n=prove3(reg,W,anchors,list(pts))
    return (not sat), S, n, st, time.time()-t0
if __name__=='__main__':
    g=int(sys.argv[1]); rM=int(sys.argv[2]); rq=int(sys.argv[3])
    ray1=tuple(map(int,sys.argv[4].split(','))); ray2=tuple(map(int,sys.argv[5].split(',')))
    ok,S,n,st,t=run(rM,rq,g,ray1,ray2)
    print(f'g={g} M=8u+{rM} q=8v+{rq} cone v/u in [{ray1[1]/ray1[0]:.3f},{ray2[1]/ray2[0]:.3f}] pts={n} {st} {t:.1f}s ->', f'PROVED (all s_i >= {S})' if ok else 'not proved')
