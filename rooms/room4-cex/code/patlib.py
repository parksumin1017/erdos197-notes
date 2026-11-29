"""patlib.py -- scale-free certificate patterns and a pattern-avoidance CEGAR (4 blocks ABAB).

Premises used by every certificate (all block-based, hence scale-free):
  * forced WMD (Lemma EP, omega): every minority value of block i (i <= L-2) is preceded by a same-team value
    of block i+1;
  * single use (both teams);
  * AP-freeness of each team's order.
A certificate = set of same-team APs whose points lie in prescribed blocks.  Any affine copy that keeps every
point in its block and in the same team is again a certificate.  We generalise a concrete certificate to a
parametric pattern (points = rational affine functions of a basis), enumerate all instances at scale M, and
forbid them in a colouring-only SAT; candidate colourings are re-checked by the exact order oracle; new
certificates are generalised and added.  Terminates with UNSAT (library + axioms exclude every colouring at
this scale) or SAT (a colouring whose order problem is satisfiable: genuine finite escape)."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, json, time, itertools
from fractions import Fraction as F
sys.path.insert(0, _ROOT)
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195
from cex import log

def blocks_of(M, L): return [list(range(M * 2 ** i + 1, M * 2 ** (i + 1) + 1)) for i in range(L)]

# ---------------------------------------------------------------- pattern generalisation
def generalise(mus, M, L):
    """mus: list of [team, a, b, c, [ia, ib, ic]] -> pattern dict (exact solution space of the AP system)."""
    team = mus[0][0]
    pts = sorted({p for r in mus for p in r[1:4]})
    blkof = {}
    for r in mus:
        for p, bi in zip(r[1:4], r[4]): blkof[p] = bi
    aps = [tuple(r[1:4]) for r in mus]
    # column order: high blocks first (pivots), low blocks last (free)
    cols = sorted(pts, key=lambda p: (-blkof[p], -p))
    ci = {p: k for k, p in enumerate(cols)}
    rows = []
    for a, b, c in aps:
        r = [F(0)] * len(cols); r[ci[a]] += 1; r[ci[b]] -= 2; r[ci[c]] += 1; rows.append(r)
    # RREF
    piv = []; R = [row[:] for row in rows]; rnk = 0
    for col in range(len(cols)):
        pr = next((i for i in range(rnk, len(R)) if R[i][col] != 0), None)
        if pr is None: continue
        R[rnk], R[pr] = R[pr], R[rnk]
        pv = R[rnk][col]; R[rnk] = [x / pv for x in R[rnk]]
        for i in range(len(R)):
            if i != rnk and R[i][col] != 0:
                f = R[i][col]; R[i] = [x - f * y for x, y in zip(R[i], R[rnk])]
        piv.append(col); rnk += 1
    free = [c for c in range(len(cols)) if c not in piv]
    basis = [cols[c] for c in free]
    expr = {}
    for k, c in enumerate(free): expr[cols[c]] = {k: F(1)}
    for r_i, c in enumerate(piv):
        e = {}
        for k, fc in enumerate(free):
            if R[r_i][fc] != 0: e[k] = -R[r_i][fc]
        expr[cols[c]] = e
    for p in pts:
        val = sum(coef * basis[k] for k, coef in expr[p].items())
        assert val == p, ("inconsistent generalisation", p, val)
    return {"team": team, "basis_blocks": [blkof[p] for p in basis],
            "points": [{"expr": {str(k): [v.numerator, v.denominator] for k, v in expr[p].items()}, "block": blkof[p]} for p in pts],
            "aps": [[pts.index(a), pts.index(b), pts.index(c)] for a, b, c in aps], "example": pts}

def lin(x, e1, y, e2):
    out = {}
    for k, v in e1.items(): out[k] = out.get(k, 0) + F(x) * v
    for k, v in e2.items(): out[k] = out.get(k, 0) + F(y) * v
    return {k: v for k, v in out.items() if v != 0}

def instances(pat, M, L, shift=0):
    """yield tuples of point values (each in its block+shift) for all basis choices."""
    bl = blocks_of(M, L)
    bb = [b + shift for b in pat["basis_blocks"]]
    if any(b < 0 or b >= L for b in bb): return
    pblk = [p["block"] + shift for p in pat["points"]]
    if any(b < 0 or b >= L for b in pblk): return
    exprs = [{int(k): F(n, d) for k, (n, d) in p["expr"].items()} for p in pat["points"]]
    lo = [bl[b][0] for b in pblk]; hi = [bl[b][-1] for b in pblk]
    for vals in itertools.product(*[bl[b] for b in bb]):
        ok = True; pts = []
        for e, l, h in zip(exprs, lo, hi):
            v = sum(c * vals[k] for k, c in e.items())
            if v.denominator != 1 or not (l <= v <= h): ok = False; break
            pts.append(int(v))
        if ok and len(set(pts)) == len(pts): yield tuple(pts)

# ---------------------------------------------------------------- order oracle (fixed colouring)
def order_check(col, M, L):
    desig = ("AB" * L)[:L]; bl = blocks_of(M, L); blk = {v: i for i, b in enumerate(bl) for v in b}
    s = Cadical195(); top = [0]
    def new(): top[0] += 1; return top[0]
    X = {}; idx = {}
    for t in "AB":
        S = [v for v in sorted(col) if col[v] == t]; idx[t] = {v: i for i, v in enumerate(S)}; n = len(S)
        for i in range(n):
            for j in range(i + 1, n): X[(t, i, j)] = new()
        for i in range(n):
            for j in range(i + 1, n):
                a = X[(t, i, j)]
                for k in range(j + 1, n):
                    b = X[(t, j, k)]; c = X[(t, i, k)]; s.add_clause([-a, -b, c]); s.add_clause([a, b, -c])
    def bf(t, u, v):
        i, j = idx[t][u], idx[t][v]; return X[(t, i, j)] if i < j else -X[(t, j, i)]
    for t in "AB":
        S = [v for v in sorted(col) if col[v] == t]
        for y in S:
            i = blk[y]
            if i <= L - 2 and desig[i] == t: s.add_clause([bf(t, x, y) for x in S if blk[x] == i + 1])
            if 1 <= i <= L - 2:
                D = new(); H = new()
                for x in S:
                    if blk[x] == i + 1: s.add_clause([-bf(t, x, y), D])
                    if blk[x] == i - 1: s.add_clause([-bf(t, y, x), H])
                s.add_clause([-D, -H])
    G = {}
    for t in "AB":
        Ss = set(v for v in col if col[v] == t)
        for b in sorted(Ss):
            for d in range(1, b):
                a_, c = b - d, b + d
                if a_ < min(col) or c > max(col): break
                if a_ in Ss and c in Ss:
                    g = new(); G[g] = (t, a_, b, c); s.add_clause([-g, -bf(t, a_, b), -bf(t, b, c)]); s.add_clause([-g, bf(t, a_, b), bf(t, b, c)])
    if s.solve(assumptions=list(G)): return None
    core = [g for g in s.get_core() if g in G]; i = 0
    while i < len(core):
        tr = core[:i] + core[i + 1:]
        if not s.solve(assumptions=tr): nc = set(s.get_core()); core = [g for g in tr if g in nc]
        else: i += 1
    mus = sorted([G[g][0], G[g][1], G[g][2], G[g][3], [blk[G[g][1]], blk[G[g][2]], blk[G[g][3]]]] for g in core)
    teams = {r[0] for r in mus}
    if len(teams) > 1:   # split by team: keep the smaller single-team part if it alone is UNSAT -- else keep mixed
        return {"mixed": True, "mus": mus}
    return {"mixed": False, "mus": mus}

# ---------------------------------------------------------------- soundness check in isolation
def iso_check(mus, L):
    """monotone premises only: transitivity, the certificate APs, all-disp relations (u in block i-1 precedes
    minority y of block i, i<=L-2), single use with witnesses among the certificate points.  UNSAT => sound."""
    desig = ("AB" * L)[:L]; team = mus[0][0]
    blk = {}
    for r in mus:
        for p, b in zip(r[1:4], r[4]): blk[p] = b
    P = sorted(blk); idx = {v: i for i, v in enumerate(P)}; n = len(P)
    s = Cadical195(); top = [0]
    def new(): top[0] += 1; return top[0]
    X = {(i, j): new() for i in range(n) for j in range(i + 1, n)}
    def bf(u, v):
        i, j = idx[u], idx[v]; return X[(i, j)] if i < j else -X[(j, i)]
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = X[(i, j)], X[(j, k)], X[(i, k)]; s.add_clause([-a, -b, c]); s.add_clause([a, b, -c])
    for r in mus:
        a_, b, c = r[1:4]; s.add_clause([-bf(a_, b), -bf(b, c)]); s.add_clause([bf(a_, b), bf(b, c)])
    for y in P:
        i = blk[y]
        if i <= L - 2 and desig[i] == team:
            for u in P:
                if blk[u] == i - 1: s.add_clause([bf(u, y)])
        if 1 <= i <= L - 2:
            D = new(); H = new()
            for x in P:
                if blk[x] == i + 1: s.add_clause([-bf(x, y), D])
                if blk[x] == i - 1: s.add_clause([-bf(y, x), H])
            s.add_clause([-D, -H])
    return not s.solve()

# ---------------------------------------------------------------- colouring solver
def colouring_solver(M, L, mods=(4,), amin=4, minfrac=4):
    desig = ("AB" * L)[:L]; bl = blocks_of(M, L)
    top = [0]; cls = []
    def new(): top[0] += 1; return top[0]
    A = {v: new() for b in bl for v in b}
    def inT(t, v): return A[v] if t == "A" else -A[v]
    def card(lits, k, kind):
        if kind == "ge" and k <= 0: return
        e = (CardEnc.atleast if kind == "ge" else CardEnc.atmost)(lits=lits, bound=k, top_id=top[0], encoding=EncType.seqcounter)
        top[0] = max(top[0], e.nv); cls.extend(e.clauses)
    for i, b in enumerate(bl):
        t = desig[i]; o = "B" if t == "A" else "A"
        card([inT(t, v) for v in b], -(-len(b) // minfrac), "ge"); card([inT(t, v) for v in b], len(b) // 2, "le")
        card([inT(o, v) for v in b], 1, "ge")
        for v in b:
            for g in (1, 2):
                if v + g <= b[-1]: cls.append([-inT(t, v), -inT(t, v + g)])
        for mod in mods:
            if len(b) >= amin * mod:
                for c in range(mod):
                    sec = [v for v in b if v % mod == c]; cls.append([A[v] for v in sec]); cls.append([-A[v] for v in sec])
    s = Cadical195(bootstrap_with=cls)
    return s, A, inT

def add_pattern(s, A, inT, pat, M, L):
    n = 0
    other = {"A": "B", "B": "A"}
    for shift in range(-L, L):
        team = pat["team"] if shift % 2 == 0 else other[pat["team"]]
        for pts in instances(pat, M, L, shift):
            s.add_clause([-inT(team, v) for v in pts]); n += 1
    return n

if __name__ == "__main__":
    M = int(sys.argv[1]); L = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 3000
    libfile = sys.argv[4] if len(sys.argv) > 4 else _DATA + "/logs/patlib.json"
    try: lib = json.load(open(libfile))
    except Exception: lib = []
    s, A, inT = colouring_solver(M, L)
    for pat in lib:
        add_pattern(s, A, inT, pat, M, L)
    t0 = time.time(); it = 0; verdict = None
    while time.time() - t0 < tl:
        it += 1
        if not s.solve(): verdict = "UNSAT"; break
        mdl = set(l for l in s.get_model() if l > 0)
        col = {v: ("A" if A[v] in mdl else "B") for v in A}
        r = order_check(col, M, L)
        if r is None:
            verdict = "SAT"
            json.dump({"M": M, "L": L, "col": "".join(col[v] for v in sorted(col))}, open(f"{_DATA}/witness/patlib_escape_M{M}_L{L}.json", "w"))
            break
        mus = r["mus"]
        if r["mixed"]:
            # forbid the exact colouring pattern of the certificate points (no generalisation)
            s.add_clause([-inT(x[0], v) for x in mus for v in x[1:4]])
            log({"exp": "patlib", "M": M, "it": it, "new": "mixed-team certificate (not generalised)", "size": len(mus)})
            continue
        if not iso_check(mus, L):
            s.add_clause([-inT(x[0], v) for x in mus for v in x[1:4]])
            log({"exp": "patlib", "M": M, "it": it, "new": "certificate not sound in isolation (not generalised)", "size": len(mus)})
            continue
        pat = generalise(mus, M, L); lib.append(pat)
        import os; json.dump(lib, open(libfile + ".tmp", "w")); os.replace(libfile + ".tmp", libfile)
        n = add_pattern(s, A, inT, pat, M, L)
        log({"exp": "patlib", "M": M, "it": it, "new_pattern": len(lib), "size": len(mus), "basis": len(pat["basis_blocks"]),
             "blocks": sorted({p["block"] for p in pat["points"]}), "instances_added": n, "example": pat["example"]})
    log({"exp": "patlib", "M": M, "L": L, "final": verdict or "TIMEOUT", "iterations": it, "library": len(lib), "secs": round(time.time() - t0, 1)})
