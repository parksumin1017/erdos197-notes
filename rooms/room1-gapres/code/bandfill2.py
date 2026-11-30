import os
import sys, json, time
from fanadapt import attempt, RES_ALL
sys.argv=['x','0.005','fanstate']
g={}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fancover.py')).read().split("tot_unc = 0")[0], g)
cov=g['covered']; cb=g['cells_by_res']
res=sorted({r for p in ((0.4325,0.0025),(0.4375,0.0025)) for r in RES_ALL if not cov(p,cb.get(r,[]))})
print('residues to do:',len(res),flush=True)
out=open('bandfill2.json','a')
part=int(sys.argv_saved[1]) if hasattr(sys,'argv_saved') else 0
for cell in ([0.427,0.439,0.0,0.003,True],[0.427,0.439,0.0025,0.0065,False],[0.433,0.445,0.0,0.003,True],[0.433,0.445,0.0025,0.0065,False]):
    t0=time.time(); fails,S=attempt(tuple(cell),res); proved=[r for r in res if r not in fails]
    out.write(json.dumps([cell,proved,str(S)])+'\n'); out.flush(); print(cell,f'{len(proved)}/{len(res)} ({time.time()-t0:.0f}s)',flush=True)
