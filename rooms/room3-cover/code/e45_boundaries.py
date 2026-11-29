"""e45: boundaries of Lemma W (NOTES §17.4), few cases per question, h ≤ 11.
Q1 critical top: least T with (N, T] contradicting (Π′ given, no hole), reported as T/N.
Q2 hole in the UPPER half / two holes / max lower-half width: fraction of 20 starts that still contradict.
Q3 reflector pairs: difference d, size, parity.
usage: python3 e45_boundaries.py Q1|Q2|Q3"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e28_core import fast_contra
def lam(n): return math.log2(n) % 1
def window(N, T, holes=()):
    # holes: list of (half 'lo'|'hi', alpha, width)
    out = []
    for n in range(N + 1, T + 1):
        bad = False
        for (half, al, w) in holes:
            inlo = n <= 2 * N
            if (half == 'lo') == inlo and ((lam(n) - al) % 1) < w: bad = True
        if not bad: out.append(n)
    return out
def ctop(N, Pi, holes=()):
    lo, hi = 2 * N, 4 * N
    if not fast_contra(window(N, hi, holes), Pi, None, None): return None
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if fast_contra(window(N, mid, holes), Pi, None, None): hi = mid
        else: lo = mid
    return hi
Q = sys.argv[1]; out = []
def rec(r):
    r['exp'] = 'e45'; r['Q'] = Q; out.append(r); print(json.dumps(r), flush=True)
if Q == 'Q1':
    for Pi in ([0, 1], [0, 2], [1, 2], [0, 3], [3, 4]):
        for h in (6, 8, 10, 11):
            for u in (1.0, 1.3):
                N = int(2 ** h * u); T = ctop(N, Pi)
                rec(dict(Pi=Pi, N=N, Tstar=T, ratio=round(T / N, 4) if T else None))
if Q == 'Q2':
    for N in (256, 1024):
        for Pi in ([0, 1], [0, 3]):
            for kind in ('hi', 'lo'):
                for w in (0.1, 0.2, 0.3, 0.4, 0.5):
                    ok = sum(fast_contra(window(N, 4 * N, [(kind, j / 20, w)]), Pi, None, None) for j in range(20))
                    rec(dict(N=N, Pi=Pi, hole=kind, width=w, contradict_of20=ok))
            for w in (0.1, 0.2):
                ok = sum(fast_contra(window(N, 4 * N, [('lo', j / 20, w), ('hi', ((j * 7) % 20) / 20, w)]), Pi, None, None) for j in range(20))
                rec(dict(N=N, Pi=Pi, hole='lo+hi', width=w, contradict_of20=ok))
                ok = sum(fast_contra(window(N, 4 * N, [('lo', j / 20, w), ('lo', (j / 20 + 0.5) % 1, w)]), Pi, None, None) for j in range(20))
                rec(dict(N=N, Pi=Pi, hole='lo+lo (antipodal)', width=w, contradict_of20=ok))
if Q == 'Q3':
    N = 1024
    for Pi in ([0, 5], [0, 7], [0, 8], [0, 16], [0, 31], [0, 64], [0, 128], [2, 4], [1, 3], [5, 9], [100, 101], [200, 203], [300, 301]):
        T = ctop(N, Pi)
        ok = sum(fast_contra(window(N, 4 * N, [('lo', j / 20, 0.1)]), Pi, None, None) for j in range(20))
        rec(dict(N=N, Pi=Pi, diff=Pi[1] - Pi[0], Tstar_ratio=round(T / N, 4) if T else None, hole01_contradict_of20=ok))
open('data/e45_boundaries.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
