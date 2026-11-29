"""Scan evade.py witnesses for Lopez Gadget P configurations (chart q = 3, any team, any class).

Corollary P in chart (a, a+3): a, a+3 in T (fixed early pair, any team pair below AMAX),
moving pair a+3c, a+3c+3 in T (c >= 8), and the complete chart interval
{a + 3i : 2c-1 <= i <= 3c+20} contained in T.  Infinitely many such c (for one anchor pair)
contradict permutability.  Reported per witness: configurations by team and by octave of the
interval's top.  (q = 1, 2, 6 charts also scanned for completeness.)
"""
import json
AMAX = 256
rows = [json.loads(l) for l in open('../data/evade.jsonl') if json.loads(l)['verdict'] == 'SAT']
for r in rows:
    N, K = r['N'], r['K']; Y = set(r['Y']); maxv = N * 2 ** K
    inT = {'Y': Y, 'X': set(range(1, maxv + 1)) - Y}
    res = {}
    for q in (1, 2, 3, 6):
        for T in 'YX':
            S = inT[T]
            cnt = {}
            for a in range(1, AMAX + 1):
                if a not in S or a + q not in S:
                    continue
                c = 8
                while a + q * (3 * c + 20) <= maxv:
                    if a + q * c in S and a + q * (c + 1) in S:
                        if all(a + q * i in S for i in range(2 * c - 1, 3 * c + 21)):
                            top = a + q * (3 * c + 20)
                            m = next(mm for mm in range(K) if top <= N * 2 ** (mm + 1))
                            cnt[m] = cnt.get(m, 0) + 1
                    c += 1
            if cnt:
                res['q%d_%s' % (q, T)] = dict(sorted(cnt.items()))
    print(json.dumps(dict(rho=r['rho'], d=r['d'], Z=r['Z'], runcap=r['runcap'], gadgetP_configs_by_octave=res)))
