"""lemma_check.py -- randomized + adversarial check of Lemma GP (giant payment).

Setting: blocks B_{i-1}, B_i, B_{i+1} (sizes N/2, N, 2N with N = |B_i|), alternating
ownership: T is minority (gap >= 3) in B_i, the other team S is minority (gap >= 3)
in B_{i-1} and B_{i+1}; block floor: minority >= ceil(|B|/4).
Claim: nu(G_T) >= min(|Y|, N/6 - 1) with Y = T ∩ B_i ∩ [5N/4 + 2, 2N] (coordinates
B_i = (N, 2N]); and |Y| >= N/6 - 1 from the floor.  Hence payment >= N/6 - 1.
"""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import random, sys
sys.path.insert(0, _ROOT)
from hgraph import max_matching


def rand_sparse(lo, hi, k, rng, bias=None):
    """random subset of (lo, hi] with gaps >= 3 and exactly k elements (if possible)."""
    L = hi - lo
    # choose k positions among L - 2(k-1) slots then spread
    slots = L - 2 * (k - 1)
    if slots < k:
        return None
    if bias == "low":
        pos = sorted(range(k))
    elif bias == "high":
        pos = sorted(range(slots - k, slots))
    else:
        pos = sorted(rng.sample(range(slots), k))
    return [lo + 1 + p + 2 * j for j, p in enumerate(pos)]


def check(N, rng, bias=None, extra=0):
    lo0, lo1, lo2, hi2 = N // 2, N, 2 * N, 4 * N
    kS0 = -(-(N // 2) // 4) + rng.randint(0, extra)
    kT = -(-N // 4) + rng.randint(0, extra)
    kS2 = -(-(2 * N) // 4) + rng.randint(0, extra)
    S0 = rand_sparse(lo0, lo1, kS0, rng); T1 = rand_sparse(lo1, lo2, kT, rng, bias)
    S2 = rand_sparse(lo2, hi2, kS2, rng)
    if None in (S0, T1, S2):
        return None
    S0, S2, T1 = set(S0), set(S2), set(T1)
    T0 = [u for u in range(lo0 + 1, lo1 + 1) if u not in S0]
    T2 = set(v for v in range(lo2 + 1, hi2 + 1) if v not in S2)
    adj = {u: [y for y in T1 if lo2 < 2 * y - u <= hi2 and (2 * y - u) in T2] for u in T0}
    nu = max_matching(adj)
    Y = [y for y in T1 if y >= 5 * N / 4 + 2]
    bound = min(len(Y), N / 6 - 1)
    return nu, len(Y), bound, nu >= bound, len(Y) >= N / 6 - 1


if __name__ == "__main__":
    rng = random.Random(197)
    bad = 0; tot = 0; minratio = 9
    for N in (16, 24, 32, 48, 64, 96, 128, 256):
        for trial in range(300):
            bias = rng.choice([None, None, "low", "high"])
            r = check(N, rng, bias, extra=N // 12)
            if r is None:
                continue
            tot += 1
            nu, y, b, ok1, ok2 = r
            minratio = min(minratio, nu / N)
            if not (ok1 and ok2):
                bad += 1
                print("FAIL", N, bias, r)
    print(f"checked {tot}, failures {bad}, min nu/N = {minratio:.3f} (claim >= 1/6 - 1/N)")
