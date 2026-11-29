import sys, json, time
sys.path.insert(0,'/home/claude/gapafford/src/erdos197-notes/scripts')
import numpy as np
from lazy import solve
from construct import build
N,K=32,14
Y,info=build(N,K,0.03,10,0.015,aperiodic=(10,14)); maxv=N*2**K
inT={'Y':Y,'X':~Y}
out=[]
# (i) fixed consecutive pairs, windows at growing scale (chart q=1 relative to anchor f)
for T in 'YX':
    S=inT[T]
    pairs=[(f,f+1) for f in range(N+1,4*N) if S[f] and S[f+1]][:3]
    for (f,g) in pairs:
        row=[]
        for Np in (24,48,96,192):
            P=[i for i in range(Np,4*Np+1) if f+i<=maxv and S[f+i]]
            sat,it=solve(P); row.append((Np,len(P),'SAT' if sat else 'UNSAT'))
        print('fixed pair',T,(f,g),row,flush=True); out.append(dict(kind='fixed',T=T,pair=(f,g),res=row))
# (ii) forall-pair sample: all pairs f<g<=48 of team, chart [2,X] with <=150 points
for T in 'YX':
    S=inT[T]; small=[v for v in range(1,49) if S[v]]
    tot=uns=0; satpairs=[]
    for a in range(len(small)):
        for b in range(a+1,len(small)):
            f,g=small[a],small[b]; q=g-f
            P=[]; i=2
            while len(P)<150 and f+q*i<=maxv:
                if S[f+q*i]: P.append(i)
                i+=1
            sat,it=solve(P); tot+=1
            if sat: satpairs.append((f,g))
            else: uns+=1
    print('forall-pair',T,': pairs',tot,'UNSAT',uns,'SAT examples',satpairs[:8],flush=True)
    out.append(dict(kind='forall',T=T,pairs=tot,unsat=uns,sat=satpairs))
json.dump(out,open('../data/generalgad.json','w'))
