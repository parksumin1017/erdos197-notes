import numpy as np, sys, json
from construct import build
N,K=32,int(sys.argv[1]); g,ell,s=float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); QMAX=int(sys.argv[5]); import construct as CC
AP=None if len(sys.argv)<7 else (int(sys.argv[6]),int(sys.argv[7])); Y,info=build(N,K,g,ell,s,aperiodic=AP); maxv=N*2**K
res={}
for T in 'YX':
    inT=(Y if T=='Y' else ~Y).copy(); inT[0]=False
    for q in range(1,QMAX+1):
        run=np.zeros(maxv+q+2,dtype=np.int64)
        for v in range(maxv,0,-1):
            run[v]=run[v+q]+1 if inT[v] else 0
        def comp(x,y):           # vectorised: all chart points x..y (step q) in T
            ok=(x>=1)&(y<=maxv)
            xx=np.where(ok,x,1); n=(y-x)//q+1
            return ok&(run[xx]>=n)
        for a in range(1,257):
            if not(inT[a] and a+q<=maxv and inT[a+q]): continue
            for kind in ('P','I','F'):
                if kind=='P':
                    c=np.arange(8,(maxv-a)//(3*q)); top=a+q*(3*c+20)
                    ok=comp(a+q*c,a+q*(c+1))&comp(a+q*(2*c-1),top)
                elif kind=='I':
                    c=np.arange(8,(maxv-a)//(2*q)); top=a+q*(2*c+6)
                    ok=comp(a+q*c,top)
                else:
                    b0=a-q; c=np.arange(40,(maxv-b0)//(2*q)); top=b0+q*(2*c+20)
                    ok=comp(b0+q*c,b0+q*(c+3))&comp(b0+q*(3*c//2-13),top)
                ok&=(top<=maxv)&(top>256)&(a*16<=top)
                for t in top[ok]:
                    m=int(np.floor(np.log2((t-1)/N)))
                    key=f'{kind}_q{q}_{T}'; res.setdefault(key,{}); res[key][m]=res[key].get(m,0)+1
print(json.dumps(dict(K=K,g=g,ell=ell,s=s,configs_by_octave=res)))
