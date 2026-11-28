"""Independent check of tower kills: for each class, scan candidate phase intervals directly (no interval
algebra): a phase x is good for depth d if x + k*alpha (mod 1) lies in a K-arc, with distance >= eps from arc
boundaries, for k<d. Find the longest run of good phases on a fine grid; kill iff run width >= need_d."""
import random, math, sys
from arcs import random_arcs
PROVEN={1:2.02, 2:1.51, 3:1.26, 4:1+17/128+0.01, 5:1+9/128+0.01, 6:1+5/128+0.01}
G=20000
def in_K(cum,K,x,eps):
    x%=1.0
    for j in range(K,8,2):
        if cum[j]+eps<=x<=cum[j+1]-eps: return True
    return False
def kill(arcs,K,eps=1e-4):
    L=sum(arcs); cum=[0.0]
    for a in arcs: cum.append(cum[-1]+a/L)
    alpha=(1.0/L)%1.0; best=(0,None)
    for d in range(1,7):
        good=[all(in_K(cum,K,g/G+k*alpha,eps) for k in range(d)) for g in range(G)]
        # longest circular run
        if all(good): run=G
        else:
            s=good.index(False); run=0; cur=0
            for t in range(1,G+1):
                if good[(s+t)%G]: cur+=1; run=max(run,cur)
                else: cur=0
        w=run/G; need=math.log2(PROVEN[d])/L
        if w/need>best[0]: best=(w/need,d)
    return best
rng=random.Random(7)
for lo,hi in ((0.5,1.0),(1.0,2.0)):
    k1=0; both=0; one=0; T=int(sys.argv[1])
    for t in range(T):
        arcs=random_arcs(rng,lo,hi)
        m0,m1=kill(arcs,0)[0],kill(arcs,1)[0]
        k1+=(m0>1)+(m1>1); both+=(m0>1 and m1>1); one+=((m0>1) or (m1>1))
    print(f'period ({lo},{hi}) [d<=6, direct grid check]: classes killed {k1}/{2*T}; >=1 class {one}/{T}; both {both}/{T}',flush=True)
