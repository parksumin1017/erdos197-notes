import random, math, sys
import towercrit as tc
from arcs import random_arcs
# PROVEN thresholds rho_d (ratio of each tower level, (A+l)/A), with a 1% safety margin on l/A
PROVEN={1:2.0+0.02, 2:1.5+0.01, 3:1.25+0.01, 4:1+17/128+0.01, 5:1+9/128+0.01, 6:1+5/128+0.01, 7:1+3/128+0.01}
def margin_proven(arcs,K):
    Karcs,L=tc.class_arcs(arcs,K); alpha=(1.0/L)%1.0; cur=tc.merge(Karcs); best=(0,None)
    for d in range(1,8):
        if d>1: cur=tc.merge(tc.intersect(sum((tc.shift([iv],0) for iv in cur),[]), tc.shift(Karcs,(d-1)*alpha)))
        if not cur: break
        w=max(b-a for a,b in cur); need=math.log2(PROVEN[d])/L
        if w/need>best[0]: best=(w/need,d)
    return best
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 7)
for lo,hi in ((0.5,1.0),(1.0,2.0)):
    k1=0; both=0; one=0; T=500
    for t in range(T):
        arcs=random_arcs(rng,lo,hi)
        m0,m1=margin_proven(arcs,0)[0],margin_proven(arcs,1)[0]
        k1+=(m0>1)+(m1>1); both+=(m0>1 and m1>1); one+=((m0>1) or (m1>1))
    print(f'period in ({lo},{hi}): classes rigorously killed {k1}/{2*T}; colourings with >=1 class killed {one}/{T}; both classes {both}/{T}')
from fractions import Fraction as F
theta=[float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
print('theta class0',margin_proven(theta,0),'class1',margin_proven(theta,1))
