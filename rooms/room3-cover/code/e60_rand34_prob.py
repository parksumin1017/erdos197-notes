"""e60: Round 17 probabilistic analysis of rand34 & bernalt (NOTES §23.1).
Modes:
  mixing  : exact 4x4 Markov transition powers P^q for the {3,4}-gap renewal process + deterministic hole anchor pair
            verification for rand34 (eps=const:1/12).
  bernalt : exact SAT (Cadical153 lazy, SAT models re-checked) UNSAT probability across 30 trials for:
            (a) stochastic-domination lower bound bernalt_dom (MinLo 0.285 / MajHi 0.713, 1/12 minority hole),
            (b) bernalt(0.262, 0.738) both alignments, (c) bern50, on [M, 3M] and [M, 4M].
  rand34  : actual rand34 (eps=const:0.083333, seeds 1..20) with deterministic hole anchor pair (f_X, f_X+50)
            and early pair (1,48)/(2,49), exact SAT UNSAT rate across h=10..13.
  mus     : exact rational kernel dimension of minimal gadgets (M=4..48) + MUS size/fraction of random UNSAT windows.
usage: python3 code/e60_rand34_prob.py [mixing|bernalt|rand34|mus|all]"""
import sys, os, json, math, random, time
from fractions import Fraction
from pysat.solvers import Cadical153

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'export'))
from theoremC import colour, lam

OUT = os.path.join(HERE, '..', 'data', 'e60_rand34_prob.jsonl')

def log(rec):
    s = json.dumps(rec)
    print(s, flush=True)
    with open(OUT, 'a') as f:
        f.write(s + '\n')

def solve_sigma(P, verify_sat=True):
    """Exact lazy-transitivity SAT decision for Sigma(P) (anchors 0,1 first)."""
    P = sorted(P); n = len(P)
    if n < 4: return True, 0
    idx = {x: i for i, x in enumerate(P)}; S = set(P)
    V = {}; cnt = 0
    for i in range(n):
        for j in range(i + 1, n):
            cnt += 1; V[(i, j)] = cnt
    def lt(i, j): return V[(i, j)] if i < j else -V[(j, i)]
    cl = []
    for x in P:
        for e in (0, 1):
            y = 2 * x - e
            if y in S and y != x:
                cl.append([lt(idx[y], idx[x])])
    for a in range(n):
        for c in range(a + 1, n):
            sm = P[a] + P[c]
            if sm % 2 == 0 and sm // 2 in S:
                b = idx[sm // 2]
                cl.append([-lt(a, b), -lt(b, c)])
                cl.append([-lt(c, b), -lt(b, a)])
    s = Cadical153(bootstrap_with=cl)
    for it in range(100000):
        if not s.solve(): return False, it
        m = set(l for l in s.get_model() if l > 0)
        bef = [[False] * n for _ in range(n)]
        out = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if V[(i, j)] in m: bef[i][j] = True; out[i] += 1
                else: bef[j][i] = True; out[j] += 1
        order = sorted(range(n), key=lambda i: -out[i])
        added = 0
        for p in range(n):
            for r in range(p + 1, n):
                i, j = order[p], order[r]
                if bef[j][i]:
                    for k in range(n):
                        if k != i and k != j and bef[i][k] and bef[k][j]:
                            s.add_clause([-lt(i, k), -lt(k, j), lt(i, j)])
                            s.add_clause([-lt(j, i), -lt(i, k), lt(j, k)])
                            s.add_clause([-lt(k, j), -lt(j, i), lt(k, i)])
                            added += 1; break
                    if added > 4 * n: break
            if added > 4 * n: break
        if added == 0:
            if verify_sat:
                pos = {P[i]: rk for rk, i in enumerate(order)}
                for x in P:
                    for e in (0, 1):
                        y = 2 * x - e
                        if y in S and y != x:
                            assert pos[y] < pos[x]
                for a in range(n):
                    for c in range(a + 1, n):
                        sm = P[a] + P[c]
                        if sm % 2 == 0 and sm // 2 in S:
                            pa, pb, pc = pos[P[a]], pos[sm // 2], pos[P[c]]
                            assert not (pa < pb < pc) and not (pc < pb < pa)
            return True, it
    raise RuntimeError('no convergence')

def run_mixing():
    P = [
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(1, 2), Fraction(0), Fraction(0), Fraction(1, 2)],
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
    ]
    def mm(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    M = [[Fraction(1 if i == j else 0) for j in range(4)] for i in range(4)]
    rows = {}
    for q in range(1, 61):
        M = mm(M, P)
        if q in (1, 2, 3, 5, 10, 20, 30, 40, 50, 60):
            vals = [float(M[s][0]) for s in range(4)]
            err = max(abs(M[s][0] - Fraction(2, 7)) for s in range(4))
            rows[str(q)] = dict(lo=round(min(vals), 6), hi=round(max(vals), 6), max_err=round(float(err), 8))
    # Verify deterministic hole anchor pairs at q=50 in O_10 (A majority) and O_11 (B majority)
    det_pairs = {}
    for team, t_blk in [('A', 10), ('B', 11)]:
        # check across 10 seeds that every integer in the other team's hole belongs to team
        col0, holes0 = colour('rand34', 'const:0.083333', 1, 12)
        own, a, e, _, _ = holes0[t_blk]
        assert own != team
        lo, hi = 2 ** t_blk + 1, 2 ** (t_blk + 1)
        H = [v for v in range(lo, hi + 1) if ((lam(v) - a) % 1.0) < e]
        for seed in range(1, 11):
            c, _ = colour('rand34', 'const:0.083333', seed, 12)
            assert all(c[v] == team for v in H)
        assert H[-1] - H[0] >= 50 and H[0] + 50 in set(H)
        det_pairs[team] = dict(block=t_blk, hole_len=len(H), f=H[0], g=H[0] + 50, q=50)
    log(dict(exp='e60', mode='mixing', renewal_Pq=rows, det_hole_pairs=det_pairs))

def run_bernalt():
    for mult, Ms in [(3.0, [16, 24, 32, 48]), (4.0, [16, 24, 32, 48])]:
        for M in Ms:
            trials = 30
            hi = int(M * mult)
            res = {}
            # (a) exact stochastic lower bound for rand34 (q=50) on MinLo [M,2M] (p=0.285 minus 1/12 hole) + MajHi (2M,mult*M] (p=0.713)
            # Worst-case hole placement in minority block: remove top 1/12 log-arc [2M*2^(-1/12), 2M]
            hole_lo = 2 * M * (2 ** (-1/12))
            for midx, (name, fn) in enumerate([
                ('dom_mM_hole', lambda x, rng: 0.0 if (hole_lo <= x <= 2 * M) else (0.285 if x <= 2 * M else 0.713)),
                ('bernalt_mM',  lambda x, rng: 0.262 if x <= 2 * M else 0.738),
                ('bernalt_Mm',  lambda x, rng: 0.738 if x <= 2 * M else 0.262),
                ('bern50',      lambda x, rng: 0.500),
            ]):
                rng = random.Random(1000 + int(mult * 100) + M * 10 + midx)
                u = 0; t0 = time.time()
                for _ in range(trials):
                    P = [x for x in range(M, hi + 1) if rng.random() < fn(x, rng)]
                    sat, _ = solve_sigma(P)
                    if not sat: u += 1
                res[name] = dict(unsat=u, trials=trials, rate=round(u / trials, 3), secs=round(time.time() - t0, 1))
            log(dict(exp='e60', mode='bernalt', mult=mult, M=M, **res))

def run_rand34():
    # Actual rand34 (eps=const:0.083333, 20 independent seeds) on deterministic hole pairs (f_X, f_X+50):
    # A: (1535, 1585) in H_10; B: (2170, 2220) in H_11; windows (2^h, 3*2^h] and (2^h, 4*2^h]
    col0, holes0 = colour('rand34', 'const:0.083333', 1, 13)
    for team, t_blk, configs in [
        ('A', 10, [(11, 3.0), (11, 4.0), (12, 3.0)]),
        ('B', 11, [(12, 3.0), (12, 3.5)]),
    ]:
        _, a, e, _, _ = holes0[t_blk]
        lo, hi = 2 ** t_blk + 1, 2 ** (t_blk + 1)
        H = [v for v in range(lo, hi + 1) if ((lam(v) - a) % 1.0) < e]
        f0, g0 = H[0], H[0] + 50
        for h, mult in configs:
            u = 0; trials = 20; ns = []; t0 = time.time()
            i_lo = max(2, (2 ** h - f0) // 50 + 1)
            i_hi = (int(mult * 2 ** h) - f0) // 50
            for seed in range(1, trials + 1):
                col, _ = colour('rand34', 'const:0.083333', seed, h + 2)
                assert col[f0] == team and col[g0] == team
                P = [i for i in range(i_lo, i_hi + 1) if col[f0 + 50 * i] == team]
                ns.append(len(P))
                sat, _ = solve_sigma(P)
                if not sat: u += 1
            log(dict(exp='e60', mode='rand34', team=team, f=f0, g=g0, q=50, h=h, mult=mult,
                     i_range=[i_lo, i_hi], avg_n=round(sum(ns) / len(ns), 1),
                     unsat=u, trials=trials, rate=round(u / trials, 3), secs=round(time.time() - t0, 1)))

def exact_rank(rows, n):
    M = [[Fraction(x) for x in r] for r in rows]
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = Fraction(1) / M[r][c]
        M[r] = [v * inv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][j] - f * M[r][j] for j in range(n)]
        r += 1
    return r

def ker_dim(g):
    g = sorted(g); n = len(g); idx = {x: i for i, x in enumerate(g)}; S = set(g)
    rows = []
    for x in g:
        for e in (0, 1):
            y = 2 * x - e
            if y in S and y != x:
                r = [0] * n; r[idx[y]] = 1; r[idx[x]] = -2; rows.append(r)
    for i, a in enumerate(g):
        for c in g[i + 1:]:
            if (a + c) % 2 == 0 and (a + c) // 2 in S:
                b = (a + c) // 2
                r = [0] * n; r[idx[a]] = 1; r[idx[c]] = 1; r[idx[b]] = -2; rows.append(r)
    rk = exact_rank(rows, n)
    return n, len(rows), rk, n - rk

def mus_lazy(P, seed=1):
    rng = random.Random(seed); cur = list(P); rng.shuffle(cur); i = 0
    while i < len(cur):
        tr = cur[:i] + cur[i + 1:]
        sat, _ = solve_sigma(tr, verify_sat=False)
        if not sat: cur = tr
        else: i += 1
    return sorted(cur)

def run_mus():
    min_gads = {
        4: [4, 5, 7, 9, 10, 13],
        8: [8, 10, 11, 15, 19, 20, 22, 30],
        12: [12, 15, 18, 23, 24, 30, 36, 45, 48],
        16: [18, 19, 21, 28, 35, 37, 38, 42, 49, 55, 63],
        24: [24, 27, 32, 36, 45, 48, 54, 63, 64, 72, 90, 96],
        32: [32, 33, 39, 45, 48, 51, 54, 57, 63, 64, 66, 75, 78, 93, 96],
        48: [54, 56, 60, 68, 81, 84, 90, 108, 112, 120, 132, 135, 150, 156, 162, 168, 180],
    }
    rig = {}
    for M, g in min_gads.items():
        sat, _ = solve_sigma(g, verify_sat=False)
        assert not sat
        n, rels, rk, kd = ker_dim(g)
        rig[str(M)] = dict(size=n, rels=rels, rank=rk, ker_dim=kd, ratio_log2=round(n / math.log2(M), 2))
    rand_mus = []
    for M in [24, 32, 48]:
        for name, plo, phi in [('bern50', 0.5, 0.5), ('bernalt_mM', 0.262, 0.738)]:
            rng = random.Random(7000 + M)
            found = []
            for t in range(40):
                P = [x for x in range(M, 3 * M + 1) if rng.random() < (plo if x <= 2 * M else phi)]
                sat, _ = solve_sigma(P, verify_sat=False)
                if not sat:
                    m = mus_lazy(P, seed=t + 1)
                    _, _, _, kd = ker_dim(m)
                    found.append(dict(n_W=len(P), n_MUS=len(m), frac=round(len(m) / len(P), 3), ker_dim=kd))
                    if len(found) >= 3: break
            rand_mus.append(dict(M=M, model=name, samples=found))
    log(dict(exp='e60', mode='mus', minimal_gadgets=rig, random_window_mus=rand_mus))

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if mode in ('mixing', 'all'): run_mixing()
    if mode in ('bernalt', 'all'): run_bernalt()
    if mode in ('rand34', 'all'): run_rand34()
    if mode in ('mus', 'all'): run_mus()
