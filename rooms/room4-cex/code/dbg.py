import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys; sys.path.insert(0,_ROOT)
from cex import *; from cex2 import Model2
w=load_witness('witness/chain_M16_L3_ABA_p1_as_su1_d1.json')
print(audit(w)['inv_counts'])
m=Model2(16,3,"ABA",eager_max=0)
m.fix_coloring(w['col'])
print(m.solve(max_rounds=50)[:2])
rank={t:{v:r for r,v in enumerate(w['orders'][t])} for t in "AB"}
# check chunk consistency
for t in "AB":
    bad=[(u,x) for u in rank[t] for x in rank[t] if m.chunk[(t,u)]<m.chunk[(t,x)] and rank[t][u]>rank[t][x]]
    print(t,"chunk violations",len(bad), bad[:3])
