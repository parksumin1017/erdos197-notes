"""exp8_kron_scaling.py — Mission 1 (Round 2): Half-circle Kronecker S(alpha) = {x : {x*alpha} < 1/2}
M-scaling, critical M/B transition, Branch (B) replacements (two-octave Pi_B & resonant charts),
and quantitative SAT witness structure analysis.

Includes:
  8A: Fixed-B single-octave (M, 2M] scaling across B in {16,24,32,48,64,96} x M in {64..512}
      for kron_invphi, kron_sqrt2, kron_021 (both teams) + permutable control S1.
      Extracts exact MUS for selected UNSAT points and measures phase-coverage of {-r*alpha mod 1}.
  8B: Branch (B) replacement #1 — Fixed-B TWO-OCTAVE (M, 4M] scaling across B in {8,12,16,24,32,48,64}
      x M in {32,48,64,80,100,128,160} (testing M/B up to 20 with NO sliver bottleneck!).
  8C: Branch (B) replacement #2 — Resonant charts {q*alpha} ~ 0 or 1/2 (convergents of alpha)
      under 2-anchor Sigma(C(f, f+q)).
  8D: Large-M 2-anchor (0,1) checks on [M, 4M] (M up to 160 eager, M=256 lazy) and [M, 8M],
      plus quantitative structural dissection of verified SAT witness orderings (rank vs
      {x*alpha}, v2(x), parity, x mod 4, anchor inversion stats).
"""
import os
import sys
import math
import json
import time
from pysat.solvers import Cadical195

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C
import exp9_meso_mus as E9

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def solve_lazy_large(P, anchors=(0, 1), max_iter=20000, timeout_s=40.0):
    """Fast flat-array lazy-transitivity SAT for |P| > 265 (with timeout guard)."""
    P = sorted(set(P))
    n = len(P)
    if n <= 1:
        return True, 0, list(P)
    idx = {x: i for i, x in enumerate(P)}
    S = set(P)
    off = [i * n - (i * (i + 1)) // 2 - i for i in range(n)]
    cl = []
    for r in anchors:
        for x in P:
            if x > r:
                y = 2 * x - r
                if y in S and y != x:
                    i, j = idx[y], idx[x]
                    cl.append([off[i] + j if i < j else -(off[j] + i)])
    for a in range(n):
        pa = P[a]
        for c in range(a + 1, n):
            sm = pa + P[c]
            if (sm & 1) == 0 and (sm >> 1) in S:
                b = idx[sm >> 1]
                v_ab = off[a] + b
                v_bc = off[b] + c
                cl.append([-v_ab, -v_bc])
                cl.append([v_ab, v_bc])
    t0 = time.time()
    with Cadical195(bootstrap_with=cl) as s:
        for it in range(max_iter):
            if time.time() - t0 > timeout_s:
                return None, it, None
            if not s.solve():
                return False, it, None
            m = s.get_model()
            mlen = len(m)
            before = [bytearray(n) for _ in range(n)]
            out = [0] * n
            for i in range(n):
                oi = off[i]
                bi = before[i]
                oi_cnt = 0
                for j in range(i + 1, n):
                    vid = oi + j
                    if vid <= mlen and m[vid - 1] > 0:
                        bi[j] = 1
                        oi_cnt += 1
                    else:
                        before[j][i] = 1
                        out[j] += 1
                out[i] += oi_cnt
            order = sorted(range(n), key=lambda i: -out[i])
            added = 0
            buf = []
            for p in range(n):
                i = order[p]
                bi = before[i]
                for r in range(p + 1, n):
                    j = order[r]
                    if before[j][i]:
                        for k in range(n):
                            if bi[k] and before[k][j]:
                                v_ik = off[i] + k if i < k else -(off[k] + i)
                                v_kj = off[k] + j if k < j else -(off[j] + k)
                                v_ij = off[i] + j if i < j else -(off[j] + i)
                                buf.append((-v_ik, -v_kj, v_ij))
                                buf.append((v_ik, v_kj, -v_ij))
                                added += 1
                                break
                        if added > 6 * n:
                            break
                if added > 6 * n:
                    break
            if added == 0:
                return True, it, [P[i] for i in order]
            s.append_formula(buf)
    return None, max_iter, None


def kron_member(v, alpha, team=0):
    u = (v * alpha) % 1.0
    return (u < 0.5) if team == 0 else (u >= 0.5)


def s1_member(v):
    """Provably 3-permutable negative control S1 = U_{k>=0} [4^k, floor(1.26 * 4^k)]."""
    if v <= 1:
        return True
    p = 1
    while p * 4 <= v:
        p *= 4
    return v <= int(1.26 * p)


def corr(xs, ys):
    n = len(xs)
    if n < 2:
        return 0.0
    mx = sum(xs) / n
    my = sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sx = sum((x - mx) ** 2 for x in xs) ** 0.5
    sy = sum((y - my) ** 2 for y in ys) ** 0.5
    if sx == 0 or sy == 0:
        return 0.0
    return round(cov / (sx * sy), 4)


def v2(x):
    return (x & -x).bit_length() - 1


def dissect_witness(order, alpha, anchors):
    """Quantitative analysis of a verified SAT witness ordering."""
    n = len(order)
    pos = {x: i for i, x in enumerate(order)}
    ranks = list(range(n))
    xs = list(order)
    phases = [(x * alpha) % 1.0 for x in order]
    v2s = [v2(x) for x in order]
    parities = [x & 1 for x in order]  # 1 = odd, 0 = even

    # Fraction of (odd, even) pairs where odd precedes even
    odds = [pos[x] for x in order if (x & 1) == 1]
    evens = [pos[x] for x in order if (x & 1) == 0]
    odd_before_even = 0
    if odds and evens:
        for po in odds:
            for pe in evens:
                if po < pe:
                    odd_before_even += 1
        obe_frac = round(odd_before_even / (len(odds) * len(evens)), 4)
    else:
        obe_frac = None

    # Mean rank by x mod 4
    mod4_mean = {}
    for r in range(4):
        rs = [pos[x] / max(1, n - 1) for x in order if (x % 4) == r]
        mod4_mean[str(r)] = round(sum(rs) / len(rs), 3) if rs else None

    # Mean rank by v2(x)
    v2_mean = {}
    for k in range(5):
        rs = [pos[x] / max(1, n - 1) for x in order if v2(x) == k]
        if rs:
            v2_mean[str(k)] = round(sum(rs) / len(rs), 3)

    # Count active anchor constraints satisfied
    S = set(order)
    anc_edges = 0
    for r in anchors:
        for x in order:
            if x > r and (2 * x - r) in S and (2 * x - r) != x:
                anc_edges += 1

    return dict(
        n=n,
        n_active_anchor_edges=anc_edges,
        corr_rank_x=corr(ranks, xs),
        corr_rank_phase=corr(ranks, phases),
        corr_rank_v2=corr(ranks, v2s),
        corr_rank_parity=corr(ranks, parities),
        odd_before_even_frac=obe_frac,
        mean_norm_rank_mod4=mod4_mean,
        mean_norm_rank_v2=v2_mean,
    )


def run_8A_single_octave():
    print("\n=== 8A: Fixed-B Single-Octave (M, 2M] M-Scaling (critical M/B boundary) ===", flush=True)
    fams = [
        ('kron_invphi', 1.0 / C.PHI),
        ('kron_sqrt2', math.sqrt(2.0) - 1.0),
        ('kron_021', 1.0 / (4.0 + 2.0 * C.BETA)),
    ]
    Bs = (16, 24, 32, 48, 64, 96)
    Ms = (64, 96, 128, 192, 256, 384, 512)
    out = {'grid': {}, 'mus_scaling': [], 'witness_flips': {}, 'control_S1': []}

    # Negative control S1 (only non-overlapping M >= B)
    for B in (32, 64, 128):
        anc = tuple(v for v in range(1, B + 1) if s1_member(v))
        for M in (64, 128, 256, 512):
            if M < B:
                continue
            P = [v for v in range(M + 1, 2 * M + 1) if s1_member(v)]
            sat, _, ord_ = C.solve_anchored(P, anc)
            if sat:
                assert C.verify_order(ord_, anc)[0]
            out['control_S1'].append(dict(B=B, M=M, nP=len(P), nAnc=len(anc), sat=sat))
    print(
        f"  [Control S1] {sum(r['sat'] for r in out['control_S1'])}/{len(out['control_S1'])} SAT (all verified!)",
        flush=True,
    )

    for name, alpha in fams:
        out['grid'][name] = {}
        print(f"\n  [{name}] alpha={alpha:.5f} (P={1.0/alpha:.3f}):", flush=True)
        for team, tname in ((0, 'A'), (1, 'B')):
            rows = []
            header = f"    Team {tname} | " + " ".join(f"M={M:3d}" for M in Ms)
            print(header, flush=True)
            for B in Bs:
                anc = tuple(v for v in range(1, B + 1) if kron_member(v, alpha, team))
                line_cells = []
                row_rec = dict(B=B, nAnc=len(anc), cells={})
                for M in Ms:
                    if M < B:
                        line_cells.append("   - ")
                        continue
                    P = [v for v in range(M + 1, 2 * M + 1) if kron_member(v, alpha, team)]
                    sat, _, ord_ = C.solve_anchored(P, anc)
                    if sat:
                        assert C.verify_order(ord_, anc)[0]
                    # Count active anchor edges in sliver (M, M+B/2]
                    Pset = set(P)
                    sliver_edges = sum(
                        1 for r in anc for x in P if x > r and (2 * x - r) in Pset and (2 * x - r) != x
                    )
                    row_rec['cells'][str(M)] = dict(
                        ratio=round(M / B, 2), nP=len(P), sliver_edges=sliver_edges,
                        status='SAT' if sat else 'UNSAT',
                    )
                    line_cells.append(" SAT " if sat else "UNSAT")
                    # Save witness analysis for the first SAT flip at B=64
                    if team == 0 and B == 64 and sat and f"{name}_B64_M{M}" not in out['witness_flips']:
                        out['witness_flips'][f"{name}_B64_M{M}"] = dissect_witness(ord_, alpha, anc)
                rows.append(row_rec)
                print(f"    B={B:3d}  | " + " ".join(line_cells), flush=True)
            out['grid'][name][tname] = rows

        # MUS scaling along fixed B=64 (team A) for UNSAT M values
        anc64 = tuple(v for v in range(1, 65) if kron_member(v, alpha, 0))
        for M in (64, 96, 128, 192, 256):
            P = [v for v in range(M + 1, 2 * M + 1) if kron_member(v, alpha, 0)]
            sat, _, _ = C.solve_anchored(P, anc64)
            if not sat:
                m = E9.extract_full_mus(P, anc64)
                refs = sorted({r for r, _, _ in m['anc_used']})
                neg_phases = sorted([round((-r * alpha) % 1.0, 4) for r in refs])
                max_phase_gap = max(
                    [(neg_phases[(i + 1) % len(neg_phases)] - neg_phases[i]) % 1.0 for i in range(len(neg_phases))]
                ) if len(neg_phases) >= 2 else 1.0
                rec = dict(
                    fam=name, B=64, M=M, ratio=round(M / 64, 2), nP=len(P),
                    n_pts=m['n_pts'], n_ap=m['n_ap'], n_anc=m['n_anc'],
                    n_refs=len(refs), refs=refs, neg_phases=neg_phases,
                    max_phase_gap=round(max_phase_gap, 4),
                    sliver_max_x=max(x for _, x, _ in m['anc_used']),
                )
                out['mus_scaling'].append(rec)
                print(
                    f"    [MUS {name} B=64 M={M:3d} (M/B={M/64:.1f})]: pts={m['n_pts']:3d} AP={m['n_ap']:3d} "
                    f"anc={m['n_anc']:2d} n_refs={len(refs):2d} max_phase_gap={max_phase_gap:.3f} sliver_x<={rec['sliver_max_x']}",
                    flush=True,
                )
    return out


def run_8B_two_octave_piB():
    print("\n=== 8B: Branch (B) Replacement #1 — Fixed-B TWO-OCTAVE (M, 4M] Scaling ===", flush=True)
    fams = [
        ('kron_invphi', 1.0 / C.PHI),
        ('kron_sqrt2', math.sqrt(2.0) - 1.0),
        ('kron_021', 1.0 / (4.0 + 2.0 * C.BETA)),
    ]
    Bs = (8, 12, 16, 24, 32, 48, 64)
    Ms = (32, 48, 64, 80, 100, 128, 160)
    out = {'grid': {}, 'control_S1': []}

    # Negative control S1 on two-octave (M, 4M]
    for B in (16, 32, 64):
        anc = tuple(v for v in range(1, B + 1) if s1_member(v))
        for M in (32, 64, 128, 160):
            P = [v for v in range(M + 1, 4 * M + 1) if s1_member(v)]
            sat, _, ord_ = C.solve_anchored(P, anc)
            if sat:
                assert C.verify_order(ord_, anc)[0]
            out['control_S1'].append(dict(B=B, M=M, nP=len(P), nAnc=len(anc), sat=sat))
    print(
        f"  [Control S1 2-oct] {sum(r['sat'] for r in out['control_S1'])}/{len(out['control_S1'])} SAT (all verified!)",
        flush=True,
    )

    for name, alpha in fams:
        out['grid'][name] = {}
        print(f"\n  [{name}] TWO-OCTAVE (M, 4M]:", flush=True)
        for team, tname in ((0, 'A'), (1, 'B')):
            rows = []
            print(f"    Team {tname} | " + " ".join(f"M={M:3d}" for M in Ms), flush=True)
            for B in Bs:
                anc = tuple(v for v in range(1, B + 1) if kron_member(v, alpha, team))
                row_rec = dict(B=B, nAnc=len(anc), cells={})
                cells = []
                for M in Ms:
                    if M < B:
                        cells.append("   - ")
                        continue
                    P = [v for v in range(M + 1, 4 * M + 1) if kron_member(v, alpha, team)]
                    sat, _, ord_ = C.solve_anchored(P, anc)
                    if sat:
                        assert C.verify_order(ord_, anc)[0]
                    row_rec['cells'][str(M)] = dict(
                        ratio=round(M / B, 2), nP=len(P), status='SAT' if sat else 'UNSAT',
                    )
                    cells.append(" SAT " if sat else "UNSAT")
                rows.append(row_rec)
                print(f"    B={B:3d}  | " + " ".join(cells), flush=True)
            out['grid'][name][tname] = rows
    return out


def run_8C_resonant_charts():
    print("\n=== 8C: Branch (B) Replacement #2 — Resonant Charts {q*alpha} ~ 0 or 1/2 (2-anchor) ===", flush=True)
    cases = [
        ('kron_invphi', 1.0 / C.PHI, [1, 2, 3, 5, 8, 13, 21, 34, 55, 89]),
        ('kron_sqrt2', math.sqrt(2.0) - 1.0, [1, 2, 5, 12, 29, 70, 169]),
        ('kron_021', 1.0 / (4.0 + 2.0 * C.BETA), [1, 2, 5, 19, 24, 43, 67, 110]),
    ]
    out = {}
    for name, alpha, qs in cases:
        out[name] = []
        print(f"  [{name}]:", flush=True)
        for q in qs:
            qa = (q * alpha) % 1.0
            dist0 = min(qa, 1.0 - qa)
            dist_half = abs(qa - 0.5)
            # Pick f in [1, 500] with f, f+q in team A (team 0)
            f = next((v for v in range(1, 5000) if kron_member(v, alpha, 0) and kron_member(v + q, alpha, 0)), None)
            if f is None:
                continue
            hit_2346 = all(kron_member(f + q * k, alpha, 0) for k in (2, 3, 4, 6))
            P_low = [i for i in range(2, 301) if kron_member(f + q * i, alpha, 0)][:220]
            sat_low, _, ord_low = C.solve_anchored(P_low, (0, 1))
            if sat_low:
                assert C.verify_order(ord_low, (0, 1))[0]
            # Also far window [64, 256] on resonant chart
            P_far = [i for i in range(64, 257) if kron_member(f + q * i, alpha, 0)]
            sat_far, _, ord_far = C.solve_anchored(P_far, (0, 1))
            if sat_far:
                assert C.verify_order(ord_far, (0, 1))[0]
            rec = dict(
                q=q, f=f, qa=round(qa, 5), dist0=round(dist0, 5), dist_half=round(dist_half, 5),
                hit_2346=hit_2346,
                low_2_300=('SAT' if sat_low else 'UNSAT'), nP_low=len(P_low),
                far_64_256=('SAT' if sat_far else 'UNSAT'), nP_far=len(P_far),
            )
            out[name].append(rec)
            print(
                f"    q={q:3d} ({qa:.4f}, d0={dist0:.4f}, d.5={dist_half:.4f}) f={f:3d}: "
                f"2346={str(hit_2346):5s} [2,300]={rec['low_2_300']:5s}({len(P_low):3d}) "
                f"[64,256]={rec['far_64_256']:5s}({len(P_far):3d})",
                flush=True,
            )
    return out


def run_8D_largeM_2anchor_and_witnesses():
    print("\n=== 8D: Large-M 2-Anchor (0,1) Checks & SAT Witness Structural Analysis ===", flush=True)
    fams = [
        ('kron_invphi', 1.0 / C.PHI),
        ('kron_sqrt2', math.sqrt(2.0) - 1.0),
        ('kron_021', 1.0 / (4.0 + 2.0 * C.BETA)),
    ]
    out = {}
    for name, alpha in fams:
        out[name] = []
        # Find smallest consecutive pair a, a+1 in team A (or d=2 if none)
        d = 1
        a = next((v for v in range(1, 200) if kron_member(v, alpha, 0) and kron_member(v + 1, alpha, 0)), None)
        if a is None:
            d = 2
            a = next(v for v in range(1, 200) if kron_member(v, alpha, 0) and kron_member(v + 2, alpha, 0))
        print(f"  [{name}] chart a={a}, d={d}:", flush=True)
        for label, lo, hi in [
            ("2oct_M128", 128, 512),
            ("2oct_M160", 160, 640),
            ("3oct_M64", 64, 512),
            ("2oct_M256_lazy", 256, 1024),
        ]:
            P = [i for i in range(lo, hi + 1) if kron_member(a + d * i, alpha, 0)]
            t0 = time.time()
            if len(P) <= 260:
                sat, it, ord_ = C.solve_anchored(P, (0, 1))
                solver = 'eager'
            else:
                sat, it, ord_ = solve_lazy_large(P, (0, 1), timeout_s=35.0)
                solver = 'lazy'
            elapsed = round(time.time() - t0, 2)
            wstat = None
            if sat is True:
                assert C.verify_order(ord_, (0, 1))[0]
                wstat = dissect_witness(ord_, (d * alpha) % 1.0, (0, 1))
            rec = dict(
                label=label, lo=lo, hi=hi, nP=len(P), solver=solver,
                status=('SAT' if sat is True else ('UNSAT' if sat is False else 'TIMEOUT')),
                elapsed_s=elapsed, witness=wstat,
            )
            out[name].append(rec)
            if wstat:
                print(
                    f"    {label:15s} |P|={len(P):3d} [{solver:5s}] => SAT ({elapsed:.2f}s) | "
                    f"odd<even={wstat['odd_before_even_frac']:.3f} corr(r,v2)={wstat['corr_rank_v2']:+.3f} "
                    f"corr(r,ph)={wstat['corr_rank_phase']:+.3f} mod4={wstat['mean_norm_rank_mod4']}",
                    flush=True,
                )
            else:
                print(f"    {label:15s} |P|={len(P):3d} [{solver:5s}] => {rec['status']} ({elapsed:.2f}s)", flush=True)
    return out


def main():
    t0 = time.time()
    assert C.validate_sat_solver()
    data = {
        '8A_single_octave_scaling': run_8A_single_octave(),
        '8B_two_octave_piB': run_8B_two_octave_piB(),
        '8C_resonant_charts': run_8C_resonant_charts(),
        '8D_largeM_2anchor_witnesses': run_8D_largeM_2anchor_and_witnesses(),
        'elapsed_s': round(time.time() - t0, 2),
    }
    out_path = os.path.join(DATA_DIR, 'exp8_kron_scaling.json')
    with open(out_path, 'w') as fp:
        json.dump(data, fp, indent=2)
    print(f"\nSaved Mission 1 (exp8) to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
