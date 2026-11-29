import random
from arcs import Col, Tester, chart_set, random_arcs
from fixgad import mus
from indep_check import is_orderable
rng=random.Random(1); T=Tester(48,4)
done=0
for t in range(12):
    arcs=random_arcs(rng,0.5,1.0); col=Col(arcs,rng.random())
    for K in (0,1):
        for trial in range(12):
            for _ in range(1000):
                q=rng.randint(2,10**6); a=rng.randint(1,q)
                if col(a)==K and col(a+q)==K: break
            S=chart_set(col,K,a,q,T.U)
            if T.unsat(S) and done<4:
                m=mus(S)
                print('L=%.3f K=%d a=%d q=%d |S|=%d MUS(%d)=%s'%(sum(arcs),K,a,q,len(S),len(m),m))
                print('   independent: full S orderable?',is_orderable(S),' MUS orderable?',is_orderable(m),
                      ' MUS minus one all orderable?',all(is_orderable([y for y in m if y!=x]) for x in m))
                done+=1
