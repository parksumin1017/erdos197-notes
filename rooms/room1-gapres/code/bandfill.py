import os
import sys, json, time, signal
sys.argv_saved=sys.argv[:]
from fanadapt import attempt, RES_ALL
import fanadapt
sys.argv=['x','0.005','fanstate']
g={}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fancover.py')).read().split("tot_unc = 0")[0], g)
cov=g['covered']; cb=g['cells_by_res']
targets=[(0.3775,0.3875),(0.4125,0.4375)]
part=int(sys.argv_saved[1])
cells=[]
for lo,hi in targets:
    x=lo-0.008
    while x<hi:
        cells.append([round(x,4),round(x+0.012,4),0.0,0.006,True]); cells.append([round(x,4),round(x+0.012,4),0.005,0.012,False])
        x+=0.008
cells=cells[part::2]
out=open(f'bandfill{part}.json','a')
for cell in cells:
    # residues not yet covered at the cell's centre line
    xc=(cell[0]+cell[1])/2; ys=[0.0025,0.0075] if not cell[4] else [0.0025]
    res=[r for r in RES_ALL if not all(cov((xc,y),cb.get(r,[])) for y in ys)]
    if not res: print('skip',cell,flush=True); continue
    t0=time.time(); fails,S=attempt(tuple(cell),res)
    proved=[r for r in res if r not in fails]
    out.write(json.dumps([cell,proved,str(S)])+'\n'); out.flush()
    print(cell,f'{len(proved)}/{len(res)} ({time.time()-t0:.0f}s)',flush=True)
