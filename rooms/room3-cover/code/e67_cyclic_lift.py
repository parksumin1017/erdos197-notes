#!/usr/bin/env python3
r"""e67 (Round 20, Claude): necessary condition for any uniform MP — the CYCLIC LIFT test (NOTES §26.2).
If T ⊆ Z_q (q odd) has a linear order with no monotone cyclic 3-AP (a, a+d, a+2d mod q, distinct), then the
periodic lift S = {x ∈ [1, L] : x mod q ∈ T} has a 3-AP-free order that is far from parity-split (contiguous
class blocks, each block both parities; inside a class use any 3-AP-free order of the quotients).  The lift is
ε-Fourier-uniform with ε = max_{a≠0} |Σ_{r∈T} e(ar/q)| / q.  So "uniform ⇒ MP" REQUIRES that no dense,
Fourier-uniform T ⊆ Z_q is cyclically orderable.
modes: random  — random T of density p in Z_q (q odd), exact SAT (eager transitivity): orderable or not;
       greedy  — for each q, search (random restarts + local moves) for an orderable T of maximal size,
                 report |T|/q and its Fourier bias;
       lift    — build the lift S for a found T and re-verify the lifted order on [1, L] with an exact checker.
usage: python3 code/e67_cyclic_lift.py random|greedy|lift"""
import cmath, itertools, json, math, os, random, sys, time
from pysat.solvers import Cadical153
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), 'data', 'e67_cyclic_lift.jsonl')
def log(r):
    print(json.dumps(r), flush=True); open(DATA, 'a').write(json.dumps(r) + '\n')
def cyc_aps(T, q):
    Ts = set(T); out = set()
    for a in T:
        for d in range(1, q):
            b, c = (a + d) % q, (a + 2 * d) % q
            if b in Ts and c in Ts and len({a, b, c}) == 3:
                out.add((min(a, c), b, max(a, c)))
    return out
def orderable(T, q, want_order=False):
    T = sorted(T); n = len(T); idx = {e: i for i, e in enumerate(T)}
    def lt(a, b):
        i, j = idx[a], idx[b]
        return (i * n + j + 1) if i < j else -(j * n + i + 1)
    s = Cadical153()
    for (a, b, c) in cyc_aps(T, q):
        s.add_clause([-lt(a, b), -lt(b, c)]); s.add_clause([-lt(c, b), -lt(b, a)])
    for a, b, c in itertools.permutations(T, 3):
        s.add_clause([-lt(a, b), -lt(b, c), lt(a, c)])
    ok = s.solve()
    if not ok or not want_order: return ok, None
    m = set(l for l in s.get_model() if l > 0)
    def before(a, b):
        i, j = idx[a], idx[b]
        return ((i * n + j + 1) in m) if i < j else ((j * n + i + 1) not in m)
    order = sorted(T, key=lambda a: sum(before(b, a) for b in T if b != a))
    return True, order
def bias(T, q):
    return max(abs(sum(cmath.exp(2j * math.pi * a * r / q) for r in T)) for a in range(1, q)) / q
def run_random():
    for q in (15, 21, 25, 27, 31, 35, 41):
        for p in (0.4, 0.5, 0.6, 0.7):
            ok = 0; n = 10; t0 = time.time()
            for s in range(n):
                rng = random.Random(6700 + q * 100 + int(p * 100) + s)
                T = [r for r in range(q) if rng.random() < p]
                ok += orderable(T, q)[0]
            log(dict(exp='e67', mode='random', q=q, p=p, trials=n, orderable=ok, sec=round(time.time() - t0, 1)))
def run_greedy():
    for q in (5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37):
        best = []
        for rs in range(12 if q <= 25 else 6):
            rng = random.Random(6710 + q * 37 + rs)
            T = []
            cand = list(range(q)); rng.shuffle(cand)
            for r in cand:                         # greedy add in random order
                if orderable(T + [r], q)[0]: T = T + [r]
            for _ in range(2 * q):                 # swap moves: drop one, try to add two
                if not T: break
                out = rng.choice(T); T2 = [x for x in T if x != out]
                added = [r for r in range(q) if r not in T2]
                rng.shuffle(added)
                for r in added:
                    if orderable(T2 + [r], q)[0]: T2 = T2 + [r]
                if len(T2) > len(T): T = T2
            if len(T) > len(best): best = sorted(T)
        _, order = orderable(best, q, want_order=True)
        log(dict(exp='e67', mode='greedy', q=q, max_found=len(best), density=round(len(best) / q, 4),
                 fourier_bias=round(bias(best, q), 4), T=best, order=order))
def run_lift():
    rows = [json.loads(l) for l in open(DATA) if '"greedy"' in l]
    for r in rows:
        q, T, order = r['q'], r['T'], r['order']
        if not order or q < 5: continue
        L = 30 * q
        S = [x for x in range(1, L + 1) if x % q in set(T)]
        rank = {c: i for i, c in enumerate(order)}
        def quot_key(x):            # inside a class: 3-AP-free order of quotients j by bit-reversal (v2 recursion)
            j = x // q; return int(format(j, '016b')[::-1], 2)
        lin = sorted(S, key=lambda x: (rank[x % q], quot_key(x)))
        pos = {x: i for i, x in enumerate(lin)}; Ss = set(S); bad = 0
        for a in S:
            for c in S:
                if c > a and (a + c) % 2 == 0 and (a + c) // 2 in Ss:
                    b = (a + c) // 2
                    if pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]: bad += 1
        ev = sum(1 for x in lin[: len(lin) // 2] if x % 2 == 0) / (len(lin) // 2)
        log(dict(exp='e67', mode='lift', q=q, L=L, n=len(S), density=round(len(S) / L, 4), monotone_3ap=bad,
                 even_fraction_first_half=round(ev, 4), lift_fourier_bias=r['fourier_bias']))
def run_scale():
    # does orderability of RANDOM dense T survive q -> infinity?  record Fourier bias of orderable ones
    for q in (41, 61, 83, 101, 131, 163, 199):
        for p in (0.25, 0.3, 0.35, 0.4, 0.45):
            ok = 0; n = 10; t0 = time.time(); biases = []
            for s in range(n):
                rng = random.Random(6800 + q * 100 + int(p * 100) + s)
                T = [r for r in range(q) if rng.random() < p]
                if orderable(T, q)[0]: ok += 1; biases.append(round(bias(T, q), 4))
            log(dict(exp='e67', mode='scale', q=q, p=p, trials=n, orderable=ok, biases=biases,
                     sec=round(time.time() - t0, 1)))
def run_arc():
    # Bohr arc T=[0,q/3): orderable (only genuine APs), exact check of lifted order + residue-class balance mod k<=12
    for q in (37, 41, 43):
        m = q // 3; T = list(range(m))
        ok, _ = orderable(T, q); arcorder = sorted(T, key=lambda r: int(format(r, '016b')[::-1], 2))   # bit-reversal = 3-AP-free order of [0,m)
        L = 40 * q; S = [x for x in range(1, L + 1) if x % q < m]
        rank = {c: i for i, c in enumerate(arcorder)}
        def qk(x):
            j = x // q; return int(format(j, '016b')[::-1], 2)
        lin = sorted(S, key=lambda x: (rank[x % q], qk(x)))
        pos = {x: i for i, x in enumerate(lin)}; Ss = set(S); bad = 0
        for a in S:
            for c in S:
                if c > a and (a + c) % 2 == 0 and (a + c) // 2 in Ss:
                    b = (a + c) // 2
                    if pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]: bad += 1
        dens = len(S) / L
        dev = max(abs(sum(1 for x in S if x % k == r) / (L / k) - dens) for k in range(2, 13) for r in range(k))
        half = len(lin) // 2
        ev = sum(1 for x in lin[:half] if x % 2 == 0) / half
        log(dict(exp='e67', mode='arc', q=q, L=L, n=len(S), density=round(dens, 4), sat_orderable=ok,
                 monotone_3ap=bad, max_residue_dev_k_le_12=round(dev, 4), even_frac_first_half=round(ev, 4),
                 fourier_bias=round(bias(T, q), 4)))
if __name__ == '__main__':
    {'scale': run_scale, 'arc': run_arc, 'random': run_random, 'greedy': run_greedy, 'lift': run_lift}[sys.argv[1]]()
