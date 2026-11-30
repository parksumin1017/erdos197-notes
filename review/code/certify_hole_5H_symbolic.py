"""Independent RUP-certified 6-slope symbolic prover for hole_gadget_5H:
  P(H) = {5H, 5H+1} U [10H - 1, 12H] U [13H, 15H + 40]
with forced relations y*(5H) < 5H and y*(5H+1) < 5H+1.

For each residue r in 0..15 (H = 16*h + r):
1. Runs lazy-transitivity symbolic prover using ONLY sound interval axioms
   (Zigzag/Flood v <= 3, no-margin-on-z Quarter Lemma on I1 and I2, identical 3-APs).
2. Extracts a minimal UNSAT core of tagged clauses, computes exact validity
   threshold core_h0(r) over ONLY clauses actually in the core, and independently
   verifies a DRUP proof of the core CNF via `rup_check`.
3. Runs a negative control at (2.35c, 2.65c) and asserts SAT.
"""
import json
import sys
import time
from pathlib import Path
from pysat.solvers import Cadical153

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_audit import rup_check, self_test_rup_checker


def v2_int(x: int) -> int:
    if x == 0:
        return 10
    v = 0
    x = abs(x)
    while (x & 1) == 0:
        x >>= 1
        v += 1
    return v


def min_h_ge(p, q, margin=0):
    """Smallest integer h >= 1 such that p[0]*h + p[1] >= q[0]*h + q[1] + margin for all >= h."""
    da = p[0] - q[0]
    dk = p[1] - q[1] - margin
    if da < 0:
        return None
    if da == 0:
        return 1 if dk >= 0 else None
    return 1 if dk >= 0 else (-dk + da - 1) // da


def run_symbolic_instance(lo1, hi1, lo2, hi2, c_s, r_offsets, pad=40, dk_lo=-16, dk_hi=36,
                          extract_rup_core=True):
    rc, r1l, r1h, r2l, r2h = r_offsets
    I1_lo = (lo1, r1l - 1)
    I1_hi = (hi1, r1h)
    I2_lo = (lo2, r2l)
    I2_hi = (hi2, r2h + pad)
    c_pt = (c_s, rc)
    c1_pt = (c_s, rc + 1)

    def refl(p, w):
        return (2 * p[0] - w[0], 2 * p[1] - w[1])

    def in_I_h(p, j, margin=0):
        h1 = min_h_ge(p, I1_lo if j == 1 else I2_lo, margin)
        h2 = min_h_ge(I1_hi if j == 1 else I2_hi, p, margin)
        return None if (h1 is None or h2 is None) else max(h1, h2)

    def where(p):
        if in_I_h(p, 1, 0) is not None:
            return 1
        if in_I_h(p, 2, 0) is not None:
            return 2
        return 0

    slopes_info = [
        (lo1, r1l),
        (2 * hi1 - lo2, 2 * r1h - r2l),
        (hi1, r1h),
        (lo2, r2l),
        (2 * lo2 - hi1, 2 * r2l - r1h),
        (hi2, r2h),
    ]
    pts = {c_pt, c1_pt}
    for sl, rk in slopes_info:
        if not ((lo1 <= sl <= hi1) or (lo2 <= sl <= hi2)):
            continue
        for dk in range(dk_lo, dk_hi + 1):
            p = (sl, rk + dk)
            hj = in_I_h(p, 1 if sl <= hi1 else 2, 0)
            if hj is not None:
                pts.add(p)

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

    def Bvar(j, v, k):
        h = 1 << v
        rho = k % (2 * h)
        lit = nv(("B", j, v, rho % h))
        return lit if rho < h else -lit

    for i in range(n):
        for j in range(i + 1, n):
            nv(("o", i, j))

    tagged = []
    yc = (lo1, 2 * rc - 1) if rc % 2 == 0 else (lo1, 2 * rc)
    yc1 = (lo1, 2 * rc + 2) if (rc + 1) % 2 == 1 else (lo1, 2 * rc + 1)
    tagged.append(([lt(yc, c_pt)], 1, "forced"))
    tagged.append(([lt(yc1, c1_pt)], 1, "forced"))

    # Identical 3-APs
    for a in range(n):
        pa = pts[a]
        for ci in range(a + 1, n):
            pc = pts[ci]
            if (pa[0] + pc[0]) % 2 == 0 and (pa[1] + pc[1]) % 2 == 0:
                mid = ((pa[0] + pc[0]) // 2, (pa[1] + pc[1]) // 2)
                if mid in S and mid != pa and mid != pc:
                    hp = max(1, min_h_ge(pc, pa, 2) or 999)
                    for q in (pa, mid, pc):
                        if q not in (c_pt, c1_pt):
                            hp = max(hp, in_I_h(q, where(q), 0))
                    tagged.append(([-lt(pa, mid), -lt(mid, pc)], hp, "ap"))
                    tagged.append(([-lt(pc, mid), -lt(mid, pa)], hp, "ap"))

    # Sound interval rules: Zigzag + Flood (v <= 3) + No-margin-on-z Quarter Lemma (v = 0)
    for j in (1, 2):
        jpts = [p for p in pts if where(p) == j]
        for p in jpts:
            vp = v2_int(p[0])
            hp0 = in_I_h(p, j, 0)
            for w in jpts:
                if w == p:
                    continue
                da, dk = w[0] - p[0], w[1] - p[1]
                if dk == 0:
                    continue
                vd = v2_int(dk)
                if vd > 3 or vd >= v2_int(da) or vd + 1 > vp:
                    continue
                r_pt = refl(p, w)
                hr = in_I_h(r_pt, j, 0)
                if hr is None:
                    continue
                hw = in_I_h(w, j, 0)
                hne = min_h_ge(w, p, 1) if w > p else min_h_ge(p, w, 1)
                hreq = max(hp0, hw, hr, hne)
                b1 = Bvar(j, vd, p[1])
                a1 = lt(p, w)
                tagged.append(([-a1, b1], hreq, f"flood_v{vd}"))
                tagged.append(([a1, -b1], hreq, f"flood_v{vd}"))
        q_pts = [p for p in jpts if in_I_h(p, j, 8) is not None and v2_int(p[0]) >= 2]
        z_pts = [p for p in jpts if v2_int(p[0]) >= 1]
        for q in q_pts:
            hq = in_I_h(q, j, 8)
            bq1 = Bvar(j, 0, q[1])
            bq2 = Bvar(j, 1, q[1])
            for z in z_pts:
                if z == q or (z[1] - q[1]) % 2 != 1:
                    continue
                hreq = max(hq, in_I_h(z, j, 0))
                tagged.append(([-bq1, -bq2, lt(q, z)], hreq, "quarter"))

    cl = [c for c, _, _ in tagged]
    s = Cadical153(bootstrap_with=cl)
    trans_tagged = []
    for it in range(5000):
        if not s.solve():
            if not extract_rup_core:
                return {"sat": False, "iters": it, "n_pts": n}
            all_tagged = tagged + trans_tagged
            next_v = len(V) + 1
            sel_clauses = []
            assumps = []
            sel_map = {}
            for c_lits, hreq, tag in all_tagged:
                sv = next_v
                next_v += 1
                sel_map[sv] = (c_lits, hreq, tag)
                assumps.append(sv)
                sel_clauses.append([-sv] + c_lits)
            sc = Cadical153(bootstrap_with=sel_clauses)
            assert not sc.solve(assumptions=assumps)
            core_items = [sel_map[sv] for sv in sc.get_core()]
            core_cnf = [x[0] for x in core_items]
            core_h0 = max(x[1] for x in core_items)
            # Re-solve core CNF with DRUP proof and verify via independent rup_check
            sp = Cadical153(bootstrap_with=core_cnf, with_proof=True)
            assert not sp.solve()
            proof = sp.get_proof()
            ok_rup = rup_check(core_cnf, proof)
            assert ok_rup, "Independent RUP check failed on symbolic core!"
            tag_counts = {}
            for _, _, t in core_items:
                tag_counts[t] = tag_counts.get(t, 0) + 1
            return {
                "sat": False, "iters": it, "n_pts": n,
                "core_clauses": len(core_cnf), "proof_lines": len(proof),
                "rup_ok": ok_rup, "core_h0": core_h0, "tag_counts": tag_counts,
            }
        m = s.get_model()
        pos = set(l for l in m if l > 0)
        out_mask = [0] * n
        in_mask = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if V[("o", i, j)] in pos:
                    out_mask[i] |= 1 << j
                    in_mask[j] |= 1 << i
                else:
                    out_mask[j] |= 1 << i
                    in_mask[i] |= 1 << j
        order = sorted(range(n), key=lambda i: -out_mask[i].bit_count())
        added = 0
        for p in range(n):
            i = order[p]
            for ri in range(p + 1, n):
                j = order[ri]
                if (out_mask[j] >> i) & 1:
                    common = out_mask[i] & in_mask[j]
                    if common:
                        kv = (common & -common).bit_length() - 1
                        tri = sorted([pts[i], pts[j], pts[kv]])
                        ht = max(1, min_h_ge(tri[1], tri[0], 1), min_h_ge(tri[2], tri[1], 1))
                        for tc in (
                            [-lt(pts[i], pts[kv]), -lt(pts[kv], pts[j]), lt(pts[i], pts[j])],
                            [-lt(pts[j], pts[i]), -lt(pts[i], pts[kv]), lt(pts[j], pts[kv])],
                            [-lt(pts[kv], pts[j]), -lt(pts[j], pts[i]), lt(pts[kv], pts[i])],
                        ):
                            s.add_clause(tc)
                            trans_tagged.append((tc, ht, "trans"))
                        added += 1
                        if added >= 8 * n:
                            break
            if added >= 8 * n:
                break
        if added == 0:
            return {"sat": True, "iters": it, "n_pts": n}
    raise RuntimeError("symbolic lazy loop did not converge")


def main():
    self_test_rup_checker()
    print("[hole_gadget_5H symbolic] RUP self-test: PASS", flush=True)

    # Negative control: (2.35c, 2.65c) -> L1=7, H=6, L2=7, c=20*16=320
    nc = run_symbolic_instance(640, 752, 848, 960, 320, (0, 0, 0, 0, 0), pad=40, extract_rup_core=False)
    assert nc["sat"], "Negative control (2.35c, 2.65c) unexpectedly UNSAT!"
    print(f"[hole_gadget_5H symbolic] Negative control (2.35c, 2.65c): SAT PASS (it={nc['iters']}, n={nc['n_pts']})",
          flush=True)

    t0 = time.time()
    summary = []
    max_uncovered_H = 0
    for r in range(16):
        res = run_symbolic_instance(
            160, 192, 208, 240, 80, (5 * r, 10 * r, 12 * r, 13 * r, 15 * r), pad=40
        )
        assert (not res["sat"]) and res["rup_ok"], f"Failed at r={r}"
        H_min = 16 * res["core_h0"] + r
        max_uncovered_H = max(max_uncovered_H, H_min - 16 if H_min >= 16 else 0)
        # Wait: for residue r, all H = 16h + r with h >= core_h0 are covered;
        # largest uncovered H in this residue is 16*(core_h0 - 1) + r!
        largest_uncov_r = 16 * (res["core_h0"] - 1) + r
        max_uncovered_H = max(max_uncovered_H, largest_uncov_r)
        res["r"] = r
        res["H_min"] = H_min
        res["largest_uncovered_H"] = largest_uncov_r
        summary.append(res)
        print(f"  r={r:2d}: CERTIFIED UNSAT (core_cl={res['core_clauses']:4d}, rup_lines={res['proof_lines']:4d}, "
              f"core_h0={res['core_h0']} => H>={H_min:2d}, max_uncov={largest_uncov_r:2d})", flush=True)

    H_all_above = max_uncovered_H + 1
    print(f"[hole_gadget_5H symbolic] ALL 16 RESIDUES CERTIFIED UNSAT for every H >= {H_all_above} "
          f"(c >= {5 * H_all_above}) in {time.time() - t0:.1f}s!", flush=True)

    out_path = Path(__file__).resolve().parent / "hole_5H_symbolic_certs.json"
    out_path.write_text(json.dumps({
        "negative_control_235_265": nc,
        "H_all_certified_ge": H_all_above,
        "residues": summary,
    }, indent=2))
    print(f"Saved summary to {out_path}", flush=True)


if __name__ == "__main__":
    main()
