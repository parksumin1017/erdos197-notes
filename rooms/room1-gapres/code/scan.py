from blockcheck import check_block
import sys
def partition(rA, rB, nblocks=12, a0=1):
    a=[a0]; 
    for i in range(nblocks):
        r = rA if i%2==0 else rB
        a.append(int(round(a[-1]*r)))
    A=[(a[i],a[i+1]) for i in range(0,nblocks,2)]
    B=[(a[i],a[i+1]) for i in range(1,nblocks,2)]
    return A,B
def test(rA,rB,a0=1,maxm=160):
    A,B=partition(rA,rB,a0=a0)
    res=[]
    for name,ivs in (('A',A),('B',B)):
        for blk in ivs:
            m=blk[1]-blk[0]
            if m>maxm or m<3: continue
            ok,nc,b3,nb3,_=check_block(ivs,blk)
            res.append((name,blk,'SAT' if ok else 'UNSAT',nc,nb3))
    return res
if __name__=='__main__':
    for rA in (2,3,4):
        for rB in (2,3,4):
            r=test(rA,rB)
            summary=' '.join(f"{n}{b}:{s[0]}{'' if f==0 else '!F'+str(f)}" for n,b,s,c,f in r)
            print(f"rA={rA} rB={rB}: {summary}",flush=True)
