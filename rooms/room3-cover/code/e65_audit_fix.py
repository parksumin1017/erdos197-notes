#!/usr/bin/env python3
r"""e65 (Round 20, Claude): audit fixes for R36 and R41 (AUDIT_ROUND3_CROSS §2.1, §2.4), with re-checks.

r36_bounds : exact integer check of the chart-index layout v_k = f_X + 50k around t_m (A: t ≡ 3 mod 48, t ≥ 51;
             B: t ≡ 26 mod 48), hole H_t = {x ∈ O_t : x ≥ 2^{t+11/12}} (φ = 11/12, ε = 1/12 exact).
             Old M_m = ⌈(2^t + 53 − f)/50⌉ vs fixed M_m = ⌈⌊(2^{t+1} − f)/50⌋ / 2⌉ (audit formula).
             For the dominating model  p = 0.285 on [M, h0),  p = 0 on [h0, 2M+2],  p = 0.713 on [2M+3, 4M]
             (h0 = ⌈M·2^{11/12}⌉ − w) it reports: points modelled 0.285/0.713 that are actually hole/other-block/too
             close to a block start (must be 0), and the least widening w that makes the model valid.
r36_sat    : re-run of the seam-sealed W_dom UNSAT frequencies with the fixed model (w from r36_bounds).
r41        : sturm34 chart windows W1 = S_base ∩ [M, 2M − f] \ H, W2 = S_comp ∩ (2M, 4M − f]: membership in team X
             (export/theoremC colour) before/after the truncation, and the R39 witness densities after truncation.
usage: python3 code/e65_audit_fix.py [r36_bounds|r36_sat|r41|all]"""
import json, math, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'export'))
DATA = os.path.join(os.path.dirname(HERE), 'data', 'e65_audit_fix.jsonl')
def log(r):
    print(json.dumps(r), flush=True); open(DATA, 'a').write(json.dumps(r) + '\n')

def ceil_pow(t, num12):   # least integer x with x^12 >= 2^(12t + num12)
    target = 1 << (12 * t + num12)
    lo, hi = 1 << t, 1 << (t + 2)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 12 >= target: hi = mid
        else: lo = mid + 1
    return lo

def ceil_mul_pow(M):    # exact ⌈M·2^{11/12}⌉ for big integers
    target = (M ** 12) << 11
    lo, hi = M, 2 * M
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 12 >= target: hi = mid
        else: lo = mid + 1
    return lo

def layout(f, t, M, w):
    """returns counts of model violations for chart indices k in [M, 4M]"""
    q = 50
    T0, T1, T2 = 1 << t, 1 << (t + 1), 1 << (t + 2)
    xh = ceil_pow(t, 11)                                  # hole start in O_t
    h0 = ceil_mul_pow(M) - w
    bad = {'p285_in_hole': 0, 'p285_not_in_Ot_or_near_start': 0, 'p713_not_in_Ot1': 0, 'p713_near_start': 0}
    # p = 0.285 region [M, h0): need T0 + 53 <= v < xh   (counts via arithmetic, no enumeration)
    def count(klo, khi, pred_lo, pred_hi):   # #k in [klo,khi] with v_k in [pred_lo, pred_hi]
        a = max(klo, -(-(pred_lo - f) // q)); b = min(khi, (pred_hi - f) // q)
        return max(0, b - a + 1)
    n285 = max(0, h0 - M)
    ok285 = count(M, h0 - 1, T0 + 53, xh - 1)
    bad['p285_in_hole'] = count(M, h0 - 1, xh, T1)
    bad['p285_not_in_Ot_or_near_start'] = n285 - ok285 - bad['p285_in_hole']
    n713 = 4 * M - (2 * M + 3) + 1
    ok713 = count(2 * M + 3, 4 * M, T1 + 53, T2)
    bad['p713_near_start'] = count(2 * M + 3, 4 * M, T1 + 1, T1 + 52)
    bad['p713_not_in_Ot1'] = n713 - ok713 - bad['p713_near_start']
    kk = dict(k_hole_start=-(-(xh - f) // q), k_last_Ot=(T1 - f) // q, h0=h0, twoM=2 * M)
    return bad, kk

def run_r36_bounds():
    for team, f, ts in (('A', 1535, (51, 99, 147, 195)), ('B', 2170, (26, 74, 122, 170))):
        for t in ts:
            Mold = -(-((1 << t) + 53 - f) // 50)
            K = ((1 << (t + 1)) - f) // 50; Mnew = (K + 1) // 2
            for tag, M in (('old', Mold), ('fixed', Mnew)):
                wmin = None
                for w in range(0, 60):
                    bad, kk = layout(f, t, M, w)
                    if sum(bad.values()) == 0: wmin = w; break
                bad0, kk0 = layout(f, t, M, 0)
                log(dict(exp='e65', mode='r36_bounds', team=team, f_X=f, t=t, formula=tag, M=M,
                         violations_w0=bad0, k_layout_offsets=dict(k_hole_start_minus_h0=kk0['k_hole_start'] - kk0['h0'],
                                                                     k_last_Ot_minus_2M=kk0['k_last_Ot'] - kk0['twoM']),
                         least_widening_w=wmin))

def run_r36_sat(w):
    from pysat.solvers import Cadical153
    sys.path.insert(0, HERE)
    from e62_entropy_container import build_apfree_cnf
    for M in (16, 24, 32, 48, 64):
        h0 = ceil_mul_pow(M) - w
        un = 0; n = 30; t0 = time.time()
        for trial in range(n):
            rng = random.Random(65000 + M * 100 + trial)
            W = [x for x in range(M, h0) if rng.random() < 0.285] + [x for x in range(2 * M + 3, 4 * M + 1) if rng.random() < 0.713]
            cl, _, _ = build_apfree_cnf(W, anchors=True)
            with Cadical153(bootstrap_with=cl) as s:
                un += not s.solve()
        log(dict(exp='e65', mode='r36_sat', M=M, widening_w=w, model='p=.285 on [M,h0), 0 on [h0,2M+2], .713 on [2M+3,4M]',
                 trials=n, unsat=un, frac=round(un / n, 4), sec=round(time.time() - t0, 1)))

def run_r41():
    from theoremC import colour
    from e63_sturm34_macro import sturm_is_base, sturm_is_comp
    col, holes = colour('sturm34', 'const:0.083333', 1, 15)
    for team, f in (('A', 18), ('B', 11)):
        for t in range(9, 14):
            if (t % 2 == 1) != (team == 'A'): continue      # O_t must be X-minority
            M = 1 << t
            _, a, e = holes[t][:3]
            def hole(x): return ((math.log2(x) % 1.0) - a) % 1.0 < e
            res = {}
            for tag, top1, top2 in (('untruncated', 2 * M, 4 * M), ('truncated', 2 * M - f, 4 * M - f)):
                W1 = [i for i in range(M, top1 + 1) if sturm_is_base(f + i) and not hole(f + i)]
                W2 = [i for i in range(2 * M + 1, top2 + 1) if sturm_is_comp(f + i)]
                bad = [i for i in W1 + W2 if col[f + i] != team]
                res[tag] = dict(n_W1=len(W1), n_W2=len(W2), not_in_team=len(bad), examples=bad[:5])
            log(dict(exp='e65', mode='r41', team=team, f_X=f, t=t, M=M, **res))

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if mode in ('r36_bounds', 'all'): run_r36_bounds()
    if mode in ('r41', 'all'): run_r41()
    if mode in ('r36_sat', 'all'): run_r36_sat(int(os.environ.get('W', '5')))
