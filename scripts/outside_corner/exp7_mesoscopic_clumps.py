"""exp7_mesoscopic_clumps.py — Test mesoscopic outside-the-corner constructions lying BETWEEN
fixed-period micro-clumps (killed by multi-reflector Pi when B >> P) and macroscopic log-arcs
(killed by 2-anchor [M,4M] doubling chains):
  1. meso_sqrt: in O_t, balanced Sturmian clumps of length k(t) = floor(2^{t/2}) (gap 1, ratio -> 1)
  2. meso_lin:  in O_t, balanced Sturmian clumps of length k(t) = 2*t (gap 1, ratio -> 1)
  3. meso_cbrt: in O_t, balanced Sturmian clumps of length k(t) = floor(2^{t/3}) (gap 1, ratio -> 1)
  4. kron_chirp: A = {x : {x/4.764 + 0.17*log2(x)} < 0.5} (Kronecker + log-phase drift)
Tests: (a)-(d) axes, T1-T5 at H=18, forall-pair, [M,4M], [M,8M], Pi128 raw (256,512], Pi128 q4h10.
"""
import os
import sys
import math
import json
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C
import exp3_outside_sat_audit as E3
import exp6_stress_survivors as E6

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def col_meso_clumps(N, mode='sqrt'):
    arr = bytearray(N + 1)
    for v in range(1, min(9, N + 1)):
        arr[v] = 0 if (v & 1) else 1
    H = N.bit_length()
    for t in range(3, H):
        lo = (1 << t) + 1
        hi = min(1 << (t + 1), N)
        if lo > N:
            break
        if mode == 'sqrt':
            k = max(2, int(round(2.0 ** (t / 2.0))))
        elif mode == 'cbrt':
            k = max(2, int(round(2.0 ** (t / 3.0))))
        else:
            k = max(2, 2 * t)
        x = lo
        step_idx = t * 7
        color = t & 1
        while x <= hi:
            run = k if (math.floor((step_idx + 1) * C.BETA) == math.floor(step_idx * C.BETA)) else (k + 1)
            end = min(x + run, hi + 1)
            for v in range(x, end):
                arr[v] = color
            x = end
            color ^= 1
            step_idx += 1
    return arr


def col_kron_chirp(N, alpha=1.0 / (4.0 + 2.0 * C.BETA), drift=0.17):
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        u = (v * alpha + drift * math.log2(v)) % 1.0
        arr[v] = 0 if u < 0.5 else 1
    return arr


def main():
    H = 18
    N = 1 << H
    N_sat = 1 << 16
    t0 = time.time()
    assert C.validate_sat_solver()

    fams = [
        ('meso_sqrt', 'Balanced Sturmian clumps k(t)=round(2^{t/2}) per block', lambda n: col_meso_clumps(n, 'sqrt')),
        ('meso_cbrt', 'Balanced Sturmian clumps k(t)=round(2^{t/3}) per block', lambda n: col_meso_clumps(n, 'cbrt')),
        ('meso_2t', 'Balanced Sturmian clumps k(t)=2t per block', lambda n: col_meso_clumps(n, 'lin')),
        ('kron_chirp', 'Kronecker {x/4.764 + 0.17*log2(x)} < 0.5', lambda n: col_kron_chirp(n)),
    ]

    results = []
    for name, desc, fn in fams:
        ts = time.time()
        col18 = fn(N)
        ax = C.check_axes(col18, H)
        tl = C.check_tools_T1_T5(col18, H, t_lo=9, max_d=16, extra_ratio_d=32)

        col16 = col18[:N_sat + 1]
        aA = E3.battery_A_forall_pair(col16, N_sat, 0)
        aB = E3.battery_A_forall_pair(col16, N_sat, 1)
        bA = E3.battery_B_far_windows(col16, N_sat, 0)
        bB = E3.battery_B_far_windows(col16, N_sat, 1)
        st = E6.stress_family(name, col16, N_sat)

        # Also test Pi128 on a HIGHER window (512, 1024] subsampled? No: exact raw (512, 768] (256 ints, ~128 pts in X)!
        pi128_hi = {}
        for X, Xn in ((0, 'A'), (1, 'B')):
            anc = tuple(v for v in range(1, 129) if col16[v] == X)
            P_hi = [v for v in range(513, 1025) if col16[v] == X]
            if len(P_hi) <= 260:
                sat_hi, _, ord_hi = C.solve_anchored(P_hi, anc)
                if sat_hi:
                    assert C.verify_order(ord_hi, anc)[0]
                pi128_hi[Xn] = f"{'SAT' if sat_hi else 'UNSAT'}(|P|={len(P_hi)})"
            else:
                pi128_hi[Xn] = f"SKIP({len(P_hi)})"

        rec = dict(
            name=name, desc=desc, axes=ax,
            maxR16=tl['max_ratio_d16'], maxR32=tl['max_ratio_d32'],
            T1_5_ge10=tl['total_hits_ge10_all_T1_T5'],
            top_exc_d8=tl['top_block_min_exc']['d8'],
            forall_pair={'A': aA, 'B': aB},
            far_win={'A': bA, 'B': bB},
            stress=st,
            pi128_O9=pi128_hi,
            elapsed_s=round(time.time() - ts, 1),
        )
        results.append(rec)
        print(
            f"{name:12s} | fails={ax['fails']} min_w={ax['min_window_density']:.3f} maxR16={tl['max_ratio_d16']} T1..5={tl['total_hits_ge10_all_T1_T5']} | "
            f"A:∀p={aA['total_unsat']}/{aA['tested']},2o={st['A']['w2_big']},3o={st['A']['w3_oct']},Π128={st['A']['pi128_raw']},O9={pi128_hi['A']},q4={st['A']['pi128_q4h10']} | "
            f"B:∀p={aB['total_unsat']}/{aB['tested']},2o={st['B']['w2_big']},3o={st['B']['w3_oct']},Π128={st['B']['pi128_raw']},O9={pi128_hi['B']},q4={st['B']['pi128_q4h10']} ({rec['elapsed_s']}s)",
            flush=True,
        )

    out_path = os.path.join(DATA_DIR, 'exp7_mesoscopic_clumps.json')
    with open(out_path, 'w') as fp:
        json.dump(results, fp, indent=2)
    print(f"\nSaved Experiment 7 to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
