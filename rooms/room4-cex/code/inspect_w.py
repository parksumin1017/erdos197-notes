import sys; sys.path.insert(0,'/root/gapafford_cex')
from cex import *
w=load_witness(sys.argv[1]); a=audit(w)
M,L=w['M'],w['L']; col=w['col']
for i in range(L):
    bl=range(M*2**i+1,M*2**(i+1)+1); t=w['desig'][i]
    mn=[v for v in bl if col[v]==t]
    print(f"B{i} minority {t} n={len(mn)}: {mn}")
    print("   gaps:",[y-x for x,y in zip(mn,mn[1:])], " mod3:",[v%3 for v in mn][:40])
for t in "AB":
    print(t,"disp",a['disp'][t]); print(t,"adv",a['adv'][t])
    o=w['orders'][t]; print(t,"order first 40:",o[:40])
