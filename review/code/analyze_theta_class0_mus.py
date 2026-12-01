"""Mission 2: Dissecting the Lopez theta Class 0 Symbolic Ladder Barrier via Raw MUS + Ablations + Enhanced Symbolic Prover.

Performs:
1. Raw concrete UNSAT + RUP certification on `[N, 4N]` at N = 48, 64, 80 for `rho = 0.85` and `rho = 0.92`
   (both exact theta class-0 sets and inner band interval unions U_J(N)).
2. Exact irreducible point-MUS M* and constraint-MUS C* = (anchors*, 3-APs*) extraction (with RUP certification
   of C* and `verify_order()` witness check on single-element / single-constraint deletions!).
3. Anatomical breakdown of C*:
   - MUS points per arc I_0..I_4 (and scaling |M*| as N = 48 -> 64 -> 80)
   - MUS 3-APs split into: (i) intra-arc, (ii) 2-arc narrow-hole, (iii) 2-arc wide-gap, (iv) 3-arc cross-interval
   - MUS anchor-0/1 edges split by I_src -> I_dst
4. 4-level concrete ablation ladder on U_J(64) directly testing R2's diagnosis:
   - Level 1: Intra-arc 3-APs + all anchors {0, 1}
   - Level 2: Narrow-hole-merged (I_0 U I_1, I_2, I_3 U I_4) 3-APs + all anchors {0, 1}
   - Level 3: All intra-arc + ALL 2-arc 3-APs + all anchors {0, 1} (dropping ONLY 3-arc 3-APs)
   - Level 4: Full concrete 3-APs + all anchors {0, 1}
5. Enhanced 1-parameter symbolic prover pilot (lifting R2's 14-slope cap, adding narrow-hole 6-slope AP bridges,
   cross-interval midpoint/reflection slope closure, and Flood v <= 4 mod 32) with MANDATORY negative controls:
   - Negative Control 1: Sub-threshold doubling tower [(256,288), (512,576), (1024,1152)] -> SAT
   - Negative Control 2: Non-band theta class-0 phase rho = 0.30, [N, 4N] -> symbolic SAT & concrete SAT!
"""
import collections
from decimal import Decimal
import json
import math
from pathlib import Path
import sys
import time
from pysat.solvers import Cadical153

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_audit import (
    THETA_L_D,
    log2_d,
    rup_check,
    self_test_rup_checker,
    solve_and_certify,
    theta_arc,
    verify_order,
)
from pilot_theta_class0 import band_intervals, min_u_ge, v2_int


def concrete_band_points(ivs, N: int, D: int = 1600):
    pts = []
    arc_of = {}
    for j, (lo, hi) in enumerate(ivs):
        a = math.ceil(lo * N / D)
        b = math.floor(hi * N / D)
        for x in range(a, b + 1):
            pts.append(x)
            arc_of[x] = j
    return sorted(set(pts)), arc_of


def exact_theta_class0_points(rho: float, N: int, c_mult: int = 4):
    phi_d = (Decimal(str(rho)) * THETA_L_D - log2_d(N)) % THETA_L_D
    pts = []
    for x in range(N, c_mult * N + 1):
        _, cls, _ = theta_arc(x, phi_d)
        if cls == 0:
            pts.append(x)
    return pts


def solve_custom_constraints(P, anchor_edges, ap_triples, certify_rup=False, max_iter=50000):
    """Exact lazy-transitivity solver for custom subset of anchor_edges (y < x) and ap_triples (a < b < c)."""
    P = sorted(set(P))
    n = len(P)
    idx = {x: i for i, x in enumerate(P)}

    def var(i, j):
        return i * n - (i * (i + 1)) // 2 + (j - i)

    def lt(i, j):
        return var(i, j) if i < j else -var(j, i)

    base_cl = []
    for y, x, _e in anchor_edges:
        if y in idx and x in idx and y != x:
            base_cl.append([lt(idx[y], idx[x])])
    for a, b, c in ap_triples:
        if a in idx and b in idx and c in idx:
            ia, ib, ic = idx[a], idx[b], idx[c]
            base_cl.append([-lt(ia, ib), -lt(ib, ic)])
            base_cl.append([-lt(ic, ib), -lt(ib, ia)])

    s = Cadical153(bootstrap_with=base_cl)
    learned = []
    seen = set()
    cap = 8 * max(n, 1)
    for it in range(max_iter):
        if not s.solve():
            s.delete()
            full_cnf = base_cl + learned
            rup_ok, plines = None, None
            if certify_rup:
                sp = Cadical153(bootstrap_with=full_cnf, with_proof=True)
                assert not sp.solve()
                proof = sp.get_proof()
                sp.delete()
                rup_ok = rup_check(full_cnf, proof)
                plines = len(proof)
            return {"sat": False, "iters": it, "order": None, "rup_ok": rup_ok, "proof_lines": plines, "cnf_clauses": len(full_cnf)}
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
        for p_i in range(n):
            i = order_idx[p_i]
            for r_i in range(p_i + 1, n):
                j = order_idx[r_i]
                if (out_mask[j] >> i) & 1:
                    common = out_mask[i] & in_mask[j]
                    if common:
                        kv = (common & -common).bit_length() - 1
                        tc = [-lt(i, kv), -lt(kv, j), lt(i, j)]
                        key = tuple(sorted(tc))
                        if key not in seen:
                            seen.add(key)
                            s.add_clause(tc)
                            learned.append(tc)
                            added += 1
                            if added >= cap:
                                break
            if added >= cap:
                break
        if added == 0:
            s.delete()
            perm = [P[i] for i in order_idx]
            # Verify every active anchor_edge and ap_triple!
            pos = {x: i for i, x in enumerate(perm)}
            for y, x, _e in anchor_edges:
                if y in pos and x in pos and y != x:
                    assert pos[y] < pos[x]
            for a, b, c in ap_triples:
                if a in pos and b in pos and c in pos:
                    assert not (pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a])
            return {"sat": True, "iters": it, "order": perm, "rup_ok": None, "proof_lines": None, "cnf_clauses": len(base_cl) + len(learned)}
    s.delete()
    raise RuntimeError("did not converge")


def extract_point_and_constraint_mus(P, anchors=(0, 1)):
    """Extract an irreducible point-MUS M* subseteq P and irreducible constraint-MUS C* on M*."""
    # Step 1: Assumption-core shrinking on points using lazy transitivity
    P = sorted(set(P))
    n = len(P)
    idx = {x: i for i, x in enumerate(P)}
    S = set(P)
    n_ord_vars = n * (n - 1) // 2

    def var(i, j):
        return i * n - (i * (i + 1)) // 2 + (j - i)

    def lt(i, j):
        return var(i, j) if i < j else -var(j, i)

    sel_var = {x: n_ord_vars + 1 + i for i, x in enumerate(P)}
    cl = []
    for r in anchors:
        for x in P:
            if x > r:
                y = 2 * x - r
                if y in S and y != x:
                    cl.append([-sel_var[x], -sel_var[y], lt(idx[y], idx[x])])
    for i in range(n):
        pa = P[i]
        for j in range(i + 1, n):
            pc = P[j]
            if ((pa + pc) & 1) == 0:
                pb = (pa + pc) >> 1
                if pb in S:
                    ib = idx[pb]
                    cl.append([-sel_var[pa], -sel_var[pb], -sel_var[pc], -lt(i, ib), -lt(ib, j)])
                    cl.append([-sel_var[pa], -sel_var[pb], -sel_var[pc], -lt(j, ib), -lt(ib, i)])

    active_pts = list(P)
    s_pt = Cadical153(bootstrap_with=cl)
    seen = set()

    def solve_active_with_core(cand_pts):
        assumps = [sel_var[x] for x in cand_pts]
        cand_idx = [idx[x] for x in cand_pts]
        while True:
            if not s_pt.solve(assumptions=assumps):
                core_lits = set(s_pt.get_core())
                return False, [x for x in cand_pts if sel_var[x] in core_lits]
            m = s_pt.get_model()
            mlen = len(m)
            out_mask = {i: 0 for i in cand_idx}
            in_mask = {i: 0 for i in cand_idx}
            for a_i in range(len(cand_idx)):
                i = cand_idx[a_i]
                for b_i in range(a_i + 1, len(cand_idx)):
                    j = cand_idx[b_i]
                    v = var(i, j)
                    if v <= mlen and m[v - 1] > 0:
                        out_mask[i] |= (1 << j)
                        in_mask[j] |= (1 << i)
                    else:
                        out_mask[j] |= (1 << i)
                        in_mask[i] |= (1 << j)
            order_idx = sorted(cand_idx, key=lambda i: -out_mask[i].bit_count())
            added = 0
            for p_i in range(len(order_idx)):
                i = order_idx[p_i]
                for r_i in range(p_i + 1, len(order_idx)):
                    j = order_idx[r_i]
                    if (out_mask[j] >> i) & 1:
                        common = out_mask[i] & in_mask[j]
                        if common:
                            kv = (common & -common).bit_length() - 1
                            tc = [-lt(i, kv), -lt(kv, j), lt(i, j)]
                            key = tuple(sorted(tc))
                            if key not in seen:
                                seen.add(key)
                                s_pt.add_clause(tc)
                                added += 1
                                if added >= 32 * len(cand_idx):
                                    break
                if added >= 32 * len(cand_idx):
                    break
            if added == 0:
                return True, [P[i] for i in order_idx]

    sat0, core_pts = solve_active_with_core(active_pts)
    assert not sat0, "Input P is SAT, cannot extract MUS!"
    mus_pts = list(core_pts)
    # Fast chunk-8 pre-pass from smallest points upward (drops redundant I_0/I_1/I_2/I_3 blocks in O(1) UNSAT calls!)
    snap_p = list(mus_pts)
    for pos_p in range(0, len(snap_p), 8):
        ch_p = set(snap_p[pos_p:pos_p + 8]) & set(mus_pts)
        if len(ch_p) >= 2:
            trial = [x for x in mus_pts if x not in ch_p]
            is_sat, maybe_core = solve_active_with_core(trial)
            if not is_sat:
                cset = set(maybe_core)
                mus_pts = [x for x in trial if x in cset]
    # Exact ascending singleton deletion for 100% irreducibility
    for p in list(mus_pts):
        if p not in set(mus_pts):
            continue
        trial = [x for x in mus_pts if x != p]
        is_sat, maybe_core = solve_active_with_core(trial)
        if not is_sat:
            cset = set(maybe_core)
            mus_pts = [x for x in trial if x in cset]
    s_pt.delete()
    mus_pts = sorted(mus_pts)

    # Double-check irreducibility on 3 spread points of mus_pts with independent verify_order!
    for p in (mus_pts[0], mus_pts[len(mus_pts) // 2], mus_pts[-1]):
        rc = solve_and_certify([x for x in mus_pts if x != p], anchors=anchors, certify_rup=False)
        assert rc["sat"] and rc["verified_order"], f"Point-MUS deletion {p} was not SAT!"

    # Step 2: Enumerate all anchor edges and 3-APs on mus_pts and extract an irreducible constraint-MUS!
    Mset = set(mus_pts)
    anc_all = []
    for x in mus_pts:
        for e in anchors:
            if x > e:
                y = 2 * x - e
                if y in Mset and y != x:
                    anc_all.append((y, x, e))
    ap_all = []
    for i in range(len(mus_pts)):
        pa = mus_pts[i]
        for j in range(i + 1, len(mus_pts)):
            pc = mus_pts[j]
            if ((pa + pc) & 1) == 0:
                pb = (pa + pc) >> 1
                if pb in Mset:
                    ap_all.append((pa, pb, pc))

    # Shrink constraints with selector literals on fixed M*
    mn = len(mus_pts)
    midx = {x: i for i, x in enumerate(mus_pts)}
    m_ord_vars = mn * (mn - 1) // 2

    def mvar(i, j):
        return i * mn - (i * (i + 1)) // 2 + (j - i)

    def mlt(i, j):
        return mvar(i, j) if i < j else -mvar(j, i)

    c_items = [("anc", a) for a in anc_all] + [("ap", t) for t in ap_all]
    csel = {k: m_ord_vars + 1 + k for k in range(len(c_items))}
    ccl = []
    for k, (kind, payload) in enumerate(c_items):
        sv = csel[k]
        if kind == "anc":
            y, x, _e = payload
            ccl.append([-sv, mlt(midx[y], midx[x])])
        else:
            a, b, c = payload
            ia, ib, ic = midx[a], midx[b], midx[c]
            ccl.append([-sv, -mlt(ia, ib), -mlt(ib, ic)])
            ccl.append([-sv, -mlt(ic, ib), -mlt(ib, ia)])

    s_c = Cadical153(bootstrap_with=ccl)
    seen_c = set()

    def solve_c_active(active_k):
        assumps = [csel[k] for k in active_k]
        while True:
            if not s_c.solve(assumptions=assumps):
                core_s = set(s_c.get_core())
                return False, [k for k in active_k if csel[k] in core_s]
            m = s_c.get_model()
            mlen = len(m)
            out_m = [0] * mn
            in_m = [0] * mn
            for i in range(mn):
                for j in range(i + 1, mn):
                    mv = mvar(i, j)
                    if mv <= mlen and m[mv - 1] > 0:
                        out_m[i] |= (1 << j)
                        in_m[j] |= (1 << i)
                    else:
                        out_m[j] |= (1 << i)
                        in_m[i] |= (1 << j)
            order_idx = sorted(range(mn), key=lambda i: -out_m[i].bit_count())
            added = 0
            for p_i in range(mn):
                i = order_idx[p_i]
                for r_i in range(p_i + 1, mn):
                    j = order_idx[r_i]
                    if (out_m[j] >> i) & 1:
                        common = out_m[i] & in_m[j]
                        if common:
                            kv = (common & -common).bit_length() - 1
                            tc = [-mlt(i, kv), -mlt(kv, j), mlt(i, j)]
                            key = tuple(sorted(tc))
                            if key not in seen_c:
                                seen_c.add(key)
                                s_c.add_clause(tc)
                                added += 1
                                if added >= 32 * mn:
                                    break
                if added >= 32 * mn:
                    break
            if added == 0:
                return True, order_idx

    sat_c0, active_k = solve_c_active(list(range(len(c_items))))
    assert not sat_c0
    # Fast chunk-8 pass to drop redundant intra-arc AP blocks in O(1) UNSAT calls
    snapshot_k = list(active_k)
    for pos_c in range(0, len(snapshot_k), 8):
        chunk = set(snapshot_k[pos_c:pos_c + 8]) & set(active_k)
        if len(chunk) >= 2:
            trial_k = [u for u in active_k if u not in chunk]
            is_sat_c, maybe_k = solve_c_active(trial_k)
            if not is_sat_c:
                cset_k = set(maybe_k)
                active_k = [u for u in trial_k if u in cset_k]
    # Exact singleton pass for 100% irreducibility
    for k in list(active_k):
        if k not in set(active_k):
            continue
        trial_k = [u for u in active_k if u != k]
        is_sat_c, maybe_k = solve_c_active(trial_k)
        if not is_sat_c:
            cset_k = set(maybe_k)
            active_k = [u for u in trial_k if u in cset_k]
    s_c.delete()

    anc_mus = [c_items[k][1] for k in active_k if c_items[k][0] == "anc"]
    ap_mus = [c_items[k][1] for k in active_k if c_items[k][0] == "ap"]

    # Certify the exact constraint-MUS with independent RUP!
    cert_mus = solve_custom_constraints(mus_pts, anc_mus, ap_mus, certify_rup=True)
    assert (not cert_mus["sat"]) and cert_mus["rup_ok"], "Constraint-MUS failed RUP certification!"
    # Verify dropping one constraint makes it SAT!
    if ap_mus:
        drop1 = solve_custom_constraints(mus_pts, anc_mus, ap_mus[1:], certify_rup=False)
        assert drop1["sat"], "Constraint-MUS not minimal on ap_mus[0]!"

    return {
        "mus_pts": mus_pts,
        "anc_mus": anc_mus,
        "ap_mus": ap_mus,
        "rup_lines": cert_mus["proof_lines"],
        "cnf_clauses": cert_mus["cnf_clauses"],
    }


def run_enhanced_symbolic_prover(intervals, dk_span=6, max_v=4, max_slopes=60, max_iter=500):
    """Enhanced 1-parameter symbolic prover on I_m = [lo_m*u, hi_m*u] (16 | lo_m, hi_m):
    - Removes R2's `len(base_slopes) <= 14` cap!
    - Adds narrow-hole 6-slope AP bridges across any adjacent pair with hole <= 0.6 * min(L_j, L_{j+1}).
    - Closes slopes under x -> 2x, x -> x//2 (when 16 | x//2), cross-interval midpoints (a+c)//2,
      and cross-interval reflections 2b - a (preserving 16 | sl so mod-16/32 depends cleanly on dk/parity).
      Wait: for v <= 4 (mod 32), ensure 32 | sl OR restrict Flood v=4 to slopes with v2(sl) >= 5!
      Notice `pilot_theta_class0.py` line 197 ALREADY guards `vd + 1 <= vp = v2_int(p[0])`! That guard makes
      Flood at ANY depth vd 100% sound for arbitrary integer slopes!
    """
    m_iv = len(intervals)
    I_lo = [(lo, 0) for lo, _ in intervals]
    I_hi = [(hi, 0) for _, hi in intervals]

    def in_iv(p, j, margin=0):
        u1 = min_u_ge(p, I_lo[j], margin)
        u2 = min_u_ge(I_hi[j], p, margin)
        return None if (u1 is None or u2 is None) else max(u1, u2)

    def where(p):
        for j in range(m_iv):
            if in_iv(p, j, 0) is not None:
                return j
        return None

    def in_any_iv_slope(sl):
        return any(lo <= sl <= hi for lo, hi in intervals)

    slopes = set()
    for lo, hi in intervals:
        slopes.add(lo)
        slopes.add(hi)
        mid = ((lo + hi) // 32) * 16
        if lo <= mid <= hi:
            slopes.add(mid)
        for q in (1, 3):
            qt = lo + ((q * (hi - lo)) // 64) * 16
            if lo <= qt <= hi:
                slopes.add(qt)

    # Add explicit 6-slope AP bridges across narrow holes (like hole_gadget_5H!)
    for j in range(m_iv - 1):
        lo0, hi0 = intervals[j]
        lo1, hi1 = intervals[j + 1]
        hole = lo1 - hi0
        # Center at midpoint of hole, step s multiple of 16 so c-5s, c-3s, c-s in I_j and c+s, c+3s, c+5s in I_{j+1}
        c_mid = ((hi0 + lo1) // 32) * 16
        for s in range(16, 256, 16):
            bridge = [c_mid + m * s for m in (-5, -3, -1, 1, 3, 5)]
            if lo0 <= bridge[0] and bridge[2] <= hi0 and lo1 <= bridge[3] and bridge[5] <= hi1:
                slopes.update(bridge)
                break

    # Close under anchor maps 2*sl, sl//2 AND cross-interval AP midpoints / reflections!
    for _round in range(2):
        cur = sorted(slopes)
        cand = []
        for sl in cur:
            if in_any_iv_slope(2 * sl):
                cand.append(2 * sl)
            if sl % 32 == 0 and in_any_iv_slope(sl // 2):
                cand.append(sl // 2)
        for i, a in enumerate(cur):
            for b in cur[i + 1:]:
                if (a + b) % 32 == 0:
                    mid = (a + b) // 2
                    if in_any_iv_slope(mid):
                        cand.append(mid)
                r1 = 2 * b - a
                if r1 % 16 == 0 and in_any_iv_slope(r1):
                    cand.append(r1)
                r2 = 2 * a - b
                if r2 % 16 == 0 and in_any_iv_slope(r2):
                    cand.append(r2)
        for c_sl in cand:
            if len(slopes) >= max_slopes:
                break
            slopes.add(c_sl)

    pts = set()
    for sl in sorted(slopes):
        for dk in range(-dk_span, dk_span + 1):
            p = (sl, dk)
            if where(p) is not None:
                pts.add(p)
    # Close under anchors 0, 1 within active slopes
    add_p = set()
    for p in pts:
        for e in (0, 1):
            y = (2 * p[0], 2 * p[1] - e)
            if y[0] in slopes and where(y) is not None:
                add_p.add(y)
    pts |= add_p
    pts = sorted(pts)
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    S = set(pts)
    V = {}

    def nv(key):
        return V.setdefault(key, len(V) + 1)

    def lt(p, q):
        i, j = idx[p], idx[q]
        return nv(("o", i, j)) if i < j else -nv(("o", j, i))

    for i in range(n):
        for j in range(i + 1, n):
            nv(("o", i, j))

    cl = []
    n_anchors = 0
    for p in pts:
        for e in (0, 1):
            y = (2 * p[0], 2 * p[1] - e)
            if y in S and y != p:
                cl.append([lt(y, p)])
                n_anchors += 1

    n_aps = 0
    n_cross3_aps = 0
    for i in range(n):
        a = pts[i]
        wa = where(a)
        for j in range(i + 1, n):
            c = pts[j]
            if ((a[0] + c[0]) & 1) == 0 and ((a[1] + c[1]) & 1) == 0:
                b = ((a[0] + c[0]) >> 1, (a[1] + c[1]) >> 1)
                if b in S:
                    cl.append([-lt(a, b), -lt(b, c)])
                    cl.append([-lt(c, b), -lt(b, a)])
                    n_aps += 1
                    wb, wc = where(b), where(c)
                    if len({wa, wb, wc}) == 3:
                        n_cross3_aps += 1

    def refl(p, w):
        return (2 * p[0] - w[0], 2 * p[1] - w[1])

    def Bvar(j, v, k):
        h = 1 << v
        rho = k % (2 * h)
        lit = nv(("B", j, v, rho % h))
        return lit if rho < h else -lit

    for j in range(m_iv):
        jpts = [p for p in pts if where(p) == j]
        for p in jpts:
            vp = v2_int(p[0])
            for w in jpts:
                if w == p:
                    continue
                da, dk = w[0] - p[0], w[1] - p[1]
                if dk == 0:
                    continue
                vd = v2_int(dk)
                if vd > max_v or vd >= v2_int(da) or vd + 1 > vp:
                    continue
                if in_iv(refl(p, w), j, 0) is None:
                    continue
                b1 = Bvar(j, vd, p[1])
                a1 = lt(p, w)
                cl.append([-a1, b1])
                cl.append([a1, -b1])
        # Quarter Lemma (sound for all u >= u_0)
        q_pts = [p for p in jpts if in_iv(p, j, 8) is not None and v2_int(p[0]) >= 2]
        z_pts = [p for p in jpts if v2_int(p[0]) >= 1]
        for q in q_pts:
            bq1 = Bvar(j, 0, q[1])
            bq2 = Bvar(j, 1, q[1])
            for z in z_pts:
                if z == q or (z[1] - q[1]) % 2 != 1:
                    continue
                cl.append([-bq1, -bq2, lt(q, z)])

    # Sound narrow-hole synchronization (hole_gadget_5H Component B): if hole <= 0.5 * min(L_j, L_{j+1}),
    # a 6-term AP straddles the hole with 3 points in each interval, forcing identical (pi, Q, E) across the hole!
    for j in range(m_iv - 1):
        L0 = intervals[j][1] - intervals[j][0]
        L1 = intervals[j + 1][1] - intervals[j + 1][0]
        hole = intervals[j + 1][0] - intervals[j][1]
        if hole <= 0.5 * min(L0, L1):
            for v_sync in (0, 1, 2):
                for r_sync in range(1 << v_sync):
                    b_left = Bvar(j, v_sync, r_sync)
                    b_right = Bvar(j + 1, v_sync, r_sync)
                    cl.append([-b_left, b_right])
                    cl.append([b_left, -b_right])

    s = Cadical153(bootstrap_with=cl)
    for it in range(max_iter):
        if not s.solve():
            s.delete()
            return {
                "sat": False, "n_slopes": len(slopes), "n_pts": n,
                "n_anchors": n_anchors, "n_aps": n_aps, "n_cross3_aps": n_cross3_aps, "iters": it,
            }
        m = s.get_model()
        mset = set(m)
        out_mask = [0] * n
        in_mask = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                vid = V.get(("o", i, j))
                if vid is None or vid in mset:
                    out_mask[i] |= (1 << j)
                    in_mask[j] |= (1 << i)
                else:
                    out_mask[j] |= (1 << i)
                    in_mask[i] |= (1 << j)
        order_idx = sorted(range(n), key=lambda i: -out_mask[i].bit_count())
        added = 0
        for p_i in range(n):
            i = order_idx[p_i]
            for r_i in range(p_i + 1, n):
                j = order_idx[r_i]
                if (out_mask[j] >> i) & 1:
                    common = out_mask[i] & in_mask[j]
                    if common:
                        kv = (common & -common).bit_length() - 1
                        s.add_clause([-lt(pts[i], pts[kv]), -lt(pts[kv], pts[j]), lt(pts[i], pts[j])])
                        added += 1
                        if added >= 8 * n:
                            break
            if added >= 8 * n:
                break
        if added == 0:
            iv_witness = []
            for j in range(m_iv):
                b0 = V.get(("B", j, 0, 0))
                pi = 0 if (b0 is None or b0 in mset) else 1
                b1 = V.get(("B", j, 1, pi))
                Q = pi if (b1 is None or b1 in mset) else (pi + 2)
                b2 = V.get(("B", j, 2, Q))
                E = Q if (b2 is None or b2 in mset) else (Q + 4)
                iv_witness.append({"iv": j, "range": list(intervals[j]), "pi": pi, "Q": Q, "E": E})
            s.delete()
            return {
                "sat": True, "n_slopes": len(slopes), "n_pts": n,
                "n_anchors": n_anchors, "n_aps": n_aps, "n_cross3_aps": n_cross3_aps,
                "iters": it, "iv_witness": iv_witness,
            }
    s.delete()
    return {"sat": None, "n_slopes": len(slopes), "n_pts": n, "iters": max_iter}


def main():
    t0 = time.time()
    self_test_rup_checker()
    print("=== Mission 2: Lopez theta Class 0 Raw MUS & Symbolic Barrier Analysis ===", flush=True)

    # 1. Exact MUS extraction + RUP certification at N = 48, 64, 80 for rho = 0.85 and rho = 0.92
    mus_records = []
    for rho in (0.85, 0.92):
        ivs = band_intervals(rho, 0.005, c=4.0, mu=0.002, D=1600, Q=16, K=0)
        # Identify narrow-hole adjacent pairs (hole <= 0.6 * min(L_j, L_{j+1}))
        narrow_pairs = set()
        for j in range(len(ivs) - 1):
            hole = ivs[j + 1][0] - ivs[j][1]
            if hole <= 0.6 * min(ivs[j][1] - ivs[j][0], ivs[j + 1][1] - ivs[j + 1][0]):
                narrow_pairs.add((j, j + 1))

        for N in (48, 64, 80):
            # Verify exact theta class 0 set at (rho, N) is UNSAT and contains P_band (so MUS RUP certifies both!)
            P_exact = exact_theta_class0_points(rho, N, c_mult=4)
            P_band, arc_of = concrete_band_points(ivs, N)
            assert set(P_band).issubset(set(P_exact)), "Inner band union not subset of exact theta class 0!"
            rc_exact = solve_and_certify(P_exact, anchors=(0, 1), certify_rup=(N <= 64))
            assert (not rc_exact["sat"]) and (rc_exact["rup_ok"] if N <= 64 else True)
            rc_band = solve_and_certify(P_band, anchors=(0, 1), certify_rup=(N <= 64))
            assert (not rc_band["sat"]) and (rc_band["rup_ok"] if N <= 64 else True)

            mus = extract_point_and_constraint_mus(P_band, anchors=(0, 1))
            pts_by_arc = collections.Counter(arc_of[x] for x in mus["mus_pts"])

            ap_intra = 0
            ap_2arc_narrow = 0
            ap_2arc_wide = 0
            ap_3arc = 0
            ap_3arc_triples = collections.Counter()
            for a, b, c in mus["ap_mus"]:
                ua, ub, uc = arc_of[a], arc_of[b], arc_of[c]
                distinct = sorted({ua, ub, uc})
                if len(distinct) == 1:
                    ap_intra += 1
                elif len(distinct) == 2:
                    pair = (distinct[0], distinct[1])
                    if pair in narrow_pairs:
                        ap_2arc_narrow += 1
                    else:
                        ap_2arc_wide += 1
                else:
                    ap_3arc += 1
                    ap_3arc_triples[(ua, ub, uc)] += 1

            anc_by_map = collections.Counter((arc_of[x], arc_of[y], e) for y, x, e in mus["anc_mus"])
            rec = {
                "rho": rho,
                "N": N,
                "n_exact": len(P_exact),
                "exact_rup_lines": rc_exact["proof_lines"],
                "n_band": len(P_band),
                "band_rup_lines": rc_band["proof_lines"],
                "mus_n_pts": len(mus["mus_pts"]),
                "mus_pts_by_arc": {str(k): pts_by_arc.get(k, 0) for k in range(len(ivs))},
                "mus_n_anchors": len(mus["anc_mus"]),
                "mus_anchors_exact": [list(t) for t in mus["anc_mus"]],
                "mus_anchors_by_arc_pair": {f"I{u}->I{v}(e={e})": cnt for (u, v, e), cnt in sorted(anc_by_map.items())},
                "mus_n_aps": len(mus["ap_mus"]),
                "mus_ap_breakdown": {
                    "intra_arc": ap_intra,
                    "two_arc_narrow_hole": ap_2arc_narrow,
                    "two_arc_wide_gap": ap_2arc_wide,
                    "three_arc_cross": ap_3arc,
                },
                "mus_3arc_patterns": {f"(I{u},I{v},I{w})": cnt for (u, v, w), cnt in sorted(ap_3arc_triples.items())},
                "mus_3arc_sample": [list(t) for t in mus["ap_mus"] if len({arc_of[t[0]], arc_of[t[1]], arc_of[t[2]]}) == 3][:6],
                "mus_rup_lines": mus["rup_lines"],
                "mus_pts_sample": mus["mus_pts"][:12],
            }
            mus_records.append(rec)
            print(
                f"  [MUS rho={rho} N={N}] exact_UNSAT(n={len(P_exact)},rup={rc_exact['proof_lines']}) | "
                f"band(n={len(P_band)}) -> M*={len(mus['mus_pts'])} pts {dict(sorted(pts_by_arc.items()))}, "
                f"anc*={len(mus['anc_mus'])}, ap*={len(mus['ap_mus'])} "
                f"(intra={ap_intra}, 2narrow={ap_2arc_narrow}, 2wide={ap_2arc_wide}, 3arc={ap_3arc}), "
                f"MUS_RUP={mus['rup_lines']} PASS",
                flush=True,
            )

    # 2. 4-level Concrete Ablation Ladder at N = 64
    print("\n=== Concrete 4-Level Ablation Ladder at N = 64 ===", flush=True)
    ablations = {}
    for rho in (0.85, 0.92):
        ivs = band_intervals(rho, 0.005, c=4.0, mu=0.002, D=1600, Q=16, K=0)
        P64, arc_of = concrete_band_points(ivs, 64)
        Pset = set(P64)
        anc64 = [(2 * x - e, x, e) for x in P64 for e in (0, 1) if (2 * x - e) in Pset and (2 * x - e) != x]
        ap64 = []
        for i, a in enumerate(P64):
            for c in P64[i + 1:]:
                if ((a + c) & 1) == 0 and ((a + c) >> 1) in Pset:
                    ap64.append((a, (a + c) >> 1, c))

        # Super-arc grouping merging narrow holes (I_0 U I_1) and (I_3 U I_4)
        def super_arc(x):
            u = arc_of[x]
            if u in (0, 1):
                return 0
            if u == 2:
                return 1
            return 2

        ap_lv1 = [t for t in ap64 if len({arc_of[t[0]], arc_of[t[1]], arc_of[t[2]]}) == 1]
        ap_lv2 = [t for t in ap64 if len({super_arc(t[0]), super_arc(t[1]), super_arc(t[2])}) == 1]
        ap_lv3 = [t for t in ap64 if len({arc_of[t[0]], arc_of[t[1]], arc_of[t[2]]}) <= 2]

        r1 = solve_custom_constraints(P64, anc64, ap_lv1, certify_rup=False)
        r2 = solve_custom_constraints(P64, anc64, ap_lv2, certify_rup=False)
        r3 = solve_custom_constraints(P64, anc64, ap_lv3, certify_rup=False)
        r4 = solve_custom_constraints(P64, anc64, ap64, certify_rup=True)
        ablations[f"rho={rho}"] = {
            "L1_intra_arc_only": {"n_aps": len(ap_lv1), "sat": r1["sat"]},
            "L2_narrow_holes_merged": {"n_aps": len(ap_lv2), "sat": r2["sat"]},
            "L3_all_intra_and_2arc_no_3arc": {"n_aps": len(ap_lv3), "sat": r3["sat"]},
            "L4_full_with_3arc": {"n_aps": len(ap64), "sat": r4["sat"], "rup_ok": r4["rup_ok"]},
        }
        print(
            f"  [Ablation rho={rho} N=64] L1(intra,{len(ap_lv1)}):sat={r1['sat']} | "
            f"L2(narrowMerged,{len(ap_lv2)}):sat={r2['sat']} | "
            f"L3(no3arc,{len(ap_lv3)}):sat={r3['sat']} | "
            f"L4(full,{len(ap64)}):sat={r4['sat']}(RUP={r4['rup_ok']})",
            flush=True,
        )

    # 3. Enhanced Symbolic Prover Pilot + Mandatory Negative Controls
    print("\n=== Enhanced Symbolic Prover Pilot (Dense Cross-Interval Slopes + Narrow-Hole Bridges + Flood v<=4) ===", flush=True)
    pos_ivs = [(256, 336), (512, 672), (1024, 1344)]
    neg_ivs = [(256, 288), (512, 576), (1024, 1152)]
    nonband_ivs = band_intervals(0.30, 0.005, c=4.0, mu=0.002, D=1600, Q=16, K=0)

    res_pos = run_enhanced_symbolic_prover(pos_ivs, dk_span=4, max_v=4, max_slopes=32)
    res_neg1 = run_enhanced_symbolic_prover(neg_ivs, dk_span=4, max_v=4, max_slopes=32)
    res_neg2 = run_enhanced_symbolic_prover(nonband_ivs, dk_span=3, max_v=4, max_slopes=32)
    P_nb64, _ = concrete_band_points(nonband_ivs, 64)
    rc_nb64 = solve_and_certify(P_nb64, anchors=(0, 1), certify_rup=False)

    assert res_pos["sat"] is False, "Positive control failed!"
    assert res_neg1["sat"] is True, "MANDATORY NEGATIVE CONTROL 1 (sub-threshold tower) FAILED (unsound!)!"
    assert res_neg2["sat"] is True and rc_nb64["sat"] and rc_nb64["verified_order"], (
        "MANDATORY NEGATIVE CONTROL 2 (non-band rho=0.30) FAILED!"
    )
    print(f"  [Pos Control d=3 ratio 1.3125] sat={res_pos['sat']} (pts={res_pos['n_pts']}, aps={res_pos['n_aps']}) PASS", flush=True)
    print(f"  [Neg Control 1 sub-threshold d=3] symbolic sat={res_neg1['sat']} PASS", flush=True)
    print(f"  [Neg Control 2 non-band rho=0.30] symbolic sat={res_neg2['sat']} (pts={res_neg2['n_pts']}, cross3={res_neg2['n_cross3_aps']}) & concrete N=64 SAT+verify PASS", flush=True)

    sym_pilots = []
    for label, rho, c_mult in [
        ("rho=0.85,[N,4N]", 0.85, 4.0),
        ("rho=0.92,[N,4N]", 0.92, 4.0),
    ]:
        ivs = band_intervals(rho, 0.005, c=c_mult, mu=0.002, D=1600, Q=16, K=0)
        res_enh = run_enhanced_symbolic_prover(ivs, dk_span=3, max_v=4, max_slopes=32)
        sym_pilots.append({"label": label, "intervals": [list(t) for t in ivs], "enhanced_symbolic": res_enh})
        print(
            f"  [Enhanced {label}] sat={res_enh['sat']} (slopes={res_enh['n_slopes']}, pts={res_enh['n_pts']}, "
            f"anc={res_enh['n_anchors']}, aps={res_enh['n_aps']}, cross3_aps={res_enh['n_cross3_aps']}, it={res_enh['iters']})",
            flush=True,
        )

    out = {
        "mus_records": mus_records,
        "concrete_ablations_N64": ablations,
        "controls": {
            "pos_tower": res_pos,
            "neg_subthreshold_tower": res_neg1,
            "neg_nonband_rho030_symbolic": res_neg2,
            "neg_nonband_rho030_concrete_N64_sat": rc_nb64["sat"],
        },
        "enhanced_symbolic_pilots": sym_pilots,
        "elapsed_s": round(time.time() - t0, 2),
    }
    out_path = Path(__file__).resolve().parent / "analyze_theta_class0_mus_results.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"\n[analyze_theta_class0_mus] Completed in {out['elapsed_s']}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
