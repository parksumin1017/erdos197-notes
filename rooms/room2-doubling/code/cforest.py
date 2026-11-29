import numpy as np, sys, json
from construct import build
def forests(N,K,g,ell,s,Z,starts):
    Y,info=build(N,K,g,ell,s); maxv=N*2**K
    out={}
    for T in 'YX':
        inT=Y if T=='Y' else ~Y
        F=np.array([f for f in range(1,Z+1) if inT[f]])
        for m0 in starts:
            lo,hi=N*2**m0+1,N*2**(m0+1)
            alive=np.nonzero(inT[lo:hi+1])[0]+lo
            hist=[]
            seen=np.zeros(maxv+1,dtype=bool); seen[alive]=True
            front=alive
            while len(front):
                ch=(2*front[:,None]-F[None,:]).ravel()
                ch=ch[(ch>front.min())&(ch<=maxv)]
                ch=np.unique(ch); ch=ch[inT[ch]&~seen[ch]]
                seen[ch]=True; front=ch
            octs=[m for m in range(K) if seen[N*2**m+1:N*2**(m+1)+1].any()]
            last=max(octs)
            # surviving relative positions in the last few octaves
            out['%s%d'%(T,m0)]=dict(last_alive_octave=last, reached_horizon=(last==K-1))
    return out,info
if __name__=='__main__':
    N,K,g,ell,s,Z=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6])
    o,info=forests(N,K,g,ell,s,Z,[1,2,3,4,5,6])
    print(json.dumps(dict(g=g,ell=ell,s=s,Z=Z,dens=[d['dens'] for d in info][-1],forests=o)))
