"""r20_rot8b.py -- Round 20: room 2's independent re-implementation of room 4's rot8b (room4-cex d52282d, Addendum 6
§3.0), written from the description, not from r4_alt.make:
  block O_t = (2^t, 2^{t+1}], minority owner A iff t odd, every non-minority value -> majority;
  8 log-cells per octave, grid phase th_t = frac(t*(sqrt5-1)/2); cell offset of v: j(v) = floor(8(log2 v - t + th_t))
  - floor(8 th_t) in {0..8} (K = 9 cells: two partial end cells);  a continuous global cell counter gives the class of
  cell j as c0(t) - j (mod 4) with c0(t) = -9(t-3) mod 4 (each earlier block uses 9 counter steps);
  minority walk: start at the first value >= 2^t+1 of class c0 (decrement counter = that value's cell), step +4; when the next +4 step would land in a later
  cell than the number of decrements so far allows, step +3 instead (exactly one class decrement per boundary).
Implemented here with explicit integer cell boundaries (bisection on the exact cell index), then compared value by
value with room 4's generator.
usage: python3 r20_rot8b.py ROOM4_CODE_DIR H"""
import sys, os, math, json

ALPHA = (5 ** 0.5 - 1) / 2


def cell_index(v, t, th):
    return math.floor(8 * (math.log2(v) - t) + 8 * th) - math.floor(8 * th)


def boundaries(t):
    """B[j] = smallest v in O_t with cell_index >= j (j = 1..9), by bisection (cell_index is monotone in v)."""
    th = (t * ALPHA) % 1.0; lo0, hi0 = 2 ** t + 1, 2 ** (t + 1); B = {}
    for j in range(1, 10):
        lo, hi = lo0, hi0 + 1
        while lo < hi:
            m = (lo + hi) // 2
            if cell_index(m, t, th) >= j: hi = m
            else: lo = m + 1
        B[j] = lo
    return B


def rot8b(H):
    col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}
    for t in range(3, H):
        lo, hi = 2 ** t + 1, 2 ** (t + 1); mino = 'A' if t % 2 else 'B'; maj = 'B' if mino == 'A' else 'A'
        B = boundaries(t); c0 = (-9 * (t - 3)) % 4
        x = lo + ((c0 - lo) % 4); th = (t * ALPHA) % 1.0; dec = cell_index(x, t, th); S = []   # count from x's own cell
        # (differs from 'dec = 0' only when cell 0 holds no value of O_t, i.e. t <= 5)
        while x <= hi:
            S.append(x)
            nx = x + 4
            # cell allowed for the current class = dec; the step crosses a boundary iff nx >= B[dec+1]
            if nx <= hi and dec + 1 <= 9 and nx >= B[dec + 1]: nx = x + 3; dec += 1
            x = nx
        Sset = set(S)
        for v in range(lo, hi + 1): col[v] = mino if v in Sset else maj
    return col


if __name__ == '__main__':
    R4, H = sys.argv[1], int(sys.argv[2]); sys.path.insert(0, R4)
    import r4_alt
    mine = rot8b(H); theirs = r4_alt.make('rot8b', H)
    N = 2 ** H
    diff = [v for v in range(1, N + 1) if mine[v] != theirs[v]]
    res = dict(H=H, diffs=len(diff), first=diff[:10])
    print(json.dumps(res))
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r20_rot8b_identity.json'), 'w'))
