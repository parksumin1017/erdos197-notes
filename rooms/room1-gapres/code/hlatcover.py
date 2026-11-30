import os
import json, collections, sys
sys.argv=['x','0.01']
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fancover.py')).read().split("tot_unc = 0")[0]
def load(prefix):
    g={}; sys.argv=['x','0.01',prefix]; exec(src,g); return g
G1=load('fanstate'); G2=load('fanstate_even')
pts=G1['pts']; RES=G1['RES_ALL']
full_odd=lambda p: all(G1['covered'](p,G1['cells_by_res'].get(r,[])) for r in RES)
full_even=lambda p: all(G2['covered'](p,G2['cells_by_res'].get(r,[])) for r in RES)
fo=[full_odd(p) for p in pts]; fe=[full_even(p) for p in pts]
both=sum(1 for a,b in zip(fo,fe) if a and b)
print(f'points outside COR: {len(pts)}; ODD-KILL all residues, odd N: {sum(fo)} ({100*sum(fo)/len(pts):.1f}%); even N: {sum(fe)} ({100*sum(fe)/len(pts):.1f}%); BOTH (H-LAT region): {both} ({100*both/len(pts):.1f}%)')
# ascii map of H-LAT region
rows=[]
for yi in range(46,-1,-1):
    y=yi*0.01+0.005; line=''
    for xi in range(47):
        x=xi*0.01+0.005
        if y>0.47-x: line+=' '; continue
        if 7*x+10*y<=2: line+='K'; continue
        a,b=full_odd((x,y)),full_even((x,y))
        line+= '#' if a and b else ('o' if a else ('e' if b else '-'))
    rows.append(f'{y:4.2f} |{line}')
print('\n'.join(rows)); print("x=q/N, y=g/N. K=Kasel COR, #=odd&even fully proved (H-LAT holds), o=odd only, e=even only, -=neither")
