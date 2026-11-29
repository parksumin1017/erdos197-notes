"""theoremC_gen.py -- Theorem C colourings (room 3 construction, ported read-only) + 4-block order test.

Generation logic ported from rooms/room3-cover/code/e22_sweep.py (sweep holes) and e26_forced_order.py
(BASE=det34); room 3's files are not modified.
  base   : minority of O_t = (2^t, 2^{t+1}] is {x : x mod 7 in {t mod 7, (t+3) mod 7}}; minority owner A <=> t odd;
           every other value of O_t goes to the majority team.  v <= 8: A iff v odd (as e22).
  holes  : per team phase phi[T]; in each own-minority block t >= hole_from, minority values x with
           (log2(x) mod 1 - phi[T]) mod 1 < eps are handed to the majority team; then phi[T] += eps/2.
           eps = 1/10 fixed (Theorem C hypothesis range) unless --room3 (eps = min(0.9, 6/t), OUTSIDE the
           hypothesis at the test heights -- comparison only).
Test: blocks B_i = (M 2^i, M 2^{i+1}] = O_{log2 M + i}, i < L.  Axis table per block, then patlib.order_check
(transitive order, 3-AP-free per team, existential WMD, single use).  Team labels are swapped when log2 M is
even so that block 0's minority is called A (order_check's convention "ABAB...").
usage: python3 theoremC_gen.py M L phiA [--room3] [--hole_from t] [--nomus]"""
import sys, os, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
DATA = (os.path.normpath(os.path.join(HERE, '..', 'data'))          # repo layout: code/ + data/
        if os.path.isdir(os.path.join(HERE, '..', 'data', 'witness')) else HERE)
LOGS = os.path.join(DATA, 'logs')


def colouring(K, phiA, eps_fn, hole_from=3):
    col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}
    phi = {'A': phiA % 1.0, 'B': (phiA + 0.5) % 1.0}
    holes = {}
    for t in range(3, K):
        owner = 'A' if t % 2 else 'B'; other = 'B' if owner == 'A' else 'A'
        lo, hi = 2 ** t + 1, 2 ** (t + 1)
        S = {v for v in range(lo, hi + 1) if v % 7 in (t % 7, (t + 3) % 7)}
        if t >= hole_from:
            eps = eps_fn(t); a = phi[owner]
            rem = {v for v in S if ((math.log2(v) % 1.0 - a) % 1.0) < eps}
            S -= rem
            holes[t] = dict(owner=owner, phi=round(a, 4), eps=round(eps, 4), removed=len(rem))
            phi[owner] = (phi[owner] + eps / 2) % 1.0
        for v in range(lo, hi + 1): col[v] = owner if v in S else other
    return col, holes


def axes(col, M, L, gap=3, mod=4):
    rows = []; ok_all = True
    for i in range(L):
        lo, hi = M * 2 ** i + 1, M * 2 ** (i + 1); t = int(math.log2(M)) + i
        owner = 'A' if t % 2 else 'B'
        S = [v for v in range(lo, hi + 1) if col[v] == owner]; n = hi - lo + 1
        alt = (i == 0) or (owner != rows[-1]['owner'])
        gaps = [b - a for a, b in zip(S, S[1:])]
        g_ok = (min(gaps) >= gap) if gaps else True
        dens = len(S) / n; d_ok = (math.ceil(n / 4) <= len(S) <= n // 2)
        if n >= 4 * mod:
            sp = all(len({col[v] for v in range(lo, hi + 1) if v % mod == r}) == 2 for r in range(mod))
        else:
            sp = None
        r = dict(block=i, t=t, owner=owner, size=n, minority=len(S), floor=math.ceil(n / 4), cap=n // 2,
                 density=round(dens, 4), alt=alt, gap_min=min(gaps) if gaps else None, gap_ok=g_ok, dens_ok=d_ok,
                 split4=sp)
        ok_all &= alt and g_ok and d_ok and (sp is not False)
        rows.append(r)
    return rows, ok_all


def main():
    a = sys.argv[1:]
    M, L, phiA = int(a[0]), int(a[1]), float(a[2])
    room3 = '--room3' in a; nomus = '--nomus' in a
    hf = int(a[a.index('--hole_from') + 1]) if '--hole_from' in a else 3
    eps_fn = (lambda t: min(0.9, 6.0 / t)) if room3 else (lambda t: 0.1)
    K = int(math.log2(M)) + L
    col, holes = colouring(K, phiA, eps_fn, hf)
    rows, ok = axes(col, M, L)
    for r in rows: print(r)
    print('all axes:', ok)
    win = {v: col[v] for v in range(M + 1, M * 2 ** L + 1)}
    if int(math.log2(M)) % 2 == 0:
        win = {v: ('B' if c == 'A' else 'A') for v, c in win.items()}
    res = None; dt = None
    if not nomus:
        import patlib
        t0 = time.time(); res = patlib.order_check(win, M, L); dt = round(time.time() - t0, 1)
        print('order_check:', 'SAT (counterexample candidate)' if res is None else 'UNSAT', dt, 's')
        if res is not None: print('MUS size', len(res['mus']), 'mixed' if res['mixed'] else 'single-team'); [print(' ', m) for m in res['mus']]
    row = dict(exp='theoremC', M=M, L=L, phiA=phiA, eps='min(0.9,6/t) [OUTSIDE HYPOTHESIS]' if room3 else '1/10',
               hole_from=hf, holes={str(k): v for k, v in holes.items() if k >= int(math.log2(M)) - 1},
               axes=rows, axes_ok=ok, result=None if nomus else ('SAT' if res is None else 'UNSAT'), secs=dt,
               mus=None if res is None else res['mus'], labels_swapped=int(math.log2(M)) % 2 == 0)
    os.makedirs(LOGS, exist_ok=True)
    with open(os.path.join(LOGS, 'theoremC.jsonl'), 'a') as f: f.write(json.dumps(row) + '\n')
    if res is None and not nomus:
        with open(os.path.join(LOGS, f'theoremC_SAT_M{M}_phi{phiA}.json'), 'w') as f: json.dump(dict(row, col=win), f)


if __name__ == '__main__':
    main()
