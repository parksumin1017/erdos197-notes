"""e28: minimal contradiction cores for the bridge + AP + transitivity propagation (NOTES §16).

Rules (all sound in any omega-order of team X in which the finite set Π precedes the window values):
  seed  (bridge)  z ∈ Π, x, y = 2x − z in V                       ⇒  y ≺ x
  AP    in-team 3-AP (e, m, e') inside V, middle m:   e ≺ m ⇒ e' ≺ m ;   m ≺ e ⇒ m ≺ e'
  TR    p ≺ q, q ≺ r ⇒ p ≺ r
Contradiction: p ≺ q and q ≺ p.
Stage 1  element reduction: chunked deletion over the window values (fast bitset engine).
Stage 2  reflector reduction: drop elements of Π one by one.
Stage 3  constraint reduction: explicit list of seeds and APs on the reduced V, deletion one by one (exact engine).
Stage 4  explicit derivation with reasons for every pair (seed / AP / TR), printed as numbered steps.
usage: python3 e28_core.py base eps seed team a b Pmax [K]      (base det34|rand345, eps e.g. kappa/t:6)"""
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import colour

def fast_contra(V, Pi, col, team):
    """bitset propagation on value list V; returns True iff contradiction"""
    V = sorted(V); idx = {v: i for i, v in enumerate(V)}; n = len(V); Vs = set(V)
    before = [0] * n; after = [0] * n; work = []
    def orient(p, q):
        i, j = idx[p], idx[q]
        if (before[i] >> j) & 1: return 'c'
        if (before[j] >> i) & 1: return 'o'
        before[j] |= 1 << i; after[i] |= 1 << j; work.append((p, q)); return 'n'
    for x in V:
        for z in Pi:
            y = 2 * x - z
            if y in Vs and y != x and orient(y, x) == 'c': return True
    for _ in range(40):
        while work:
            p, q = work.pop()
            e2 = 2 * q - p
            if e2 in Vs and e2 != q and orient(e2, q) == 'c': return True
            e2 = 2 * p - q
            if e2 in Vs and e2 != p and orient(p, e2) == 'c': return True
        changed = 0
        for i in range(n):
            acc = before[i]; m = acc
            while m:
                low = m & -m; j = low.bit_length() - 1; m ^= low; acc |= before[j]
            new = acc & ~before[i]
            if new:
                if after[i] & new: return True
                mm = new
                while mm:
                    low = mm & -mm; j = low.bit_length() - 1; mm ^= low
                    before[i] |= low; after[j] |= 1 << i; work.append((V[j], V[i])); changed += 1
        if not changed and not work: return False
    return False

def explicit(V, seeds, aps, want_reasons=False):
    """exact small engine on explicit constraint lists. seeds: list of (y, x, z); aps: list of (e, m, e2)"""
    rel = {}; order = []
    def add(p, q, why):
        if (p, q) in rel: return None
        rel[(p, q)] = why; order.append((p, q))
        if (q, p) in rel: return (p, q)
        return None
    for (y, x, z) in seeds:
        c = add(y, x, ('seed', z))
        if c: return c, rel, order
    changed = True
    while changed:
        changed = False
        for (e, m, e2) in aps:
            for (a1, a2, b1, b2) in ((e, m, e2, m), (e2, m, e, m), (m, e, m, e2), (m, e2, m, e)):
                if (a1, a2) in rel and (b1, b2) not in rel:
                    c = add(b1, b2, ('AP', (e, m, e2), (a1, a2))); changed = True
                    if c: return c, rel, order
        pairs = list(rel)
        succ = {}
        for (p, q) in pairs: succ.setdefault(p, []).append(q)
        for (p, q) in pairs:
            for r in succ.get(q, []):
                if r != p and (p, r) not in rel:
                    c = add(p, r, ('TR', (p, q), (q, r))); changed = True
                    if c: return c, rel, order
                elif r == p:
                    pass
    for (p, q) in rel:
        if (q, p) in rel: return (p, q), rel, order
    return None, rel, order

def main():
    base, eps, seed, team, a, b, Pmax = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
    K = int(sys.argv[8]) if len(sys.argv) > 8 else b + 1
    col, holes = colour(base, eps, seed, K)
    Pi = [z for z in range(1, Pmax + 1) if col[z] == team]
    if os.environ.get('PI'):
        Pi = [int(z) for z in os.environ['PI'].split(',')]
        assert all(col[z] == team for z in Pi)
    W = [v for v in range(2 ** a + 1, 2 ** b + 1) if col[v] == team]
    t0 = time.time()
    assert fast_contra(W, Pi, col, team), 'no contradiction on the full window'
    runs = 1
    if os.environ.get('REFL_FIRST'):        # reflector reduction on the full window first (fewer reflectors, smaller cores)
        for z in list(Pi):
            trial = [w for w in Pi if w != z]
            runs += 1
            if trial and fast_contra(W, trial, col, team): Pi = trial
    V = list(W); chunk = max(1, len(V) // 2)
    while chunk >= 1:
        i = 0
        while i < len(V):
            trial = V[:i] + V[i + chunk:]
            runs += 1
            if fast_contra(trial, Pi, col, team): V = trial
            else: i += chunk
        if chunk == 1: break
        chunk = max(1, chunk // 2)
    # reflector reduction
    P = list(Pi)
    for z in list(P):
        trial = [w for w in P if w != z]
        runs += 1
        if trial and fast_contra(V, trial, col, team): P = trial
    # explicit constraint lists on V
    Vs = set(V)
    seeds = [(2 * x - z, x, z) for x in V for z in P if (2 * x - z) in Vs and 2 * x - z != x]
    aps = [(e, (e + e2) // 2, e2) for i, e in enumerate(sorted(V)) for e2 in sorted(V)[i + 1:] if (e + e2) % 2 == 0 and (e + e2) // 2 in Vs]
    c, _, _ = explicit(V, seeds, aps)
    exact_ok = c is not None
    if exact_ok:
        for lst in ('seeds', 'aps'):
            cur = list(seeds if lst == 'seeds' else aps)
            k = 0
            while k < len(cur):
                trial = cur[:k] + cur[k + 1:]
                s_, a_ = (trial, aps) if lst == 'seeds' else (seeds, trial)
                if explicit(V, s_, a_)[0] is not None:
                    cur = trial
                    if lst == 'seeds': seeds = cur
                    else: aps = cur
                else: k += 1
        c, rel, order = explicit(V, seeds, aps)
        # derivation: backtrack both directions
        need = []; seen = set()
        def back(pq):
            if pq in seen: return
            seen.add(pq); why = rel[pq]
            if why[0] == 'AP': back(why[2])
            elif why[0] == 'TR': back(why[1]); back(why[2])
            need.append((pq, why))
        back(c); back((c[1], c[0]))
        steps = [dict(pair=f'{p} ≺ {q}', why=(f'bridge z={w[1]} (y=2x−z: {p}=2·{q}−{w[1]})' if w[0] == 'seed' else
                                             f'AP {w[1]} middle {w[1][1]}, from {w[2][0]} ≺ {w[2][1]}' if w[0] == 'AP' else
                                             f'transitivity {w[1][0]}≺{w[1][1]}≺{w[2][1]}')) for (p, q), w in need]
    else:
        steps = None
    def blk(v): return v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
    used_vals = sorted(V)
    row = dict(exp='e28', pi_env=os.environ.get('PI'), base=base, eps=eps, seed=seed, team=team, window=[a, b], Pmax=Pmax, n_window=len(W),
               core_size=len(V), core_values=used_vals, core_blocks={str(t): sum(1 for v in V if blk(v) == t) for t in range(a, b + 1)},
               core_lambda=[round((__import__('math').log2(v)) % 1.0, 4) for v in used_vals],
               reflectors=P, exact_engine_confirms=exact_ok,
               n_seeds=len(seeds) if exact_ok else None, n_aps=len(aps) if exact_ok else None,
               seeds=seeds if exact_ok else None, aps=aps if exact_ok else None, derivation=steps,
               holes_in_window={str(t): dict(owner=holes[t][0], start=round(holes[t][1], 4), width=round(holes[t][2], 4)) for t in holes if a <= t <= b},
               runs=runs, secs=round(time.time() - t0, 1))
    print(json.dumps(row))
    os.makedirs('data', exist_ok=True); open('data/e28_core.jsonl', 'a').write(json.dumps(row) + '\n')

if __name__ == '__main__':
    main()
