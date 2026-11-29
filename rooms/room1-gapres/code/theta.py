import sys, random
from fractions import Fraction as F
from arcs import Col, Tester, chart_set
arcs=[float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
print('period',sum(arcs),'dens0',sum(arcs[0::2])/sum(arcs),'dens1',sum(arcs[1::2])/sum(arcs))
rng=random.Random(7)
for N in [int(x) for x in sys.argv[1].split(',')]:
    T=Tester(N,float(sys.argv[2])); out={0:0,1:0}; tr=int(sys.argv[3])
    for K in (0,1):
        for t in range(tr):
            col=Col(arcs,rng.random())   # random phase (theta's own phase is arbitrary: 'at every phase')
            for _ in range(10000):
                q=rng.randint(2,10**6); a=rng.randint(1,q)
                if col(a)==K and col(a+q)==K: break
            out[K]+=T.unsat(chart_set(col,K,a,q,T.U))
    print(f'N={N} c={sys.argv[2]} class0 unsat {out[0]}/{tr}  class1 unsat {out[1]}/{tr}',flush=True)
