"""Certify UNSAT of key gadget instances: encode Sigma(P) literally (full transitivity), solve with
CaDiCaL producing a DRUP proof, check the proof with our own rup_check.py. Also sanity: a SAT instance
must not be 'certified'."""
import itertools, time
from pysat.solvers import Cadical153
from rup_check import check

def encode(P):
    P=sorted(P); n=len(P); idx={x:i for i,x in enumerate(P)}; S=set(P); V={}
    def lt(i,j):
        if i<j: return V.setdefault((i,j),len(V)+1)
        return -V.setdefault((j,i),len(V)+1)
    cl=[]
    for i,j,k in itertools.permutations(range(n),3):
        cl.append([-lt(i,j),-lt(j,k),lt(i,k)])
    for x in P:
        for e in (0,1):
            y=2*x-e
            if y in S and y!=x: cl.append([lt(idx[y],idx[x])])
    for a in range(n):
        for c in range(a+1,n):
            sm=P[a]+P[c]
            if sm%2==0 and sm//2 in S:
                b=idx[sm//2]; cl.append([-lt(a,b),-lt(b,c)]); cl.append([-lt(c,b),-lt(b,a)])
    return cl

def certify(name,P):
    cl=encode(P); t0=time.time()
    s=Cadical153(bootstrap_with=cl, with_proof=True)
    r=s.solve()
    if r: print(f'{name}: SAT (|P|={len(P)})'); return False
    pr=s.get_proof(); ok=check(cl,pr)
    print(f'{name}: |P|={len(P)} clauses={len(cl)} proof lines={len(pr)} RUP-check={"OK" if ok else "FAILED"} ({time.time()-t0:.1f}s)',flush=True)
    return ok

cases={
 'G4 {2,3,4,6}':[2,3,4,6],
 'Lopez window M=8 [8,22]':list(range(8,23)),
 'theta class0 pair s~355, MUS(43)':[108,110,111,112,120,131,216,219,222,224,225,240,262,276,288,322,324,330,333,336,360,363,378,382,384,390,393,396,398,406,408,414,422,423,432,438,441,442,443,444,445,447,450],
 'random 8-arc L=0.567 class0 window MUS(26)':[51,55,56,63,76,77,82,83,93,101,102,103,110,111,113,120,125,126,127,139,149,151,152,153,163,165],
 'tower d=3 A=24 l=7 MUS(38)':[24,25,26,27,31,47,50,51,53,62,93,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,117,118,119,120,121,123,124],
}
for k,v in cases.items(): certify(k,v)
# negative control: Lopez window shortened [8,21] is SAT (Lopez's nonvacuity), must not certify
certify('control [8,21] (should be SAT)',list(range(8,22)))
