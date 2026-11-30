"""exp1_catalog_scope.py — Run exact SPLIT axes (a)-(d) + ASPLIT + T1-T5 + Cor.3 reach
screening across all 26 outside-the-corner and control colouring families at H=18 (N=262,144).
"""
import os
import sys
import json
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def main():
    H = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    t0 = time.time()
    assert C.validate_sat_solver(), "SAT solver validation failed!"
    print(f"[OK] SAT solver validated against ground truth in {time.time() - t0:.2f}s", flush=True)

    catalog = C.build_catalog(H)
    results = []
    print(
        f"\n{'Name':22s} | {'Quad':11s} | {'a b c d odd':15s} | {'min_w':6s} | {'gap':3s} | "
        f"{'maxR16(A,B)':14s} | {'maxR32(A,B)':14s} | {'T1..5>=10':9s} | {'T1,4,5>=10':10s} | {'TopExc(d8)':10s}",
        flush=True,
    )
    print("-" * 140, flush=True)

    for name, quad, desc, col in catalog:
        ts = time.time()
        ax = C.check_axes(col, H)
        tl = C.check_tools_T1_T5(col, H, t_lo=9, max_d=16, extra_ratio_d=32)
        f = ax['fails']
        ax_str = (
            f"{'✓' if f['a']==0 else '✗'} "
            f"{'✓' if f['b']==0 else '✗'} "
            f"{'✓' if f['c']==0 else '✗'} "
            f"{'✓' if f['d']==0 else '✗'} "
            f"{'✓' if f['asplit_odd']==0 else '✗'}"
        )
        mr16 = f"{tl['max_ratio_d16']['A']:.2f},{tl['max_ratio_d16']['B']:.2f}"
        mr32 = f"{tl['max_ratio_d32']['A']:.2f},{tl['max_ratio_d32']['B']:.2f}"
        hits_all = tl['total_hits_ge10_all_T1_T5']
        hits_pr = tl['total_hits_ge10_proved_T1_T4_T5']
        exc8 = tl['top_block_min_exc']['d8']

        # Summarize which tools hit at >=10
        hit_detail = {
            k: v['heights'] for k, v in tl['tools'].items() if v['hit_gt9'] > 0
        }

        rec = dict(
            name=name,
            expected_quad=quad,
            description=desc,
            H=H,
            axes=ax,
            tools_summary=dict(
                max_ratio_d16=tl['max_ratio_d16'],
                max_ratio_d32=tl['max_ratio_d32'],
                top_block_min_exc=tl['top_block_min_exc'],
                total_hits_ge10_all_T1_T5=hits_all,
                total_hits_ge10_proved_T1_T4_T5=hits_pr,
                hit_detail_ge10=hit_detail,
            ),
            tools_full=tl['tools'],
            elapsed_s=round(time.time() - ts, 2),
        )
        results.append(rec)
        print(
            f"{name:22s} | {quad:11s} | {ax_str:15s} | {ax['min_window_density']:6.4f} | "
            f"{str(ax['min_minority_gap']):>3s} | {mr16:14s} | {mr32:14s} | "
            f"{hits_all:9d} | {hits_pr:10d} | {exc8:10d}  ({rec['elapsed_s']:.1f}s)",
            flush=True,
        )
        if hit_detail:
            print(f"    -> hits>=10: {hit_detail}", flush=True)

    out_path = os.path.join(DATA_DIR, f'exp1_catalog_H{H}.json')
    with open(out_path, 'w') as fp:
        json.dump(results, fp, indent=2)
    print(f"\nSaved {len(results)} records to {out_path} (total {time.time() - t0:.1f}s)", flush=True)


if __name__ == '__main__':
    main()
