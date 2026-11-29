from fractions import Fraction as F
from arcs import Col
from indep_check import is_orderable
from fixgad import mus
arcs=[float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
col=Col(arcs,0.3141)
f,q=2429491564476,332708071
C=[i for i in range(2,301) if col(f+q*i)==0]
print('C=',C,'anchors in K:',col(f)==0,col(f+q)==0)
print('independent orderable (literal def, incl. AP(0,1,2)):',is_orderable(C))
m=mus(C); print('MUS (relaxed encoding, ignores anchor order):',m, 'indep:',is_orderable(m))
