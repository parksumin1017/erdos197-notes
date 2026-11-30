"""exp12b_width_threshold.py — Round 3 Mission 3:
Sharp arc-width L = 1/2 threshold for 2-anchor immunity on Kronecker cut sets
  S(alpha, L) = {x >= 1 : {x * alpha} in [0, L)}.

Verifies:
  1. Corollary 1b (PROVED-HUMAN): For EVERY L <= 1/2, 2*N(b) - N(a) - N(c) in (-2L, 2L) cap Z = {0}
     has ZERO carry defects on all 3-APs and collinear anchor pairs -> 100% 2-anchor SAT forever
     (verified both by non-SAT kernel construction on [64, 1024] and by exact CaDiCaL SAT).
     Hence in any 2-colouring L_A + L_B = 1, L_A = L_B = 1/2 is the UNIQUE point where both
     teams simultaneously enjoy 2-anchor immunity!
  2. Sharp L > 1/2 phase transition: Sweeps L in {0.45, 0.49, 0.50, 0.505, 0.51, 0.52, 0.53, 0.55, 0.60}
     for alpha in {1/phi, sqrt(2)-1, 0.21} across M in {16,24,32,48,64,80,100,128,160,200}
     under BOTH first-pair R = (r0, r1) on (M, 4M] and adjacent chart C(a, a+1) on [M, 4M],
     measuring carry-defect count and exact first-UNSAT M*(L).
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


def solve_auto(P, R, timeout_s=6.0):
    if len(P) <= 290:
        sat, it, ord_ = C.solve_anchored(P, R)
    else:
        sat, it, ord_ = E8.solve_lazy_large(P, R, timeout_s=timeout_s)
    if sat is True:
        assert C.verify_order(ord_, R)[0]
    return sat, it, ord_


def count_carry_defects(P, alpha):
    """Count 3-APs (a, b, c) in P where N(a) + N(c) != 2*N(b), N(x) = floor(x*alpha)."""
    S = set(P)
    Nmap = {x: math.floor(x * alpha) for x in P}
    defects = 0
    total_ap = 0
    n = len(P)
    for ia in range(n):
        pa = P[ia]
        for ic in range(ia + 1, n):
            sm = pa + P[ic]
            if (sm & 1) == 0 and (sm >> 1) in S:
                total_ap += 1
                b = sm >> 1
                if Nmap[pa] + Nmap[P[ic]] != 2 * Nmap[b]:
                    defects += 1
    return defects, total_ap


def build_collinear_2ref_order(P, R, alpha):
    """Construct explicit Lemma 4a order on P for any 2 reflectors R=(r0, r1) in S(alpha, L <= 0.5)."""
    r0, r1 = R
    n0, n1 = math.floor(r0 * alpha), math.floor(r1 * alpha)
    p = -(n1 - n0)
    q = (r1 - r0)
    if p + q * alpha < 0:
        p, q = -p, -q
    c = -(p * r0 + q * n0)
    ws = {x: p * x + q * math.floor(x * alpha) + c for x in P}
    assert all(v > 0 for v in ws.values()), f"Need larger X0: min w = {min(ws.values())}"
    K = 4 * max(P) + 5
    buckets = {}
    for x in P:
        buckets.setdefault(E8.v2(ws[x]), []).append(x)
    order = []
    for k in sorted(buckets.keys(), reverse=True):
        phi_map = {K * ws[x] + x: x for x in buckets[k]}
        for pv in E8B.parity_split_order(list(phi_map.keys())):
            order.append(phi_map[pv])
    return order


def main():
    t0 = time.time()
    assert C.validate_sat_solver()

    alphas = [
        ('kron_invphi', 1.0 / C.PHI),
        ('kron_sqrt2', math.sqrt(2.0) - 1.0),
        ('kron_021', 1.0 / (4.0 + 2.0 * C.BETA)),
    ]
    Ls = (0.45, 0.49, 0.50, 0.505, 0.51, 0.52, 0.53, 0.55, 0.60)
    Ms = (16, 24, 32, 48, 64, 80, 100, 128, 160, 200)

    out = {'non_sat_kernel_L_le_half': [], 'sweep': {}, 'control_S1': {}}

    # 1. Verify non-SAT kernel order for L in {0.30, 0.45, 0.49, 0.50} on [64, 1024]
    print("=== 1. Direct Non-SAT Kernel Verification for L <= 0.50 on [64, 1024] ===", flush=True)
    for aname, alpha in alphas:
        for L in (0.30, 0.45, 0.49, 0.50):
            elems = [x for x in range(1, 50) if (x * alpha) % 1.0 < L]
            R = (elems[0], elems[1])
            P = [x for x in range(64, 1025) if (x * alpha) % 1.0 < L]
            defects, total_ap = count_carry_defects(P, alpha)
            assert defects == 0, f"Unexpected carry defect at L={L} <= 0.5!"
            ord_ = build_collinear_2ref_order(P, R, alpha)
            ok, msg = C.verify_order(ord_, R)
            assert ok, msg
            out['non_sat_kernel_L_le_half'].append(dict(
                fam=aname, L=L, R=list(R), nP=len(P), total_ap=total_ap, defects=defects, verified=ok,
            ))
            print(f"  [PROVED L={L:.2f}] {aname:12s} R={str(R):8s} |P|={len(P):3d} APs={total_ap:5d} defects=0 verify_order=OK", flush=True)

    # Permutable S1 = U_{k>=1} [4^k, floor(1.26 * 4^k)] negative control
    s1_set = set()
    for k in range(1, 7):
        s1_set.update(range(4 ** k, int(1.26 * (4 ** k)) + 1))
    s1_R = tuple(sorted(x for x in s1_set if x <= 20)[:2])
    for M in Ms:
        P = [x for x in range(M + 1, 4 * M + 1) if x in s1_set]
        sat, _, _ = solve_auto(P, s1_R)
        assert sat is True
        out['control_S1'][str(M)] = 'SAT'

    # 2. Exact SAT sweep across L = 0.45 .. 0.60
    print("\n=== 2. Sharp Phase Transition Sweep Across L in [0.45, 0.60] on (M, 4M] ===", flush=True)
    for aname, alpha in alphas:
        out['sweep'][aname] = []
        print(f"\n  [{aname}] (alpha={alpha:.6f}):", flush=True)
        print("    L     | R_first | first_UNSAT_M | " + " ".join(f"M={M:3d}" for M in Ms), flush=True)
        for L in Ls:
            elems = [x for x in range(1, 60) if (x * alpha) % 1.0 < L]
            R = (elems[0], elems[1])
            adj_a = next((x for x in range(1, 500) if ((x * alpha) % 1.0 < L) and (((x + 1) * alpha) % 1.0 < L)), None)
            cells = {}
            adj_cells = {}
            defects_M128 = None
            first_unsat = None
            first_unsat_adj = None
            for M in Ms:
                P = [x for x in range(M + 1, 4 * M + 1) if (x * alpha) % 1.0 < L]
                if M == 128:
                    defects_M128, _ = count_carry_defects(P, alpha)
                if L <= 0.50:
                    if len(P) <= 212:
                        sat, _, _ = solve_auto(P, R, timeout_s=15.0)
                        assert sat is True, f"L={L} <= 0.50 MUST be SAT!"
                    else:
                        ord_ = build_collinear_2ref_order(P, R, alpha)
                        assert C.verify_order(ord_, R)[0]
                        sat = True
                else:
                    sat, _, _ = solve_auto(P, R, timeout_s=15.0)
                st = 'SAT' if sat else ('UNSAT' if sat is False else 'TIMEOUT')
                cells[str(M)] = st
                if st == 'UNSAT' and first_unsat is None:
                    first_unsat = M

                if adj_a is not None and M <= 128:
                    P_adj = [i for i in range(M, 4 * M + 1) if ((adj_a + i) * alpha) % 1.0 < L]
                    sat_a, _, _ = solve_auto(P_adj, (0, 1), timeout_s=15.0)
                    st_a = 'SAT' if sat_a else ('UNSAT' if sat_a is False else 'TIMEOUT')
                    adj_cells[str(M)] = st_a
                    if st_a == 'UNSAT' and first_unsat_adj is None:
                        first_unsat_adj = M

            row = dict(
                L=L, R=list(R), adj_a=adj_a,
                defects_at_M128=defects_M128,
                first_unsat_M=first_unsat,
                first_unsat_adj_M=first_unsat_adj,
                cells=cells, adj_cells=adj_cells,
            )
            out['sweep'][aname].append(row)
            c_str = " ".join(f"{cells[str(M)][0]:>5s}" for M in Ms)
            print(f"    {L:5.3f} | {str(R):7s} | {str(first_unsat):>13s} | {c_str}  (def@128={defects_M128}, adj_M*={first_unsat_adj})", flush=True)

    out['elapsed_s'] = round(time.time() - t0, 2)
    out_path = os.path.join(DATA_DIR, 'exp12b_width_threshold.json')
    with open(out_path, 'w') as fp:
        json.dump(out, fp, indent=2)
    print(f"\nSaved exp12b to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
