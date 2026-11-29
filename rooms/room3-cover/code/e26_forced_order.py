"""e26: do prefix-forced bridge orders clash with AP-freeness?  (sound propagation; a contradiction = kill certificate)

Team X, prefix Π = X ∩ [1, Pmax] assumed placed before every window value (true for all but finitely many values in any
omega-order).  Seed relations (bridges): for x in the window W = X ∩ (2^a, 2^b] and z ∈ Π with y = 2x − z ∈ W:  y ≺ x.
Propagation rules, all sound for AP-free orders:
  (AP)  for an in-team AP (e, m, e') with middle m: e ≺ m ⇒ e' ≺ m ;  m ≺ e ⇒ m ≺ e'     (the middle is first or last)
  (TR)  transitivity of ≺ (bitset closure on the window)
Contradiction = some pair forced both ways (a cycle).  Reports oriented-pair counts and the verdict.
usage: python3 e26_forced_order.py mode kappa Pmax K a b seed team [prefix]
  prefix: 'small' (default: Π = X ∩ [1, Pmax]) or 'abj' (SOUNDNESS CONTROL: X ∩ [1, 2^b] ordered by the
          Ardal–Brown–Jungić 3-AP-free order; Π = its first Pmax elements; window = the rest — a real AP-free order
          satisfying every assumption exists, so no contradiction may be reported)"""
import sys, json, os, random, math
mode, kappa, Pmax, K, a, b, seed, team = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
prefix = sys.argv[9] if len(sys.argv) > 9 else 'small'
N = 2 ** K; rng = random.Random(seed)
def lam(x): return math.log2(x) % 1.0
col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}
phi = {'A': 0.0, 'B': 0.5}
if mode.startswith('witness:'):
    d = json.load(open(mode.split(':', 1)[1])); Aset = set(d['A']); K = d['hor'].bit_length() - 1
    col = {v: ('A' if v in Aset else 'B') for v in range(1, d['hor'] + 1)}
elif mode == 'rot4':
    col = {}
    for v in range(1, 2 ** K + 1):
        t = v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
        q = min(3, (4 * (v - 2 ** t - 1)) // (2 ** t)) if t >= 2 else 0
        col[v] = 'A' if (q - t) % 4 in (0, 1) else 'B'
for t in (range(3, K) if not (mode.startswith('witness:') or mode == 'rot4') else []):
    owner = 'A' if t % 2 else 'B'; other = 'B' if owner == 'A' else 'A'
    lo, hi = 2 ** t + 1, 2 ** (t + 1)
    if os.environ.get('BASE') == 'det34':
        S = {v for v in range(lo, hi + 1) if v % 7 in (t % 7, (t + 3) % 7)}     # gaps 3,4,3,4,... density 2/7, block phase t mod 7
    else:
        S = set(); x = lo + rng.randrange(3)
        while x <= hi:
            S.add(x); x += rng.choice([3, 4, 5])
    if mode != 'none' and t >= 6:
        eps = min(0.9, kappa / t) if mode == 'sweep' else 0.25
        aa = phi[owner] if mode == 'sweep' else 0.3
        S = {v for v in S if ((lam(v) - aa) % 1.0) >= eps}
        if mode == 'sweep': phi[owner] = (phi[owner] + eps / 2) % 1.0
    for v in range(lo, hi + 1): col[v] = owner if v in S else other
if prefix == 'small':
    Pi = [z for z in range(1, Pmax + 1) if col[z] == team]
    W = [v for v in range(2 ** a + 1, 2 ** b + 1) if col[v] == team]
    if os.environ.get('ARC'):
        a0, wd = map(float, os.environ['ARC'].split(','))
        W = [v for v in W if ((math.log2(v) % 1.0) - a0) % 1.0 < wd]
else:
    import functools
    def rho(u, q):
        r = u % (1 << q); out = 0
        for _ in range(q): out = (out << 1) | (r & 1); r >>= 1
        return out
    def cmp(u, v):
        if u == v: return 0
        d = abs(v - u); q = 1 + ((d & -d).bit_length() - 1)
        return -1 if rho(u, q) < rho(v, q) else 1
    allv = sorted([v for v in range(1, 2 ** b + 1) if col[v] == team], key=functools.cmp_to_key(cmp))
    # check the ABJ order really is 3-AP-free on this set (sanity)
    pos = {v: i for i, v in enumerate(allv)}; S_ = set(allv)
    bad = sum(1 for x in allv for y in allv if y > x and (2 * y - x) in S_ and (pos[x] < pos[y] < pos[2 * y - x] or pos[x] > pos[y] > pos[2 * y - x]))
    assert bad == 0, bad
    Pi = allv[:Pmax]; W = sorted(allv[Pmax:])
idx = {v: i for i, v in enumerate(W)}; n = len(W); Wset = set(W)
before = [0] * n     # before[i] bitset: j with W[j] ≺ W[i]   (predecessors)
after = [0] * n      # after[i]: j with W[i] ≺ W[j]
work = []
reason = {}
cur_reason = [None]
def orient(p, q):    # p ≺ q (values)
    i, j = idx[p], idx[q]
    if (before[i] >> j) & 1: return 'contra'   # q ≺ p already
    if (before[j] >> i) & 1: return 'old'
    before[j] |= 1 << i; after[i] |= 1 << j; work.append((p, q)); reason[(p, q)] = cur_reason[0]; return 'new'
contra = None; seeds = 0
for x in W:
    for z in Pi:
        y = 2 * x - z
        if y in Wset and y != x and (prefix == 'small' or z < x):
            seeds += 1
            cur_reason[0] = ('bridge', z)
            if orient(y, x) == 'contra': contra = ('seed', y, x)
def ap_consequences(p, q):
    # p ≺ q.  Roles: (endpoint p, middle q): other endpoint 2q - p ⇒ (2q-p) ≺ q
    #                (middle p, endpoint q): other endpoint 2p - q ⇒ p ≺ (2p - q)
    out = []
    e2 = 2 * q - p
    if e2 in Wset and e2 != q: out.append((e2, q))
    e2 = 2 * p - q
    if e2 in Wset and e2 != p: out.append((p, e2))
    return out
rounds = 0; total_new = seeds
while contra is None:
    rounds += 1
    # AP propagation to fixpoint
    while work and contra is None:
        p, q = work.pop()
        for (r, s) in ap_consequences(p, q):
            cur_reason[0] = ('AP', p, q)
            res = orient(r, s)
            if res == 'contra': contra = ('AP', r, s, 'from', p, q); break
            if res == 'new': total_new += 1
    if contra: break
    # transitivity: for each i, add before[i] |= before[j] for j in before[i] (one sweep), record new pairs
    changed = 0
    for i in range(n):
        acc = before[i]; m = acc
        while m:
            low = m & -m; j = low.bit_length() - 1; m ^= low
            acc |= before[j]
        new = acc & ~before[i]
        if new:
            if (after[i] & new):
                contra = ('TR', W[i]); break
            mm = new
            while mm:
                low = mm & -mm; j = low.bit_length() - 1; mm ^= low
                before[i] |= low; after[j] |= 1 << i; work.append((W[j], W[i])); changed += 1
                reason[(W[j], W[i])] = ('TR',)
    total_new += changed
    if contra or (changed == 0 and not work) or rounds > 30: break
oriented = sum(bin(x).count('1') for x in before)
cert = None
if contra and contra[0] == 'AP' and os.environ.get('CERT') == '1':
    # backtrack the derivation of both orientations (r ≺ s new attempt and the existing s ≺ r), stop at TR (report count)
    _, r_, s_, _, p_, q_ = contra
    def back(pair, depth=0, seen=None):
        if seen is None: seen = set()
        if pair in seen or depth > 60: return []
        seen.add(pair); rs = reason.get(pair)
        if rs is None: return [('?', pair)]
        if rs[0] == 'bridge': return [('bridge', pair, rs[1])]
        if rs[0] == 'TR': return [('TR', pair)]
        return [('AP', pair, (rs[1], rs[2]))] + back((rs[1], rs[2]), depth + 1, seen)
    chain1 = back((p_, q_)); chain2 = back((s_, r_))
    vals = set()
    for c in chain1 + chain2:
        vals |= set(c[1])
    cert = dict(new=(r_, s_), from_=(p_, q_), existing=(s_, r_), chain_from=chain1[:25], chain_existing=chain2[:25],
                len=(len(chain1), len(chain2)), n_TR=sum(1 for c in chain1 + chain2 if c[0] == 'TR'),
                span=(min(vals), max(vals)) if vals else None)
row = dict(exp='e26', base=os.environ.get('BASE', 'rand345'), arc=os.environ.get('ARC'), prefix=prefix, mode=mode, kappa=kappa, Pmax=Pmax, K=K, window=[a, b], team=team, seed=seed, n_window=n,
           seed_bridges=seeds, oriented_pairs=oriented, rounds=rounds, contradiction=contra, certificate=cert)
print(json.dumps(row))
os.makedirs('data', exist_ok=True); open('data/e26_forced_order.jsonl', 'a').write(json.dumps(row) + '\n')
