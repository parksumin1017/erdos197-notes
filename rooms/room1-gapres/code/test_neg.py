from ladderprover import Config, build_points, prove
from lazy import solve
# concrete feasibility of [M,2M+5] with the 7 anchor constraints inside: use Sigma(P) on P=[M,2M+5] (anchor rule only where 2x-e in P)
conc={}
for M in range(8,91):
    conc[M]=solve(list(range(M,2*M+6)))[0]
feas=[M for M,v in conc.items() if v]
print('concrete feasible M<=90 for [M,2M+5]:',feas)
for r in range(8):
    cfg=Config([((8,r),(16,2*r+5))])
    seeds=[(8,r+j) for j in range(0,8)]+[(16,2*r+j) for j in range(-8,6)]+[(12,3*r//2+j) for j in range(-6,10)]
    res='not proved'
    for rounds in (1,2):
        pts=build_points(cfg,seeds,rounds=rounds,cap=300)
        sat,st,it=prove(cfg,pts)
        if not sat: res=f'PROVED rounds={rounds}'; break
    fe=[M for M in feas if M%8==r]
    print(f'r={r}: prover {res}; concrete feasible M in class: {fe}',flush=True)
