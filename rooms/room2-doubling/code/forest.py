"""F-orbit forests in the alternating corner (colouring only; illustrates lem:orbit's content).

Team T: gap>=3 minority (density rho) on even octaves I_m = (N 2^m, N 2^{m+1}], majority on odd
octaves (complement = other team's gap>=3 minority, density rho).  Reflector menu F (fixed,
finite, subset of T).  Forest started at octave m0: S_{m0} = T cap I_{m0}; S_{m+1} = T cap
(2 S_m - F) cap I_{m+1}.  By lem:orbit + Koenig, a forest that never dies = an infinite
F-orbit inside T = T not permutable.

Adversary (greedy, sees all active forests): on T-minority octaves it places T's gap>=3 set
preferring positions OUTSIDE the union of active covers (to kill forests); on T-majority
octaves it places the other team's gap>=3 minority preferring positions INSIDE the covers
(to strip children).  Oldest-first: positions in the cover of the oldest live forest are
avoided first.  This is a heuristic adversary: forest survival under it does NOT prove
survival under every colouring.
"""
import sys, json
import numpy as np


RUNCAP = None


def runlen(chosen, i):
    n = 1; j = i - 3
    while j >= 0 and chosen[j]:
        n += 1; j -= 3
    j = i + 3
    while j < len(chosen) and chosen[j]:
        n += 1; j += 3
    return n


def gap3_pick(cands_priority, lo, hi, need):
    """gap>=3 subset of size >= need: process priority classes best-first; inside a class scan
    left-to-right (optimal packing for gap constraints); stop when need reached."""
    L = hi - lo + 1
    chosen = np.zeros(L, dtype=bool)
    cnt = 0
    for p in np.unique(cands_priority):
        idx = np.nonzero(cands_priority == p)[0]
        for i in idx:
            if cnt >= need:
                return chosen, cnt
            if not chosen[max(0, i - 2):i + 3].any() and (RUNCAP is None or runlen(chosen, i) <= RUNCAP):
                chosen[i] = True; cnt += 1
    # last resort: repack everything left-to-right ignoring priority (guarantees ceil(L/3))
    if cnt < need:
        chosen[:] = False; cnt = 0; i = 0; run = 0
        while i < L and cnt < need:
            chosen[i] = True; cnt += 1; run += 1
            if RUNCAP is not None and run >= RUNCAP:
                i += 4; run = 0
            else:
                i += 3
    return chosen, cnt


def run(N, K, rho, F, mstart):
    F = np.array(sorted(F))
    forests = {}          # m0 -> boolean survivor array over current octave
    log = []
    for m in range(K):
        lo, hi = N * 2 ** m + 1, N * 2 ** (m + 1)
        L = hi - lo + 1
        # covers for octave m from every live forest (survivors in octave m-1)
        covers = {}
        for m0, (plo, surv) in forests.items():
            xs = plo + np.nonzero(surv)[0]
            ch = (2 * xs[:, None] - F[None, :]).ravel()
            ch = ch[(ch >= lo) & (ch <= hi)] - lo
            c = np.zeros(L, dtype=bool); c[ch] = True
            covers[m0] = c
        # priority: rank by the age of the oldest forest whose cover contains the position
        ages = sorted(covers)
        pri = np.full(L, len(ages) + 1, dtype=float)
        for r, m0 in enumerate(ages):
            pri = np.where(covers[m0] & (pri > r), r, pri)
        need = int(np.ceil(rho * L))
        if m % 2 == 0:      # T minority: put T where covers are absent / youngest
            Tm, cnt = gap3_pick(-pri, lo, hi, need)
            row_fallback = cnt
        else:               # T majority: other team's minority goes onto oldest covers
            Xm, cnt = gap3_pick(pri, lo, hi, need)
            Tm = ~Xm
        newf = {}
        row = dict(m=m, own='m' if m % 2 == 0 else 'M', placed=int(cnt), need=need)
        mino = np.nonzero(Tm if m % 2 == 0 else ~Tm)[0]
        g = np.diff(mino)
        if len(g):
            # longest run of consecutive gap-3 steps -> segment [a,b] of a mod-3 class; ratio b/a
            best = 1.0; st = 0
            for i in range(len(g) + 1):
                if i == len(g) or g[i] != 3:
                    a, b = lo + mino[st], lo + mino[i]
                    best = max(best, b / a); st = i + 1
            row['maxseg_ratio'] = round(best, 3)
        row['gap3share'] = round(float((g == 3).mean()), 3) if len(g) else None
        alive = {}
        for m0 in ages:
            s = covers[m0] & Tm
            if s.any():
                newf[m0] = (lo, s); alive[m0] = round(float(s.sum()) / L, 3)
        if m >= mstart:
            newf[m] = (lo, Tm.copy()); alive[m] = round(float(Tm.sum()) / L, 3)
        forests = newf
        row['alive'] = alive
        log.append(row)
    return log


if __name__ == '__main__':
    N, K, rho = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    F = [int(x) for x in sys.argv[4].split(',')]
    mstart = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    if len(sys.argv) > 6:
        RUNCAP = int(sys.argv[6])
    log = run(N, K, rho, F, mstart)
    out = dict(N=N, K=K, rho=rho, F=F, runcap=RUNCAP, log=log)
    with open('../data/forest.jsonl', 'a') as f:
        f.write(json.dumps(out) + '\n')
    for r in log:
        al = r['alive']
        oldest = min(al) if al else None
        print(r['m'], r['own'], 'placed', r['placed'], '/', r['need'], '| live forests:', len(al),
              '| oldest start', oldest, 'frac', al.get(oldest) if al else None)
