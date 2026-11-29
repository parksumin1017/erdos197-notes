"""R_k analysis on chain witnesses (data/chain.jsonl).
R_k(T) = values w in I_k cap T that are HIGH member of an inversion at beta_{k-1}
(some u in I_{k-1} cap T with w before u) AND LOW member at beta_k (some w' in I_{k+1} cap T
placed before w): the double-duty set.
Test: does the minority of I_{k+1} avoid / prefer the affine images 2R_k - z (z in the
prefix of the team owning that minority)?  Enrichment = P(minority | image) / P(minority).
"""
import json
rows = [json.loads(l) for l in open('../data/chain.jsonl') if json.loads(l)['verdict'] == 'SAT' and json.loads(l)['L'] >= 3]
for r in rows:
    N, L = r['N'], r['L']
    blocks = [list(range(N * 2 ** k + 1, N * 2 ** (k + 1) + 1)) for k in range(L)]
    pat = ['m' if k % 2 == 0 else 'M' for k in range(L)]
    minority = [set(m) for m in r['minority']]
    Yset = set(r['prefY'])
    for k, blk in enumerate(blocks):
        for v in blk:
            if (v in minority[k]) == (pat[k] == 'm'):
                Yset.add(v)
    out = []
    for T in 'YX':
        o = r['orders'][T]
        pos = {v: i for i, v in enumerate(o)}
        mem = (lambda v: v in Yset) if T == 'Y' else (lambda v: v not in Yset)
        pref = [z for z in range(1, r['Z'] + 1) if mem(z)]
        for k in range(1, L - 1):
            Tk = [v for v in blocks[k] if mem(v)]
            Tkm = [v for v in blocks[k - 1] if mem(v)]
            Tkp = [v for v in blocks[k + 1] if mem(v)]
            R = []
            for w in Tk:
                hi = any(pos[w] < pos[u] for u in Tkm)
                lo = any(pos[x] < pos[w] for x in Tkp)
                if hi and lo:
                    R.append(w)
            # minority of I_{k+1}
            mk = minority[k + 1]
            owner = 'Y' if pat[k + 1] == 'm' else 'X'
            memo = (lambda v: v in Yset) if owner == 'Y' else (lambda v: v not in Yset)
            zo = [z for z in range(1, r['Z'] + 1) if memo(z)]
            img = set(2 * w - z for w in R for z in zo) & set(blocks[k + 1])
            base = len(mk) / len(blocks[k + 1])
            hit = len(img & mk) / len(img) if img else float('nan')
            out.append(dict(T=T, k=k, T_in_Ik=len(Tk), R=len(R), R_frac=round(len(R) / max(1, len(Tk)), 3),
                            img_cover=round(len(img) / len(blocks[k + 1]), 3), minority_owner=owner,
                            p_min=round(base, 3), p_min_on_img=round(hit, 3),
                            enrich=round(hit / base, 3) if img and base else None))
    print(json.dumps(dict(N=N, L=L, rho=r['rho'])))
    for x in out:
        print('  ', json.dumps(x))
