"""tc_common.py -- shared encoder for Round-3 measurements on Theorem C colourings (one team at a time; in the
pure 3-AP-free model the two teams' orders are independent).  Values (M, M 2^L], blocks B_i = O_{log2 M + i}."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pysat.solvers import Cadical195
from pysat.card import ITotalizer
from theoremC_gen import colouring, LOGS


def rot4(v):
    """room 3 / Kasel control colouring ROT4 (quarter-cells rotating with the octave), from e26_forced_order.py"""
    t = v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
    q = min(3, (4 * (v - 2 ** t - 1)) // (2 ** t)) if t >= 2 else 0
    return 'A' if (q - t) % 4 in (0, 1) else 'B'


def window(M, L, phi, eps=0.1):
    """phi = float -> Theorem C colouring (det34 + sweep holes, width eps); phi = 'rot4' -> ROT4 control"""
    if phi == 'rot4':
        return {v: rot4(v) for v in range(M + 1, M * 2 ** L + 1)}
    col, _ = colouring(int(math.log2(M)) + L, phi, lambda t: eps, 3)
    return {v: col[v] for v in range(M + 1, M * 2 ** L + 1)}


class TeamOrder:
    """transitive tournament on the team's values in the window, no monotone 3-AP; optional existential WMD
    (every own-minority value of B_i, i <= L-2, is preceded by a same-team value of B_{i+1})."""
    def __init__(self, col, M, L, team, wmd=False):
        self.M, self.L, self.team = M, L, team
        self.S = [v for v in sorted(col) if col[v] == team]
        self.blk = {v: int(math.floor(math.log2((v - 1) // M))) if v > M else -1 for v in self.S}
        self.idx = {v: i for i, v in enumerate(self.S)}
        self.s = Cadical195(); self.top = 0; n = len(self.S); self.X = {}
        for i in range(n):
            for j in range(i + 1, n): self.X[(i, j)] = self.new()
        for i in range(n):
            for j in range(i + 1, n):
                a = self.X[(i, j)]
                for k in range(j + 1, n):
                    b = self.X[(j, k)]; c = self.X[(i, k)]
                    self.s.add_clause([-a, -b, c]); self.s.add_clause([a, b, -c])
        Ss = set(self.S); lo, hi = min(col), max(col)
        for b in self.S:
            for d in range(1, b):
                a_, c = b - d, b + d
                if a_ < lo or c > hi: break
                if a_ in Ss and c in Ss:
                    self.s.add_clause([-self.bf(a_, b), -self.bf(b, c)]); self.s.add_clause([self.bf(a_, b), self.bf(b, c)])
        if wmd:
            t0 = int(math.log2(M))
            for y in self.S:
                i = self.blk[y]; owner = 'A' if (t0 + i) % 2 else 'B'
                if i <= L - 2 and owner == team:
                    self.s.add_clause([self.bf(x, y) for x in self.S if self.blk[x] == i + 1])

    def new(self):
        self.top += 1; return self.top

    def bf(self, u, v):           # literal "u precedes v"
        i, j = self.idx[u], self.idx[v]
        return self.X[(i, j)] if i < j else -self.X[(j, i)]

    def seam_lits(self, i):       # inverted pairs at seam i: (u in B_i, w in B_{i+1}, w before u)
        return [self.bf(w, u) for u in self.S if self.blk[u] == i for w in self.S if self.blk[w] == i + 1]

    def tot(self, lits):
        t = ITotalizer(lits=lits, ubound=len(lits), top_id=self.top); self.top = t.top_id
        for c in t.cnf.clauses: self.s.add_clause(c)
        return t

    def minimise(self, t, extra=()):
        """exact min of sum(t.lits) under assumptions extra; at-most-k via -t.rhs[k] (correct direction)."""
        if not self.s.solve(assumptions=list(extra)): return None, None
        best = sum(1 for l in t.lits if self.val(l)); model = self.model
        lo = -1
        while best - lo > 1:
            mid = (lo + best) // 2
            if self.s.solve(assumptions=list(extra) + [-t.rhs[mid]]):
                self.model = set(x for x in self.s.get_model() if x > 0)
                best = sum(1 for l in t.lits if self.val(l)); model = self.model
            else: lo = mid
        self.model = model; return best, model

    def solve(self, assumptions=()):
        r = self.s.solve(assumptions=list(assumptions))
        self.model = set(x for x in self.s.get_model() if x > 0) if r else None
        return r

    def val(self, lit):
        if not hasattr(self, 'model') or self.model is None:
            self.model = set(x for x in self.s.get_model() if x > 0)
        return (lit in self.model) if lit > 0 else (-lit not in self.model)

    def order(self):              # linear order from the current model
        import functools
        return sorted(self.S, key=functools.cmp_to_key(lambda u, v: 0 if u == v else (-1 if self.val(self.bf(u, v)) else 1)))
