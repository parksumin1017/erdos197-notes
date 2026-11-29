"""Independent X-CAP / CENTRE-CAP check on chain witnesses.
Universe U = prefix + all encoded blocks.  Only centres v with 2v-1 <= max(U) are
evaluated (so (v,2v) and every reflection 2v-x lie inside U)."""
import json, sys
for l in open('../data/xcap_chain.jsonl'):
    r = json.loads(l)
    if r['verdict'] != 'SAT':
        continue
    Y = set(r['Yset']); top = r['N'] * 2 ** (r['L'] + r['free'])
    U = list(range(1, r['Z'] + 1)) + list(range(r['N'] + 1, top + 1))
    Us = set(U)
    teams = {'Y': Y & Us, 'X': Us - Y}
    pos = {T: {v: i for i, v in enumerate(r['orders'][T])} for T in 'YX'}
    Zc, P = {}, {}
    gl = 0
    for T in 'YX':
        S = teams[T]; p = pos[T]
        Zc[T] = []
        for v in S:
            if any(z not in Us for z in range(v + 1, 2 * v)):
                continue
            H = sum(1 for z in S if v < z < 2 * v and p[z] < p[v])
            Pv = [x for x in S if x < v and p[x] < p[v]]
            D = sum(1 for x in Pv if (2 * v - x) in S)
            gl += D > H
            if H == 0:
                Zc[T].append(v); P[(T, v)] = set(Pv)
    viol = tested = active = 0
    for v in Zc['Y']:
        for w in Zc['X']:
            tested += 1
            sh = 2 * (v - w)
            cand = [x for x in P[('Y', v)] if x - sh in P[('X', w)]]
            # 'active' = the shifted sets could overlap in range at all
            if P[('Y', v)] and P[('X', w)] and min(P[('Y', v)]) <= max(P[('X', w)]) + sh and max(P[('Y', v)]) >= min(P[('X', w)]) + sh:
                active += 1
            viol += bool(cand)
    print(json.dumps(dict(N=r['N'], L=r['L'], free=r['free'], rho=r['rho'], centresY=len(Zc['Y']), centresX=len(Zc['X']),
                          pairs_tested=tested, pairs_range_overlap=active, XCAP_viol=viol, GL_viol=gl)))
