"""Q-SHORT: evade.py + direct prohibition of Lopez Gadget P and Theorem I configurations.

For every team T, chart difference q in QS, anchor pair (a, a+q) with a <= AMAX (membership
literals, not fixed), configurations whose interval top lies in octave >= MMIN are forbidden:
  Gadget P : a, a+q, a+qc, a+q(c+1) in T and {a+qi : 2c-1 <= i <= 3c+20} subset of T   (c >= 8)
  Thm I    : a, a+q in T and {a+qi : M <= i <= 2M+6} subset of T                        (M >= 8)
Interval completeness via a sparse table W(v, 2^j) <- W(v,2^{j-1}) & W(v+2^{j-1}q, 2^{j-1}),
W(v,1) <- v in T (upward implications only: a real configuration forces the clause; spurious
W can always be set false, so the encoding is exact).
"""
import sys, json, time
from pysat.solvers import Cadical153
from evade import build

QS = (1, 2, 3, 4, 5, 6)
REL = None   # if set: ban only when anchor a <= top/REL


def add_gadget_bans(cls, col, top, N, K, AMAX, MMIN):
    maxv = N * 2 ** K
    lo_ban = N * 2 ** MMIN          # interval top must exceed this to be banned
    mem = {'Y': lambda v: col[v], 'X': lambda v: -col[v]}
    nban = 0

    def new():
        top[0] += 1
        return top[0]
    for T in 'YX':
        for q in QS:
            W = {}
            for v in range(1, maxv + 1):
                x = new(); W[(v, 0)] = x
                cls.append([-mem[T](v), x])
            j = 1
            while (1 << j) * q <= maxv:
                h = 1 << (j - 1)
                for v in range(1, maxv + 1 - (2 * h - 1) * q):
                    if (v, j - 1) in W and (v + h * q, j - 1) in W:
                        x = new(); W[(v, j)] = x
                        cls.append([-W[(v, j - 1)], -W[(v + h * q, j - 1)], x])
                j += 1

            def complete(x0, y0):
                n = (y0 - x0) // q + 1
                jj = n.bit_length() - 1
                k1, k2 = (x0, jj), (y0 - ((1 << jj) - 1) * q, jj)
                return [W[k1], W[k2]]
            for a in range(1, AMAX + 1):
                if a + q > maxv:
                    continue
                anc = [mem[T](a), mem[T](a + q)]
                c = 8
                while a + q * (3 * c + 20) <= maxv:
                    top_v = a + q * (3 * c + 20)
                    if top_v > lo_ban and (REL is None or a * REL <= top_v):
                        cl = [-l for l in anc + [mem[T](a + q * c), mem[T](a + q * (c + 1))]
                                                + complete(a + q * (2 * c - 1), top_v)]
                        cls.append(cl); nban += 1
                    c += 1
                # Gadget F (Lopez Addendum 3, Lean): chart i -> b0 + q*i with anchors at i = 1, 2
                # (values a, a+q), c >= 40: [c, c+3] and [floor(3c/2)-13, 2c+20] complete.
                b0 = a - q
                c = 40
                while b0 + q * (2 * c + 20) <= maxv:
                    top_v = b0 + q * (2 * c + 20)
                    if top_v > lo_ban and (REL is None or a * REL <= top_v) and b0 + q * c >= 1:
                        cl = [-l for l in anc + complete(b0 + q * c, b0 + q * (c + 3))
                                                + complete(b0 + q * (3 * c // 2 - 13), top_v)]
                        cls.append(cl); nban += 1
                    c += 1
                M = 8
                while a + q * (2 * M + 6) <= maxv:
                    top_v = a + q * (2 * M + 6)
                    if top_v > lo_ban and (REL is None or a * REL <= top_v):
                        cls.append([-l for l in anc + complete(a + q * M, top_v)]); nban += 1
                    M += 1
    return nban


if __name__ == '__main__':
    N, K, rho, d, Z = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    R = None if sys.argv[6] == 'none' else int(sys.argv[6])
    AMAX, MMIN = int(sys.argv[7]), int(sys.argv[8])
    if len(sys.argv) > 9:
        REL = int(sys.argv[9]); QS = (1, 2, 3, 4, 5, 6, 9, 12)
    t0 = time.time()
    cls, col, nfor = build(N, K, rho, d, Z, R)
    top = [max(abs(l) for c in cls for l in c)]
    nban = add_gadget_bans(cls, col, top, N, K, AMAX, MMIN)
    s = Cadical153(bootstrap_with=cls)
    ok = s.solve()
    row = dict(N=N, K=K, rho=rho, d=d, Z=Z, runcap=R, AMAX=AMAX, MMIN=MMIN, REL=REL, QS=list(QS), forests=nfor, bans=nban,
               verdict='SAT' if ok else 'UNSAT', secs=round(time.time() - t0, 1), ncls=len(cls))
    if ok:
        m = set(l for l in s.get_model() if l > 0)
        row['Y'] = [v for v in col if col[v] in m]
    print(json.dumps({k: v for k, v in row.items() if k != 'Y'}), flush=True)
    with open('../data/evadePF.jsonl', 'a') as f:
        f.write(json.dumps(row) + '\n')
