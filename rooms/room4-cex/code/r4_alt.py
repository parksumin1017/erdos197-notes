"""r4_alt.py -- Round 4, task 2: R18-style exact test (Pi = X cap [1,64] placed first, high windows, exact SAT,
<= 300 window values per team) for mod-4 near-lattice colourings.
Colourings (owner of the minority alternates: A minority in O_t iff t odd; every non-minority value -> majority):
  altlat      minority = class 1 mod 4 in every block (the "same class, alternating owner" lattice; CONTROL —
              dead by main chart_lemma Cor. 3 / R30 with an anchor a >= 29, see w_anchor.py)
  altshift    minority = class t mod 4 (class changes every block; CONTROL — dead by Cor. 3)
  rotlin      quarter-cell near-lattice: O_t split into 4 linear quarters j = 0..3, minority class in quarter j is
              (j + t) mod 4, gap >= 3 enforced greedily (a value closer than 3 to the previous minority value is
              skipped). Every class section of both teams is bichromatic: chart-immune at ratio > 2.
  rotlog      same with log-quarters (lambda in [j/4, (j+1)/4)) rotated by 1/8 per block.
  rot8irr     Round 5 axis-compliant aperiodic near-lattice: 8 log-cells per octave, grid rotated by frac(t*golden)
              each block; the minority steps by 4 inside a cell and by 3 across a cell boundary (class c -> c-1), so
              every minority gap is 3 or 4 (mostly 4) and each class mod 4 is minority in two cells per block.
  rot8b       round-6 corrected rot8irr (exactly one class decrement per cell boundary).
  rot4        Kasel/room-3 ROT4 (position cells, no minority) — room 3's passing control.
Windows per team X and height h ('--sub': only the subclass windows): 'sub{q}r{r}' = X cap (r mod q) cap O_h,
q = 2^{h-8} (about 256 values; r = 0..3 mod q); 'class' = X cap (class c) cap O_h for each class c with that section inside X
(only if <= 300 values); 'seg' = the first <= 280 X-values above 2^h; 'seam' = <= 280 X-values centred on 2^{h+1}.
usage: python3 r4_alt.py colouring h_lo h_hi"""
import sys, os, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from w_anchor import check
from tc_common import rot4


ALPHA = (5 ** 0.5 - 1) / 2


def make(kind, H):
    col = {}
    J0 = {}; acc = 0
    for t in range(3, H + 1):            # J0[t] = cells used by earlier blocks (continuous global counter)
        J0[t] = acc; th = (t * ALPHA) % 1.0
        acc += int(8 * (math.log2(2 ** (t + 1)) - t) + 8 * th) - int(8 * th) + 1
    for v in range(1, 9): col[v] = 'A' if v % 2 else 'B'
    for t in range(3, H):
        lo, hi = 2 ** t + 1, 2 ** (t + 1); mino = 'A' if t % 2 else 'B'; maj = 'B' if mino == 'A' else 'A'
        S = set(); last = -10
        if kind == 'rot8b':
            # round-6 fix of rot8irr: the class decrements EXACTLY once per cell boundary crossed (rot8irr could
            # decrement twice when x+3 still lay in the old cell, giving a 3-cycle of classes and a full class
            # section at t = 14 -- an axis (d) violation found in round 6)
            th = (t * ALPHA) % 1.0
            cell = lambda v: int(8 * (math.log2(v) - t) + 8 * th)
            x = next(v for v in range(lo, lo + 4) if v % 4 == (-(J0[t])) % 4); cur = cell(x)
            while x <= hi:
                S.add(x); nx = x + 4
                if nx <= hi and cell(nx) > cur: nx = x + 3; cur += 1
                x = nx
            for v in range(lo, hi + 1): col[v] = mino if v in S else maj
            continue
        if kind == 'rot8irr':
            # step rule: from the last minority value step 4 inside a cell, step 3 when the next step crosses a cell
            # boundary (so the class moves c -> c-1); gaps are 3 or 4, density >= 1/4 in every stretch
            th = (t * ALPHA) % 1.0
            cell = lambda v: int(8 * (math.log2(v) - t) + 8 * th)
            x = next(v for v in range(lo, lo + 4) if v % 4 == (-(J0[t])) % 4)
            while x <= hi:
                S.add(x); nx = x + 4
                if nx <= hi and cell(nx) != cell(x): nx = x + 3
                x = nx
            for v in range(lo, hi + 1): col[v] = mino if v in S else maj
            continue
        for v in range(lo, hi + 1):
            if kind == 'altlat': want = v % 4 == 1
            elif kind == 'altshift': want = v % 4 == t % 4
            elif kind == 'rotlin': j = min(3, 4 * (v - lo) // 2 ** t); want = v % 4 == (j + t) % 4
            elif kind == 'rotlog': j = int(4 * ((math.log2(v) - t + t / 8.0) % 1.0)); want = v % 4 == (j + t) % 4
            elif kind == 'rot8irr':
                # 8 log-cells per octave, grid rotated by theta_t = frac(t*alpha), alpha = golden; global cell counter
                # J continues across blocks; minority class = (-J) mod 4, so every class switch is c -> c-1 (gap 3)
                th = (t * ALPHA) % 1.0; s_ = int(8 * (math.log2(v) - t) + 8 * th)
                J = J0[t] + s_ - int(8 * th); want = v % 4 == (-J) % 4
            else: raise ValueError(kind)
            if want and v - last >= 3: S.add(v); last = v
        for v in range(lo, hi + 1): col[v] = mino if v in S else maj
    return col


if __name__ == '__main__':
    kind, hlo, hhi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ONLY_SUB = '--sub' in sys.argv
    H = hhi + 3
    col = {v: rot4(v) for v in range(1, 2 ** H + 1)} if kind == 'rot4' else make(kind, H)
    for h in range(hlo, hhi + 1):
        for X in 'AB':
            Pi = [v for v in range(1, 65) if col[v] == X]
            Xh = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if col[v] == X]
            wins = []
            for c in range(4):
                sec = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if v % 4 == c]
                if all(col[v] == X for v in sec) and len(sec) <= 300: wins.append((f'class{c}', sec))
            wins.append(('seg', Xh[:280]))
            up = [v for v in range(2 ** (h + 1) - 600, 2 ** (h + 1) + 601) if col[v] == X and v > 64]
            if up:
                mid = min(range(len(up)), key=lambda i: abs(up[i] - 2 ** (h + 1)))
                wins.append(('seam', up[max(0, mid - 140): mid + 140]))
            q = 2 ** (h - 8)                 # subclass windows: X cap (r mod q) cap O_h, about 2^h/q = 256 values
            for r in range(4):
                sub = [v for v in Xh if v % q == r % q]
                if sub: wins.append((f'sub{q}r{r % q}', sub))
            if ONLY_SUB: wins = [w for w in wins if w[0].startswith('sub')]
            for name, W in wins:
                t0 = time.time(); sat = check(W + Pi, set(Pi))
                row = dict(exp='r4_alt', colouring=kind, h=h, team=X, window=name, n=len(W), lo=W[0], hi=W[-1],
                           Pi='X cap [1,64]', result='SAT' if sat else 'UNSAT', secs=round(time.time() - t0, 1))
                print(json.dumps(row), flush=True)
                open(os.path.join(LOGS, 'r4_alt.jsonl'), 'a').write(json.dumps(row) + '\n')
