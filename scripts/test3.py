"""Validate v3 against v2 on one-parameter Theorem I (window [M,2M+6], anchors 0,1), single ray (1,)."""
from ladder3 import Region, prove3
for r in range(8):
    reg=Region([(1,)])
    lo=(r,8); hi=(2*r+6,16)   # forms (c0, c1): M = 8u + r
    pts=[(b,a) for a in (8,12,16) for b in range(-12,30)]
    sat,st,S,n=prove3(reg,(lo,hi),[(0,0),(1,0)],pts)
    print(r,'PROVED S='+str(S) if not sat else 'not proved',n,st)
