# Brute-force check of the arithmetic in Theorem 2 / Corollary 3 of chart_lemma.md
import random
random.seed(1)
bad=0; n=0
for trial in range(3000):
    q=random.choice([1,2,3,4,5,6,7,8,12,16,32,48,64])
    r=random.randrange(q)
    m1=max(1,(40*q).bit_length())+random.randrange(0,4)
    lo1,hi1=2**m1,2**(m1+1)
    alpha=min(u for u in range(lo1+1,lo1+q+1) if u%q==r)
    s=(alpha-r)//q-15
    assert s>=16 and alpha+q<=hi1
    c=r+q*s; beta=c+16*q; assert alpha==c+15*q
    for m in range(m1+1,m1+12):
        if 2**m<=4*c+64*q: continue
        M=2**m
        cands=[Mp for Mp in range((M-c)//q-2,(2*M-c)//(2*q)+3) if c+q*Mp>=M and c+2*q*Mp<=2*M and Mp%8==0]
        n+=1
        if not cands: bad+=1; continue
        Mp=cands[0]
        w0,w1=c+q*(Mp+1),c+q*2*Mp
        ok = Mp>=16 and M<w0 and w1<=2*M and w0%q==r and w0>beta
        if not ok: bad+=1
print('window instances checked',n,'failures',bad)
