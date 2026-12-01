#!/usr/bin/env python3
r"""e66 (Round 20, Claude): deterministic MP — uniform side vs structured side (NOTES §26).
rstar   : exact adversarial Ferrers parity-exception index r* (max over ALL 3-AP-free orders; e64's incremental
          Cadical + ITotalizer solver, witnesses re-verified) for subsets S of [1, L], L = 48..160:
            uniform deterministic : QR_P (quadratic residues mod P = 100003), Weyl2_0.5 / Weyl2_0.713 ({x^2 sqrt2} < c),
            random control        : Bern(0.5),
            Bohr (structured)     : Kron_half ({x phi} < 1/2), BohrHole0.2 ({x phi} not in [0, 0.2)),
            periodic (MP false)   : P5 = {x != 4 mod 5}.
          Also the uniformity statistics of S: max_{q<=12, r} |relative density in class r mod q - 1|, and
          max_theta |sum_{x in S} e(x theta) - p sum_{x<=L} e(x theta)| / L (theta on a 4L grid).
zp      : stability probe for odd cyclic groups: min over near-balanced cuts A of Z_m (|A| = (m-1)/2) of the number
          of ABBA/BAAB 4-APs (x, x+d, x+2d, x+3d), d != 0, normalised by m^2 (simulated annealing, several restarts;
          an upper bound for the minimum). Cuts considered: R43 says ABBA-free balanced cuts do not exist for p <= 37.
usage: python3 code/e66_uniform_mp.py [rstar|zp] [L list]"""
import cmath, json, math, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
DATA = os.path.join(os.path.dirname(HERE), 'data', 'e66_uniform_mp.jsonl')
def log(r):
    print(json.dumps(r), flush=True); open(DATA, 'a').write(json.dumps(r) + '\n')
PHI = (math.sqrt(5) - 1) / 2; SQ2 = math.sqrt(2)
P = 100003
def legendre(x): return pow(x, (P - 1) // 2, P) == 1
FAM = [
    ('QR_P', lambda L: [x for x in range(1, L + 1) if legendre(x)]),
    ('Weyl2_0.5', lambda L: [x for x in range(1, L + 1) if (x * x * SQ2) % 1.0 < 0.5]),
    ('Weyl2_0.713', lambda L: [x for x in range(1, L + 1) if (x * x * SQ2) % 1.0 < 0.713]),
    ('Bern(0.5)', lambda L: [x for x in range(1, L + 1) if random.Random(66000 + L * 7 + x).random() < 0.5]),
    ('Kron_half', lambda L: [x for x in range(1, L + 1) if (x * PHI) % 1.0 < 0.5]),
    ('BohrHole0.2', lambda L: [x for x in range(1, L + 1) if (x * PHI) % 1.0 >= 0.2]),
    ('P5', lambda L: [x for x in range(1, L + 1) if x % 5 != 4]),
]
def unif_stats(S, L):
    p = len(S) / L; Ss = set(S)
    res = 0.0
    for q in range(2, 13):
        for r in range(q):
            cls = [x for x in range(1, L + 1) if x % q == r]
            if cls: res = max(res, abs(sum(1 for x in cls if x in Ss) / len(cls) / p - 1))
    four = 0.0
    for j in range(1, 4 * L):
        th = j / (4 * L)
        if abs(th - round(th)) < 1 / L: continue        # skip the trivial peak at theta ~ 0
        z = sum(cmath.exp(2j * math.pi * x * th) for x in S) - p * sum(cmath.exp(2j * math.pi * x * th) for x in range(1, L + 1))
        four = max(four, abs(z) / L)
    return round(p, 4), round(res, 4), round(four, 4)
def run_rstar(Ls):
    from e64_cut_stability import exact_r_star_incremental
    only = os.environ.get('E66_FAMS')            # optional comma list to run a subset of families
    for name, gen in FAM:
        if only and name not in only.split(','): continue
        for L in Ls:
            t0 = time.time(); W = gen(L)
            S_all = list(range(len(W))); S_int = [i for i, x in enumerate(W) if 0.2 * L <= x <= 0.8 * L]
            r_all = exact_r_star_incremental(W, S_all); r_int = exact_r_star_incremental(W, S_int)
            p, res, four = unif_stats(W, L)
            log(dict(exp='e66', mode='rstar', family=name, L=L, n=len(W), density=p, residue_dev_q_le_12=res,
                     fourier_bias=four, r_all=r_all, r_all_frac=round(r_all / len(W), 4), r_int=r_int,
                     r_int_frac=round(r_int / max(1, len(S_int)), 4), sec=round(time.time() - t0, 1)))
def abba_count(A, m):
    c = 0
    for x in range(m):
        for d in range(1, m):
            a0, a1, a2, a3 = A[x], A[(x + d) % m], A[(x + 2 * d) % m], A[(x + 3 * d) % m]
            if a0 == a3 and a1 == a2 and a0 != a1: c += 1
    return c
def run_zp(ms):
    for m in ms:
        best = None; t0 = time.time()
        for rs in range(4):
            rng = random.Random(6600 + m * 10 + rs)
            idx = list(range(m)); rng.shuffle(idx)
            A = [0] * m
            for i in idx[:(m - 1) // 2]: A[i] = 1
            cur = abba_count(A, m); T = 0.05 * m * m
            for it in range(4000 if m <= 61 else 1500):
                i = rng.choice([k for k in range(m) if A[k]]); j = rng.choice([k for k in range(m) if not A[k]])
                A[i], A[j] = 0, 1
                new = abba_count(A, m)
                if new <= cur or rng.random() < math.exp(-(new - cur) / max(T, 1e-9)): cur = new
                else: A[i], A[j] = 1, 0
                T *= 0.998
                if best is None or cur < best[0]: best = (cur, [k for k in range(m) if A[k]])
        par = [k for k in range(m) if k % 2 == 1][: (m - 1) // 2]
        Ap = [1 if k in set(par) else 0 for k in range(m)]
        interval = [1 if k < (m - 1) // 2 else 0 for k in range(m)]
        log(dict(exp='e66', mode='zp', m=m, min_abba_found=best[0], min_over_m2=round(best[0] / m / m, 4),
                 parity_like_cut=round(abba_count(Ap, m) / m / m, 4), interval_cut=round(abba_count(interval, m) / m / m, 4),
                 best_cut=best[1], sec=round(time.time() - t0, 1)))
if __name__ == '__main__':
    mode = sys.argv[1]
    args = [int(a) for a in sys.argv[2:]]
    if mode == 'rstar': run_rstar(args or [48, 64, 96, 128, 160])
    if mode == 'zp': run_zp(args or [15, 21, 31, 45, 61, 101])
