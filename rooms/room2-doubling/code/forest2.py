"""Symmetric two-team F-orbit forests (alternating corner, colouring only).

Octave m: minority team = Y on even m, X on odd m (gap>=3, density rho); the other team is the
majority (complement).  Each team has its own menu (F_Y, F_X) and forests started at every
octave >= mstart.  Adversary for octave m places the minority set:
  primary   : avoid the minority team's OWN live covers (oldest first)  -> kills own forests
  secondary : among equal primary rank, prefer the majority team's covers -> strips its children
Runs-of-gap-3 cap optional.  Heuristic adversary: survival under it is not a proof.
"""
import sys, json
import numpy as np

RUNCAP = None


def runlen(ch, i):
    n = 1; j = i - 3
    while j >= 0 and ch[j]:
        n += 1; j -= 3
    j = i + 3
    while j < len(ch) and ch[j]:
        n += 1; j += 3
    return n


def pick(key, L, need):
    order = np.lexsort((key[1], key[0]))
    ch = np.zeros(L, dtype=bool); cnt = 0
    for i in order:
        if cnt >= need:
            break
        if not ch[max(0, i - 2):i + 3].any() and (RUNCAP is None or runlen(ch, i) <= RUNCAP):
            ch[i] = True; cnt += 1
    return ch, cnt


def covers_for(forests, F, lo, hi):
    L = hi - lo + 1
    cov = {}
    for m0, (plo, surv) in forests.items():
        xs = plo + np.nonzero(surv)[0]
        c = np.zeros(L, dtype=bool)
        if len(xs):
            ch = (2 * xs[:, None] - F[None, :]).ravel()
            ch = ch[(ch >= lo) & (ch <= hi)] - lo
            c[ch] = True
        cov[m0] = c
    return cov


def rank(cov, L):
    ages = sorted(cov)
    r = np.full(L, len(ages) + 1, dtype=float)
    for k, m0 in enumerate(ages):
        r = np.where(cov[m0] & (r > k), k, r)
    return r


def run(N, K, rho, FY, FX, mstart):
    F = {'Y': np.array(FY), 'X': np.array(FX)}
    forests = {'Y': {}, 'X': {}}
    log = []
    for m in range(K):
        lo, hi = N * 2 ** m + 1, N * 2 ** (m + 1)
        L = hi - lo + 1
        mino = 'Y' if m % 2 == 0 else 'X'
        majo = 'X' if mino == 'Y' else 'Y'
        cov = {T: covers_for(forests[T], F[T], lo, hi) for T in 'YX'}
        own = rank(cov[mino], L)          # small = in an old own cover -> avoid
        oth = rank(cov[majo], L)          # small = in an old majority cover -> prefer
        need = int(np.ceil(rho * L))
        S, cnt = pick((-own, oth), L, need)
        member = {mino: S, majo: ~S}
        row = dict(m=m, minority=mino, placed=int(cnt), need=need, alive={})
        for T in 'YX':
            newf = {}
            for m0, c in cov[T].items():
                s = c & member[T]
                if s.any():
                    newf[m0] = (lo, s)
            if m >= mstart:
                newf[m] = (lo, member[T].copy())
            forests[T] = newf
            row['alive'][T] = sorted(newf)
        log.append(row)
    return log


if __name__ == '__main__':
    N, K, rho = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    FY = [int(x) for x in sys.argv[4].split(',')]
    FX = [int(x) for x in sys.argv[5].split(',')]
    if len(sys.argv) > 6 and sys.argv[6] != 'none':
        RUNCAP = int(sys.argv[6])
    log = run(N, K, rho, FY, FX, 2)
    with open('../data/forest2.jsonl', 'a') as f:
        f.write(json.dumps(dict(N=N, K=K, rho=rho, FY=FY, FX=FX, runcap=RUNCAP, log=log)) + '\n')
    ok = all(r['placed'] >= r['need'] for r in log)
    oy = [min(r['alive']['Y']) for r in log[4:]]
    ox = [min(r['alive']['X']) for r in log[4:]]
    print('rho', rho, '|F|', len(FY), 'cap', RUNCAP, 'placed_ok', ok, '| oldest Y:', oy, '| oldest X:', ox)
