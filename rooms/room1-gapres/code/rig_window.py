from ladderprover import Config, build_points, prove, u0_of
from lazy import solve
for w in (6,5):
    print(f'== window [M,2M+{w}]')
    for r in range(8):
        cfg=Config([((8,r),(16,2*r+w))])
        seeds=[(8,r+j) for j in range(0,8)]+[(16,2*r+j) for j in range(-8,w+1)]+[(12,3*r//2+j) for j in range(-6,10)]
        pts=build_points(cfg,seeds,rounds=1,cap=300); sat,st,it=prove(cfg,pts)
        if sat: print(f' r={r}: not proved'); continue
        u0=u0_of(cfg,pts)
        small=[8*u+r for u in range(1,u0) if 8*u+r>=8]
        bad=[M for M in small if solve(list(range(M,2*M+w+1)))[0]]
        print(f' r={r}: abstract UNSAT valid for u>={u0} (M>={8*u0+r}); concrete check M in {small[:1]}..{small[-1:] if small else []}: feasible exceptions {bad}',flush=True)
