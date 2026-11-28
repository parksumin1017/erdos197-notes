from fractions import Fraction as Fr
def rich_seeds(cfg, span=6):
    ends=[e for iv in cfg.I for e in iv]
    slopes=set()
    for a in ends:
        for b in ends:
            for num,den in ((1,1),(1,2),(1,4),(3,4)):
                sl=Fr(a[0])*(1-Fr(num,den))+Fr(b[0])*Fr(num,den)
                of=Fr(a[1])*(1-Fr(num,den))+Fr(b[1])*Fr(num,den)
                if sl.denominator==1: slopes.add((int(sl), of))
    S=set()
    for sl,of in slopes:
        base=int(of) if of.denominator==1 else None
        if base is None: base=int(of)
        for t in range(-span,span+1):
            p=(sl,base+t)
            if cfg.where(p) is not None: S.add(p)
    return sorted(S)
