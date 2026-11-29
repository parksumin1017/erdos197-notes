"""cex2.py -- chunked version of the witness model (same semantics as cex.py
with an explicit payer schedule).

pay[i] = set of teams allowed to have inverted pairs at seam i (B_i -> B_{i+1}).
For a team T, the seams where T may NOT invert cut T's values into CHUNKS;
T's enumeration order is then (forced) chunk-ascending, and order variables
exist only inside a chunk.  pay[i] = "AB" everywhere reproduces cex.Model
(full model); pay[i] = desig[i] is the 'minority pays' schedule.
Skip inversions (B_i vs B_{i+2}) are allowed inside a chunk (a chunk may
span >2 blocks if a team is allowed to pay at consecutive seams).
"""
import sys, time
import numpy as np
from pysat.card import CardEnc, EncType, ITotalizer
from pysat.solvers import Cadical195


class Model2:
    def __init__(self, M, L, desig, pay=None, gap=3, k=1, diffuse=True,
                 single_use=True, asplit=(), asplit_min=4, minfrac=4, extra_desig_free=False, eager_max=0):
        self.M, self.L, self.desig, self.gap = M, L, desig, gap
        self.pay = pay or list(desig[:L - 1])
        self.blocks = [list(range(M * 2 ** i + 1, M * 2 ** (i + 1) + 1)) for i in range(L)]
        self.V = [v for b in self.blocks for v in b]
        self.blk = {v: i for i, b in enumerate(self.blocks) for v in b}
        self.top = 0
        cls = []
        self.TRUE = self._new(); cls.append([self.TRUE])
        self.a = {v: self._new() for v in self.V}
        # chunks
        self.chunk = {}
        for t in "AB":
            c = 0
            for i in range(L):
                if i > 0 and t not in self.pay[i - 1]:
                    c += 1
                for v in self.blocks[i]:
                    self.chunk[(t, v)] = c
        self.ovar = {"A": {}, "B": {}}
        for t in "AB":
            byc = {}
            for v in self.V:
                byc.setdefault(self.chunk[(t, v)], []).append(v)
            self.chunks = byc if t == "B" else None
            setattr(self, "chunks_" + t, byc)
            for c, vs in byc.items():
                for p in range(len(vs)):
                    for q in range(p + 1, len(vs)):
                        self.ovar[t][(vs[p], vs[q])] = self._new()
        for t in "AB":
            for c, vs in getattr(self, "chunks_" + t).items():
                if len(vs) <= eager_max:
                    ov = self.ovar[t]
                    nn = len(vs)
                    for p in range(nn):
                        for q in range(p + 1, nn):
                            x = ov[(vs[p], vs[q])]
                            for r in range(q + 1, nn):
                                y = ov[(vs[q], vs[r])]; z = ov[(vs[p], vs[r])]
                                cls.append([-x, -y, z]); cls.append([x, y, -z])
        lo, hi = self.V[0], self.V[-1]
        for t in "AB":
            for b in self.V:
                for d in range(1, min(b - lo, hi - b) + 1):
                    a_, c = b - d, b + d
                    l1, l2 = self.lit(t, a_, b), self.lit(t, b, c)
                    g = [self.out(t, a_), self.out(t, b), self.out(t, c)]
                    # forbid a<b<c in order and c<b<a
                    for cl in (g + [-l1, -l2], g + [l1, l2]):
                        if self.TRUE in cl:      # satisfied constant
                            continue
                        cls.append([x for x in cl if x != -self.TRUE])
        self.cls = cls
        for i, blk in enumerate(self.blocks):
            t = desig[i]
            o = "B" if t == "A" else "A"
            self.atleast([self.inT(o, v) for v in blk], k)
            self.atleast([self.inT(t, v) for v in blk], max(k, -(-len(blk) // minfrac)) if diffuse else k)
            self.atmost([self.inT(t, v) for v in blk], len(blk) // 2)
            for v in blk:
                for gg in range(1, gap):
                    if v + gg <= blk[-1]:
                        self.cls.append([-self.inT(t, v), -self.inT(t, v + gg)])
        for mod in asplit:
            for blk in self.blocks:
                if len(blk) < asplit_min * mod:
                    continue
                for c in range(mod):
                    sec = [v for v in blk if v % mod == c]
                    self.cls.append([self.a[v] for v in sec])
                    self.cls.append([-self.a[v] for v in sec])
        self.D = {t: {} for t in "AB"}
        self.H = {t: {} for t in "AB"}
        for t in "AB":
            for i in range(L - 1):
                if t not in self.pay[i]:
                    continue
                for u in self.blocks[i]:
                    self.D[t][u] = self._new()
                for w in self.blocks[i + 1]:
                    self.H[t][w] = self._new()
                for u in self.blocks[i]:
                    for w in self.blocks[i + 1]:
                        base = [self.out(t, u), self.out(t, w), self.lit(t, u, w)]
                        self.cls.append(base + [self.D[t][u]])
                        self.cls.append(base + [self.H[t][w]])
            if single_use:
                for v in self.V:
                    if v in self.D[t] and v in self.H[t]:
                        self.cls.append([-self.D[t][v], -self.H[t][v]])
        self.ncls0 = len(self.cls)
        self.solver = Cadical195(bootstrap_with=self.cls)
        self.cls = None
        self.added_trans = 0

    def _new(self):
        self.top += 1
        return self.top

    def lit(self, t, u, w):
        cu, cw = self.chunk[(t, u)], self.chunk[(t, w)]
        if cu != cw:
            return self.TRUE if cu < cw else -self.TRUE
        if u < w:
            return self.ovar[t][(u, w)]
        return -self.ovar[t][(w, u)]

    def inT(self, t, v):
        return self.a[v] if t == "A" else -self.a[v]

    def out(self, t, v):
        return -self.inT(t, v)

    def atmost(self, lits, b):
        enc = CardEnc.atmost(lits=lits, bound=b, top_id=self.top, encoding=EncType.seqcounter)
        self.top = max(self.top, enc.nv); self.cls += enc.clauses

    def atleast(self, lits, b):
        if b <= 0:
            return
        enc = CardEnc.atleast(lits=lits, bound=b, top_id=self.top, encoding=EncType.seqcounter)
        self.top = max(self.top, enc.nv); self.cls += enc.clauses

    def add(self, cl):
        self.solver.add_clause(cl)

    def cap(self, lits, b):
        enc = CardEnc.atmost(lits=lits, bound=b, top_id=self.top, encoding=EncType.seqcounter)
        self.top = max(self.top, enc.nv)
        for c in enc.clauses:
            self.add(c)

    def totalizer(self, lits, ub):
        tot = ITotalizer(lits=lits, ubound=ub, top_id=self.top)
        self.top = max(self.top, tot.top_id)
        for c in tot.cnf.clauses:
            self.add(c)
        return tot

    def fix_coloring(self, col):
        for v, t in col.items():
            if v in self.a:
                self.add([self.inT(t, v)])

    def solve(self, assumptions=(), max_rounds=2000, verbose=False, time_limit=None):
        t0 = time.time()
        rounds = 0
        while True:
            ok = self.solver.solve(assumptions=list(assumptions))
            if not ok:
                return "UNSAT", round(time.time() - t0, 1), None
            model = self.solver.get_model()
            pos = np.zeros(self.top + 2, dtype=bool)
            mv = np.array([l for l in model if 0 < l <= self.top])
            pos[mv] = True
            added = 0
            for t in "AB":
                for c, vs in getattr(self, "chunks_" + t).items():
                    mem = [v for v in vs if pos[self.a[v]] == (t == "A")]
                    m = len(mem)
                    if m < 3:
                        continue
                    Adj = np.zeros((m, m), dtype=np.int32)
                    for p in range(m):
                        for q in range(p + 1, m):
                            if pos[self.ovar[t][(mem[p], mem[q])]]:
                                Adj[p, q] = 1
                            else:
                                Adj[q, p] = 1
                    P2 = Adj @ Adj
                    cyc = np.argwhere((P2 > 0) & (Adj.T > 0))
                    if len(cyc) == 0:
                        continue
                    np.random.shuffle(cyc)
                    for (i, kx) in cyc[:30000]:
                        j = int(np.argmax(Adj[i] * Adj[:, kx]))
                        x, y, z = mem[i], mem[j], mem[kx]
                        self.add([-self.lit(t, x, y), -self.lit(t, y, z), self.lit(t, x, z)])
                        added += 1
            self.added_trans += added
            rounds += 1
            if verbose:
                print(f"  round {rounds}: +{added} ({round(time.time()-t0)}s)", file=sys.stderr, flush=True)
            if added == 0:
                return "SAT", round(time.time() - t0, 1), self.extract(pos)
            if rounds >= max_rounds or (time_limit and time.time() - t0 > time_limit):
                return "UNKNOWN", round(time.time() - t0, 1), None

    def extract(self, pos):
        col = {v: ("A" if pos[self.a[v]] else "B") for v in self.V}
        orders = {}
        for t in "AB":
            out = []
            for c in sorted(getattr(self, "chunks_" + t)):
                mem = [v for v in getattr(self, "chunks_" + t)[c] if col[v] == t]
                score = {v: 0 for v in mem}
                for p in range(len(mem)):
                    for q in range(p + 1, len(mem)):
                        if pos[self.ovar[t][(mem[p], mem[q])]]:
                            score[mem[p]] += 1
                        else:
                            score[mem[q]] += 1
                out += sorted(mem, key=lambda v: -score[v])
            orders[t] = out
        return {"M": self.M, "L": self.L, "desig": self.desig, "pay": self.pay,
                "col": col, "orders": orders}
