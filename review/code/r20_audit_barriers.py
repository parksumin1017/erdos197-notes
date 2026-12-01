"""r20_audit_barriers.py -- Round 20 (room-2 Claude, audit room): independent checks for review/AUDIT_R20_BARRIERS.md.
Decider: review/code/c2_decide.py (room 2's own encoder: order variables, every 3-AP of the set, 'early first' units with
the early set's internal order free, lazy transitivity; SAT orders are re-checked by check_order).
Sections (python3 review/code/r20_audit_barriers.py [section ...]):
  rat5      K3-Rat5: (i) the explicit 3-tier order of S(1/5) n [6, X] is AP-free with {1,2,5} first (no SAT solver),
            (ii) Sigma(S(1/5) n (M,4M], {1,2,5}) by SAT, (iii) the drift identity S(a_eps) n [1,4M] = S(1/5) n [1,4M]
  thm3      Theorem 3 (zero-defect periodic shift): consecutive anchors (AGY's test) vs same-residue anchors f = g (mod 2k)
  cor1b     Corollary 1b: winding-defect count at L = 1/2 and just above, and a 2-anchor SAT probe at L = 0.505
  r43       R43(2) AB^{m-1}A: SAT for m = 2..40; the doubling-cycle certificate for odd m; A_q cuts on [1, L]
  r43a      R43(1): A_q in Z_{2q}: G_A / G_B cycle lengths = ord_q(2), ABBA count, 7-point count on [1, 200]
  r42       R42: brute-force acyclic partitions of Z_m, m = 2..16, vs the 2-adic tree-cut description and N(m)
  agy2_sample  re-checks of earlier AGY-2 OK verdicts (R40 P5 order, B1 2-anchor SAT on S(phi))
Writes review/code/r20_audit_barriers_results.json."""
import sys, os, json, math, itertools, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c2_decide as D
OUT = os.path.join(HERE, 'r20_audit_barriers_results.json')
res = json.load(open(OUT)) if os.path.exists(OUT) else {}


def apfree_with_first(order, first):
    """order: list (positions); first: elements that must precede every element of order. Checks every monotone 3-AP
    among first+order where the first-set's own mutual order is irrelevant only if no AP has two first-set terms
    (checked separately by the caller)."""
    pos = {x: i for i, x in enumerate(order)}
    S = set(order)
    for x in order:
        for r in first:
            y = 2 * x - r
            if y in S and pos[y] > pos[x]: return False, ('anchor', r, x, y)
    for b in order:
        for d in range(1, b):
            a, c = b - d, b + d
            if a in S and c in S:
                if (pos[a] < pos[b] < pos[c]) or (pos[c] < pos[b] < pos[a]): return False, ('ap', a, b, c)
    return True, None


def v2(n):
    return (n & -n).bit_length() - 1 if n else 10 ** 9


def parity_split(xs):
    """recursive parity split AP-free order of a finite set of integers"""
    if len(xs) <= 2: return sorted(xs)
    lo = min(xs); ev = [x for x in xs if (x - lo) % 2 == 0]; od = [x for x in xs if (x - lo) % 2 == 1]
    if not od: return [lo + 2 * y for y in parity_split([(x - lo) // 2 for x in ev])]
    return parity_split(ev) + parity_split(od)


def sec_rat5():
    out = {}
    X = 2000; P = [x for x in range(6, X + 1) if x % 5 in (0, 1, 2)]
    def tier_order(js, kfun):
        xs = [x for x in P if x % 5 in js]
        groups = {}
        for x in xs: groups.setdefault(v2(kfun(x)), []).append(x)
        o = []
        for g in sorted(groups, reverse=True): o += parity_split(groups[g])
        return o
    order = tier_order((0,), lambda x: x // 5 - 1) + tier_order((2,), lambda x: x // 5) + tier_order((1,), lambda x: x // 5)
    ok, why = apfree_with_first(order, [1, 2, 5])
    two_first_aps = [(a, b, c) for a, b, c in itertools.permutations([1, 2, 5], 3) if 2 * b == a + c]
    extra = [(r1, r2, 2 * r2 - r1) for r1 in (1, 2, 5) for r2 in (1, 2, 5) if r1 != r2 and (2 * r2 - r1) in set(P)]
    out['explicit_order'] = dict(X=X, n=len(P), ok=ok, why=why, aps_inside_R=two_first_aps, aps_two_reflectors_one_P=extra)
    sat = {}
    for M in (8, 16, 32, 64, 100):
        W = [x for x in range(M + 1, 4 * M + 1) if x % 5 in (0, 1, 2)]
        r = D.decide(W, [1, 2, 5], return_order=True); v = r['verdict']
        if v == 'SAT': v += '/' + ('ok' if D.check_order(r['order'], [1, 2, 5], W)[0] else 'BAD')
        sat[M] = v
    out['sigma_window_SAT'] = sat
    drift = {}
    for eps in (1e-2, 1e-3, 1e-4):
        a = Fraction(1, 5) + Fraction(eps).limit_denominator(10 ** 9) * Fraction(14142135623730951, 10 ** 16)
        Xd = math.ceil(1 / (10 * math.sqrt(2) * eps)); bad = None
        for x in range(1, Xd):
            if ((x * a) % 1 < Fraction(1, 2)) != (x % 5 in (0, 1, 2)): bad = x; break
        first_diff = next(x for x in range(1, 10 * Xd + 10) if ((x * a) % 1 < Fraction(1, 2)) != (x % 5 in (0, 1, 2)))
        drift[eps] = dict(X_drift=Xd, agree_below=bad is None, first_difference=first_diff)
    out['drift'] = drift
    res['rat5'] = out; print('rat5', json.dumps(out, default=str))


def periodic(N, k, S, s):
    return {x: ('A' if ((x - 1) % (2 * k) if x <= S else (x - 1 + s) % (2 * k)) < k else 'B') for x in range(1, N + 1)}


def sec_thm3():
    out = []
    for k, s, anchors, Ms in [(8, 1, (1, 2), (80, 128)), (8, 1, (3, 19), (80, 100, 128, 160)), (8, 0, (1, 17), (40, 80, 128)),
                              (8, -1, (4, 20), (80, 128)), (12, 1, (5, 29), (80, 128))]:
        col = periodic(4 * max(Ms) + 4, k, 256, s)
        assert all(col[a] == 'A' for a in anchors), anchors
        for M in Ms:
            W = [x for x in range(M + 1, 4 * M + 1) if col[x] == 'A']
            r = D.decide(W, list(anchors), return_order=True); v = r['verdict']
            if v == 'SAT': v += '/' + ('ok' if D.check_order(r['order'], list(anchors), W)[0] else 'BAD')
            out.append(dict(k=k, s=s, anchors=anchors, same_residue=(anchors[1] - anchors[0]) % (2 * k) == 0, M=M, n=len(W), verdict=v))
            print('thm3', out[-1], flush=True)
    res['thm3'] = out


def sec_cor1b():
    out = {}
    phi = (5 ** 0.5 - 1) / 2
    for L in (0.5, 0.505, 0.51):
        X = [x for x in range(1, 1025) if (x * phi) % 1 < L]; Xs = set(X); u = {x: (x * phi) % 1 for x in X}
        defect = sum(1 for b in X for d in range(1, b) if b - d in Xs and b + d in Xs and abs(u[b - d] + u[b + d] - 2 * u[b]) >= 1 - 1e-12)
        out[L] = dict(defect_APs_upto_1024=defect)
    for L in (0.505,):
        X = {x for x in range(1, 4000) if (x * phi) % 1 < L}; f = min(X); g = min(x for x in X if x > f)
        probe = {}
        for M in (128, 256):
            W = [x for x in range(M + 1, 4 * M + 1) if x in X]
            probe[M] = D.decide(W, [f, g])['verdict']
        out['probe_L0.505'] = dict(anchors=(f, g), verdicts=probe)
    res['cor1b'] = out; print('cor1b', out)


def sec_r43():
    out = {}
    sand = {}
    for m in range(2, 41):
        r = D.decide(list(range(1, m)), [0, m], return_order=True); v = r['verdict']
        if v == 'SAT': v += '/' + ('ok' if D.check_order(r['order'], [0, m], list(range(1, m)))[0] else 'BAD')
        sand[m] = v
    out['sandwich'] = sand
    out['sandwich_matches_power_of_2'] = all((sand[m].startswith('SAT')) == (m & (m - 1) == 0) for m in sand)
    # certificate for odd m: f(j) = 2j mod m is a permutation of [1, m-1] and the endpoint rule forces f(j) < j
    cert = {}
    for m in range(3, 200, 2):
        f = {j: (2 * j) % m for j in range(1, m)}
        forced = all((f[j] == 2 * j and 2 * j <= m - 1) or (f[j] == 2 * j - m and f[j] >= 1) for j in range(1, m))
        cert[m] = forced and sorted(f.values()) == list(range(1, m))
    out['odd_doubling_certificate_all_ok'] = all(cert.values())
    cuts = {}
    for q in (5, 7, 11):
        Aq = lambda x: (x % 2 == 0 and x % (2 * q) != 0) or x % (2 * q) == q
        for L in (3 * q - 1, 3 * q):
            A = [x for x in range(1, L + 1) if Aq(x)]; B = [x for x in range(1, L + 1) if not Aq(x)]
            cuts[f'q{q}_L{L}'] = D.decide(B, A)['verdict']
    out['Aq_cuts'] = cuts
    res['r43'] = out; print('r43', json.dumps(out))


def sec_r43a():
    out = {}
    for q in (5, 7, 11, 13):
        m = 2 * q; RA = {x for x in range(m) if (x % 2 == 0 and x != 0) or x == q}
        GA = {y: [x for x in RA if x != y and (2 * y - x) % m not in RA] for y in RA}
        RB = set(range(m)) - RA
        GB = {x: [y for y in RB if y != x and (2 * y - x) % m in RA] for x in RB}
        def cyc_lengths(G):
            lens = set()
            for s in G:                       # simple cycles through s (graphs are tiny)
                stack = [(s, [s])]
                while stack:
                    v, path = stack.pop()
                    for w in G[v]:
                        if w == s: lens.add(len(path))
                        elif w not in path and w > s: stack.append((w, path + [w]))
            return sorted(lens)
        ordq = next(r for r in range(1, q) if pow(2, r, q) == 1)
        L = 200; A = lambda x: (x % 2 == 0 and x % m != 0) or x % m == q
        abba = sum(1 for x in range(1, L + 1) for d in range(1, L) if x + 3 * d <= L and
                   A(x) == A(x + 3 * d) and A(x + d) == A(x + 2 * d) and A(x) != A(x + d))
        out[q] = dict(ord_q_2=ordq, GA_cycle_lengths=cyc_lengths(GA), GB_cycle_lengths=cyc_lengths(GB), ABBA_BAAB_on_1_200=abba)
    res['r43a'] = out; print('r43a', out)


def sec_r42():
    out = {}
    def acyclic(m, RA):
        RB = [x for x in range(m) if x not in RA]; RAs = set(RA)
        GA = {y: [x for x in RA if x != y and (2 * y - x) % m not in RAs] for y in RA}
        GB = {x: [y for y in RB if y != x and (2 * y - x) % m in RAs] for x in RB}
        for G in (GA, GB):
            indeg = {v: 0 for v in G}
            for v in G:
                for w in G[v]: indeg[w] += 1
            st = [v for v in G if indeg[v] == 0]; seen = 0
            while st:
                v = st.pop(); seen += 1
                for w in G[v]:
                    indeg[w] -= 1
                    if indeg[w] == 0: st.append(w)
            if seen < len(G): return False
        return True
    def tree_cuts(k):                      # nontrivial 2-adic tree cuts of Z_{2^k} as frozensets R_A
        if k == 0: return set()
        n = 2 ** k; E = frozenset(range(0, n, 2)); O = frozenset(range(1, n, 2)); res_ = {E, O}
        for sub in tree_cuts(k - 1):
            for cls, emb in ((E, lambda y: 2 * y), (O, lambda y: 2 * y + 1)):
                other = O if cls is E else E
                part = frozenset(emb(y) for y in sub)
                res_.add(part); res_.add(part | other)
        return res_
    for m in range(2, 17):
        k = v2(m); found = set()
        for bits in range(1, 2 ** m - 1):
            RA = [x for x in range(m) if bits >> x & 1]
            if acyclic(m, RA): found.add(frozenset(RA))
        pred = {frozenset(x for x in range(m) if (x % 2 ** k) in t) for t in tree_cuts(k)}
        bal = sorted(sorted(s) for s in found if len(s) == m // 2) if m % 2 == 0 else []
        out[m] = dict(N=len(found), formula=2 * (4 ** k - 1) // 3, equals_tree_cuts=(found == pred), balanced=bal)
    res['r42'] = out; print('r42', {m: (v['N'], v['formula'], v['equals_tree_cuts'], len(v['balanced'])) for m, v in out.items()})


def sec_agy2_sample():
    """sample re-checks of earlier AGY-2 verdicts: R40 P5 order (OK claimed), B1 Theorem 1 (OK claimed)."""
    out = {}
    blk = {1: 0, 0: 1, 3: 2, 2: 3}                        # R40: P5 = {x != 4 mod 5}, block order 1 < 0 < 3 < 2
    for L in (200, 1000):
        P = [x for x in range(1, L + 1) if x % 5 != 4]
        order = []
        for r in (1, 0, 3, 2): order += parity_split([x for x in P if x % 5 == r])
        out[f'R40_P5_L{L}'] = apfree_with_first(order, [])[0]
    phi = (5 ** 0.5 - 1) / 2
    S = [x for x in range(1, 3000) if (x * phi) % 1 < 0.5]
    for anchors in ((S[0], S[1]), (S[0], S[5]), (S[2], S[9])):
        v = {}
        for M in (128, 256):
            W = [x for x in range(M + 1, 4 * M + 1) if (x * phi) % 1 < 0.5]
            r = D.decide(W, list(anchors), return_order=True)
            v[M] = r['verdict'] + ('/' + ('ok' if D.check_order(r['order'], list(anchors), W)[0] else 'BAD') if r['verdict'] == 'SAT' else '')
        out[f'B1_kron_invphi_{anchors}'] = v
    res['agy2_sample'] = out; print('agy2_sample', out)


if __name__ == '__main__':
    secs = sys.argv[1:] or ['rat5', 'thm3', 'cor1b', 'r43', 'r43a', 'r42', 'agy2_sample']
    for s in secs:
        t = time.time(); globals()['sec_' + s](); print(f'[{s}] {time.time() - t:.1f}s', flush=True)
        json.dump(res, open(OUT, 'w'), indent=1, default=str)
