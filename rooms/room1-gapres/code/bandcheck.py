import sys
from farband import band_config, theta
from lazy import solve
K=int(sys.argv[1]); r0=float(sys.argv[2]); w=float(sys.argv[3]); c=float(sys.argv[4]) if len(sys.argv)>4 else 4.0
cum,L=theta(); cfg=band_config(cum,L,K,r0,w,c=c,D=1600,Q=16)
for N in (40,64,96,128):
    P=sorted(set(i for lo,hi in cfg.I for i in range(-(-lo[0]*N//1600), hi[0]*N//1600+1)))
    print(f'N={N} |P|={len(P)}','SAT' if solve(P)[0] else 'UNSAT',flush=True)
