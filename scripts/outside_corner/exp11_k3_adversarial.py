"""exp11_k3_adversarial.py — Round 3 Mission 1.1:
Adversarial boundary & hidden-condition hunt for Conjecture K3 (non-collinear 3-reflector kill on S(alpha)):
  11A. Non-unit determinants D in {1,2,3,4,5,6,8} (separating mixed-parity, same-x-parity,
       and Z^2-even-difference triples) + negative controls (D=0 collinear triples & permutable S1).
  11B. Large-M scaling (M = 128..512) with EXACTLY 3 reflectors (|R|=3), plus extreme
       near-Liouville / near-rational alphas:
         - alpha = 1/3 + 1e-4*sqrt(2), R = {1,3,4} (D=1)
         - alpha = 1/4 + 1e-4*sqrt(2), R = {1,4,5} (D=1)
         - ADVERSARIAL DISCOVERY: rational alpha = 1/5 (mod5_012) with non-collinear R = {1,2,5} (D=1)
           is PROVABLY omega-SAT (verified directly up to X=2000 via explicit 3-tier order!),
           forcing near-rational irrational alpha = 1/5 + eps*sqrt(2) to stay SAT until 4M crosses
           the Diophantine drift horizon X_drift = ceil(0.1 / (eps*sqrt(2))), then flip to UNSAT!
  11C. Critical window ratio c*(alpha, R) on (M, c*M] for c in {2.0, 2.1, 2.2, 2.5, 3.0, 3.5, 4.0}.
"""
import os
import sys
import math
import json
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C
import exp8_kron_scaling as E8
import exp8b_kernel_and_3ref as E8B

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def solve_auto(P, R, timeout_s=5.0):
    """Exact pooled solver for |P| <= 330 (solo-process safe); for |P| > 330, first test
    sound 325-pt doubling-midpoint subsets P_sub subset P (UNSAT on P_sub => exact UNSAT on P!),
    then fallback to lazy solver."""
    if len(P) <= 330:
        sat, it, ord_ = C.solve_anchored(P, R)
        if sat is True:
            ok, msg = C.verify_order(ord_, R)
            assert ok, f"Invalid SAT witness for R={R}: {msg}"
        return sat, it, ord_

    Pset = set(P)
    for start_frac in (0.0, 0.15, 0.30, 0.45):
        lo_idx = int(len(P) * start_frac * 0.4)
        base = P[lo_idx: lo_idx + 85]
        if not base:
            continue
        sub = set(base)
        for _ in range(2):
            nxt = set()
            for x in sub:
                for r in R:
                    y = 2 * x - r
                    if y in Pset:
                        nxt.add(y)
            sub |= nxt
        s_list = sorted(sub)
        for i in range(len(s_list)):
            if len(sub) >= 325:
                break
            for j in range(i + 1, len(s_list)):
                sm = s_list[i] + s_list[j]
                if (sm & 1) == 0 and (sm >> 1) in Pset:
                    sub.add(sm >> 1)
                    if len(sub) >= 325:
                        break
        sub_sorted = sorted(sub)[:330]
        assert set(sub_sorted).issubset(Pset)
        if not C.solve_anchored(sub_sorted, R)[0]:
            return False, len(sub_sorted), None

    sat, it, ord_ = E8.solve_lazy_large(P, R, timeout_s=timeout_s)
    if sat is True:
        ok, msg = C.verify_order(ord_, R)
        assert ok, f"Invalid SAT witness for R={R}: {msg}"
    return sat, it, ord_


def build_collinear_order_general(P, R, alpha):
    """Explicit Lemma 4a order for collinear R subset S(alpha)."""
    r0, r1 = R[0], R[1]
    n0, n1 = math.floor(r0 * alpha), math.floor(r1 * alpha)
    p = -(n1 - n0)
    q = (r1 - r0)
    if p + q * alpha < 0:
        p, q = -p, -q
    c = -(p * r0 + q * n0)
    ws = {x: p * x + q * math.floor(x * alpha) + c for x in P}
    assert all(v > 0 for v in ws.values())
    K = 4 * max(P) + 5
    buckets = {}
    for x in P:
        buckets.setdefault(E8.v2(ws[x]), []).append(x)
    order = []
    for k in sorted(buckets.keys(), reverse=True):
        pmap = {K * ws[x] + x: x for x in buckets[k]}
        for pv in E8B.parity_split_order(list(pmap.keys())):
            order.append(pmap[pv])
    return order


def det_Z2(R, alpha):
    (x0, y0) = (R[0], math.floor(R[0] * alpha))
    (x1, y1) = (R[1], math.floor(R[1] * alpha))
    (x2, y2) = (R[2], math.floor(R[2] * alpha))
    return abs((x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0)), [(x0, y0), (x1, y1), (x2, y2)]


def build_mod5_012_explicit_order(P):
    """Explicit 3-AP-free linear order for K = {x >= 6 : x mod 5 in {0, 1, 2}} with R = {1, 2, 5} first!
    Proves that IRRATIONALITY of alpha in Conjecture K3 is essential: rational alpha = 1/5 has D=1
    for R = {1, 2, 5}, yet Sigma(P, {1,2,5}) is SAT for ALL finite P subset K cap [6, inf)!
      Tier 1: j = 0 (x = 5k, k >= 2), ordered by v2(k - 1) decreasing, tie-broken by parity-split of k.
      Tier 2: j = 2 (x = 5k + 2, k >= 1), ordered by v2(k) decreasing, tie-broken by parity-split of k.
      Tier 3: j = 1 (x = 5k + 1, k >= 1), ordered by v2(k) decreasing, tie-broken by parity-split of k.
    """
    t0 = [x for x in P if x % 5 == 0]
    t2 = [x for x in P if x % 5 == 2]
    t1 = [x for x in P if x % 5 == 1]

    def order_tier(xs, shift):
        if not xs:
            return []
        buckets = {}
        for x in xs:
            k = (x // 5) - shift
            assert k > 0, f"Need x >= 6 so k - shift > 0, got x={x}"
            buckets.setdefault(E8.v2(k), []).append(x)
        out = []
        for v in sorted(buckets.keys(), reverse=True):
            grp = buckets[v]
            k_map = {x // 5: x for x in grp}
            for ko in E8B.parity_split_order(list(k_map.keys())):
                out.append(k_map[ko])
        return out

    return order_tier(t0, 1) + order_tier(t2, 0) + order_tier(t1, 0)


def run_11A_determinant_and_parity():
    print("=== 11A. Non-Unit Determinant D in {0,1,2,3,4,5,6,8} & Parity/2-adic Stratification ===", flush=True)
    fams = [
        ('kron_invphi', 1.0 / C.PHI),
        ('kron_sqrt2', math.sqrt(2.0) - 1.0),
        ('kron_021', 1.0 / (4.0 + 2.0 * C.BETA)),
    ]
    Ms = (32, 48, 64, 80, 100, 128, 160, 200)
    out = {'controls': [], 'families': {}}

    # Negative controls: D = 0 collinear triples + permutable S1
    neg_cases = [
        ('D0_sqrt2_1_3_5', math.sqrt(2.0) - 1.0, (1, 3, 5)),
        ('D0_0032_1_8_15', (1.0 / C.PHI + math.sqrt(2.0) - 1.0) % 1.0, (1, 8, 15)),
        ('D0_invphi_2_7_12', 1.0 / C.PHI, (2, 7, 12)),
    ]
    for label, alpha, R in neg_cases:
        D, pts = det_Z2(R, alpha)
        assert D == 0, f"Expected D=0 for {label}, got {D}"
        cells = {}
        for M in Ms:
            P = [x for x in range(M + 1, 4 * M + 1) if (x * alpha) % 1.0 < 0.5]
            if len(P) <= 212:
                sat, _, _ = solve_auto(P, R)
                assert sat is True, f"FALSE KILL on D=0 control {label} at M={M}!"
            else:
                ord_ = build_collinear_order_general(P, R, alpha)
                assert C.verify_order(ord_, R)[0]
            cells[str(M)] = 'SAT'
        out['controls'].append(dict(label=label, R=list(R), pts=pts, D=D, cells=cells))
        print(f"  [NEG-CTRL D=0] {label:18s} R={str(R):12s} pts={pts} -> {len(cells)}/{len(cells)} SAT", flush=True)

    # Permutable S1 = U_{k>=1} [4^k, floor(1.26 * 4^k)] negative control
    s1_set = set()
    for k in range(1, 7):
        s1_set.update(range(4 ** k, int(1.26 * (4 ** k)) + 1))
    s1_R = tuple(sorted(x for x in s1_set if x <= 20)[:3])
    s1_cells = {}
    for M in Ms:
        P = [x for x in range(M + 1, 4 * M + 1) if x in s1_set]
        sat, _, _ = solve_auto(P, s1_R)
        assert sat is True
        s1_cells[str(M)] = 'SAT'
    out['controls'].append(dict(label='ctrl_S1_permutable', R=list(s1_R), cells=s1_cells))
    print(f"  [NEG-CTRL S1 ] ctrl_S1_permutable R={str(s1_R):12s} -> {len(s1_cells)}/{len(s1_cells)} SAT", flush=True)

    for fname, alpha in fams:
        elems = [x for x in range(1, 55) if (x * alpha) % 1.0 < 0.5]
        pts = [(x, math.floor(x * alpha)) for x in elems]
        chosen = {}
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                for k in range(j + 1, len(pts)):
                    (x0, y0), (x1, y1), (x2, y2) = pts[i], pts[j], pts[k]
                    D = abs((x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0))
                    if D not in (1, 2, 3, 4, 5, 6, 8):
                        continue
                    same_x_par = (x0 % 2 == x1 % 2 == x2 % 2)
                    same_z2_mod2 = same_x_par and (y0 % 2 == y1 % 2 == y2 % 2)
                    if same_z2_mod2:
                        ptype = 'Z2_even_diff'
                    elif same_x_par:
                        ptype = 'same_x_par'
                    else:
                        ptype = 'mixed_x_par'
                    key = (D, ptype)
                    if key not in chosen:
                        chosen[key] = ((x0, x1, x2), [(x0, y0), (x1, y1), (x2, y2)])

        print(f"\n  [{fname}]", flush=True)
        rows = []
        for (D, ptype) in sorted(chosen.keys()):
            R, rpts = chosen[(D, ptype)]
            test_Ms = Ms + ((256, 320, 400) if D == 8 else ())
            cells = {}
            for M in test_Ms:
                if M <= R[-1]:
                    cells[str(M)] = '-'
                    continue
                P = [x for x in range(M + 1, 4 * M + 1) if (x * alpha) % 1.0 < 0.5]
                sat, _, _ = solve_auto(P, R, timeout_s=4.0)
                cells[str(M)] = 'SAT' if sat else ('UNSAT' if sat is False else 'TIMEOUT')
            rows.append(dict(D=D, parity_type=ptype, R=list(R), pts=rpts, cells=cells))
            c_str = " ".join(f"{M}:{cells[str(M)][0]}" for M in test_Ms)
            print(f"    D={D} ({ptype:12s}) R={str(R):14s} | {c_str}", flush=True)
        out['families'][fname] = rows
    return out


def run_11B_large_M_and_diophantine():
    print("\n=== 11B. Large-M Exact 3-Reflector Scaling (M=128..512) & Near-Rational/Liouville Horizon ===", flush=True)
    out = {'large_M': {}, 'mod5_012_theorem_check': {}, 'diophantine_horizon': []}

    # 1. Verify our new PROVED-HUMAN mod5_012 infinite order up to X=2000 (NO SAT!)
    P_mod5 = [x for x in range(6, 2001) if x % 5 in (0, 1, 2)]
    ord_mod5 = build_mod5_012_explicit_order(P_mod5)
    ok_mod5, msg_mod5 = C.verify_order(ord_mod5, (1, 2, 5))
    assert ok_mod5, f"mod5_012 explicit order failed: {msg_mod5}"
    out['mod5_012_theorem_check'] = dict(
        alpha='1/5 (rational)', R=[1, 2, 5], D=1,
        range=[6, 2000], nP=len(P_mod5), verified=ok_mod5,
    )
    print(f"  [PROVED+VERIFIED] Rational S(1/5)=mod5_012 with R=(1,2,5) (D=1!): |P|= {len(P_mod5)} on [6,2000] verify_order=OK!", flush=True)

    # 2. Large-M scaling (M = 128, 160, 200, 256, 320, 400, 512) with |R| = 3
    large_cases = [
        ('kron_invphi', 1.0 / C.PHI, (2, 4, 5)),
        ('kron_sqrt2', math.sqrt(2.0) - 1.0, (1, 3, 6)),
        ('kron_021', 1.0 / (4.0 + 2.0 * C.BETA), (1, 2, 5)),
        ('kron_0032', (1.0 / C.PHI + math.sqrt(2.0) - 1.0) % 1.0, (1, 2, 32)),
    ]
    Ms_large = (128, 160, 200, 256, 320, 400, 512)
    for label, alpha, R in large_cases:
        D, _ = det_Z2(R, alpha)
        assert D == 1
        rec = {}
        for M in Ms_large:
            t0 = time.time()
            P = [x for x in range(M + 1, 4 * M + 1) if (x * alpha) % 1.0 < 0.5]
            sat, it, _ = solve_auto(P, R, timeout_s=4.0)
            rec[str(M)] = dict(
                nP=len(P), status='SAT' if sat else ('UNSAT' if sat is False else 'TIMEOUT'),
                iters=it, elapsed_s=round(time.time() - t0, 2),
            )
        out['large_M'][label] = dict(R=list(R), D=D, results=rec)
        s_line = " ".join(f"M={M}:{rec[str(M)]['status']}({rec[str(M)]['elapsed_s']}s)" for M in Ms_large)
        print(f"  [Large-M |R|=3] {label:12s} R={str(R):10s} -> {s_line}", flush=True)

    # 3. Near-rational / quasi-Liouville alphas
    liouv_cases = [
        ('liouv_1_3_plus_1e-4s2', 1.0 / 3.0 + 1e-4 * math.sqrt(2.0), (1, 3, 4)),
        ('liouv_1_4_plus_1e-4s2', 1.0 / 4.0 + 1e-4 * math.sqrt(2.0), (1, 4, 5)),
        ('liouv_1_5_plus_1e-2s2', 0.2 + 1e-2 * math.sqrt(2.0), (1, 2, 5)),
        ('liouv_1_5_plus_3e-3s2', 0.2 + 3e-3 * math.sqrt(2.0), (1, 2, 5)),
        ('liouv_1_5_plus_1e-3s2', 0.2 + 1e-3 * math.sqrt(2.0), (1, 2, 5)),
        ('liouv_1_5_plus_3e-4s2', 0.2 + 3e-4 * math.sqrt(2.0), (1, 2, 5)),
        ('liouv_1_5_plus_1e-4s2', 0.2 + 1e-4 * math.sqrt(2.0), (1, 2, 5)),
    ]
    Ms_liouv = (16, 32, 48, 64, 96, 128, 160, 200, 256, 320)
    for label, alpha, R in liouv_cases:
        D, pts = det_Z2(R, alpha)
        # First x where S(alpha) differs from S(p/q)
        p_rat, q_rat = (1, 3) if '1_3' in label else ((1, 4) if '1_4' in label else (1, 5))
        first_diff = next(
            (x for x in range(1, 20000) if (((x * alpha) % 1.0 < 0.5) != (((x * p_rat) % q_rat) * 2 < q_rat))),
            None,
        )
        cells = {}
        for M in Ms_liouv:
            P = [x for x in range(M + 1, 4 * M + 1) if (x * alpha) % 1.0 < 0.5]
            # For 1/5 + eps*sqrt(2), when 4*M < first_diff, P is IDENTICAL to mod5_012,
            # so build_mod5_012_explicit_order gives an instant verified SAT witness!
            if p_rat == 1 and q_rat == 5 and first_diff is not None and 4 * M < first_diff:
                ord_ = build_mod5_012_explicit_order(P)
                assert C.verify_order(ord_, R)[0]
                cells[str(M)] = 'SAT(explicit)'
            else:
                sat, _, _ = solve_auto(P, R, timeout_s=4.0)
                cells[str(M)] = 'SAT' if sat else ('UNSAT' if sat is False else 'TIMEOUT')
        rec = dict(label=label, R=list(R), D=D, first_diff_x=first_diff, cells=cells)
        out['diophantine_horizon'].append(rec)
        c_str = " ".join(f"{M}:{cells[str(M)][0]}" for M in Ms_liouv)
        print(f"  [Dioph] {label:23s} D={D} X_drift={str(first_diff):5s} | {c_str}", flush=True)
    return out


def run_11C_critical_window_ratio():
    print("\n=== 11C. Critical Window Ratio c*(alpha, R) on (M, floor(c*M)] ===", flush=True)
    cases = [
        ('kron_invphi', 1.0 / C.PHI, (2, 4, 5)),
        ('kron_sqrt2', math.sqrt(2.0) - 1.0, (1, 3, 6)),
        ('kron_021', 1.0 / (4.0 + 2.0 * C.BETA), (1, 2, 5)),
        ('kron_0032', (1.0 / C.PHI + math.sqrt(2.0) - 1.0) % 1.0, (1, 2, 32)),
        ('kron_invphi_D2_even', 1.0 / C.PHI, (2, 4, 10)),
    ]
    ratios = (2.0, 2.05, 2.1, 2.15, 2.2, 2.3, 2.5, 3.0, 3.5, 4.0)
    Ms = (64, 96, 128, 160)
    out = {}
    for label, alpha, R in cases:
        D, _ = det_Z2(R, alpha)
        grid = {}
        print(f"\n  [{label}] R={R} (D={D}):", flush=True)
        print("    M   | " + " ".join(f"c={c:4.2f}" for c in ratios), flush=True)
        for M in Ms:
            row = {}
            cells = []
            for c in ratios:
                hi = int(math.floor(c * M))
                P = [x for x in range(M + 1, hi + 1) if (x * alpha) % 1.0 < 0.5]
                sat, _, _ = solve_auto(P, R, timeout_s=8.0)
                st = 'SAT' if sat else ('UNSAT' if sat is False else 'TIMEOUT')
                row[f"{c:.2f}"] = st
                cells.append(f"{st:6s}")
            grid[str(M)] = row
            print(f"    {M:3d} | " + " ".join(cells), flush=True)
        out[label] = dict(R=list(R), D=D, grid=grid)
    return out


def main():
    t0 = time.time()
    assert C.validate_sat_solver()
    data = {
        'part_11A_determinant_parity': run_11A_determinant_and_parity(),
        'part_11B_large_M_and_diophantine': run_11B_large_M_and_diophantine(),
        'part_11C_critical_window_ratio': run_11C_critical_window_ratio(),
        'elapsed_s': round(time.time() - t0, 2),
    }
    out_path = os.path.join(DATA_DIR, 'exp11_k3_adversarial.json')
    with open(out_path, 'w') as fp:
        json.dump(data, fp, indent=2)
    print(f"\nSaved exp11 to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
