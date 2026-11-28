"""Far-regime band gadget for a log-periodic class.
Class K (arcs with normalized cumulative boundaries cum, period L). Window [N, cN] at relative phase rho:
x = n/N in [1, c], n in K  <=>  frac(log2(x)/L + rho) in K-arcs.
For a phase band J = [r0-w, r0+w], the inner set (valid for every rho in J, with multiplicative margin mu) is
  U_J = union over K-arcs (b,t) and periods k of  [2^{L(b - r_lo + k)}(1+mu), 2^{L(t - r_hi + k)}(1-mu)]  cap [1, c].
Endpoints are rounded inward to multiples of Q/D so that U_J(u) = union [lo*u, hi*u] (N = D*u).
If the ladder prover shows U_J(u) infeasible (anchors 0,1 first) for all u >= u0, then class K is not permutable:
fix any two elements f < g of K as anchors (chart i -> f + (g-f) i); for every large u whose window phase lies in J,
the chart window contains U_J(u) (margins absorb the offset f and rounding); infinitely many such u, and all but
finitely many windows lie after f and g in the enumeration.
"""
import math, sys, time
from fractions import Fraction as F
from ladderprover import Config
from seeds2 import rich_seeds
from ladder2 import prove2

def band_config(cum, L, K, r0, w, c=4.0, mu=0.005, D=1600, Q=16):
    rlo, rhi = r0 - w, r0 + w; ivs = []
    for k in range(-2, 4):
        for j in range(K, 8, 2):
            b, t = cum[j], cum[j + 1]
            lo = 2 ** (L * (b - rlo + k)) * (1 + mu); hi = 2 ** (L * (t - rhi + k)) * (1 - mu)
            lo = max(lo, 1.0); hi = min(hi, c)
            if hi <= lo: continue
            LO = Q * math.ceil(lo * D / Q); HI = Q * math.floor(hi * D / Q)
            if HI > LO: ivs.append(((LO, 0), (HI, 0)))
    ivs.sort()
    return Config(ivs)

def theta():
    arcs = [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]
    L = float(sum(arcs)); cum = [0.0]
    for a in arcs: cum.append(cum[-1] + float(a) / L)
    return cum, L

if __name__ == '__main__':
    K = int(sys.argv[1]); r0 = float(sys.argv[2]); w = float(sys.argv[3]); span = int(sys.argv[4])
    c = float(sys.argv[5]) if len(sys.argv) > 5 else 4.0
    cum, L = theta()
    cfg = band_config(cum, L, K, r0, w, c=c)
    print('band', (r0 - w, r0 + w), 'config (N=1600u):', [(lo[0], hi[0]) for lo, hi in cfg.I], flush=True)
    sd = rich_seeds(cfg, span); t0 = time.time()
    sat, st, u0 = prove2(cfg, sd, 0)
    print(f'pts={len(sd)} {st} {time.time()-t0:.1f}s ->', 'not proved' if sat else f'PROVED for u >= {u0}', flush=True)
