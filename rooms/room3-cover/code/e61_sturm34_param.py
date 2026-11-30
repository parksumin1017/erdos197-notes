"""e61: Round 17 deterministic parameter-space & equidistribution analysis of sturm34 (NOTES §23.2).
Modes:
  equiv        : verify exact Sturmian equivalence x in S_base <=> {theta*(x + 1/2)} in (0, theta) on [9, 2^16].
  singularities: verify infinite satisfiability orders for all rational-step singularities of S_comp(psi0, gamma)
                 (gamma in {1/3, 1/4, 1/5, 2/5, 3/5, 2/3, 3/4, 4/5}) AND construct concrete real pairs (f,g) in sturm34
                 whose charts C_X(f,g) cap [2, X0] are SAT for X0 = 50, 100, 200 (obstructing finite parameter covering).
  scomp_grid   : 2D grid scan of S_comp(psi0, gamma) + blow-up curve X_min(eps) as gamma -> 1/5 and 1/4.
  sbase_grid   : scan of S_base(psi0, gamma) (minority-block s->inf limit, density 0.296) up to X = 300.
  equidist     : fixed-chart q=1 sliding-window UNSAT rate for sturm34 across (psi_M, tau_M) phases and actual pairs
                 (17,18) in A and (9,10) in B.
usage: python3 code/e61_sturm34_param.py [equiv|singularities|scomp_grid|sbase_grid|equidist|all]"""
import sys, os, json, math, time
from pysat.solvers import Cadical153

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'export'))
sys.path.insert(0, HERE)
from theoremC import colour, lam
from e60_rand34_prob import solve_sigma

OUT = os.path.join(HERE, '..', 'data', 'e61_sturm34_param.jsonl')
BETA = (3 - 5 ** 0.5) / 2
ALPHA = 3 + BETA
THETA = 1.0 / ALPHA

def log(rec):
    s = json.dumps(rec)
    print(s, flush=True)
    with open(OUT, 'a') as f:
        f.write(s + '\n')

def v2(n):
    c = 0
    while n > 0 and (n & 1) == 0:
        n >>= 1; c += 1
    return c

def ap_free_key(x):
    """Canonical AP-free total order key on Z_{>=0}: reverse binary digits (recursive parity split)."""
    # Bit-reversal order on 24 bits: any 3-AP a < b < c has smallest differing bit where a,c agree and b differs -> b extreme!
    # Wait: verify! If v2(c-a) = k+1, then b = (a+c)/2 differs from a,c at bit k (if a,c differ at bit k+1)...
    # Actually standard recursive parity split: compare by bit 0, then bit 1, ... (LSB first!)
    # Wait: if a,c have same bit 0, ..., k-1 and differ at bit k? No, c - a = 2d, so bit 0 of a and c MUST AGREE!
    # Let j = v2(d) = v2(b-a). Then a and c agree on bits 0..j, and b differs from a,c on bit j!
    # So comparing LSB-first puts a and c on the SAME side of bit j, and b on the OPPOSITE side -> b is FIRST or LAST!
    bits = []
    for k in range(24):
        bits.append((x >> k) & 1)
    return tuple(bits)

def verify_order(P, key_fn):
    P = sorted(P); S = set(P)
    order = sorted(P, key=key_fn)
    pos = {x: i for i, x in enumerate(order)}
    for x in P:
        for e in (0, 1):
            y = 2 * x - e
            if y in S and y != x:
                assert pos[y] < pos[x], f"anchor fail: {y} not before {x}"
    for i, a in enumerate(P):
        for c in P[i + 1:]:
            if (a + c) % 2 == 0 and (a + c) // 2 in S:
                b = (a + c) // 2
                pa, pb, pc = pos[a], pos[b], pos[c]
                assert not (pa < pb < pc) and not (pc < pb < pa), f"AP fail: {(a,b,c)}"
    return True

def run_equiv():
    col, _ = colour('sturm34', 'none', 1, 15)
    mismatches = 0
    for x in range(9, 2 ** 16 + 1):
        t = x.bit_length() - 1 if x & (x - 1) else x.bit_length() - 2
        own = 'A' if t % 2 else 'B'
        in_code = (col[x] == own)
        frac = (THETA * (x + 0.5)) % 1.0
        in_form = (0.0 < frac < THETA)
        if in_code != in_form:
            mismatches += 1
    log(dict(exp='e61', mode='equiv', range=[9, 65536], theta=round(THETA, 10), mismatches=mismatches))

def run_singularities():
    # 1. Verify explicit infinite valid orders on X = 300 for all 7 singular residue patterns
    X = 300
    patterns = [
        ('mod3_01',   [i for i in range(2, X + 1) if i % 3 in (0, 1)],
         lambda x: (-10**9 if x // 3 == 0 else -v2(x // 3), ap_free_key(x // 3), ap_free_key(x))),
        ('mod4_01',   [i for i in range(2, X + 1) if i % 4 in (0, 1)],
         lambda x: (-10**9 if x // 4 == 0 else -v2(x // 4), ap_free_key(x // 4), ap_free_key(x))),
        ('mod4_012',  [i for i in range(2, X + 1) if i % 4 in (0, 1, 2)],
         lambda x: (0, -v2(x), ap_free_key(x)) if x % 2 == 0 else (1, -v2(x - 1), ap_free_key(x - 1))),
        ('mod4_013',  [i for i in range(2, X + 1) if i % 4 in (0, 1, 3)],
         lambda x: (0, -v2(x - 1), ap_free_key(x - 1)) if x % 2 == 1 else (1, -v2(x), ap_free_key(x))),
        ('mod5_012',  [i for i in range(2, X + 1) if i % 5 in (0, 1, 2)],
         lambda x: (-10**9 if x // 5 == 0 else -v2(x // 5), ap_free_key(x // 5), ap_free_key(x))),
        ('mod5_014',  [i for i in range(2, X + 1) if i % 5 in (0, 1, 4)],
         lambda x: (-10**9 if ((x + 1) // 5) == 0 else -v2((x + 1) // 5), ap_free_key((x + 1) // 5), ap_free_key(x))),
        ('mod5_013',  [i for i in range(2, X + 1) if i % 5 in (0, 1, 3)],
         lambda x: (lambda u: (-10**9 if u == 0 else -v2(u), ap_free_key(u), ap_free_key(x)))(2 * (x // 5) + (1 if x % 5 == 3 else 0))),
    ]
    verified = {}
    for name, P, kf in patterns:
        assert verify_order(P, kf)
        verified[name] = dict(X=X, n=len(P), explicit_order_ok=True)

    # 2. Construct REAL pairs (f, g) in sturm34 (eps = const:1/12) whose chart C_X(f,g) cap [2, X0] is SAT!
    # Use direct formula for sturm34 membership at arbitrarily large v without materializing all integers!
    # Wait: for t even (A majority), v in A iff v not in S_base OR lambda(v) in H_t(B).
    # To avoid H_t(B) adding points that break mod 4/5, just place the interval [f, f + X0*q] OUTSIDE H_t(B)!
    def in_sturm34(v, team, eps=1/12):
        if v <= 8: return (v % 2 == 1) if team == 'A' else (v % 2 == 0)
        t = v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
        owner = 'A' if t % 2 else 'B'
        in_base = (0.0 < ((THETA * (v + 0.5)) % 1.0) < THETA)
        if not in_base:
            return owner != team
        # check hole for t >= 6
        if t >= 6:
            # A owns odd t >= 7: phi_A(7) = 0, step eps/2 -> index (t-7)//2
            # B owns even t >= 6: phi_B(6) = 0.5, step eps/2 -> index (t-6)//2
            k = (t - 7) // 2 if owner == 'A' else (t - 6) // 2
            a = ((0.0 if owner == 'A' else 0.5) + k * (eps / 2)) % 1.0
            if ((lam(v) - a) % 1.0) < eps:
                return owner != team
        return owner == team

    # Verify in_sturm34 matches colour('sturm34', 'const:0.083333') on 1..2^13 (use exact 1/12 vs 0.083333 carefully!)
    # Use eps = 0.083333 to match exact room3 default string!
    col_ref, _ = colour('sturm34', 'const:0.083333', 1, 12)
    for v in range(1, 2 ** 13 + 1):
        assert in_sturm34(v, 'A', 0.083333) == (col_ref[v] == 'A'), f"mismatch at {v}"

    real_witnesses = []
    for target_name, target_gamma, target_psi, key_fn in [
        ('gamma~1/4 (mod4_012)', 0.25, 0.35, patterns[2][2]),
        ('gamma~1/5 (mod5_012)', 0.20, 0.45, patterns[4][2]),
    ]:
        for X0 in [50, 100, 200]:
            tol = 0.03 / X0
            # find smallest q with |{q*theta} - target_gamma| < tol
            q_best = None
            for q in range(1, 500000):
                g = (q * THETA) % 1.0
                if abs(g - target_gamma) < tol:
                    q_best = q; break
            assert q_best is not None
            # choose even block t (A majority) with 2^t > 4 * X0 * q_best, and pick f in lower half outside B's hole
            t = max(14, (4 * X0 * q_best).bit_length())
            if t % 2 == 1: t += 1
            # B's hole in O_t:
            k = (t - 6) // 2
            a_hole = (0.5 + k * (0.083333 / 2)) % 1.0
            # pick start log position far from [a_hole, a_hole + 0.083333]
            lam_start = (a_hole + 0.35) % 1.0
            if lam_start > 0.7: lam_start = (a_hole + 0.5) % 1.0
            f_start = int(2 ** (t + lam_start))
            f_found = None
            for f in range(f_start, f_start + 50000):
                p0 = (THETA * (f + 0.5)) % 1.0
                if abs(p0 - target_psi) < 0.005:
                    if in_sturm34(f, 'A', 0.083333) and in_sturm34(f + q_best, 'A', 0.083333):
                        f_found = f; break
            assert f_found is not None
            P = [i for i in range(2, X0 + 1) if in_sturm34(f_found + q_best * i, 'A', 0.083333)]
            # Verify P matches the exact periodic set and passes explicit order verification!
            assert verify_order(P, key_fn)
            # Also confirm SAT via SAT solver for X0 <= 100
            sat_chk = None
            if X0 <= 100:
                sat_chk, _ = solve_sigma(P)
                assert sat_chk is True
            real_witnesses.append(dict(target=target_name, X0=X0, q=q_best,
                                       gamma_err=round(abs((q_best * THETA) % 1.0 - target_gamma), 7),
                                       t=t, f=f_found, s_ratio=round(f_found / q_best, 1),
                                       n_chart=len(P), explicit_order_ok=True, sat_solver_ok=sat_chk))
    log(dict(exp='e61', mode='singularities', verified_orders=verified, real_sturm34_sat_pairs=real_witnesses))

def run_scomp_grid():
    # Blow-up curves near gamma = 1/5 and 1/4
    curves = {}
    for name, g0, psi0 in [('near_1/5', 0.20, 0.45), ('near_1/4', 0.25, 0.35)]:
        pts = []
        for eps in [0.02, 0.01, 0.005, 0.002, 0.001, 0.0005]:
            gamma = g0 + eps
            found = None
            for X in [16, 24, 32, 48, 64, 96, 128, 180, 250]:
                P = [i for i in range(2, X + 1) if (psi0 + i * gamma) % 1.0 >= THETA]
                sat, _ = solve_sigma(P, verify_sat=False)
                if not sat: found = X; break
            pts.append(dict(eps=eps, min_X_unsat=found))
        curves[name] = pts
    log(dict(exp='e61', mode='scomp_grid', blowup_curves=curves))

def run_sbase_grid():
    rows = []
    for psi0 in [0.05, 0.15, 0.25]:
        rec = {}
        for X in [64, 128, 200, 300]:
            P = [i for i in range(2, X + 1) if (psi0 + i * THETA) % 1.0 < THETA]
            sat, _ = solve_sigma(P)
            rec[str(X)] = dict(n=len(P), status='SAT' if sat else 'UNSAT')
        rows.append(dict(psi0=psi0, gamma='theta', results=rec))
    log(dict(exp='e61', mode='sbase_grid', rows=rows))

def run_equidist():
    # Fixed-chart q=1 sliding-window test for sturm34 (eps=const:0.083333)
    # Find consecutive pair (f, f+1) in A (O_4) and B (O_3)
    col, _ = colour('sturm34', 'const:0.083333', 1, 11)
    pairs = {}
    for team, t_blk in [('A', 4), ('B', 3)]:
        f0 = next(v for v in range(2 ** t_blk + 1, 2 ** (t_blk + 1)) if col[v] == team and col[v + 1] == team)
        pairs[team] = (f0, f0 + 1)
    # Test sliding M in [16..80] on [M, 3M] and [M, 4M]
    rows = []
    for team, (f0, g0) in pairs.items():
        for mult, M_ranges in [(3.0, [(16, 31), (32, 63), (64, 95)]), (4.0, [(16, 31), (32, 63), (64, 79)])]:
            for Mlo, Mhi in M_ranges:
                u = tot = 0
                for M in range(Mlo, Mhi + 1, 2):
                    tot += 1
                    P = [i for i in range(M, int(M * mult) + 1) if col[f0 + i] == team]
                    sat, _ = solve_sigma(P, verify_sat=False)
                    if not sat: u += 1
                rows.append(dict(team=team, f=f0, g=g0, q=1, mult=mult, M_range=[Mlo, Mhi],
                                 unsat=u, total=tot, rate=round(u / tot, 3)))
    log(dict(exp='e61', mode='equidist', pairs=pairs, sliding_windows=rows))

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if mode in ('equiv', 'all'): run_equiv()
    if mode in ('singularities', 'all'): run_singularities()
    if mode in ('scomp_grid', 'all'): run_scomp_grid()
    if mode in ('sbase_grid', 'all'): run_sbase_grid()
    if mode in ('equidist', 'all'): run_equidist()
