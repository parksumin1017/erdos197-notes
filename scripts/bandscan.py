import sys
from farband import band_config, theta
from lazy import solve
K=int(sys.argv[1]); c=float(sys.argv[2]); w=float(sys.argv[3])
cum,L=theta()
for i in range(20):
    r0=i/20
    cfg=band_config(cum,L,K,r0,w,c=c)
    res='--'
    for N in (8,12,16,24,32):
        P=sorted(set(x for lo,hi in cfg.I for x in range(-(-lo[0]*N//1600), hi[0]*N//1600+1)))
        if len(P)>450: res=f'cap@{N}'; break
        if not solve(P)[0]: res=f'UNSAT@N={N} |P|={len(P)}'; break
    print(f'r0={r0:.2f}: {res}',flush=True)
