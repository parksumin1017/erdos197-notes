"""Independent verifier for evade.py witnesses (exact forest reachability, all axes)."""
import json, sys
for l in open('../data/evadePF.jsonl'):
    r = json.loads(l)
    if r['verdict'] != 'SAT':
        continue
    N, K, rho, d, Z, R = r['N'], r['K'], r['rho'], r['d'], r['Z'], r['runcap']
    Y = set(r['Y']); maxv = N * 2 ** K
    team = {'Y': Y, 'X': set(range(1, maxv + 1)) - Y}
    octv = lambda m: range(N * 2 ** m + 1, N * 2 ** (m + 1) + 1)
    bad = []
    if not (Y & set(range(1, N + 1))) or not (team['X'] & set(range(1, N + 1))):
        bad.append('prefix')
    maxratio = 1.0
    for m in range(K):
        I = list(octv(m)); mino = team['Y'] if m % 2 == 0 else team['X']
        S = [v for v in I if v in mino]
        if any(b - a < 3 for a, b in zip(S, S[1:])): bad.append('gap%d' % m)
        if len(S) < rho * len(I) - 1e-9: bad.append('dens%d' % m)
        for mod in (4, 8):
            for c in range(mod):
                cl = [v for v in I if v % mod == c]
                if all(v in Y for v in cl) or not any(v in Y for v in cl): bad.append('hsplit%d' % m)
        Ss = set(S)
        for a in S:
            if a - 3 in Ss: continue
            b = a
            n = 1
            while b + 3 in Ss: b += 3; n += 1
            if R is not None and n > R: bad.append('run%d' % m)
            maxratio = max(maxratio, b / a)
    deaths = {}
    for T in 'YX':
        F = [f for f in range(1, Z + 1) if f in team[T]]
        for m0 in range(1, K - d):
            alive = set(v for v in octv(m0) if v in team[T]); front = sorted(alive); depth = None
            allv = set(alive)
            changed = True
            while front:
                nxt = []
                for y in front:
                    for f in F:
                        x = 2 * y - f
                        if x > y and x <= maxv and x in team[T] and x not in allv:
                            allv.add(x); nxt.append(x)
                front = nxt
            lastoct = max(m for m in range(K) if any(v in allv for v in octv(m)))
            deaths['%s%d' % (T, m0)] = lastoct - m0
            if any(v in allv for v in octv(m0 + d)): bad.append('alive %s m0=%d' % (T, m0))
    print(json.dumps(dict(N=N, K=K, rho=rho, d=d, Z=Z, runcap=R, ok=not bad, issues=bad[:5],
                          max_segment_ratio=round(maxratio, 3), last_alive_octave_offset=deaths)))
