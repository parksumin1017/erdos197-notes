"""Coloring-only evader search for the (A)/(B) pincer (finite truncation of lem:orbit).

Values: prefix [1,N] (free colours, both teams present) and octaves I_m = (N 2^m, N 2^{m+1}], m < K.
Corner axes: minority alternates (Y on even m), minority gap>=3 with density >= rho; HSPLIT:
every class mod 4 and mod 8 bichromatic in every octave (proved necessary, Kasel Cor. HSPLIT).
(B)-avoidance: no run of more than R points in arithmetic progression with difference 3 inside
the minority (segment ratio -> 1).  Menu: the colouring's OWN T cap [1,Z] (PIN-Omega form).
Forests: for each team T and each start octave m0 in [1, K-1-d]: alive_x forced true on
T cap I_{m0}; alive_y & (f in T) & (2y-f in T) -> alive_{2y-f}.  Death: no alive value in
octave m0+d.  Forward implications only -> alive over-approximates true reachability, so a SAT
model really kills every listed forest within d octaves (sound for the evader side).
"""
import sys, json, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType


def build(N, K, rho, d, Z, R, hsplit=True):
    top = [0]

    def new():
        top[0] += 1
        return top[0]
    maxv = N * 2 ** K
    col = {v: new() for v in range(1, maxv + 1)}       # True = Y
    octv = lambda m: range(N * 2 ** m + 1, N * 2 ** (m + 1) + 1)
    cls = []
    mem = {'Y': lambda v: col[v], 'X': lambda v: -col[v]}
    # prefix: both teams present
    cls.append([col[v] for v in range(1, N + 1)]); cls.append([-col[v] for v in range(1, N + 1)])
    for par in (0, 1):
        zs = [z for z in range(1, Z + 1) if z % 2 == par]
        cls.append([col[z] for z in zs]); cls.append([-col[z] for z in zs])
    for m in range(K):
        I = list(octv(m))
        mino = mem['Y'] if m % 2 == 0 else mem['X']
        Is = set(I)
        for v in I:
            for dd in (1, 2):
                if v + dd in Is:
                    cls.append([-mino(v), -mino(v + dd)])
            if R is not None and v + 3 * R in Is:
                cls.append([-mino(v + 3 * j) for j in range(R + 1)])
        need = -(-int(rho * len(I) * 1000) // 1000)
        enc = CardEnc.atleast([mino(v) for v in I], bound=need, top_id=top[0], encoding=EncType.seqcounter)
        top[0] = max(top[0], enc.nv); cls += enc.clauses
        if hsplit and len(I) >= 32:
            for mod in (4, 8):
                for c in range(mod):
                    cl = [v for v in I if v % mod == c]
                    cls.append([col[v] for v in cl]); cls.append([-col[v] for v in cl])
    nfor = 0
    for T in 'YX':
        for m0 in range(1, K - d):
            alive = {}
            span = [v for m in range(m0, m0 + d + 1) for v in octv(m)]
            for v in span:
                alive[v] = new()
            for v in octv(m0):
                cls.append([-mem[T](v), alive[v]])
            for y in span:
                for f in range(1, Z + 1):
                    x = 2 * y - f
                    if x in alive and x > y:
                        cls.append([-alive[y], -mem[T](f), -mem[T](x), alive[x]])
            for v in octv(m0 + d):
                cls.append([-alive[v]])
            nfor += 1
    return cls, col, nfor


if __name__ == '__main__':
    N, K, rho, d, Z = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    R = None if sys.argv[6] == 'none' else int(sys.argv[6])
    t0 = time.time()
    cls, col, nfor = build(N, K, rho, d, Z, R)
    s = Cadical153(bootstrap_with=cls)
    ok = s.solve()
    row = dict(N=N, K=K, rho=rho, d=d, Z=Z, runcap=R, forests=nfor, verdict='SAT' if ok else 'UNSAT',
               secs=round(time.time() - t0, 1), ncls=len(cls))
    if ok:
        m = set(l for l in s.get_model() if l > 0)
        row['Y'] = [v for v in col if col[v] in m]
    print(json.dumps({k: v for k, v in row.items() if k != 'Y'}), flush=True)
    with open('../data/evade.jsonl', 'a') as f:
        f.write(json.dumps(row) + '\n')
