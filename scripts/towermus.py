import random
from kappa import tower
from fixgad import build
from pysat.solvers import Cadical153
def mus_best(P,trials=6):
    cl,sel=build(P); s=Cadical153(bootstrap_with=cl); best=None
    for t in range(trials):
        cur=P[:]; random.Random(t).shuffle(cur)
        assert not s.solve(assumptions=[sel[x] for x in cur])
        core=set(abs(l) for l in s.get_core()); cur=[x for x in cur if sel[x] in core]; i=0
        while i<len(cur):
            tr=cur[:i]+cur[i+1:]
            if s.solve(assumptions=[sel[x] for x in tr]): i+=1
            else:
                core=set(abs(l) for l in s.get_core()); cur=[x for x in tr if sel[x] in core]
        if best is None or len(cur)<len(best): best=sorted(cur)
    return best
for A in (24,32,40,48,64):
    l=A//4+1
    P=tower(A,l,3)
    m=mus_best(P)
    lv=lambda x: 0 if x<=A+l else (1 if x<=2*(A+l) else 2)
    print(f'A={A} l={l} |T|={len(P)} MUS {len(m)}: ', ' '.join(f'{x}^{lv(x)}' for x in m),flush=True)
