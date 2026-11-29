"""Tool validation: Theorem I, window [M,2M+6], M = 8u + r, all r."""
from ladderprover import Config, build_points, prove
import time
for r in range(8):
    M=(8,r)
    cfg=Config([(M,(16,2*r+6))])
    seeds=[(8,r+j) for j in range(0,8)]+[(16,2*r+j) for j in range(-8,7)]+[(12,(3*r)//1 + j) for j in range(-6,10)]
    t0=time.time()
    for rounds in (1,2):
        pts=build_points(cfg,seeds,rounds=rounds,cap=250)
        sat,st,it=prove(cfg,pts)
        if not sat: break
    print(f'r={r}: {"PROVED (abstract UNSAT)" if not sat else "not proved"} |pts|={len(pts)} rounds={rounds} {st} {time.time()-t0:.1f}s',flush=True)
