import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys; sys.path.insert(0,_ROOT)
from cex import *
for (M,d,gap) in [(16,"ABA",3),(16,"ABA",2),(16,"ABA",1),(16,"AAA",3)]:
    m=Model(M,3,d,gap=gap,k=1,block_order=True)
    v,s,w=m.solve()
    row={"exp":"validate_s4core","M":M,"L":3,"desig":d,"gap":gap,"block_order":True,"verdict":v,"secs":s,"trans":m.added_trans}
    if w: a=audit(w,gap=gap); row["minority_sizes"]=a["minority_sizes"]
    log(row)
