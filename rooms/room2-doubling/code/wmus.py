import sys, json, random, time
sys.path.insert(0,'/home/claude/gapafford/src/erdos197-notes/scripts')
from fixgad import build as fbuild
from pysat.solvers import Cadical153
from construct import build
N,K=32,14
Y,info=build(N,K,0.03,10,0.015,aperiodic=(10,14)); maxv=N*2**K
inT={'Y':Y,'X':~Y}
def mus(P,trials=3):
    cl,sel=fbuild(P); s=Cadical153(bootstrap_with=cl); best=None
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
out=[]
for (T,f,Np) in [('Y',64,24),('X',35,48),('Y',64,96),('X',35,96)]:
    S=inT[T]; P=[i for i in range(Np,4*Np+1) if S[f+i]]
    t0=time.time(); m=mus(P)
    row=dict(T=T,pair=(f,f+1),Np=Np,window=len(P),mus=m,size=len(m),secs=round(time.time()-t0,1))
    print(json.dumps(row),flush=True); out.append(row)
json.dump(out,open('../data/wmus.json','w'))
