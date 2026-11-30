"""exp12_seam_break.py — Round 3 Mission 2:
Resolution of the `seam_shift_half` Team B survival mystery, exact phase-jump sweep
Delta_phi in {0, 1/16, ..., 15/16}, Zero-Defect Singular Shift Theorem, and 3-reflector
kill verification for the Seam-Break Lemma.

Includes:
  12A. Exact forensic dissection of `exp9` `seam_shift_half` at S=256, k_lo=12:
       - Shows Team A merged across S=256 into a 14-element oversize clump [249, 262] (> k_lo+1=13),
         whereas Team B kept clump lengths in {12, 13} with only a +2 step shift (Delta_phi ~ 0.0805).
       - Checks exact carry defects, tests larger M/S, and verifies 100% kill by 3 non-collinear reflectors.
  12B. Periodic clumps of length k (period 2k):
       - Direct non-SAT proof & verification of the Zero-Defect Singular Shift Theorem (PROVED-HUMAN):
         integer shifts s in {-1, 0, +1} mod 2k (Delta_phi in {0, +-1/(2k)}) have ZERO carry defects
         across S because |+-1/(2k) + (2u_b - u_a - u_c)| <= 1 - 1/(2k) < 1!
       - Full sweep s = 0..2k-1 for k = 8 (S=128, 256) and Delta_phi = j/16 for k = 12, 16, plus
         verification that 3 non-collinear reflectors kill ALL singular shifts 100%.
  12C. Irrational half-circle Kronecker S(alpha) seam jump sweep Delta_phi = j/16 (j = 0..15)
       for kron_invphi, kron_021, and Sturmian alpha = 1/(2*(12+beta)) at S = 128, 256
       (both teams, 2-anchor vs 3-reflector Pi_B).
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
import exp9_meso_mus as E9

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def solve_auto(P, R, timeout_s=6.0):
    if len(P) <= 265:
        sat, it, ord_ = C.solve_anchored(P, R)
    else:
        sat, it, ord_ = E8.solve_lazy_large(P, R, timeout_s=timeout_s)
    if sat is True:
        assert C.verify_order(ord_, R)[0]
    return sat, it, ord_


def make_periodic_seam_col(N, k, S, shift_steps):
    """Exact periodic clumps of length k (period 2k) with integer step shift `shift_steps` above S."""
    arr = bytearray(N + 1)
    p2 = 2 * k
    for x in range(1, N + 1):
        ph = (x - 1) % p2 if x <= S else (x - 1 + shift_steps) % p2
        arr[x] = 0 if ph < k else 1
    return arr


def make_kronecker_seam_col(N, alpha, S, dphi):
    """Exact half-circle Kronecker colouring with phase jump +dphi in [0, 1) above S."""
    arr = bytearray(N + 1)
    for x in range(1, N + 1):
        ph = (x * alpha) % 1.0 if x <= S else (x * alpha + dphi) % 1.0
        arr[x] = 0 if ph < 0.5 else 1
    return arr


def find_3_noncollinear_below_S(col, X, N_func, S):
    """Pick minimal 3 reflectors in [1, min(S, 100)] that are non-collinear wrt N_func(x)."""
    elems = [x for x in range(1, min(S, 100) + 1) if col[x] == X]
    pts = [(x, N_func(x)) for x in elems]
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            for m in range(j + 1, len(pts)):
                (x0, y0), (x1, y1), (x2, y2) = pts[i], pts[j], pts[m]
                if (x1 - x0) * (y2 - y0) != (y1 - y0) * (x2 - x0):
                    return (x0, x1, x2)
    return tuple(elems[:4])


def run_12A_forensic_seam_shift_half():
    print("=== 12A. Forensic Dissection of exp9 `seam_shift_half` (S=256, k_lo=12) ===", flush=True)
    N = 2048
    col = E9.make_ablation_colouring(N, 12, 'seam_shift_half', seam_t=8)
    runs_A = E9.get_runs(col, 0, 200, 320)
    runs_B = E9.get_runs(col, 1, 200, 320)
    print(f"  Team A runs near S=256: {[(a, b, b - a + 1) for a, b in runs_A]}", flush=True)
    print(f"  Team B runs near S=256: {[(a, b, b - a + 1) for a, b in runs_B]}", flush=True)

    out = {'runs_A_near_256': [(a, b, b - a + 1) for a, b in runs_A],
           'runs_B_near_256': [(a, b, b - a + 1) for a, b in runs_B],
           'teams': {}}

    for X, tname in ((0, 'A'), (1, 'B')):
        a2 = next(v for v in range(1, 100) if col[v] == X and col[v + 1] == X)
        # Exact clump index below S=256 is the exact winding number N(x) of col_clump_sturm_balanced!
        clumps_X = E9.get_runs(col, X, 1, 256)
        clump_map = {}
        for ci, (r0, r1) in enumerate(clumps_X):
            for v in range(r0, r1 + 1):
                clump_map[v] = ci
        R3 = find_3_noncollinear_below_S(col, X, lambda x, cm=clump_map: cm[x], 256)
        res_2anc = {}
        res_3ref = {}
        for M in (64, 80, 96, 100, 112, 120, 140, 160, 180, 200):
            P2 = [i for i in range(M, 4 * M + 1) if col[a2 + i] == X]
            sat2, _, _ = solve_auto(P2, (0, 1))
            res_2anc[str(M)] = 'SAT' if sat2 else ('UNSAT' if sat2 is False else 'TIMEOUT')

            P3 = [x for x in range(M + 1, 4 * M + 1) if col[x] == X]
            sat3, _, _ = solve_auto(P3, R3)
            res_3ref[str(M)] = 'SAT' if sat3 else ('UNSAT' if sat3 is False else 'TIMEOUT')
        out['teams'][tname] = dict(a2=a2, R3=list(R3), two_anchor=res_2anc, three_ref=res_3ref)
        print(f"  Team {tname} (a={a2}, R3={R3}):", flush=True)
        print(f"    2-anchor [M,4M]: {res_2anc}", flush=True)
        print(f"    3-ref   (M,4M]:  {res_3ref}", flush=True)
    return out


def verify_periodic_zero_defect_theorem():
    print("\n=== 12B-1. Direct Non-SAT Proof Check of Zero-Defect Singular Shifts s in {-1, 0, +1} ===", flush=True)
    checks = []
    for k in (8, 12, 16):
        S = 256
        p2 = 2 * k
        for s_signed in (-1, 0, 1):
            s_mod = s_signed % p2
            col = make_periodic_seam_col(2048, k, S, s_mod)
            for X, tname in ((0, 'A'), (1, 'B')):
                offset_color = 0 if X == 0 else -k

                def N_pw(x):
                    num = (x - 1 + offset_color) if x <= S else (x - 1 + offset_color + s_signed)
                    return num // p2

                elems = [x for x in range(1, 60) if col[x] == X]
                f = next(x for x in elems if col[x + 1] == X)
                R = (f, f + 1)
                n0, n1 = N_pw(f), N_pw(f + 1)
                p = -(n1 - n0)
                q = 1
                if p + q / float(p2) < 0:
                    p, q = -p, -q
                c = -(p * f + q * n0)
                P = [x for x in range(64, 1025) if col[x] == X]
                ws = {x: p * x + q * N_pw(x) + c for x in P}
                assert all(v > 0 for v in ws.values()), f"Non-positive w for k={k}, s={s_signed}, {tname}"
                Pset = set(P)
                for r in R:
                    for x in P:
                        y = 2 * x - r
                        if y in Pset and y != x:
                            assert ws[y] == 2 * ws[x], f"Anchor defect at k={k} s={s_signed}"
                for ia in range(len(P)):
                    pa = P[ia]
                    for ic in range(ia + 1, len(P)):
                        sm = pa + P[ic]
                        if (sm & 1) == 0 and (sm >> 1) in Pset:
                            assert ws[pa] + ws[P[ic]] == 2 * ws[sm >> 1], f"AP defect at k={k} s={s_signed}"
                K = 4 * max(P) + 5
                buckets = {}
                for x in P:
                    buckets.setdefault(E8.v2(ws[x]), []).append(x)
                order = []
                for v in sorted(buckets.keys(), reverse=True):
                    pmap = {K * ws[x] + x: x for x in buckets[v]}
                    for pv in E8B.parity_split_order(list(pmap.keys())):
                        order.append(pmap[pv])
                assert C.verify_order(order, R)[0]
                checks.append(dict(k=k, S=S, s_signed=s_signed, team=tname, R=list(R), nP=len(P), ok=True))
        print(f"  [PROVED+VERIFIED] Periodic k={k:2d}, S=256, s in {{-1, 0, +1}} (A & B): 0 defects on [64,1024], verify_order=OK!", flush=True)
    return checks


def run_12B_periodic_sweep():
    print("\n=== 12B-2. Exhaustive Periodic Seam Jump Sweep (s = 0..15 for k=8, S=128 & S=256) ===", flush=True)
    out = {}
    for k, S, Ms in [(8, 128, (48, 64, 80, 100)), (8, 256, (80, 100, 128, 160)), (12, 256, (80, 100, 128, 160))]:
        key = f"k{k}_S{S}"
        out[key] = []
        p2 = 2 * k
        steps = list(range(p2)) if k == 8 else sorted(set([0, 1, p2 - 1] + [int(round(j * p2 / 16.0)) % p2 for j in range(16)]))
        print(f"\n  [Periodic k={k}, period={p2}, seam S={S}, Ms={Ms}]", flush=True)
        for s in steps:
            col = make_periodic_seam_col(1200, k, S, s)
            rec = dict(s=s, dphi=round(s / float(p2), 4))
            for X, tname in ((0, 'A'), (1, 'B')):
                f = next(x for x in range(1, 60) if col[x] == X and col[x + 1] == X)
                R2 = (f, f + 1)
                N_fn = (lambda x, p2=p2: (x - 1) // p2) if X == 0 else (lambda x, k=k, p2=p2: (x - 1 - k) // p2)
                R3 = find_3_noncollinear_below_S(col, X, N_fn, S)
                u2 = sum(
                    1 for M in Ms
                    if not solve_auto([x for x in range(M + 1, 4 * M + 1) if col[x] == X], R2)[0]
                )
                u3 = sum(
                    1 for M in Ms
                    if not solve_auto([x for x in range(M + 1, 4 * M + 1) if col[x] == X], R3)[0]
                )
                rec[f"{tname}_2anc_unsat"] = f"{u2}/{len(Ms)}"
                rec[f"{tname}_3ref_unsat"] = f"{u3}/{len(Ms)}"
            out[key].append(rec)
            print(
                f"    s={s:2d}/{p2} (dphi={rec['dphi']:6.4f}) | "
                f"A: 2anc={rec['A_2anc_unsat']} 3ref={rec['A_3ref_unsat']} | "
                f"B: 2anc={rec['B_2anc_unsat']} 3ref={rec['B_3ref_unsat']}",
                flush=True,
            )
    return out


def run_12C_kronecker_dphi_sweep():
    print("\n=== 12C. Irrational Kronecker Seam Phase-Jump Sweep Delta_phi = j/16 (j = 0..15) ===", flush=True)
    fams = [
        ('kron_invphi', 1.0 / C.PHI),
        ('kron_021', 1.0 / (4.0 + 2.0 * C.BETA)),
        ('kron_sturm12', 1.0 / (2.0 * (12.0 + C.BETA))),
    ]
    seams = [
        (128, (48, 64, 80, 100)),
        (256, (80, 100, 128, 160)),
    ]
    out = {}
    for fname, alpha in fams:
        out[fname] = {}
        for S, Ms in seams:
            skey = f"S{S}"
            out[fname][skey] = []
            print(f"\n  [{fname}, S={S}, Ms={Ms}]", flush=True)
            for j in range(16):
                dphi = j / 16.0
                col = make_kronecker_seam_col(1200, alpha, S, dphi)
                rec = dict(j=j, dphi=dphi)
                for X, tname in ((0, 'A'), (1, 'B')):
                    elems = [x for x in range(1, 80) if col[x] == X]
                    R2 = (elems[0], elems[1])
                    N_fn = (lambda x, a=alpha: math.floor(x * a)) if X == 0 else (lambda x, a=alpha: math.floor(x * a - 0.5))
                    R3 = find_3_noncollinear_below_S(col, X, N_fn, S)
                    u2 = sum(
                        1 for M in Ms
                        if not solve_auto([x for x in range(M + 1, 4 * M + 1) if col[x] == X], R2)[0]
                    )
                    u3 = sum(
                        1 for M in Ms
                        if not solve_auto([x for x in range(M + 1, 4 * M + 1) if col[x] == X], R3)[0]
                    )
                    rec[f"{tname}_2anc_unsat"] = f"{u2}/{len(Ms)}"
                    rec[f"{tname}_3ref_unsat"] = f"{u3}/{len(Ms)}"
                out[fname][skey].append(rec)
                print(
                    f"    dphi={j:2d}/16 ({dphi:6.4f}) | "
                    f"A: 2anc={rec['A_2anc_unsat']} 3ref={rec['A_3ref_unsat']} | "
                    f"B: 2anc={rec['B_2anc_unsat']} 3ref={rec['B_3ref_unsat']}",
                    flush=True,
                )
    return out


def main():
    t0 = time.time()
    assert C.validate_sat_solver()
    data = {
        'part_12A_forensic_seam_shift_half': run_12A_forensic_seam_shift_half(),
        'part_12B_zero_defect_proof_checks': verify_periodic_zero_defect_theorem(),
        'part_12B_periodic_sweep': run_12B_periodic_sweep(),
        'part_12C_kronecker_dphi_sweep': run_12C_kronecker_dphi_sweep(),
        'elapsed_s': round(time.time() - t0, 2),
    }
    out_path = os.path.join(DATA_DIR, 'exp12_seam_break.json')
    with open(out_path, 'w') as fp:
        json.dump(data, fp, indent=2)
    print(f"\nSaved exp12 to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
