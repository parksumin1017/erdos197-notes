"""Shared independent verification utilities for AGY-2 Erdős #197 audits.

Includes:
- Exact rational / 80-digit Decimal definitions for Lopez's 8-arc colouring theta.
- Independent linear-order verifier `verify_order` (checks every 3-AP and forced edge).
- Independent forward RUP proof checker `rup_check` (with bogus-proof rejection self-test).
- Exact lazy-transitivity SAT + DRUP/RUP certifier `solve_and_certify`.
"""
from collections import defaultdict
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pysat.solvers import Cadical153

getcontext().prec = 100

THETA_ARCS = [
    F(2502, 7603), F(949, 3573), F(254, 9897), F(3283, 9867),
    F(428, 3665), F(1763, 7719), F(1735, 9617), F(394, 9865),
]
THETA_L = sum(THETA_ARCS)
THETA_CUM = [F(0)]
for _a in THETA_ARCS:
    THETA_CUM.append(THETA_CUM[-1] + _a)

LN2 = Decimal(2).ln()
THETA_L_D = Decimal(THETA_L.numerator) / Decimal(THETA_L.denominator)
THETA_CUM_D = [Decimal(x.numerator) / Decimal(x.denominator) for x in THETA_CUM]


def ystar(e: int) -> int:
    """Lopez Gadget P mirror target: 2e - 1 for even e, 2e for odd e."""
    return 2 * e - 1 if e % 2 == 0 else 2 * e


def log2_d(n: int) -> Decimal:
    return Decimal(n).ln() / LN2


def pow2_d(x: Decimal) -> Decimal:
    return (x * LN2).exp()


def theta_arc(n: int, phi_d: Decimal):
    """Return (arc_idx, class_01, min_dist_to_boundary) at 100-digit precision."""
    x = (log2_d(n) + phi_d) % THETA_L_D
    for j in range(8):
        if THETA_CUM_D[j] <= x < THETA_CUM_D[j + 1]:
            return j, j % 2, min(x - THETA_CUM_D[j], THETA_CUM_D[j + 1] - x)
    return 7, 1, min(x - THETA_CUM_D[7], THETA_L_D - x)


def verify_order(order, forced_pairs=(), anchors=()):
    """Independently verify that `order` is a bijection on its elements with no
    monotone 3-term AP and satisfying every (u < v) in forced_pairs and every
    anchor relation (2x - r < x) for r in anchors, r < x, 2x - r in order.
    """
    if len(order) != len(set(order)):
        return False, "duplicate element in order"
    pos = {x: i for i, x in enumerate(order)}
    S = set(order)
    for u, v in forced_pairs:
        if u not in S or v not in S:
            return False, f"forced pair missing: {(u, v)}"
        if not (pos[u] < pos[v]):
            return False, f"forced pair violated: {u} not before {v}"
    for r in anchors:
        for x in order:
            if x > r:
                y = 2 * x - r
                if y in S and y != x and not (pos[y] < pos[x]):
                    return False, f"anchor violated: r={r}, x={x}, 2x-r={y}"
    P = sorted(order)
    n = len(P)
    for a in range(n):
        pa = P[a]
        for c in range(a + 1, n):
            sm = pa + P[c]
            if (sm & 1) == 0:
                mid = sm >> 1
                if mid in S:
                    i, j, k = pos[pa], pos[mid], pos[P[c]]
                    if (i < j < k) or (k < j < i):
                        return False, f"monotone 3-AP: {(pa, mid, P[c])}"
    return True, "OK"


class _RUPDB:
    """Minimal independent forward RUP checker (2-watched literals, deletions honoured)."""
    def __init__(self):
        self.clauses = {}
        self.watch = defaultdict(list)
        self.next = 0
        self.units = []
        self.key = defaultdict(list)

    def add(self, cl):
        cl = list(dict.fromkeys(cl))
        cid = self.next
        self.next += 1
        self.clauses[cid] = cl
        self.key[tuple(sorted(cl))].append(cid)
        if len(cl) == 1:
            self.units.append(cid)
        elif len(cl) >= 2:
            self.watch[cl[0]].append(cid)
            self.watch[cl[1]].append(cid)
        return cid

    def delete(self, cl):
        k = tuple(sorted(set(cl)))
        if self.key[k]:
            cid = self.key[k].pop()
            c = self.clauses.pop(cid)
            if len(c) == 1:
                self.units.remove(cid)

    def propagate(self, assumps):
        val = {}
        trail = []

        def assign(l):
            if val.get(-l):
                return False
            if l not in val:
                val[l] = True
                trail.append(l)
            return True

        for l in assumps:
            if not assign(l):
                return True
        for cid in self.units:
            if not assign(self.clauses[cid][0]):
                return True
        i = 0
        while i < len(trail):
            l = trail[i]
            i += 1
            fl = -l
            wl = self.watch[fl]
            j = 0
            while j < len(wl):
                cid = wl[j]
                c = self.clauses.get(cid)
                if c is None:
                    wl[j] = wl[-1]
                    wl.pop()
                    continue
                if c[0] == fl:
                    c[0], c[1] = c[1], c[0]
                if c[1] != fl:
                    wl[j] = wl[-1]
                    wl.pop()
                    continue
                if val.get(c[0]):
                    j += 1
                    continue
                found = False
                for k in range(2, len(c)):
                    if not val.get(-c[k]):
                        c[1], c[k] = c[k], c[1]
                        self.watch[c[1]].append(cid)
                        wl[j] = wl[-1]
                        wl.pop()
                        found = True
                        break
                if found:
                    continue
                if val.get(-c[0]):
                    return True
                if not assign(c[0]):
                    return True
                j += 1
        return False


def _rup_check_py(cnf, proof_lines) -> bool:
    """Pure-Python independent forward RUP checker."""
    db = _RUPDB()
    for cl in cnf:
        if not cl:
            return True
        db.add(cl)
    for line in proof_lines:
        t = line.split()
        if not t:
            continue
        if t[0] == "d":
            db.delete([int(x) for x in t[1:-1]])
            continue
        lem = [int(x) for x in t[:-1]]
        if not db.propagate([-l for l in lem]):
            return False
        if not lem:
            return True
        db.add(lem)
    return db.propagate([])


_FAST_RUP_BIN = None


def _get_fast_rup_bin():
    global _FAST_RUP_BIN
    if _FAST_RUP_BIN is not None:
        return _FAST_RUP_BIN or None
    import os
    import shutil
    import subprocess
    from pathlib import Path

    src = Path(__file__).resolve().parent / "rup_check_fast.c"
    if not src.exists() or not shutil.which("gcc"):
        _FAST_RUP_BIN = ""
        return None
    out_bin = f"/tmp/agy2_rup_check_{os.getuid()}"
    need_build = (not os.path.exists(out_bin)) or (os.path.getmtime(out_bin) < os.path.getmtime(src))
    if need_build:
        tmp_bin = f"{out_bin}.{os.getpid()}"
        res = subprocess.run(["gcc", "-O2", "-std=c99", str(src), "-o", tmp_bin], capture_output=True)
        if res.returncode == 0:
            os.replace(tmp_bin, out_bin)
        else:
            if os.path.exists(tmp_bin):
                os.unlink(tmp_bin)
            _FAST_RUP_BIN = ""
            return None
    _FAST_RUP_BIN = out_bin
    return out_bin


def _rup_check_c(cnf, proof_lines, bin_path) -> bool:
    import os
    import subprocess
    import tempfile

    fd_c, p_cnf = tempfile.mkstemp(prefix="agy2_cnf_", suffix=".cnf", dir="/tmp")
    fd_p, p_drup = tempfile.mkstemp(prefix="agy2_drup_", suffix=".drup", dir="/tmp")
    try:
        with os.fdopen(fd_c, "w") as fc:
            for cl in cnf:
                fc.write(" ".join(str(x) for x in cl) + " 0\n")
        with os.fdopen(fd_p, "w") as fp:
            for line in proof_lines:
                fp.write(line if line.endswith("\n") else line + "\n")
        res = subprocess.run([bin_path, p_cnf, p_drup], capture_output=True)
        return res.returncode == 0
    finally:
        for p in (p_cnf, p_drup):
            if os.path.exists(p):
                os.unlink(p)


def rup_check(cnf, proof_lines) -> bool:
    """Return True iff every added lemma in proof_lines is RUP and [] is derived.
    Uses pure-Python checker for small proofs (< 2000 lines) and independent C99 checker
    (`rup_check_fast.c`, compiled to /tmp) for large proofs when gcc is available.
    """
    if len(proof_lines) >= 2000:
        bin_path = _get_fast_rup_bin()
        if bin_path:
            return _rup_check_c(cnf, proof_lines, bin_path)
    return _rup_check_py(cnf, proof_lines)


def self_test_rup_checker():
    """Verify both pure-Python and C99 RUP checkers accept valid UNSAT DRUP and reject bogus SAT proofs."""
    sat_cnf = [[1, 2], [-1, 2]]
    unsat_cnf = [[1, 2], [-1, 2], [1, -2], [-1, -2]]
    sp = Cadical153(bootstrap_with=unsat_cnf, with_proof=True)
    assert not sp.solve()
    valid_proof = sp.get_proof()
    sp.delete()

    # Pure-Python checker
    assert not _rup_check_py(sat_cnf, ["0"]), "py rup_check accepted bogus empty clause on SAT!"
    assert not _rup_check_py(sat_cnf, ["-2 0", "0"]), "py rup_check accepted bogus lemma on SAT!"
    assert _rup_check_py(unsat_cnf, valid_proof), "py rup_check rejected valid DRUP!"

    # C99 checker (if compiled)
    bin_path = _get_fast_rup_bin()
    if bin_path:
        assert not _rup_check_c(sat_cnf, ["0"], bin_path), "C rup_check accepted bogus empty clause on SAT!"
        assert not _rup_check_c(sat_cnf, ["-2 0", "0"], bin_path), "C rup_check accepted bogus lemma on SAT!"
        assert _rup_check_c(unsat_cnf, valid_proof, bin_path), "C rup_check rejected valid DRUP!"


def solve_and_certify(P, forced_pairs=(), anchors=(), certify_rup=True, max_iter=50000):
    """Exact lazy-transitivity solver for AP-free linear order of P.

    Returns dict with keys:
      sat (bool), iters (int), order (list|None), verified_order (bool),
      rup_ok (bool|None), proof_lines (int|None), cnf_clauses (int), core_clauses (int|None).
    """
    P = sorted(set(P))
    n = len(P)
    idx = {x: i for i, x in enumerate(P)}
    S = set(P)

    def var(i, j):
        return i * n - (i * (i + 1)) // 2 + (j - i)

    def lt(i, j):
        return var(i, j) if i < j else -var(j, i)

    base_cl = []
    for u, v in forced_pairs:
        base_cl.append([lt(idx[u], idx[v])])
    for r in anchors:
        for x in P:
            if x > r:
                y = 2 * x - r
                if y in S and y != x:
                    base_cl.append([lt(idx[y], idx[x])])
    for a in range(n):
        pa = P[a]
        for ci in range(a + 1, n):
            sm = pa + P[ci]
            if (sm & 1) == 0:
                mid = sm >> 1
                if mid in S:
                    b = idx[mid]
                    base_cl.append([-lt(a, b), -lt(b, ci)])
                    base_cl.append([-lt(ci, b), -lt(b, a)])

    s = Cadical153(bootstrap_with=base_cl)
    learned_trans = []
    seen_trans = set()
    cap_per_iter = 8 * n
    for it in range(max_iter):
        if not s.solve():
            s.delete()
            full_cnf = base_cl + learned_trans
            rup_ok = None
            plines = None
            if certify_rup:
                sp = Cadical153(bootstrap_with=full_cnf, with_proof=True)
                assert not sp.solve()
                proof = sp.get_proof()
                sp.delete()
                rup_ok = rup_check(full_cnf, proof)
                plines = len(proof)
            return {
                "sat": False, "iters": it, "order": None, "verified_order": False,
                "rup_ok": rup_ok, "proof_lines": plines, "cnf_clauses": len(full_cnf),
                "core_clauses": len(full_cnf) if certify_rup else None,
            }
        m = s.get_model()
        mlen = len(m)
        out_mask = [0] * n
        in_mask = [0] * n
        k = 0
        for i in range(n):
            for j in range(i + 1, n):
                if k < mlen and m[k] > 0:
                    out_mask[i] |= (1 << j)
                    in_mask[j] |= (1 << i)
                else:
                    out_mask[j] |= (1 << i)
                    in_mask[i] |= (1 << j)
                k += 1
        order_idx = sorted(range(n), key=lambda i: -out_mask[i].bit_count())
        added = 0
        for p in range(n):
            i = order_idx[p]
            for r_i in range(p + 1, n):
                j = order_idx[r_i]
                if (out_mask[j] >> i) & 1:
                    common = out_mask[i] & in_mask[j]
                    if common:
                        kv = (common & -common).bit_length() - 1
                        tc = [-lt(i, kv), -lt(kv, j), lt(i, j)]
                        key = tuple(sorted(tc))
                        if key not in seen_trans:
                            seen_trans.add(key)
                            s.add_clause(tc)
                            learned_trans.append(tc)
                            added += 1
                            if added >= cap_per_iter:
                                break
            if added >= cap_per_iter:
                break
        if added == 0:
            s.delete()
            perm = [P[i] for i in order_idx]
            ok, msg = verify_order(perm, forced_pairs=forced_pairs, anchors=anchors)
            assert ok, f"SAT model failed independent verify_order: {msg}"
            return {
                "sat": True, "iters": it, "order": perm, "verified_order": True,
                "rup_ok": None, "proof_lines": None, "cnf_clauses": len(base_cl) + len(learned_trans),
                "core_clauses": None,
            }
    s.delete()
    raise RuntimeError("lazy transitivity did not converge")
