"""apmus_wmd.py witness.json : fixed colouring; both teams' orders; forced WMD (every minority value of block
i<=L-2 is preceded by a same-team value of block i+1); single use both teams; AP groups -> deletion-minimal
AP certificate."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, json; sys.path.insert(0,_ROOT)
from cex import load_witness, log
from pysat.solvers import Cadical195
w=load_witness(sys.argv[1]); M,L,col,desig=w["M"],w["L"],w["col"],w["desig"]
blocks=[list(range(M*2**i+1,M*2**(i+1)+1)) for i in range(L)]; blk={v:i for i,b in enumerate(blocks) for v in b}
s=Cadical195(); top=[0]
def new(): top[0]+=1; return top[0]
X={}; idx={}
for t in "AB":
    S=[v for v in sorted(col) if col[v]==t]; idx[t]={v:i for i,v in enumerate(S)}
    for i in range(len(S)):
        for j in range(i+1,len(S)): X[(t,i,j)]=new()
    n=len(S)
    for i in range(n):
        for j in range(i+1,n):
            a=X[(t,i,j)]
            for k in range(j+1,n):
                b=X[(t,j,k)]; c=X[(t,i,k)]; s.add_clause([-a,-b,c]); s.add_clause([a,b,-c])
def bf(t,u,v):
    i,j=idx[t][u],idx[t][v]; return X[(t,i,j)] if i<j else -X[(t,j,i)]
for t in "AB":
    S=[v for v in sorted(col) if col[v]==t]
    for y in S:
        i=blk[y]
        if i<=L-2 and desig[i]==t:
            s.add_clause([bf(t,x,y) for x in S if blk[x]==i+1])     # forced WMD
        if 1<=i<=L-2:
            D=new(); H=new()
            for x in S:
                if blk[x]==i+1: s.add_clause([-bf(t,x,y),D])
                if blk[x]==i-1: s.add_clause([-bf(t,y,x),H])
            s.add_clause([-D,-H])
G={}
for t in "AB":
    Ss=set(v for v in col if col[v]==t)
    for b in sorted(Ss):
        for d in range(1,b):
            a_,c=b-d,b+d
            if a_<min(col) or c>max(col): break
            if a_ in Ss and c in Ss:
                g=new(); G[g]=(t,a_,b,c); s.add_clause([-g,-bf(t,a_,b),-bf(t,b,c)]); s.add_clause([-g,bf(t,a_,b),bf(t,b,c)])
ok=s.solve(assumptions=list(G))
row={"exp":"apmus_wmd","witness":sys.argv[1].split('/')[-1],"verdict":"SAT" if ok else "UNSAT"}
if not ok:
    core=[g for g in s.get_core() if g in G]; i=0
    while i<len(core):
        tr=core[:i]+core[i+1:]
        if not s.solve(assumptions=tr): nc=set(s.get_core()); core=[g for g in tr if g in nc]
        else: i+=1
    row["mus"]=sorted([G[g][0],G[g][1],G[g][2],G[g][3],[blk[G[g][1]],blk[G[g][2]],blk[G[g][3]]]] for g in core)
    row["mus_size"]=len(core)
log(row)
