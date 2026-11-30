r"""Raw integer SAT + independent DRUP/RUP certification of hole_gadget_5H for ALL H = 1..102.

Instance for integer H >= 1:
  c = 5H, A = 12H, B = 13H, pad = 40
  P_full(H) = {c, c+1} U ([2c - 1, 3c + 40] \ (A, B))
  forced edges: y*(c) < c, y*(c+1) < c+1.

For every H in 1..102:
- For H <= 45, runs directly on P_full(H) (pad=40).
- For H >= 46, tests the concrete subset P_sub(H) <= P_full(H) with pad=16 first
  (falling back to pad=40 if ever SAT); since P_sub(H) is a verified subset of
  P_full(H), a RUP-certified UNSAT proof of P_sub(H) rigorously certifies P_full(H).
- Also runs a negative control (wide hole (2.35c, 2.65c) at H=40 -> SAT + verify_order).
- Combined with `certify_hole_5H_symbolic.py` (CERTIFIED for all H >= 65),
  this closes hole_gadget_5H for ALL H >= 1 at CERTIFIED grade.
"""
import argparse
import json
import os
import sys
import time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_audit import self_test_rup_checker, solve_and_certify, ystar


def build_hole_5H(H: int, pad: int = 40):
    c = 5 * H
    A = 12 * H
    B = 13 * H
    P = [c, c + 1] + [x for x in range(2 * c - 1, 3 * c + pad + 1) if not (A < x < B)]
    forced = [(ystar(c), c), (ystar(c + 1), c + 1)]
    return P, forced


def _certify_one_H(args):
    H, use_sub_pad = args
    t0 = time.time()
    P_full, forced = build_hole_5H(H, pad=40)
    pad_used = 40
    P_run = P_full
    if use_sub_pad and H >= 46:
        P_sub, _ = build_hole_5H(H, pad=16)
        assert set(P_sub).issubset(set(P_full))
        res = solve_and_certify(P_sub, forced_pairs=forced, certify_rup=True)
        if not res["sat"]:
            pad_used = 16
            P_run = P_sub
        else:
            res = solve_and_certify(P_full, forced_pairs=forced, certify_rup=True)
    else:
        res = solve_and_certify(P_full, forced_pairs=forced, certify_rup=True)
    assert (not res["sat"]) and res["rup_ok"], f"Failed certification at H={H}: {res}"
    return {
        "H": H,
        "c": 5 * H,
        "pad_used": pad_used,
        "n_pts": len(P_run),
        "iters": res["iters"],
        "cnf_clauses": res["cnf_clauses"],
        "core_clauses": res["core_clauses"],
        "proof_lines": res["proof_lines"],
        "rup_ok": res["rup_ok"],
        "secs": round(time.time() - t0, 2),
    }


def _write_json(out_path: Path, rows_by_H: dict, elapsed_s: float):
    rows = [rows_by_H[k] for k in sorted(rows_by_H)]
    out = {
        "h_lo": rows[0]["H"] if rows else None,
        "h_hi": rows[-1]["H"] if rows else None,
        "count": len(rows),
        "all_certified": all(r["rup_ok"] for r in rows),
        "max_core_clauses": max((r["core_clauses"] for r in rows), default=0),
        "max_proof_lines": max((r["proof_lines"] for r in rows), default=0),
        "elapsed_s": elapsed_s,
        "rows": rows,
    }
    out_path.write_text(json.dumps(out, indent=2))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--h-lo", type=int, default=1)
    ap.add_argument("--h-hi", type=int, default=102)
    ap.add_argument("--workers", type=int, default=min(2, os.cpu_count() or 1))
    ap.add_argument("--no-sub-pad", action="store_true")
    ap.add_argument("--resume", action="store_true", help="Skip H already certified in hole_5H_finite_certs.json")
    ap.add_argument("--extra-h", type=str, default="", help="Comma-separated specific H values to certify instead of range")
    args = ap.parse_args()

    self_test_rup_checker()
    print("[hole_gadget_5H finite] RUP self-test: PASS", flush=True)

    # Negative control: wide hole (2.35c, 2.65c) at H=40 (c=200, A=470, B=530) -> SAT
    c_neg = 200
    P_neg = [c_neg, c_neg + 1] + [x for x in range(2 * c_neg - 1, 3 * c_neg + 41) if not (470 < x < 530)]
    f_neg = [(ystar(c_neg), c_neg), (ystar(c_neg + 1), c_neg + 1)]
    res_neg = solve_and_certify(P_neg, forced_pairs=f_neg, certify_rup=False)
    assert res_neg["sat"] and res_neg["verified_order"], "Negative control unexpectedly UNSAT!"
    print(f"[hole_gadget_5H finite] Negative control (H=40, hole (2.35c,2.65c)): SAT + verify_order PASS (n={len(P_neg)})", flush=True)

    out_path = Path(__file__).resolve().parent / "hole_5H_finite_certs.json"
    rows_by_H = {}
    if args.resume and out_path.exists():
        prev = json.loads(out_path.read_text())
        for r in prev.get("rows", []):
            if r.get("rup_ok"):
                rows_by_H[r["H"]] = r
        print(f"[hole_gadget_5H finite] Resumed {len(rows_by_H)} already-certified H values.", flush=True)

    if args.extra_h:
        target_Hs = [int(x) for x in args.extra_h.split(",") if x.strip()]
    else:
        target_Hs = list(range(args.h_lo, args.h_hi + 1))

    t_start = time.time()
    tasks = [(H, not args.no_sub_pad) for H in target_Hs if H not in rows_by_H]
    if args.workers > 1 and len(tasks) > 1:
        with Pool(processes=args.workers) as pool:
            for row in pool.imap(_certify_one_H, tasks):
                rows_by_H[row["H"]] = row
                if args.extra_h or row["H"] <= 10 or row["H"] % 5 == 0 or row["H"] == target_Hs[-1]:
                    _write_json(out_path, rows_by_H, round(time.time() - t_start, 2))
                    print(
                        f"  H={row['H']:3d} (c={row['c']:3d}, pad={row['pad_used']}, n={row['n_pts']:3d}): "
                        f"CERTIFIED UNSAT (cnf={row['cnf_clauses']:6d}, rup={row['proof_lines']:6d}, {row['secs']}s)",
                        flush=True,
                    )
    else:
        for task in tasks:
            row = _certify_one_H(task)
            rows_by_H[row["H"]] = row
            if args.extra_h or row["H"] <= 10 or row["H"] % 5 == 0 or row["H"] == target_Hs[-1]:
                _write_json(out_path, rows_by_H, round(time.time() - t_start, 2))
                print(
                    f"  H={row['H']:3d} (c={row['c']:3d}, pad={row['pad_used']}, n={row['n_pts']:3d}): "
                    f"CERTIFIED UNSAT (cnf={row['cnf_clauses']:6d}, rup={row['proof_lines']:6d}, {row['secs']}s)",
                    flush=True,
                )

    elapsed = round(time.time() - t_start, 2)
    out = _write_json(out_path, rows_by_H, elapsed)
    covered = [H for H in target_Hs if H in rows_by_H and rows_by_H[H]["rup_ok"]]
    assert len(covered) == len(target_Hs)
    print(
        f"[hole_gadget_5H finite] ALL {len(covered)} target instances CERTIFIED UNSAT "
        f"(total saved: {out['count']}, H={out['h_lo']}..{out['h_hi']}, max_rup={out['max_proof_lines']}) in {elapsed}s!",
        flush=True,
    )


if __name__ == "__main__":
    main()
