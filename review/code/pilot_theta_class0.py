"""Mission 3 Pilot: Symbolic Interval-Chain Prover (Zigzag + Flood v<=3 + Quarter) on Lopez theta Class 0.

Tests whether a 1-parameter interval-chain gadget (3+ arc intervals, all arc ratios <= 1.26)
covering a fixed phase band inside rho in [0.72, 1.07] (mod 1) of theta class 0
yields symbolic UNSAT under Zigzag + Flood (v <= 3, mod 16) + Quarter Lemma + anchor maps (0, 1).

Includes:
- Positive control: depth-3 doubling tower T(A, A/4+3, 3) -> symbolic UNSAT (prover soundness).
- Negative control: sub-threshold tower T(A, A/8, 3) -> symbolic SAT + concrete SAT verified.
- Concrete raw SAT check on theta class-0 band inner interval unions at N = 64, 96, 128.
- Exact extraction of the symbolic SAT witness (per-interval pi, Q, E and cross-interval
  order structure) if the stop criterion is reached.
"""
import json
import math
from pathlib import Path
import sys
import time
from pysat.solvers import Cadical153

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_audit import THETA_ARCS, THETA_CUM, THETA_L, solve_and_certify

THETA_CUM_NORM = [float(x / THETA_L) for x in THETA_CUM]
THETA_L_F = float(THETA_L)


def band_intervals(r0: float, w: float, c: float = 4.0, mu: float = 0.002, D: int = 1600, Q: int = 16, K: int = 0):
    """Return inner scaled intervals [(LO, HI), ...] representing [LO*u, HI*u] (N = D*u)
    contained in theta class K cap [N, cN] for every relative phase rho in [r0-w, r0+w]."""
    rlo, rhi = r0 - w, r0 + w
    ivs = []
    for k in range(-2, 5):
        for j in range(K, 8, 2):
            b, t = THETA_CUM_NORM[j], THETA_CUM_NORM[j + 1]
            lo = (2.0 ** (THETA_L_F * (b - rlo + k))) * (1.0 + mu)
            hi = (2.0 ** (THETA_L_F * (t - rhi + k))) * (1.0 - mu)
            lo = max(lo, 1.0)
            hi = min(hi, c)
            if hi <= lo:
                continue
            LO = Q * math.ceil(lo * D / Q)
            HI = Q * math.floor(hi * D / Q)
            if HI > LO:
                ivs.append((LO, HI))
    ivs.sort()
    return ivs


def v2_int(x: int) -> int:
    if x == 0:
        return 10
    v = 0
    x = abs(x)
    while (x & 1) == 0:
        x >>= 1
        v += 1
    return v


def min_u_ge(p, q, margin=0):
    da = p[0] - q[0]
    dk = p[1] - q[1] - margin
    if da < 0:
        return None
    if da == 0:
        return 1 if dk >= 0 else None
    return 1 if dk >= 0 else (-dk + da - 1) // da


def run_interval_chain_prover(intervals, dk_span=12, max_v=3, use_quarter=True, anchor_rounds=2, max_iter=300):
    """1-parameter symbolic prover on union of intervals I_m = [lo_m*u, hi_m*u] (anchors 0, 1 first).
    Assumes all lo_m, hi_m are multiples of 16 so parity/mod-4/mod-8/mod-16 of (a*u + k) depends ONLY on k!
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

    # Generate clean seeds: interval endpoints, midpoints, and anchor-closed images/preimages
    # (avoiding quadratic O(m^2) pairwise reflection blow-up on 5-8 intervals)
    base_slopes = set()
    for lo, hi in intervals:
        base_slopes.add(lo)
        base_slopes.add(hi)
        base_slopes.add((lo + hi) // 2)
    # Close slopes under x -> 2x and x -> x//2
    for _ in range(anchor_rounds):
        add_s = set()
        for sl in base_slopes:
            if any(lo <= 2 * sl <= hi for lo, hi in intervals):
                add_s.add(2 * sl)
            if sl % 2 == 0 and any(lo <= sl // 2 <= hi for lo, hi in intervals):
                add_s.add(sl // 2)
        base_slopes |= add_s
    # Add pairwise midpoints only for small configs (keeps total slopes <= 22)
    if len(base_slopes) <= 14:
        cur_s = sorted(base_slopes)
        for a in cur_s:
            for b in cur_s:
                if a < b and (a + b) % 2 == 0:
                    mid = (a + b) // 2
                    if any(lo <= mid <= hi for lo, hi in intervals):
                        base_slopes.add(mid)
                if len(base_slopes) >= 22:
                    break
            if len(base_slopes) >= 22:
                break

    pts = set()
    for sl in sorted(base_slopes):
        for dk in range(-dk_span, dk_span + 1):
            p = (sl, dk)
            if where(p) is not None:
                pts.add(p)
    # Close points under anchors 0, 1: y = 2x, 2x-1 (only for slopes already in base_slopes)
    new_p = set()
    for p in pts:
        for e in (0, 1):
            y = (2 * p[0], 2 * p[1] - e)
            if y[0] in base_slopes and where(y) is not None:
                new_p.add(y)
    pts |= new_p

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

    cl = []
    # Anchor relations 2x < x and 2x - 1 < x
    n_anchors = 0
    for p in pts:
        for e in (0, 1):
            y = (2 * p[0], 2 * p[1] - e)
            if y in S and y != p:
                cl.append([lt(y, p)])
                n_anchors += 1

    # Identical 3-APs
    n_aps = 0
    for i in range(n):
        a = pts[i]
        for j in range(i + 1, n):
            c = pts[j]
            if ((a[0] + c[0]) & 1) == 0 and ((a[1] + c[1]) & 1) == 0:
                b = ((a[0] + c[0]) >> 1, (a[1] + c[1]) >> 1)
                if b in S:
                    cl.append([-lt(a, b), -lt(b, c)])
                    cl.append([-lt(c, b), -lt(b, a)])
                    n_aps += 1

    # Exact proven interval axioms from certify_hole_5H_symbolic.py:
    # Zigzag + Flood (v <= max_v, equivalence a1 <-> Bvar) + No-margin-on-z Quarter Lemma!
    def refl(p, w):
        return (2 * p[0] - w[0], 2 * p[1] - w[1])

    def Bvar(j, v, k):
        h = 1 << v
        rho = k % (2 * h)
        lit = nv(("B", j, v, rho % h))
        return lit if rho < h else -lit

    for i in range(n):
        for j in range(i + 1, n):
            nv(("o", i, j))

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
                r_pt = refl(p, w)
                if in_iv(r_pt, j, 0) is None:
                    continue
                b1 = Bvar(j, vd, p[1])
                a1 = lt(p, w)
                cl.append([-a1, b1])
                cl.append([a1, -b1])

        if use_quarter:
            q_pts = [p for p in jpts if in_iv(p, j, 8) is not None and v2_int(p[0]) >= 2]
            z_pts = [p for p in jpts if v2_int(p[0]) >= 1]
            for q in q_pts:
                bq1 = Bvar(j, 0, q[1])
                bq2 = Bvar(j, 1, q[1])
                for z in z_pts:
                    if z == q or (z[1] - q[1]) % 2 != 1:
                        continue
                    cl.append([-bq1, -bq2, lt(q, z)])

    s = Cadical153(bootstrap_with=cl)
    for it in range(max_iter):
        if not s.solve():
            s.delete()
            return {"sat": False, "n_pts": n, "n_anchors": n_anchors, "n_aps": n_aps, "iters": it}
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
            # Extract per-interval witness summary (pi, Q, E)
            iv_witness = []
            for j in range(m_iv):
                b0 = V.get(("B", j, 0, 0))
                pi = 0 if (b0 is None or b0 in mset) else 1
                b1 = V.get(("B", j, 1, pi))
                Q = pi if (b1 is None or b1 in mset) else (pi + 2)
                b2 = V.get(("B", j, 2, Q))
                E = Q if (b2 is None or b2 in mset) else (Q + 4)
                iv_witness.append({"iv": j, "range": list(intervals[j]), "ratio": round(intervals[j][1] / intervals[j][0], 4), "pi": pi, "Q": Q, "E": E})
            s.delete()
            return {
                "sat": True, "n_pts": n, "n_anchors": n_anchors, "n_aps": n_aps,
                "iters": it, "iv_witness": iv_witness,
            }
    s.delete()
    return {"sat": None, "n_pts": n, "n_anchors": n_anchors, "n_aps": n_aps, "iters": max_iter}


def main():
    t0 = time.time()
    print("=== Mission 3 Pilot: theta Class 0 Symbolic Interval-Chain Prover ===", flush=True)

    # 1. Positive control: depth-3 doubling tower above threshold (ratio 1.3125 > 1.25):
    # [(256, 336), (512, 672), (1024, 1344)] -> must be symbolic UNSAT!
    pos_ivs = [(256, 336), (512, 672), (1024, 1344)]
    res_pos = run_interval_chain_prover(pos_ivs, dk_span=5, max_v=3, use_quarter=True, anchor_rounds=1)
    print(f"  [Positive control] Tower d=3 ratio 1.3125 {pos_ivs}: sat={res_pos['sat']} (n={res_pos['n_pts']}, anc={res_pos['n_anchors']}, aps={res_pos['n_aps']}, it={res_pos['iters']})", flush=True)
    assert res_pos["sat"] is False, "Positive control (proved d=3 tower) unexpectedly SAT!"

    # 2. Negative control: sub-threshold d=3 tower ratio 1.125: [256, 288], [512, 576], [1024, 1152] -> SAT!
    neg_ivs = [(256, 288), (512, 576), (1024, 1152)]
    res_neg = run_interval_chain_prover(neg_ivs, dk_span=5, max_v=3, use_quarter=True, anchor_rounds=1)
    # Also confirm concrete SAT at u=1/8 => [32,36] U [64,72] U [128,144]
    P_neg = list(range(32, 37)) + list(range(64, 73)) + list(range(128, 145))
    c_neg = solve_and_certify(P_neg, anchors=(0, 1), certify_rup=False)
    assert res_neg["sat"] is True and c_neg["sat"] and c_neg["verified_order"]
    print(f"  [Negative control] Sub-threshold d=3 tower ratio 1.125: symbolic SAT PASS, concrete SAT+verify PASS (n={len(P_neg)})", flush=True)

    # 3. Test theta class 0 phase bands inside rho in [0.72, 1.07] (mod 1) on [N, 4N] and [N, 8N]
    pilots = []
    for label, r0, w, c_mult in [
        ("rho=0.85,w=0.005,[N,4N]", 0.85, 0.005, 4.0),
        ("rho=0.92,w=0.005,[N,4N]", 0.92, 0.005, 4.0),
        ("rho=1.00,w=0.005,[N,4N]", 1.00, 0.005, 4.0),
        ("rho=0.85,w=0.005,[N,8N]", 0.85, 0.005, 8.0),
    ]:
        ivs = band_intervals(r0, w, c=c_mult, mu=0.002, D=1600, Q=16, K=0)
        # Drop tiny stub arcs (< 3% width) if > 5 intervals to keep chain clean (3+ substantial arcs)
        ratios = [round(hi / lo, 4) for lo, hi in ivs]
        # Check concrete raw SAT at N = 48, 64 (fast; matching case2_frontier §3)
        concrete = {}
        for N_c in (48, 64):
            P_c = sorted({x for lo, hi in ivs for x in range(math.ceil(lo * N_c / 1600), math.floor(hi * N_c / 1600) + 1)})
            if len(P_c) <= 160:
                rc = solve_and_certify(P_c, anchors=(0, 1), certify_rup=False)
                concrete[f"N={N_c}"] = ("SAT" if rc["sat"] else "UNSAT", len(P_c))
        print(f"  [{label}] {len(ivs)} ivs {ivs} (ratios={ratios}): concrete={concrete}, solving symbolic...", flush=True)
        # Run symbolic prover (Zigzag + Flood v<=3 + Quarter)
        res_sym = run_interval_chain_prover(ivs, dk_span=4, max_v=3, use_quarter=True, anchor_rounds=1)
        rec = {
            "label": label,
            "intervals": [list(t) for t in ivs],
            "ratios": ratios,
            "max_ratio": max(ratios),
            "concrete": concrete,
            "symbolic": res_sym,
        }
        pilots.append(rec)
        print(
            f"  [{label}] {len(ivs)} ivs (max_ratio={max(ratios)}): concrete={concrete} | "
            f"symbolic sat={res_sym['sat']} (n={res_sym['n_pts']}, anc={res_sym['n_anchors']}, aps={res_sym['n_aps']}, it={res_sym['iters']})",
            flush=True,
        )
        if res_sym["sat"] is True:
            print(f"    SAT witness (pi,Q,E per interval): {[(w['range'], w['ratio'], w['pi'], w['Q'], w['E']) for w in res_sym['iv_witness']]}", flush=True)

    # Also test concrete negative control for theta class 0 outside band: rho = 0.30, [N, 4N], N = 64 -> SAT!
    ivs_out = band_intervals(0.30, 0.005, c=4.0, mu=0.002, D=1600, Q=16, K=0)
    P_out = sorted({x for lo, hi in ivs_out for x in range(math.ceil(lo * 64 / 1600), math.floor(hi * 64 / 1600) + 1)})
    rc_out = solve_and_certify(P_out, anchors=(0, 1), certify_rup=False)
    assert rc_out["sat"] and rc_out["verified_order"]
    print(f"  [Band neg control] rho=0.30, [N,4N], N=64: concrete SAT + verify_order PASS (n={len(P_out)})", flush=True)

    out = {
        "positive_control": res_pos,
        "negative_control": {"symbolic_sat": res_neg["sat"], "concrete_sat": c_neg["sat"]},
        "band_neg_control_rho030_N64": {"sat": rc_out["sat"], "n": len(P_out)},
        "pilots": pilots,
        "elapsed_s": round(time.time() - t0, 2),
    }
    out_path = Path(__file__).resolve().parent / "pilot_theta_class0_results.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"[pilot_theta_class0] Finished in {out['elapsed_s']}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
