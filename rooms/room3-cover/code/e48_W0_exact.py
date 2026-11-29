"""e48: exact (complete) SAT decision of Lemma W₀ instances and the W₀ ≡ ThFG equivalence (NOTES §18, docs §8).
exact_W0(N, T, holes): literal encoding — elements {0,1} ∪ V, V = (N,T] minus holes; variables x_ab ("a before b");
unit clauses 0 ≺ v, 1 ≺ v; for EVERY 3-AP (a,b,c) inside {0,1} ∪ V forbid a≺b≺c and c≺b≺a; EAGER transitivity
(all triples).  Complete: SAT ⟺ a valid order exists (the model is decoded and re-checked).
exact_fan(q, p, L, removed): ThFG(q,p;L) on [1,L] minus `removed`, fan units (2a+r) ≺ a, eager transitivity.
Room 1's sat_fan (rooms/room1-gapres/code/fan.py, read-only copy, lazy transitivity) is a third, independent check.
usage: python3 e48_W0_exact.py compare | thresholds | holes"""
import sys, os, json, math, itertools, time
from pysat.solvers import Cadical153
sys.path.insert(0, os.environ.get('ROOM1_CODE', '/tmp/room1'))   # read-only copy of room 1's fan.py:
# git show origin/room1-gapres:rooms/room1-gapres/code/fan.py > /tmp/room1/fan.py

def solve_order(E, units, aps):
    """E: list of elements; units: list of (a,b) meaning a ≺ b; aps: list of (a,b,c) 3-APs, b middle.
    Returns (sat, order or None)."""
    idx = {e: i for i, e in enumerate(E)}; n = len(E); V = {}
    def var(i, j): return V.setdefault((i, j), len(V) + 1)
    def lt(a, b):
        i, j = idx[a], idx[b]
        return var(i, j) if i < j else -var(j, i)
    cl = [[lt(a, b)] for (a, b) in units]
    for (a, b, c) in aps:
        cl.append([-lt(a, b), -lt(b, c)]); cl.append([-lt(c, b), -lt(b, a)])
    # complete (eager) transitivity: for every ordered triple a, b, c: a≺b ∧ b≺c ⇒ a≺c
    cl2 = [[-lt(a, b), -lt(b, c), lt(a, c)] for a, b, c in itertools.permutations(E, 3)]
    s = Cadical153(bootstrap_with=cl + cl2)
    sat = s.solve()
    if not sat: return False, None
    m = set(l for l in s.get_model() if l > 0)
    def before(a, b):
        i, j = idx[a], idx[b]
        return (V[(i, j)] in m) if i < j else (V[(j, i)] not in m)
    order = sorted(E, key=lambda a: sum(before(b, a) for b in E if b != a))
    pos = {a: k for k, a in enumerate(order)}
    assert all(pos[a] < pos[b] for (a, b) in units)
    assert all(not (pos[a] < pos[b] < pos[c]) and not (pos[c] < pos[b] < pos[a]) for (a, b, c) in aps)
    return True, order

def exact_W0(N, T, removed=frozenset()):
    V = [n for n in range(N + 1, T + 1) if n not in removed]
    E = [0, 1] + V; Es = set(E)
    units = [(z, v) for z in (0, 1) for v in V]
    aps = [(a, (a + c) // 2, c) for i, a in enumerate(sorted(E)) for c in sorted(E)[i + 1:] if (a + c) % 2 == 0 and (a + c) // 2 in Es]
    return solve_order(E, units, aps)[0]

def exact_fan(q, p, L, removed=frozenset()):
    O = [a for a in range(1, L + 1) if a not in removed]; Os = set(O)
    units = [(2 * a + r, a) for r in (q, p) for a in O if 2 * a + r in Os]
    aps = [(a, (a + c) // 2, c) for i, a in enumerate(O) for c in O[i + 1:] if (a + c) % 2 == 0 and (a + c) // 2 in Os]
    return solve_order(O, units, aps)[0]

def hole_set(N, alpha, w, region_top):
    return frozenset(n for n in range(N + 1, region_top + 1) if ((math.log2(n) % 1) - alpha) % 1 < w)

if __name__ == '__main__':
    mode = sys.argv[1]; out = []
    if mode == 'compare':
        from fan import sat_fan
        mism = 0; tot = 0
        for N in range(6, 17):
            for T in range(2 * N, int(3.4 * N) + 1):
                L = T - N
                a = exact_W0(N, T); b = exact_fan(N - 1, N, L); c = sat_fan(L, N - 1, N)
                tot += 1; mism += not (a == b == c)
                out.append(dict(exp='e48', mode=mode, N=N, T=T, W0_exact=a, fan_exact=b, room1_sat_fan=c))
        print(json.dumps(dict(compared=tot, mismatches=mism)))
    if mode == 'thresholds':
        for N in range(8, 33, 4):
            T = 2 * N
            while exact_W0(N, T): T += 1
            out.append(dict(exp='e48', mode=mode, N=N, Tmin_unsat=T, ratio=round(T / N, 4))); print(json.dumps(out[-1]), flush=True)
    if mode == 'holes':
        # holey W₀ vs holey ThFG under a = n − N, both exact; hole in n ≤ 2N + 6 with width w at a few starts
        mism = 0; tot = 0
        for N in (10, 12, 14, 16):
            for T in (int(2.6 * N), int(3.0 * N), int(3.4 * N)):
                for al in (0.1, 0.4, 0.7):
                    for w in (0.125, 0.25):
                        R = hole_set(N, al, w, 2 * N + 6)
                        a = exact_W0(N, T, R); b = exact_fan(N - 1, N, T - N, frozenset(n - N for n in R))
                        tot += 1; mism += a != b
                        out.append(dict(exp='e48', mode=mode, N=N, T=T, alpha=al, w=w, n_removed=len(R), W0=a, fan=b))
        print(json.dumps(dict(compared=tot, mismatches=mism)))
    open('data/e48_W0_exact.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
