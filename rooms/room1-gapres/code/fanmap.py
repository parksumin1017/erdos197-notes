import os
import json, collections
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fancover.py')).read().split("tot_unc = 0")[0].replace("h = float(sys.argv[1]) if len(sys.argv) > 1 else 0.004","h=0.01"))
# ascii map: rows y (g/N) top->bottom, cols x (q/N); char = fraction of residues covered
rows=[]
for yi in range(46,-1,-1):
    y=yi*0.01+0.005; line=''
    for xi in range(0,47):
        x=xi*0.01+0.005
        if y>0.47-x: line+=' '; continue
        if 7*x+10*y<=2.0: line+='K'; continue
        c=sum(1 for r in RES_ALL if covered((x,y),cells_by_res.get(r,[])))/len(RES_ALL)
        line+= '#' if c==1 else ('+' if c>=0.5 else ('.' if c>0 else '-'))
    rows.append(f'{y:4.2f} |{line}')
print('\n'.join(rows)); print('      '+''.join(str(i//10) if i%10==0 else ' ' for i in range(47)))
print("x = q/N (0..0.47), y = g/N; K = Kasel's COR (proved), # = all residues proved, + = >=50%, . = some, - = none")
