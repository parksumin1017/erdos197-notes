import random, math
from arcs import Tester
def inS(n, r=1.26, base=4):
    k=math.floor(math.log(n,base)+1e-12)
    for kk in (k-1,k,k+1):
        if kk>=0 and base**kk<=n<=r*base**kk: return True
    return False
