import sys
from kernel_check import relations
gad={64:[75,80,88,110,120,125,131,150,160,175,200,219,225,240,262],32:[32,37,42,47,62,63,65,83,84,94,123,126,129],16:[16,17,21,26,32,34,42,51,63,68]}
for M,g in gad.items():
    print('M',M,g)
    for r in relations(g):
        print('  ',r)
