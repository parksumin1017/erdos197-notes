"""Combined search (alpha)+(beta) with CP-SAT integer positions.

(beta) both teams admit monotone-3-AP-free orders with their prefix members first (general
       anchored gadgets of any shape avoided — the full finite order theory, PIN-Omega form);
(alpha) every F-forest (F = the team's own prefix members, i.e. T cap [1,Z]) started at octave
       m0 in STARTS dies within d octaves (forward implications: SAT => real death);
corner axes: alternating minority (Y on even octaves), gap>=3, density >= rho, HSPLIT mod 4/8
       (octaves >= HS), prefix: both colours, both parities in each team.
Order model: pos_T is a permutation; prefix positions [0, Z) (all prefix values first, which is
harmless for non-members); for each 3-AP (a<b<c) of the universe, Booleans l_ab <-> pos a < pos b
and l_bc <-> pos b < pos c, and (a,b,c all in T) -> l_ab XOR l_bc  (middle is first or last).
"""
import sys, json, time
from ortools.sat.python import cp_model


def build(N, K, rho, Z, d, starts, forests=True, hs=2):
    m = cp_model.CpModel()
    W = [v for k in range(K) for v in range(N * 2 ** k + 1, N * 2 ** (k + 1) + 1)]
    U = list(range(1, Z + 1)) + W
    n = len(U); Us = set(U)
    y = {v: m.NewBoolVar(f'y{v}') for v in U}
    mem = {'Y': lambda v: y[v], 'X': lambda v: y[v].Not()}
    octv = lambda k: list(range(N * 2 ** k + 1, N * 2 ** (k + 1) + 1))
    # prefix
    P = list(range(1, Z + 1))
    m.AddBoolOr([y[v] for v in P]); m.AddBoolOr([y[v].Not() for v in P])
    for par in (0, 1):
        zs = [z for z in P if z % 2 == par]
        m.AddBoolOr([y[z] for z in zs]); m.AddBoolOr([y[z].Not() for z in zs])
    # corner axes
    for k in range(K):
        I = octv(k); mino = mem['Y'] if k % 2 == 0 else mem['X']
        for v in I:
            for dd in (1, 2):
                if v + dd in I[-1:] or (v + dd <= I[-1]):
                    m.AddBoolOr([mino(v).Not(), mino(v + dd).Not()])
        m.Add(sum(mino(v) for v in I) >= int(-(-rho * len(I) // 1)))
        if k >= hs:
            for mod in (4, 8):
                for c in range(mod):
                    cl = [v for v in I if v % mod == c]
                    if len(cl) >= 2:
                        m.AddBoolOr([y[v] for v in cl]); m.AddBoolOr([y[v].Not() for v in cl])
    # (beta) orders
    for T in 'YX':
        pos = {v: m.NewIntVar(0, n - 1, f'p{T}{v}') for v in U}
        m.AddAllDifferent(list(pos.values()))
        for v in P:
            m.Add(pos[v] <= Z - 1)
        for v in W:
            m.Add(pos[v] >= Z)
        lt = {}

        def L(a, b):
            if (a, b) not in lt:
                x = m.NewBoolVar('')
                m.Add(pos[a] < pos[b]).OnlyEnforceIf(x)
                m.Add(pos[a] > pos[b]).OnlyEnforceIf(x.Not())
                lt[(a, b)] = x
            return lt[(a, b)]
        for b in U:
            for dd in range(1, b):
                a, c = b - dd, b + dd
                if a in Us and c in Us:
                    l1, l2 = L(a, b), L(b, c)
                    g = [mem[T](a).Not(), mem[T](b).Not(), mem[T](c).Not()]
                    m.AddBoolOr(g + [l1, l2])
                    m.AddBoolOr(g + [l1.Not(), l2.Not()])
    # (alpha) forests
    if forests:
        for T in 'YX':
            for m0 in starts:
                span = [v for k in range(m0, m0 + d + 1) for v in octv(k)]
                alive = {v: m.NewBoolVar('') for v in span}
                for v in octv(m0):
                    m.AddImplication(mem[T](v), alive[v])
                for yv in span:
                    for f in P:
                        x = 2 * yv - f
                        if x in alive and x > yv:
                            m.AddBoolOr([alive[yv].Not(), mem[T](f).Not(), mem[T](x).Not(), alive[x]])
                for v in octv(m0 + d):
                    m.Add(alive[v] == 0)
    return m, y, U


if __name__ == '__main__':
    N, K, rho, Z, d = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    starts = [int(x) for x in sys.argv[6].split(',')] if sys.argv[6] != 'none' else []
    tl = float(sys.argv[7])
    t0 = time.time()
    model, y, U = build(N, K, rho, Z, d, starts, forests=bool(starts))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 2
    st = s.Solve(model)
    name = s.StatusName(st)
    row = dict(N=N, K=K, rho=rho, Z=Z, d=d, starts=starts, status=name, secs=round(time.time() - t0, 1))
    if name in ('OPTIMAL', 'FEASIBLE'):
        row['Y'] = [v for v in U if s.Value(y[v])]
    print(json.dumps({k: v for k, v in row.items() if k != 'Y'}), flush=True)
    with open('../data/combo.jsonl', 'a') as f:
        f.write(json.dumps(row) + '\n')
