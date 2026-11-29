"""
lpcore.py -- LP relaxation of the GAP-AFFORD' payment ledger (Erdos #197, Case 2)
Room: LP relaxation / duality.  Work dir ~/gapafford_lp only.

Model (see NOTES.md for the full spec):
  blocks B_j = (M0*2^j, M0*2^(j+1)], j = 0..K-1
  coloring: alternating ownership (MmM / mMm): team 'A' is the block minority
            in odd j (or even j, param), team 'B' in the others; the block minority
            is a gap>=3 subset (all pairwise differences >= 3).
  per team T: order variables x[u,w] (u<w, same team) = Pr(u precedes w).
     AP equality  : for every in-team 3-AP a<b<c  : x[a,b] + x[b,c] = 1   (b extremal)
     triangle ineq: for u<v<w same team          : 0 <= x[u,v]+x[v,w]-x[u,w] <= 1 (lazy)
  anchor j (window B_j,B_{j+1},B_{j+2}), seams s_j, s_{j+1}:
     Inv_T(j) = sum over same-team pairs (u in B_i, w in B_{i+1}, i in {j,j+1}) of (1 - x[u,w])
"""
import random, itertools, json, time, sys
import numpy as np
import highspy

# ---------------------------------------------------------------- colorings
def blocks(M0, K):
    return [list(range(M0 * 2**j + 1, M0 * 2**(j + 1) + 1)) for j in range(K)]

def gap3_subset(vals, rho, shape, rng, offset=0):
    """minority subset of the interval `vals` with gaps >= 3, density ~ rho (<= 1/3)."""
    n = len(vals); lo = vals[0]
    target = max(1, int(round(rho * n)))
    if shape == 'lat3':                       # residue class mod 3
        S = [v for v in vals if v % 3 == offset % 3]
        return S[:]                            # density exactly 1/3
    if shape == 'altw':                        # gaps from {3,4,5}, aperiodic
        S = []; v = lo + rng.randrange(3)
        while v <= vals[-1]:
            S.append(v); v += rng.choice([3, 4, 5])
        return S
    if shape == 'rand':                        # uniform random gap>=3 set of given size
        # stars and bars: choose target points with gaps >= 3 in n slots
        slack = n - 3 * (target - 1) - 1
        if slack < 0:
            target = (n - 1) // 3 + 1; slack = n - 3 * (target - 1) - 1
        cuts = sorted(rng.randrange(slack + 1) for _ in range(target))
        return [lo + cuts[i] + 3 * i for i in range(target)]
    raise ValueError(shape)

def make_coloring(M0, K, rho=0.3, shape='rand', seed=0, minority_parity=1):
    """returns dict v -> 'A'/'B'.  team A is minority in blocks j with j%2==minority_parity."""
    rng = random.Random(seed)
    col = {}
    for j, B in enumerate(blocks(M0, K)):
        minor = 'A' if j % 2 == minority_parity else 'B'
        major = 'B' if minor == 'A' else 'A'
        S = set(gap3_subset(B, rho, shape, rng, offset=j))
        for v in B:
            col[v] = minor if v in S else major
    return col

def check_coloring(col, M0, K):
    """audit: gap>=3 minority, HSPLIT mod 4/8 bichromatic, window floor 1/4."""
    rep = {}
    for j, B in enumerate(blocks(M0, K)):
        cnt = {'A': 0, 'B': 0}
        for v in B: cnt[col[v]] += 1
        minor = min(cnt, key=cnt.get)
        S = [v for v in B if col[v] == minor]
        g = min((b - a for a, b in zip(S, S[1:])), default=99)
        mono = 0
        for m in (4, 8):
            for c in range(m):
                sec = {col[v] for v in B if v % m == c}
                if len(sec) == 1: mono += 1
        rep[j] = dict(minor=minor, dens=len(S) / len(B), mingap=g, mono_sections=mono)
    return rep

# ---------------------------------------------------------------- structure
class Instance:
    def __init__(self, col, M0, K):
        self.col, self.M0, self.K = col, M0, K
        self.B = blocks(M0, K)
        self.blk = {v: j for j, Bj in enumerate(self.B) for v in Bj}
        self.teams = {}
        for T in 'AB':
            vals = sorted(v for v in col if col[v] == T)
            S = set(vals)
            aps = [(a, (a + c) // 2, c) for i, a in enumerate(vals) for c in vals[i + 1:]
                   if (a + c) % 2 == 0 and (a + c) // 2 in S]
            self.teams[T] = dict(vals=vals, set=S, aps=aps)
    def seam_pairs(self, T, i):
        """same-team pairs (u,w) u in B_i, w in B_{i+1}"""
        S = self.teams[T]['set']
        return [(u, w) for u in self.B[i] if u in S for w in self.B[i + 1] if w in S]
    def anchor_pairs(self, T, j):
        return self.seam_pairs(T, j) + self.seam_pairs(T, j + 1)
    def mu(self, T, j):
        """# mono H-triples (u,y,2y-u) with u in B_j, y in B_{j+1}, 2y-u in B_{j+2} (cross 3 blocks)"""
        S = self.teams[T]['set']; c = 0
        for (a, b, cc) in self.teams[T]['aps']:
            if self.blk[a] == j and self.blk[b] == j + 1 and self.blk[cc] == j + 2: c += 1
        return c

# ---------------------------------------------------------------- LP
class OrderLP:
    """LP over both teams' order variables; caller adds budget rows/objective."""
    def __init__(self, inst, teams=('A', 'B'), restrict=None):
        self.inst = inst
        self.h = highspy.Highs(); self.h.setOptionValue('output_flag', False)
        self.h.setOptionValue('solver', 'simplex')
        self.var = {}; self.nv = 0
        self.teams = teams
        self.tri_added = set()
        self.rowinfo = []           # (kind, data) per row for dual reading
        for T in teams:
            vals = inst.teams[T]['vals']
            if restrict is not None: vals = [v for v in vals if restrict(v)]
            self.tvals = getattr(self, 'tvals', {}); self.tvals[T] = vals
            for i, u in enumerate(vals):
                for w in vals[i + 1:]:
                    self._newvar((T, u, w), 0.0, 1.0)
        # AP equalities
        for T in teams:
            for (a, b, c) in inst.teams[T]['aps']:
                if (T, a, b) in self.var and (T, b, c) in self.var:
                    self.addrow([(self.var[(T, a, b)], 1), (self.var[(T, b, c)], 1)], 1, 1, ('ap', T, a, b, c))
    def _newvar(self, key, lo, hi, cost=0.0):
        self.h.addVar(lo, hi); self.var[key] = self.nv
        if cost: self.h.changeColCost(self.nv, cost)
        self.nv += 1; return self.nv - 1
    def newaux(self, key, lo=0.0, hi=highspy.kHighsInf, cost=0.0):
        return self._newvar(key, lo, hi, cost)
    def addrow(self, terms, lo, hi, info):
        idx = np.array([t[0] for t in terms], dtype=np.int32)
        val = np.array([t[1] for t in terms], dtype=np.float64)
        self.h.addRow(lo, hi, len(idx), idx, val); self.rowinfo.append(info)
    def inv_terms(self, T, pairs):
        """sum (1 - x[u,w]) = len - sum x ; returns (terms, const)"""
        return [(self.var[(T, u, w)], -1.0) for (u, w) in pairs], float(len(pairs))
    def xval(self, sol, T, u, w):
        if u < w: return sol[self.var[(T, u, w)]]
        return 1 - sol[self.var[(T, w, u)]]
    def solve(self, max_rounds=200, tol=1e-7, per_round=6000, verbose=False):
        """solve with lazy triangle separation; returns (status, obj, sol)"""
        for r in range(max_rounds):
            self.h.run()
            st = self.h.getModelStatus()
            if st != highspy.HighsModelStatus.kOptimal:
                return str(st), None, None
            sol = np.array(self.h.getSolution().col_value)
            obj = self.h.getInfo().objective_function_value
            self.last_obj = obj
            viol = self.separate(sol, tol, per_round)
            if verbose: print(f'  round {r}: obj={obj:.4f} viol={viol} rows={self.h.getNumRow()} t={time.time():.0f}', flush=True)
            if viol == 0:
                return 'Optimal', obj, sol
        return 'RoundLimit', obj, sol   # obj = value of the last LP solved (a valid LOWER bound for min, UPPER for max)
    def separate(self, sol, tol, cap):
        found = []
        for T in self.teams:
            vals = self.tvals[T]
            n = len(vals)
            if n < 3: continue
            idx = {v: i for i, v in enumerate(vals)}
            X = np.zeros((n, n))
            for i, u in enumerate(vals):
                for k in range(i + 1, n):
                    X[i, k] = sol[self.var[(T, u, vals[k])]]
            # t(i,j,k) = X[i,j] + X[j,k] - X[i,k], need in [0,1]
            for j in range(1, n - 1):
                a = X[:j, j][:, None]          # X[i,j], i<j
                b = X[j, j + 1:][None, :]      # X[j,k], k>j
                c = X[:j, j + 1:]              # X[i,k]
                t = a + b - c
                hi = np.argwhere(t > 1 + tol); lo = np.argwhere(t < -tol)
                for (ii, kk) in hi: found.append((t[ii, kk] - 1, T, vals[ii], vals[j], vals[j + 1 + kk], 'hi'))
                for (ii, kk) in lo: found.append((-t[ii, kk], T, vals[ii], vals[j], vals[j + 1 + kk], 'lo'))
        found.sort(reverse=True)
        added = 0
        for (_, T, u, v, w, side) in found:
            key = (T, u, v, w)
            if key in self.tri_added: continue
            self.tri_added.add(key)
            self.addrow([(self.var[(T, u, v)], 1), (self.var[(T, v, w)], 1), (self.var[(T, u, w)], -1)], 0, 1, ('tri', T, u, v, w))
            added += 1
            if added >= cap: break
        return added
