"""Bounded-N regions: the parameter set {t = sum s_i R_i, s_i >= 0, u1 <= u(t) <= u2} is a polytope whose
vertices are (u1/R_i[0]) R_i and (u2/R_i[0]) R_i. A linear form is >= 0 on it iff it is >= 0 at every vertex,
so no asymptotic threshold is involved. u2 = None: the region {u >= u1} (polytope + recession cone):
a form is >= 0 there iff its linear part is >= 0 on every ray and it is >= 0 at the vertices with u = u1. Patch: set BOUND['u'] = (u1, u2) before fanprove3.run."""
from fractions import Fraction as Fr
import ladder3
BOUND = {'u': None}
_orig = ladder3.Region.sign_ge
def sign_ge(self, f):
    if BOUND['u'] is None: return _orig(self, f)
    u1, u2 = BOUND['u']
    for r in self.rays:
        L = self.lin(f, r)
        if u2 is None and L < 0: return False, None          # unbounded above: recession directions
        for u in ((u1,) if u2 is None else (u1, u2)):
            if f[0] + Fr(u, r[0]) * L < 0: return False, None
    return True, 0
ladder3.Region.sign_ge = sign_ge
