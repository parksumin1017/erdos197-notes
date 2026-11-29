import sys, random
from arcs import Col, Tester, chart_set, random_arcs
Ns=[int(x) for x in sys.argv[1].split(',')]; ncol=int(sys.argv[2]); trials=int(sys.argv[3])
rng=random.Random(1); cols=[]
for t in range(ncol):
    arcs=random_arcs(rng,0.5,1.0); cols.append((arcs,Col(arcs,rng.random())))
for N in Ns:
    T=Tester(N,4); line=[]
    r2=random.Random(99)
    for arcs,col in cols:
        out=[]
        for K in (0,1):
            h=0
            for tr in range(trials):
                for _ in range(1000):
                    q=r2.randint(2,10**6); a=r2.randint(1,q)
                    if col(a)==K and col(a+q)==K: break
                h+=T.unsat(chart_set(col,K,a,q,T.U))
            out.append(h)
        line.append(f"L{sum(arcs):.2f}:{out[0]}/{out[1]}")
    print(f"N={N:3d} (of {trials})", ' '.join(line), flush=True)
