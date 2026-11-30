import os
import sys, json
sys.argv=['x','0.005','fanstate_even']
g={}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fancover.py')).read().split("tot_unc = 0")[0], g)
RES=g['RES_ALL']; cov=g['covered']; cb=g['cells_by_res']
pts=[(0.34+0.0025+i*0.005, 0.0025+j*0.005) for i in range(20) for j in range(6)]
full=[p for p in pts if all(cov(p,cb.get(r,[])) for r in RES)]
pairs=sum(1 for p in pts for r in RES if cov(p,cb.get(r,[])))
print(f'band x[0.34,0.44] y[0,0.03] even N: points fully covered {len(full)}/{len(pts)}; (point,residue) covered {100*pairs/(len(pts)*len(RES)):.1f}%')
