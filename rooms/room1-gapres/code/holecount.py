import os
import sys
prefix=sys.argv[1]; box=[float(v) for v in sys.argv[2].split(',')]
sys.argv=['x','0.005',prefix]
g={}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fancover.py')).read().split("tot_unc = 0")[0], g)
cov=g['covered']; cb=g['cells_by_res']; RES=g['RES_ALL']
x0,x1,y0,y1=box; h=0.005; holes=[]; x=x0+h/2
while x<x1:
    y=y0+h/2
    while y<y1:
        if 7*x+10*y>2 and y<=0.47-x:
            n=sum(1 for r in RES if not cov((x,y),cb.get(r,[])))
            if n: holes.append((round(x,4),round(y,4),n))
        y+=h
    x+=h
print(prefix,box,'hole points',len(holes),'sum residues',sum(n for *_,n in holes))
