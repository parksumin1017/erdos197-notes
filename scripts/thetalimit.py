from fractions import Fraction as F
import math
arcs=[F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]
L=float(sum(arcs)); cum=[0.0]
for a in arcs: cum.append(cum[-1]+float(a)/L)
def limit_intervals(jtop, xmax=3.0):
    """f at the very top of class-0 arc jtop; return class-0 x-intervals (x=i/s) in (0,xmax)."""
    top=cum[jtop+1]; out=[]
    for per in range(0,4):
        for j in (0,2,4,6):
            b=cum[j]+per; t=cum[j+1]+per
            if t<=top+1e-12: continue
            lo=2**((max(b,top)-top)*L)-1; hi=2**((t-top)*L)-1
            if lo<xmax: out.append((lo,min(hi,xmax)))
    return sorted(out)
for j in (0,2,4,6):
    print('top of arc',j, [(round(a,4),round(b,4)) for a,b in limit_intervals(j)])
