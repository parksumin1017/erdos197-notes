"""e17: asymptotics of the exact lat3 value-demand ratio δ_j(M0) (data: OPTIMAL CP-SAT values from e5/e10, NOTES §7-9).
Models:  δ(M) = δ∞ − c·M^(−α)  (free δ∞)   vs   same with δ∞ fixed to 2/3.
Fits on δ_1 (anchor 1, 5 points), on δ_0 (all 6 points), and on δ_0 restricted to the M0 ≡ 0 (mod 3) phase class.
Leave-one-out spread of δ∞ is reported as an honest uncertainty; with 3–6 points this is a descriptive fit, not a proof."""
import json, numpy as np
from scipy.optimize import curve_fit

d0 = {12: 20 / 36, 16: 27 / 48, 24: 44 / 72, 32: 61 / 96, 40: 74 / 120, 48: 92 / 144}
d1 = {12: 43 / 72, 16: 59 / 96, 24: 91 / 144, 32: 123 / 192, 48: 187 / 288}
def model(M, dinf, c, a): return dinf - c * M ** (-a)
def fit(series, fix=None):
    M = np.array(sorted(series), float); y = np.array([series[int(m)] for m in M])
    if fix is None:
        p, _ = curve_fit(model, M, y, p0=[0.68, 1.0, 0.7], bounds=([0.5, 0, 0.05], [1.0, 50, 4]), maxfev=20000)
    else:
        p2, _ = curve_fit(lambda M, c, a: model(M, fix, c, a), M, y, p0=[1.0, 0.7], bounds=([0, 0.05], [50, 4]), maxfev=20000)
        p = [fix, *p2]
    res = y - model(M, *p)
    return dict(dinf=round(float(p[0]), 4), c=round(float(p[1]), 3), alpha=round(float(p[2]), 3), rms=float(np.sqrt(np.mean(res ** 2))))
out = {}
for name, s in (('delta1', d1), ('delta0_all', d0), ('delta0_phase0', {k: v for k, v in d0.items() if k % 3 == 0})):
    r = dict(free=fit(s) if len(s) >= 4 else None, fixed_two_thirds=fit(s, 2 / 3))
    if len(s) >= 5:
        loo = []
        for k in s:
            s2 = {kk: vv for kk, vv in s.items() if kk != k}
            loo.append(fit(s2)['dinf'])
        r['loo_dinf_range'] = [min(loo), max(loo)]
    r['last_increments_per_doubling'] = None
    out[name] = r
# increment per doubling where both M and 2M are available
inc = {}
for name, s in (('delta0', d0), ('delta1', d1)):
    inc[name] = {f'{m}->{2*m}': round(s[2 * m] - s[m], 4) for m in s if 2 * m in s}
out['increments_per_doubling'] = inc
print(json.dumps(out, indent=1))
open('data/e17_delta_fit.json', 'w').write(json.dumps(out, indent=1))
