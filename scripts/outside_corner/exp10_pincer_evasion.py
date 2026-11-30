"""exp10_pincer_evasion.py — Mission 3 (Round 2): Adversarial Pincer-Gap Evasion Search.
Tests 11 adversarial balanced 50/50 outside-the-corner families engineered to slip between
Jaw 1 (single-octave Pi_B) and Jaw 2 (2-anchor [M,4M]/[M,8M]), plus 2 provably 3-permutable
negative controls (S1, S2), across ALL 5 required verdicts:
  (1) H=18 SPLIT axes (a)-(d) & T1-T5
  (2) 2-anchor [M, 4M] (M=48,64,80,100,128) & [M, 8M] (M=24,32,48,64)
  (3) Single-octave Pi128 on O8=(256,512] & O9=(512,1024], and Pi256 on O9=(512,1024]
  (4) Combined Pincer: Pi64 + (128, 512], Pi32 + (160, 640] (M/B=5, ratio 4), Pi128 + (256, 768] (ratio 3)
  (5) Independent verify_order() on every SAT witness.
"""
import os
import sys
import math
import json
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)

ALPHA_021 = 1.0 / (4.0 + 2.0 * C.BETA)
ALPHA_PHI = 1.0 / C.PHI
ALPHA_SQ2 = math.sqrt(2.0) - 1.0


def col_meso_stair(N, L=3):
    """Hold clump length k constant for L consecutive octaves (continuous runs inside each
    plateau!), then jump k -> round(k * 2^{L/2}) at plateau boundaries."""
    arr = bytearray(N + 1)
    for v in range(1, min(9, N + 1)):
        arr[v] = 0 if (v & 1) else 1
    H = N.bit_length()
    x = 9
    color = 0
    step_idx = 0
    while x <= N:
        t = C.blk(x)
        # Plateau index p = max(0, (t - 3) // L)
        p = max(0, (t - 3) // L)
        k = max(2, int(round(2.0 * (2.0 ** (0.5 * L * p)))))
        run = k if (math.floor((step_idx + 1) * C.BETA) == math.floor(step_idx * C.BETA)) else (k + 1)
        end = min(x + run, N + 1)
        for v in range(x, end):
            arr[v] = color
        x = end
        color ^= 1
        step_idx += 1
    return arr


def col_kron_chirp(N, c_drift, alpha=ALPHA_021):
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        u = (v * alpha + c_drift * math.log2(v)) % 1.0
        arr[v] = 0 if u < 0.5 else 1
    return arr


def col_kron_2freq_sum(N):
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        u = ((v * ALPHA_PHI) % 1.0 + (v * ALPHA_SQ2) % 1.0) % 1.0
        arr[v] = 0 if u < 0.5 else 1
    return arr


def col_kron_torus_sin(N):
    arr = bytearray(N + 1)
    two_pi = 2.0 * math.pi
    for v in range(1, N + 1):
        val = math.sin(two_pi * v * ALPHA_PHI) + math.sin(two_pi * v * ALPHA_SQ2)
        arr[v] = 0 if val > 0.0 else 1
    return arr


def col_meso_continuous(N, k_fn):
    """Continuous Sturmian runs (NO forced color flip at 2^t!), with clump length k(t) = k_fn(blk(x))."""
    arr = bytearray(N + 1)
    x = 1
    color = 0
    step_idx = 0
    while x <= N:
        t = C.blk(x) if x >= 2 else 0
        k = max(2, k_fn(t))
        run = k if (math.floor((step_idx + 1) * C.BETA) == math.floor(step_idx * C.BETA)) else (k + 1)
        end = min(x + run, N + 1)
        for v in range(x, end):
            arr[v] = color
        x = end
        color ^= 1
        step_idx += 1
    return arr


def col_perm_control(N, base, ratio):
    """Provably 3-permutable set S = U [base^k, floor(ratio * base^k)] placed in team A (0)."""
    arr = bytearray([1]) * (N + 1)
    arr[0] = 0
    k = 0
    while True:
        lo = int(math.ceil(base ** k))
        hi = int(math.floor(ratio * (base ** k)))
        if lo > N:
            break
        for v in range(max(1, lo), min(hi, N) + 1):
            arr[v] = 0
        k += 1
    return arr


def check_and_verify(P, anc):
    if len(P) < 4 or len(anc) < 2:
        return 'SKIP'
    sat, _, ord_ = C.solve_anchored(P, anc)
    if sat:
        ok, msg = C.verify_order(ord_, anc)
        assert ok, f"Order verification failed: {msg}"
        return 'SAT'
    return 'UNSAT'


def run_sat_suite(col, N, teams=(0, 1)):
    out = {}
    for X in teams:
        Xn = 'A' if X == 0 else 'B'
        # Find smallest consecutive pair (a, a+1) or (a, a+2)
        d = 1
        a = next((v for v in range(1, 256) if col[v] == X and col[v + 1] == X), None)
        if a is None:
            d = 2
            a = next((v for v in range(1, 256) if col[v] == X and col[v + 2] == X), None)

        # (2) 2-anchor [M, 4M] and [M, 8M]
        w2_detail = {}
        w2_uns = w2_tot = 0
        w3_detail = {}
        w3_uns = w3_tot = 0
        if a is not None:
            for M in (48, 64, 80, 100, 128):
                if a + d * 4 * M <= N:
                    P = [i for i in range(M, 4 * M + 1) if col[a + d * i] == X][:230]
                    st = check_and_verify(P, (0, 1))
                    w2_detail[str(M)] = st
                    if st != 'SKIP':
                        w2_tot += 1
                        if st == 'UNSAT':
                            w2_uns += 1
            for M in (24, 32, 48, 64):
                if a + d * 8 * M <= N:
                    P = [i for i in range(M, 8 * M + 1) if col[a + d * i] == X][:230]
                    st = check_and_verify(P, (0, 1))
                    w3_detail[str(M)] = st
                    if st != 'SKIP':
                        w3_tot += 1
                        if st == 'UNSAT':
                            w3_uns += 1

        # (3) Single-octave Pi128 on O8=(256,512] & O9=(512,1024], Pi256 on O9=(512,1024]
        anc128 = tuple(v for v in range(1, 129) if col[v] == X)
        anc256 = tuple(v for v in range(1, 257) if col[v] == X)
        P_O8 = [v for v in range(257, 513) if col[v] == X]
        P_O9 = [v for v in range(513, 1025) if col[v] == X]
        pi128_O8 = check_and_verify(P_O8, anc128) if len(P_O8) <= 265 else f'SKIP({len(P_O8)})'
        pi128_O9 = check_and_verify(P_O9, anc128) if len(P_O9) <= 265 else f'SKIP({len(P_O9)})'
        pi256_O9 = check_and_verify(P_O9, anc256) if len(P_O9) <= 265 else f'SKIP({len(P_O9)})'

        # (4) Combined Pincer:
        #   - Pi64 + 2-octave (128, 512] (M/B=2, ratio 4)
        #   - Pi32 + 2-octave (160, 640] (M/B=5, ratio 4)
        #   - Pi128 + (256, 768] (M/B=2, ratio 3)
        anc32 = tuple(v for v in range(1, 33) if col[v] == X)
        anc64 = tuple(v for v in range(1, 65) if col[v] == X)
        P_c1 = [v for v in range(129, 513) if col[v] == X]
        P_c2 = [v for v in range(161, 641) if col[v] == X]
        P_c3 = [v for v in range(257, 769) if col[v] == X]
        comb_64_4x = check_and_verify(P_c1, anc64) if len(P_c1) <= 265 else f'SKIP({len(P_c1)})'
        comb_32_4x = check_and_verify(P_c2, anc32) if len(P_c2) <= 265 else f'SKIP({len(P_c2)})'
        comb_128_3x = check_and_verify(P_c3, anc128) if len(P_c3) <= 265 else f'SKIP({len(P_c3)})'

        out[Xn] = dict(
            anchor_a=a, anchor_d=d,
            w2_unsat=f"{w2_uns}/{w2_tot}", w2_detail=w2_detail,
            w3_unsat=f"{w3_uns}/{w3_tot}", w3_detail=w3_detail,
            pi128_O8=pi128_O8, pi128_O9=pi128_O9, pi256_O9=pi256_O9,
            comb_Pi64_128_512=comb_64_4x,
            comb_Pi32_160_640=comb_32_4x,
            comb_Pi128_256_768=comb_128_3x,
        )
    return out


def main():
    H = 18
    N = 1 << H
    N_sat = 1 << 14
    t0 = time.time()
    assert C.validate_sat_solver()

    # Negative controls first!
    print("=== Negative Controls (provably 3-permutable S1, S2) ===", flush=True)
    controls = {}
    for cname, base, ratio in (('ctrl_S1_perm', 4.0, 1.26), ('ctrl_S2_perm', 3.05, 1.50)):
        col_c = col_perm_control(N_sat, base, ratio)
        r = run_sat_suite(col_c, N_sat, teams=(0,))
        controls[cname] = r['A']
        print(f"  {cname:14s}: {r['A']}", flush=True)
        # Assert NO false UNSAT kills on provably permutable controls!
        for k, v in r['A'].items():
            if isinstance(v, str) and v == 'UNSAT':
                raise AssertionError(f"FALSE KILL on permutable control {cname}: {k}={v}")

    fams = [
        ('meso_stair_L3', 'Staircase clumps constant for L=3 octaves then *2^{1.5}', lambda n: col_meso_stair(n, 3)),
        ('meso_stair_L4', 'Staircase clumps constant for L=4 octaves then *4', lambda n: col_meso_stair(n, 4)),
        ('kron_chirp_0005', 'Ultra-slow chirp {x*0.21 + 0.005*log2(x)} < 0.5', lambda n: col_kron_chirp(n, 0.005)),
        ('kron_chirp_001', 'Slow chirp {x*0.21 + 0.01*log2(x)} < 0.5', lambda n: col_kron_chirp(n, 0.01)),
        ('kron_chirp_002', 'Slow chirp {x*0.21 + 0.02*log2(x)} < 0.5', lambda n: col_kron_chirp(n, 0.02)),
        ('kron_chirp_005', 'Chirp {x*0.21 + 0.05*log2(x)} < 0.5', lambda n: col_kron_chirp(n, 0.05)),
        ('kron_2freq_sum', '2-frequency quasicrystal ({x/phi}+{x*(sqrt2-1)}) mod 1 < 0.5', lambda n: col_kron_2freq_sum(n)),
        ('kron_torus_sin', '2D torus half-area sin(2pi*x/phi)+sin(2pi*x*(sqrt2-1)) > 0', lambda n: col_kron_torus_sin(n)),
        ('meso_pow04_cont', 'Continuous clumps k(t)=floor(2^{0.4t}), no seam flip', lambda n: col_meso_continuous(n, lambda t: int(2.0 ** (0.4 * t)))),
        ('meso_t2_cont', 'Continuous clumps k(t)=floor(t^2/4), no seam flip', lambda n: col_meso_continuous(n, lambda t: (t * t) // 4)),
        ('meso_noflip_sqrt', 'Continuous clumps k(t)=round(2^{t/2}), no seam flip', lambda n: col_meso_continuous(n, lambda t: int(round(2.0 ** (0.5 * t))))),
    ]

    print(
        f"\n{'Name':17s} | {'abcd':4s} {'minW':5s} {'T1..5':5s} | "
        f"{'A:2o':4s} {'A:3o':4s} {'A:Π128(8/9)':11s} {'A:Π256':6s} {'A:Comb(64/32/128)':17s} | "
        f"{'B:2o':4s} {'B:3o':4s} {'B:Π128(8/9)':11s} {'B:Π256':6s} {'B:Comb(64/32/128)':17s}",
        flush=True,
    )
    print("-" * 145, flush=True)

    results = []
    for name, desc, fn in fams:
        ts = time.time()
        col18 = fn(N)
        ax = C.check_axes(col18, H)
        tl = C.check_tools_T1_T5(col18, H, t_lo=9, max_d=16, extra_ratio_d=32)
        sat_res = run_sat_suite(col18[:N_sat + 1], N_sat, teams=(0, 1))

        f = ax['fails']
        ax_s = f"{'✓' if f['a']==0 else '✗'}{'✓' if f['b']==0 else '✗'}{'✓' if f['c']==0 else '✗'}{'✓' if f['d']==0 else '✗'}"
        sA, sB = sat_res['A'], sat_res['B']

        def sh(v):
            return 'S' if v == 'SAT' else ('U' if v == 'UNSAT' else '-')

        rec = dict(
            name=name, desc=desc, axes=ax,
            maxR16=tl['max_ratio_d16'], maxR32=tl['max_ratio_d32'],
            T1_5_ge10=tl['total_hits_ge10_all_T1_T5'],
            top_exc_d8=tl['top_block_min_exc']['d8'],
            sat=sat_res,
            elapsed_s=round(time.time() - ts, 1),
        )
        results.append(rec)
        print(
            f"{name:17s} | {ax_s:4s} {ax['min_window_density']:5.3f} {tl['total_hits_ge10_all_T1_T5']:5d} | "
            f"{sA['w2_unsat']:4s} {sA['w3_unsat']:4s} {sh(sA['pi128_O8'])}/{sh(sA['pi128_O9']):9s} {sA['pi256_O9']:6s} "
            f"{sh(sA['comb_Pi64_128_512'])}/{sh(sA['comb_Pi32_160_640'])}/{sh(sA['comb_Pi128_256_768']):13s} | "
            f"{sB['w2_unsat']:4s} {sB['w3_unsat']:4s} {sh(sB['pi128_O8'])}/{sh(sB['pi128_O9']):9s} {sB['pi256_O9']:6s} "
            f"{sh(sB['comb_Pi64_128_512'])}/{sh(sB['comb_Pi32_160_640'])}/{sh(sB['comb_Pi128_256_768']):13s} ({rec['elapsed_s']}s)",
            flush=True,
        )

    out_path = os.path.join(DATA_DIR, 'exp10_pincer_evasion.json')
    with open(out_path, 'w') as fp:
        json.dump(dict(controls=controls, results=results, elapsed_s=round(time.time() - t0, 2)), fp, indent=2)
    print(f"\nSaved Mission 3 (exp10) to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
