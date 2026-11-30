"""exp2_heuristic_b_boundary.py — Sharp SAT/UNSAT phase-transition sweep testing
Kasel notes/46 §5 Heuristic (b) (window diffusion >= 1/4) across dust geometries:
  2A: Single ratio-2 Lopez window (N, 2N+8] with anchors (0,1) — Sturmian, random, clumped,
      both unprotected and boundary-cleared (N+1..N+6, 2N+3..2N+8 kept).
  2B: Two-octave window (N, 4N] with anchors (0,1) — Sturmian, random, clumped (no boundary-luck escape!).
  2C: Macroscopic clear holes (W-H regime): 1 hole, 2 holes, 4 holes vs total density removed.
"""
import os
import sys
import math
import json
import time
import random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def sturm_dust_set(lo, hi, g_lo, phase=0.0, slope=C.BETA):
    """Return subset of [lo, hi] where minority (dust) occurs with Sturmian gaps {g_lo, g_lo+1}."""
    gamma = g_lo + slope
    dust = set()
    # Positions floor((n + phase) * gamma)
    n0 = max(1, int(lo / gamma) - 2)
    n = n0
    while True:
        v = math.floor((n + phase) * gamma)
        if v > hi:
            break
        if v >= lo:
            dust.add(v)
        n += 1
    return dust


def clump_dust_set(lo, hi, k, rho, phase=0.0):
    """Clumps of k consecutive dust points spaced quasi-periodically to achieve density rho."""
    period = k / rho
    dust = set()
    n0 = max(0, int(lo / period) - 2)
    n = n0
    while True:
        start = math.floor((n + phase) * period)
        if start > hi:
            break
        for j in range(k):
            v = start + j
            if lo <= v <= hi:
                dust.add(v)
        n += 1
    return dust


def run_2A_single_window():
    print("\n=== 2A: Single Lopez window (N, 2N+8], anchors=(0,1), N=128 & 256 ===", flush=True)
    out = {}
    for N, nph, nt in ((128, 12, 16), (256, 6, 8)):
        lo, hi = N + 1, 2 * N + 8
        all_pts = list(range(lo, hi + 1))
        out[f'N{N}'] = {'sturm': [], 'rand': [], 'clump2': [], 'clump4': []}
        prot = set(range(lo, lo + 6)) | set(range(hi - 5, hi + 1))

        # 1. Sturmian dust
        print(f"  [N={N}] Sturmian gaps (unprotected vs boundary-protected [lo..lo+5, hi-5..hi]):", flush=True)
        for g in (2, 3, 4, 5, 6, 8, 10, 12, 16, 24, 40):
            rho = 1.0 / (g + C.BETA)
            unsat_u = 0
            unsat_p = 0
            for p_idx in range(nph):
                ph = p_idx / nph
                dust = sturm_dust_set(lo, hi, g, phase=ph)
                P_u = [x for x in all_pts if x not in dust]
                sat_u, _, _ = C.solve_anchored(P_u, (0, 1))
                if not sat_u:
                    unsat_u += 1
                P_p = [x for x in all_pts if (x not in dust) or (x in prot)]
                sat_p, _, _ = C.solve_anchored(P_p, (0, 1))
                if not sat_p:
                    unsat_p += 1
            rec = dict(g=g, rho=round(rho, 4), unsat_unprot=unsat_u, unsat_prot=unsat_p, trials=nph)
            out[f'N{N}']['sturm'].append(rec)
            print(f"    g={g:3d} (rho={rho:.4f}): unprot={unsat_u:2d}/{nph}, prot={unsat_p:2d}/{nph}", flush=True)

        # 2. Random i.i.d. dust
        print(f"  [N={N}] Random i.i.d. dust:", flush=True)
        rng = random.Random(1970 + N)
        for rho in (0.01, 0.03, 0.05, 0.08, 0.12, 0.16, 0.20, 0.25, 0.30, 0.35):
            unsat_u = 0
            unsat_p = 0
            for _ in range(nt):
                dust = {x for x in all_pts if rng.random() < rho}
                P_u = [x for x in all_pts if x not in dust]
                sat_u, _, _ = C.solve_anchored(P_u, (0, 1))
                if not sat_u:
                    unsat_u += 1
                P_p = [x for x in all_pts if (x not in dust) or (x in prot)]
                sat_p, _, _ = C.solve_anchored(P_p, (0, 1))
                if not sat_p:
                    unsat_p += 1
            rec = dict(rho=rho, unsat_unprot=unsat_u, unsat_prot=unsat_p, trials=nt)
            out[f'N{N}']['rand'].append(rec)
            print(f"    rho={rho:.3f}: unprot={unsat_u:2d}/{nt}, prot={unsat_p:2d}/{nt}", flush=True)

        # 3. Clumped dust k=2, 4
        for k in (2, 4):
            key = f'clump{k}'
            print(f"  [N={N}] Clumped dust k={k}:", flush=True)
            for rho in (0.04, 0.08, 0.12, 0.16, 0.20, 0.25, 0.30, 0.35):
                unsat_u = 0
                unsat_p = 0
                for p_idx in range(nph):
                    dust = clump_dust_set(lo, hi, k, rho, phase=p_idx / nph)
                    P_u = [x for x in all_pts if x not in dust]
                    sat_u, _, _ = C.solve_anchored(P_u, (0, 1))
                    if not sat_u:
                        unsat_u += 1
                    P_p = [x for x in all_pts if (x not in dust) or (x in prot)]
                    sat_p, _, _ = C.solve_anchored(P_p, (0, 1))
                    if not sat_p:
                        unsat_p += 1
                rec = dict(k=k, rho=rho, unsat_unprot=unsat_u, unsat_prot=unsat_p, trials=nph)
                out[f'N{N}'][key].append(rec)
                print(f"    k={k}, rho={rho:.2f}: unprot={unsat_u:2d}/{nph}, prot={unsat_p:2d}/{nph}", flush=True)
    return out


def run_2B_two_octave():
    print("\n=== 2B: Two-octave window (N, 4N], anchors=(0,1), N=64 & 80 ===", flush=True)
    out = {}
    for N, nph, nt in ((64, 8, 10), (80, 6, 8)):
        lo, hi = N + 1, 4 * N
        all_pts = list(range(lo, hi + 1))
        out[f'N{N}'] = {'sturm': [], 'rand': [], 'clump2': [], 'clump4': []}

        print(f"  [N={N}, |full|={len(all_pts)}] Sturmian dust:", flush=True)
        for g in (2, 3, 4, 5, 6, 8, 10, 14, 20):
            rho = 1.0 / (g + C.BETA)
            unsat = 0
            for p_idx in range(nph):
                dust = sturm_dust_set(lo, hi, g, phase=p_idx / nph)
                P = [x for x in all_pts if x not in dust]
                sat, _, _ = C.solve_anchored(P, (0, 1))
                if not sat:
                    unsat += 1
            out[f'N{N}']['sturm'].append(dict(g=g, rho=round(rho, 4), unsat=unsat, trials=nph))
            print(f"    g={g:2d} (rho={rho:.4f}): UNSAT={unsat:2d}/{nph}", flush=True)

        print(f"  [N={N}] Random i.i.d. dust:", flush=True)
        rng = random.Random(20260 + N)
        for rho in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40):
            unsat = 0
            for _ in range(nt):
                dust = {x for x in all_pts if rng.random() < rho}
                P = [x for x in all_pts if x not in dust]
                sat, _, _ = C.solve_anchored(P, (0, 1))
                if not sat:
                    unsat += 1
            out[f'N{N}']['rand'].append(dict(rho=rho, unsat=unsat, trials=nt))
            print(f"    rho={rho:.2f}: UNSAT={unsat:2d}/{nt}", flush=True)

        for k in (2, 4):
            print(f"  [N={N}] Clumped dust k={k}:", flush=True)
            for rho in (0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40):
                unsat = 0
                for p_idx in range(nph):
                    dust = clump_dust_set(lo, hi, k, rho, phase=p_idx / nph)
                    P = [x for x in all_pts if x not in dust]
                    sat, _, _ = C.solve_anchored(P, (0, 1))
                    if not sat:
                        unsat += 1
                out[f'N{N}'][f'clump{k}'].append(dict(k=k, rho=rho, unsat=unsat, trials=nph))
                print(f"    k={k}, rho={rho:.2f}: UNSAT={unsat:2d}/{nph}", flush=True)
    return out


def run_2C_macro_holes():
    print("\n=== 2C: Macroscopic clear holes (W-H regime), N=128 & 256 ===", flush=True)
    out = {}
    for label, N, hi_off, anc in [
        ("WH_N128_a89", 128, 0, (8, 9)),
        ("WH_N256_a89", 256, 0, (8, 9)),
        ("LOPEZ_N256_a01", 256, 8, (0, 1)),
    ]:
        lo, hi = N + 1, 2 * N + hi_off
        all_pts = list(range(lo, hi + 1))
        out[label] = {'1hole_mid': [], '2holes_sep': [], '4holes_sep': []}
        print(f"  [{label}] N={N}, T={hi}, anchors={anc}:", flush=True)

        for w in [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55]:
            a0, a1 = 0.50 - w / 2.0, 0.50 + w / 2.0
            P = [x for x in all_pts if not (a0 <= math.log2(x / N) < a1)]
            lin_rem = 1.0 - len(P) / len(all_pts)
            sat, _, _ = C.solve_anchored(P, anc)
            out[label]['1hole_mid'].append(dict(w=w, lin_rem=round(lin_rem, 4), sat=sat))
            print(f"    1-hole w={w:.2f} (lin={lin_rem:.3f}): {'SAT' if sat else 'UNSAT'}", flush=True)

        for w in [0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55]:
            hw = w / 4.0
            arcs = [(0.28 - hw, 0.28 + hw), (0.72 - hw, 0.72 + hw)]
            P = [x for x in all_pts if not any(a0 <= math.log2(x / N) < a1 for a0, a1 in arcs)]
            lin_rem = 1.0 - len(P) / len(all_pts)
            sat, _, _ = C.solve_anchored(P, anc)
            out[label]['2holes_sep'].append(dict(w=w, lin_rem=round(lin_rem, 4), sat=sat))
            print(f"    2-hole w={w:.2f} (lin={lin_rem:.3f}): {'SAT' if sat else 'UNSAT'}", flush=True)

        for w in [0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50]:
            hw = w / 8.0
            arcs = [(c - hw, c + hw) for c in (0.16, 0.38, 0.62, 0.84)]
            P = [x for x in all_pts if not any(a0 <= math.log2(x / N) < a1 for a0, a1 in arcs)]
            lin_rem = 1.0 - len(P) / len(all_pts)
            sat, _, _ = C.solve_anchored(P, anc)
            out[label]['4holes_sep'].append(dict(w=w, lin_rem=round(lin_rem, 4), sat=sat))
            print(f"    4-hole w={w:.2f} (lin={lin_rem:.3f}): {'SAT' if sat else 'UNSAT'}", flush=True)
    return out


def main():
    t0 = time.time()
    assert C.validate_sat_solver()
    data = {
        '2A_single_window': run_2A_single_window(),
        '2B_two_octave': run_2B_two_octave(),
        '2C_macro_holes': run_2C_macro_holes(),
        'elapsed_s': round(time.time() - t0, 2),
    }
    out_path = os.path.join(DATA_DIR, 'exp2_heuristic_b_boundary.json')
    with open(out_path, 'w') as fp:
        json.dump(data, fp, indent=2)
    print(f"\nSaved Experiment 2 results to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
