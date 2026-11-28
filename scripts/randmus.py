import sys, random
from fixgad import build
from pysat.solvers import Cadical153
def run(M, hi, trials, seed=1):
    U=list(range(M,hi)); cl,sel=build(U); s=Cadical153(bootstrap_with=cl)
    best=None; rng=random.Random(seed)
    for t in range(trials):
        cur=U[:]; rng.shuffle(cur)
        assert not s.solve(assumptions=[sel[x] for x in cur])
        core=set(abs(l) for l in s.get_core()); cur=[x for x in cur if sel[x] in core]
        i=0
        while i<len(cur):
            tr=cur[:i]+cur[i+1:]
            if s.solve(assumptions=[sel[x] for x in tr]): i+=1
            else:
                core=set(abs(l) for l in s.get_core()); cur=[x for x in tr if sel[x] in core]
        if best is None or len(cur)<len(best): best=sorted(cur)
    return best
M=int(sys.argv[1]); hi=int(sys.argv[2]); T=int(sys.argv[3])
b=run(M,hi,T); print(M,hi,len(b),b,flush=True)
