"""cex.py -- witness-coloring model for GAP-AFFORD'''-SPLIT (Erdos #197, Case 2).

Finite model W(M, L, desig):
  values  (M, M*2^L], blocks B_i = (M 2^i, M 2^{i+1}], i = 0..L-1
  two teams A/B (a partition of the values); each team has a linear order
  ("enumeration order") on its own values with NO monotone 3-AP:
      for every 3-AP a<b<c with a,b,c in the same team, b is first or last.
  ownership: desig[i] in {A,B} names the MINORITY team of block i;
      minority count <= floor(|B_i|/2) and minority gaps >= gap inside B_i
      (gap=3: no two minority values at distance 1 or 2).
  per-team per-block floor k (k=1 = Kasel s4core; diffuse => minority >= |B_i|/4).
  seams: seam i = B_i -> B_{i+1}.  An inverted pair of team T at seam i is
      (u, w), u in B_i, w in B_{i+1}, both in T, w before u.
      u = displaced value (low member, P3), w = advanced value (high member).
  ledger options:
      single_use : no value is both a high member at seam i-1 and a low
                   member at seam i (L-DOUBLE-DUTY value-disjointness)
      budgets    : caps on #displaced values per (team, seam), or totals.
Transitivity is added lazily (3-cycles found in the model's tournaments);
the final model is always a genuine linear order on every team.
"""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import json
import sys
import time

import numpy as np
from pysat.card import CardEnc, EncType, ITotalizer
from pysat.solvers import Cadical195


class Model:
    def __init__(self, M, L, desig, gap=3, k=1, diffuse=False, cap_half=True,
                 block_order=False, single_use=False, skip_seams=False,
                 payer_only=False, asplit=(), asplit_min=4, eager=False, lag=0, qs=0, qmod=4, both=(), su_teams="AB", minfrac=4):
        self.M, self.L, self.desig, self.gap = M, L, desig, gap
        self.blocks = [list(range(M * 2 ** i + 1, M * 2 ** (i + 1) + 1)) for i in range(L)]
        self.V = [v for b in self.blocks for v in b]
        self.n = len(self.V)
        self.idx = {v: i for i, v in enumerate(self.V)}
        self.blk = {v: i for i, b in enumerate(self.blocks) for v in b}
        self.top = 0
        self.cls = []
        self.a = {}
        for v in self.V:
            self.a[v] = self._new()
        n = self.n
        # order var for team t, pair (i<j): true  <=>  V[i] before V[j]
        self.off = {}
        for t in "AB":
            base = self.top
            self.off[t] = base
            self.top += n * (n - 1) // 2
        Vs = set(self.V)
        lo, hi = self.V[0], self.V[-1]
        self.n_ap = 0
        for t in "AB":
            for b in self.V:
                for d in range(1, min(b - lo, hi - b) + 1):
                    a_, c = b - d, b + d
                    g = [self.out(t, a_), self.out(t, b), self.out(t, c)]
                    self.cls.append(g + [-self.lit(t, a_, b), -self.lit(t, b, c)])
                    self.cls.append(g + [self.lit(t, a_, b), self.lit(t, b, c)])
                    self.n_ap += 1
        for i, blk in enumerate(self.blocks):
            for t in "AB":
                kk = k
                if diffuse and t == desig[i]:
                    kk = max(k, -(-len(blk) // minfrac))
                self.atleast([self.inT(t, v) for v in blk], kk)
            if desig[i] in "AB":
                t = desig[i]
                if cap_half:
                    self.atmost([self.inT(t, v) for v in blk], len(blk) // 2)
                for v in blk:
                    for gg in range(1, gap):
                        if v + gg <= blk[-1]:
                            self.cls.append([-self.inT(t, v), -self.inT(t, v + gg)])
        # ASPLIT/HSPLIT: every class mod m bichromatic in every block whose
        # class sections have >= asplit_min elements
        for mod in asplit:
            for blk in self.blocks:
                if len(blk) < asplit_min * mod:
                    continue
                for c in range(mod):
                    sec = [v for v in blk if v % mod == c]
                    self.cls.append([self.a[v] for v in sec])
                    self.cls.append([-self.a[v] for v in sec])
        # quantitative split (Q-HSPLIT proxy): minority team has >= |B|//qs values in EVERY class mod qmod
        if qs:
            for i, blk in enumerate(self.blocks):
                t = desig[i]
                q = len(blk) // qs
                if q > 0:
                    for c in range(qmod):
                        self.atleast([self.inT(t, v) for v in blk if v % qmod == c], q)
        # lag: for every team, all of B_i precedes all of B_{i+lag} (bans skip inversions of span >= lag)
        if lag:
            for t in "AB":
                for i in range(L):
                    for j in range(i + lag, L):
                        for u in self.blocks[i]:
                            for w in self.blocks[j]:
                                self.cls.append([self.out(t, u), self.out(t, w), self.lit(t, u, w)])
        # seam indicators
        self.D = {t: {} for t in "AB"}   # D[t][v]  v displaced at its own seam (v in B_i, seam i)
        self.H = {t: {} for t in "AB"}   # H[t][v]  v advanced at seam blk(v)-1
        for t in "AB":
            for i in range(L - 1):
                for u in self.blocks[i]:
                    self.D[t][u] = self._new()
                for w in self.blocks[i + 1]:
                    self.H[t][w] = self._new()
                for u in self.blocks[i]:
                    for w in self.blocks[i + 1]:
                        # u,w in t and w before u  =>  D[u], H[w]
                        base = [self.out(t, u), self.out(t, w), self.lit(t, u, w)]
                        if block_order or (payer_only and t != desig[i] and i not in both):
                            self.cls.append(base)
                        else:
                            self.cls.append(base + [self.D[t][u]])
                            self.cls.append(base + [self.H[t][w]])
            if single_use:
                sub = None if single_use is True else set(single_use)
                for v in self.V:
                    if sub is not None and self.blk[v] not in sub:
                        continue
                    if t in su_teams and v in self.D[t] and v in self.H[t]:
                        self.cls.append([-self.D[t][v], -self.H[t][v]])
        self.solver = Cadical195(bootstrap_with=self.cls)
        self.ncls0 = len(self.cls)
        if eager:
            add = self.solver.add_clause
            for t in "AB":
                for i in range(n):
                    for j in range(i + 1, n):
                        x = self.lit(t, self.V[i], self.V[j])
                        for kq in range(j + 1, n):
                            y = self.lit(t, self.V[j], self.V[kq]); z = self.lit(t, self.V[i], self.V[kq])
                            add([-x, -y, z]); add([x, y, -z])

        self.cls = None
        self.added_trans = 0

    # ---- literals
    def _new(self):
        self.top += 1
        return self.top

    def lit(self, t, u, w):
        """literal: u before w in team t's order"""
        i, j = self.idx[u], self.idx[w]
        n = self.n
        if i < j:
            return self.off[t] + 1 + i * n - i * (i + 1) // 2 + (j - i - 1)
        return -(self.off[t] + 1 + j * n - j * (j + 1) // 2 + (i - j - 1))

    def inT(self, t, v):
        return self.a[v] if t == "A" else -self.a[v]

    def out(self, t, v):
        return -self.inT(t, v)

    def atmost(self, lits, b):
        enc = CardEnc.atmost(lits=lits, bound=b, top_id=self.top, encoding=EncType.seqcounter)
        self.top = max(self.top, enc.nv)
        self.cls += enc.clauses

    def atleast(self, lits, b):
        if b <= 0:
            return
        enc = CardEnc.atleast(lits=lits, bound=b, top_id=self.top, encoding=EncType.seqcounter)
        self.top = max(self.top, enc.nv)
        self.cls += enc.clauses

    def add(self, cl):
        self.solver.add_clause(cl)

    def fix_coloring(self, col):
        """col: dict v -> 'A'/'B' (subset allowed)"""
        for v, t in col.items():
            if v in self.a:
                self.add([self.inT(t, v)])

    def totalizer(self, lits, ub):
        tot = ITotalizer(lits=lits, ubound=ub, top_id=self.top)
        self.top = max(self.top, tot.top_id)
        for c in tot.cnf.clauses:
            self.add(c)
        return tot

    def disp_lits(self, t, seam):
        return [self.D[t][u] for u in self.blocks[seam]]

    # ---- lazy solve
    def solve(self, assumptions=(), timeout_rounds=400, verbose=False):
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
                mem = [v for v in self.V if pos[self.a[v]] == (t == "A")]
                m = len(mem)
                if m < 3:
                    continue
                Adj = np.zeros((m, m), dtype=np.int32)
                for p in range(m):
                    for q in range(p + 1, m):
                        l = self.lit(t, mem[p], mem[q])
                        if pos[l]:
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
                print(f"  round {rounds}: +{added} trans", file=sys.stderr, flush=True)
            if added == 0:
                return "SAT", round(time.time() - t0, 1), self.extract(pos)
            if rounds >= timeout_rounds:
                return "UNKNOWN", round(time.time() - t0, 1), None

    def extract(self, pos):
        col = {v: ("A" if pos[self.a[v]] else "B") for v in self.V}
        orders = {}
        for t in "AB":
            mem = [v for v in self.V if col[v] == t]
            score = {v: 0 for v in mem}
            for p in range(len(mem)):
                for q in range(p + 1, len(mem)):
                    if pos[self.lit(t, mem[p], mem[q])]:
                        score[mem[p]] += 1
                    else:
                        score[mem[q]] += 1
            orders[t] = sorted(mem, key=lambda v: -score[v])   # earliest first
        return {"M": self.M, "L": self.L, "desig": self.desig, "col": col, "orders": orders}


# ---------------------------------------------------------------- independent audit
def audit(w, gap=3, k=1, cap_half=True):
    """Pure-python re-check of a witness. Returns dict with stats; raises on failure."""
    M, L, desig, col, orders = w["M"], w["L"], w["desig"], w["col"], w["orders"]
    col = {int(v): t for v, t in col.items()}
    blocks = [list(range(M * 2 ** i + 1, M * 2 ** (i + 1) + 1)) for i in range(L)]
    blk = {v: i for i, b in enumerate(blocks) for v in b}
    rank = {}
    for t in "AB":
        mem = [int(v) for v in orders[t]]
        assert sorted(mem) == sorted(v for v in col if col[v] == t), "order/colour mismatch"
        for r, v in enumerate(mem):
            rank[v] = r
    V = sorted(col)
    Vs = set(V)
    for b in V:
        for d in range(1, b):
            a_, c = b - d, b + d
            if a_ not in Vs or c not in Vs:
                if a_ < V[0] or c > V[-1]:
                    break
                continue
            if col[a_] == col[b] == col[c]:
                ra, rb, rc = rank[a_], rank[b], rank[c]
                assert not (min(ra, rc) < rb < max(ra, rc)), f"monotone AP {a_},{b},{c}"
    for i, bl in enumerate(blocks):
        t = desig[i]
        mn = [v for v in bl if col[v] == t]
        if cap_half:
            assert len(mn) <= len(bl) // 2, "cap"
        for x, y in zip(mn, mn[1:]):
            assert y - x >= gap, f"gap {x},{y}"
        for tt in "AB":
            assert sum(col[v] == tt for v in bl) >= k, "floor"
    inv = {t: [[] for _ in range(L - 1)] for t in "AB"}
    for t in "AB":
        for i in range(L - 1):
            for u in blocks[i]:
                if col[u] != t:
                    continue
                for w2 in blocks[i + 1]:
                    if col[w2] == t and rank[w2] < rank[u]:
                        inv[t][i].append((u, w2))
    disp = {t: [sorted({u for u, _ in inv[t][i]}) for i in range(L - 1)] for t in "AB"}
    adv = {t: [sorted({w2 for _, w2 in inv[t][i]}) for i in range(L - 1)] for t in "AB"}
    double = {t: [v for i in range(1, L - 1) for v in disp[t][i] if v in set(adv[t][i - 1])] for t in "AB"}
    return {"inv_counts": {t: [len(x) for x in inv[t]] for t in "AB"},
            "disp": disp, "adv": adv, "double_duty": double,
            "minority_sizes": [sum(col[v] == desig[i] for v in bl) for i, bl in enumerate(blocks)]}


def save_witness(w, path):
    ww = dict(w)
    ww["col"] = "".join(w["col"][v] for v in sorted(w["col"]))
    with open(path, "w") as f:
        json.dump(ww, f)


def load_witness(path):
    w = json.load(open(path))
    M, L = w["M"], w["L"]
    V = list(range(M + 1, M * 2 ** L + 1))
    w["col"] = {v: c for v, c in zip(V, w["col"])}
    return w


def log(row, path=_DATA + "/results.jsonl"):
    row["ts"] = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "a") as f:
        f.write(json.dumps(row) + "\n")
    print(json.dumps(row), flush=True)
