import sys, time
from farband import band_config, theta
from seeds2 import rich_seeds
from ladder2 import prove2
def anchor_close(cfg, pts, rounds=2):
    S=set(pts)
    for _ in range(rounds):
        new=set()
        for x in S:
            for e in (0,1):
                y=(2*x[0],2*x[1]-e)
                if cfg.where(y) is not None: new.add(y)
                if (x[0])%2==0 and (x[1]+e)%2==0:
                    z=(x[0]//2,(x[1]+e)//2)
                    if cfg.where(z) is not None: new.add(z)
        S|=new
    return sorted(S)
if __name__=='__main__':
    K=int(sys.argv[1]); r0=float(sys.argv[2]); w=float(sys.argv[3]); span=int(sys.argv[4]); c=float(sys.argv[5]) if len(sys.argv)>5 else 4.0
    cum,L=theta(); cfg=band_config(cum,L,K,r0,w,c=c)
    print('config:',[(lo[0],hi[0]) for lo,hi in cfg.I],flush=True)
    sd=anchor_close(cfg,rich_seeds(cfg,span)); t0=time.time()
    sat,st,u0=prove2(cfg,sd,0)
    print(f'pts={len(sd)} {st} {time.time()-t0:.1f}s ->','not proved' if sat else f'PROVED for u >= {u0}',flush=True)
    