import sys
from fixgad import mus
for M in map(int, sys.argv[1:]):
    for hi in (2*M+7, 3*M, 4*M+16):
        U=list(range(M,hi))
        # try order: put big numbers first in deletion so they get removed first? deletion removes in list order
        r=mus(U)
        print(M,hi,len(U), None if r is None else (len(r), r), flush=True)
