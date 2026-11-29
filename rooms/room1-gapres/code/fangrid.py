import sys, time
from fanprove3 import run
QB=[(0.0,0.09),(0.08,0.17),(0.16,0.25),(0.24,0.33),(0.32,0.41),(0.40,0.47)]
GB=[('free',0.0,0.011),('c',0.01,0.06),('c',0.05,0.10),('c',0.09,0.14),('c',0.13,0.20),('c',0.19,0.30)]
part=int(sys.argv[1]); cells=[(qb,gb) for qb in QB for gb in GB if qb[0]+gb[1] <= 0.52]
cells=cells[part::2]
for (a,b),(kind,c,d) in cells:
    t0=time.time(); ok=0; fails=[]
    for rM in range(8):
        for rq in range(8):
            for rg in (1,3,5,7):
                try:
                    r=run(rM,rq,rg,max(a,0.001) if kind=='free' or True else a,b,c,d,freeg=(kind=='free'),scale=1000 if a<0.01 else 100)
                    if r[0]: ok+=1
                    else: fails.append((rM,rq,rg))
                except Exception as e:
                    fails.append(('ERR',str(e)[:40]))
    print(f'q/N[{a},{b}] g/N[{c},{d}]{"(free)" if kind=="free" else ""}: {ok}/256 proved ({time.time()-t0:.0f}s)',flush=True)
