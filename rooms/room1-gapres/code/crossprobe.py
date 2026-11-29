"""Empirical probe: in AP-free orders (anchors 0,1 first) of a union of intervals, is the cross-interval relation
[b < c] for an AP (a,b,c) with a, b, c in three different intervals determined by residues and the per-interval
early parities?  Sample diverse solutions with random phase assumptions."""
import random, itertools, collections
from fixgad import build
from pysat.solvers import Cadical153
def solutions(P, k, seed):
    cl,sel=build(P); s=Cadical153(bootstrap_with=cl+[[sel[x]] for x in P]); rng=random.Random(seed)
    idx={x:i for i,x in enumerate(P)}; outs=[]
    # recover order var: build() numbers selectors first then pair vars in order (i<j)
    n=len(P); base=n; pairvar={}
    c=base
    for i in range(n):
        for j in range(i+1,n): c+=1; pairvar[(i,j)]=c
    allv=list(pairvar.values())
    for t in range(k):
        assum=[v if rng.random()<0.5 else -v for v in rng.sample(allv,40)]
        if not s.solve(assumptions=assum):
            if not s.solve(): return outs
        m=set(l for l in s.get_model() if l>0)
        def before(x,y):
            i,j=idx[x],idx[y]
            return (pairvar[(i,j)] in m) if i<j else not (pairvar[(j,i)] in m)
        outs.append(before)
    return outs
N=40
I2=list(range(int(145/16*N*0+ 145*N//16), 152*N//16+1)); I3=list(range(184*N//16,201*N//16+1)); I4=list(range(215*N//16,256*N//16+1))
P=sorted(set(I2+I3+I4)); print('intervals',(I2[0],I2[-1]),(I3[0],I3[-1]),(I4[0],I4[-1]),'|P|',len(P))
sols=solutions(P,60,1); print('solutions',len(sols))
def early(bef, I):  # early parity of interval I (by zigzag): parity of x with x<x+1 at a middle point
    x=I[len(I)//2]; return x%2 if bef(x,x+1) else (x+1)%2
S=set(P); stats=collections.Counter(); tot=collections.Counter()
for bef in sols:
    e2,e3,e4=early(bef,I2),early(bef,I3),early(bef,I4)
    for b in I3:
        for c in I4:
            a=2*b-c
            if a in S and I2[0]<=a<=I2[-1]:
                key=(b%2==e3, c%2==e4, a%2==e2)
                tot[key]+=1; stats[key]+=bef(b,c)
for k in sorted(tot): print('b early?',k[0],'c early?',k[1],'a early?',k[2],' P[b<c]=%.3f'%(stats[k]/tot[k]),'n=',tot[k])
# unlinked vs linked pairs, all interval pairs
names={'I2':I2,'I3':I3,'I4':I4}
for (n1,J1),(n2,J2) in itertools.permutations(names.items(),2):
    lk=collections.Counter(); lkn=collections.Counter()
    for bef in sols:
        e1,e2=early(bef,J1),early(bef,J2)
        for b in J1[2:-2:3]:
            for c in J2[2:-2:3]:
                if b%2!=e1 or c%2==e2: continue   # b early, c late
                linked=any((2*b-c) in S for _ in [0]) or ((b+c)%2==0 and (b+c)//2 in S) or (2*c-b) in S
                lk[linked]+=bef(b,c); lkn[linked]+=1
    print(f'b early in {n1}, c late in {n2}:', {k:f'{lk[k]/lkn[k]:.3f} (n={lkn[k]})' for k in lkn})
