"""lemma_lb.py -- randomized + adversarial check of Lemma LB (long doubling bridges for hidden points).

Octaves B_{i-j} = (N/2^j, N/2^{j-1}], j = 0..J (B_i = (N, 2N]), and B_{i+1} = (2N, 4N].
Team T is sparse (minority, gap >= g) in B_i, B_{i-2}, B_{i-4}, ... and dense in B_{i+1}, B_{i-1}, B_{i-3}, ...;
the other team S is the minority (gap >= g) in T's dense octaves.  Hidden points H = T ∩ (N, 5N/4].
Long bridge: (z, y, 2y-z), z in T, z <= N/2, y in H, 2y-z in T ∩ B_{i+1}.
Claim (g >= 6): nu(G_long) >= |H| - 3 ;  (g = 5): nu >= |H|/2 - 3.  Prints min over trials of nu - |H| etc."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import random, sys
sys.path.insert(0, _ROOT)
from hgraph import max_matching

def sparse_set(lo, hi, g, rng, dens, mode):
    """subset of (lo, hi] with gaps >= g; mode 'rand' / 'low' (packed at bottom) / 'max' (every g-th)"""
    pts = []; v = lo + 1 + rng.randint(0, g - 1)
    while v <= hi:
        if mode == "max" or rng.random() < dens:
            pts.append(v); v += g
        else:
            v += 1
    return pts

def trial(N, g, rng, J=None):
    if J is None: J = max(1, N.bit_length() - 3)
    T = set()
    # octaves below and B_i
    for j in range(J, -1, -1):
        lo, hi = N >> j, N >> (j - 1) if j > 0 else 2 * N
        if j == 0: lo, hi = N, 2 * N
        else: lo, hi = N // 2 ** j, N // 2 ** (j - 1)
        if j % 2 == 0:      # T sparse
            if j == 0:      # B_i: hidden points only in the bottom quarter
                T |= set(sparse_set(N, N + N // 4, g, rng, rng.choice([0.3, 0.7, 1.0]), rng.choice(["rand", "max"])))
            else:
                T |= set(sparse_set(lo, hi, g, rng, rng.random(), rng.choice(["rand", "max"])))
        else:               # T dense: S sparse
            S = set(sparse_set(lo, hi, g, rng, rng.random(), rng.choice(["rand", "max"])))
            T |= set(range(lo + 1, hi + 1)) - S
    S2 = set(sparse_set(2 * N, 4 * N, g, rng, rng.random(), rng.choice(["rand", "max"])))
    T2 = set(range(2 * N + 1, 4 * N + 1)) - S2
    H = sorted(y for y in T if N < y <= N + N // 4)
    Z = sorted(z for z in T if z <= N // 2)
    adj = {y: [z for z in Z if (2 * y - z) in T2] for y in H}
    # matching hidden points -> reflectors (adj keyed by left side)
    nu = max_matching(adj)
    return len(H), nu

if __name__ == "__main__":
    rng = random.Random(1971)
    for g in (4, 5, 6, 7, 8, 12):
        worst_diff, worst_ratio, n = 10**9, 9, 0
        for N in (512, 1024, 2048):
            for _ in range(40):
                h, nu = trial(N, g, rng)
                if h == 0: continue
                n += 1
                worst_diff = min(worst_diff, nu - h); worst_ratio = min(worst_ratio, nu / h)
        print(f"g={g:2d} trials={n} min(nu-|H|)={worst_diff}  min(nu/|H|)={worst_ratio:.3f}")
