"""Independent verification of Lopez Addendum 3 theta class 1 non-permutability:
1. Exact 100-digit Decimal + pure-integer (norm_num-ready) proofs of the 5 strict
   inequalities (I1..I5) AND the 1-parameter (2.4c, 2.6c) subset bounds.
2. Concrete integer verification across 216 phases (200 uniform + 16 rational
   boundary phases), verifying open-arc membership and Lopez's exact hole inequalities.
3. Direct raw SAT + independent RUP certification on actual theta class 1 integer
   sets at k = 6 (4 phases, no hole theorem assumed).
4. Verification of combinatorial-type perturbation (delta=0.04 preserves 16-point
   cyclic order while breaking I1) and all 8 adjacent arc pairs (class 0 untouched).
"""
import math
import sys
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_audit import (
    THETA_ARCS, THETA_L, THETA_CUM, THETA_L_D, THETA_CUM_D, LN2,
    log2_d, pow2_d, theta_arc, ystar, self_test_rup_checker, solve_and_certify,
)


def verify_five_inequalities():
    a0, a1, a2, a3, a4, a5, a6, a7 = THETA_ARCS
    L = THETA_L
    c = THETA_CUM

    # Pure rational / integer power proofs (no floats, no interval arithmetic)
    assert a1 + a2 + a3 > F(3, 5) and 2 ** 8 > 3 ** 5
    assert c[3] < c[1] + L - 1
    assert c[1] + L - 1 < c[4]
    assert a1 > F(1, 4) and 118 ** 4 < 2 * (100 ** 4)
    assert a1 + a2 < F(3, 10) and (2 ** 3) * (100 ** 10) < 124 ** 10
    assert 3 * F(118, 100) - 2 * F(124, 100) > 1
    assert 3 + 4 * F(118, 100) - 6 * F(124, 100) > 0

    # 1-parameter (2.4c, 2.6c) subset pure integer proof at t* = c1 + 1/1000
    assert a1 - F(1, 1000) > F(5, 19) and (6 ** 19) < (2 ** 5) * (5 ** 19)
    assert a1 + a2 - F(1, 1000) < F(3, 10) and (2 ** 3) * (10 ** 10) < (13 ** 10)

    # 100-digit Decimal margins
    a_d = [Decimal(x.numerator) / Decimal(x.denominator) for x in THETA_ARCS]
    u1 = pow2_d(a_d[1])
    u12 = pow2_d(a_d[1] + a_d[2])
    u123 = pow2_d(a_d[1] + a_d[2] + a_d[3])
    margins = {
        "I1": float(u123 - Decimal("1.5")),
        "I2": float(THETA_CUM_D[1] + THETA_L_D - 1 - THETA_CUM_D[3]),
        "I3": float(THETA_CUM_D[4] - (THETA_CUM_D[1] + THETA_L_D - 1)),
        "I4": float(3 * u1 - 2 * u12 - 1),
        "I5": float(3 + 4 * u1 - 6 * u12),
    }
    assert all(v > 0 for v in margins.values())
    print("[theta class 1] 5 strict inequalities + 1-param pure-integer bounds: PASS")
    print("  margins:", {k: round(v, 6) for k, v in margins.items()})


def verify_216_phases():
    log2_3_2 = (Decimal(3) / Decimal(2)).ln() / LN2
    t_star = (THETA_CUM_D[1] + (THETA_CUM_D[4] - log2_3_2)) / Decimal(2)
    s_star = t_star + THETA_L_D - Decimal(1)

    phases = [THETA_L_D * Decimal(i) / Decimal(200) for i in range(200)]
    for j in range(8):
        phases.append(THETA_CUM_D[j])
        phases.append((THETA_CUM_D[j] - Decimal(1)) % THETA_L_D)

    worst_a = 0
    worst_k = 0
    for phi in phases:
        a = 1
        while True:
            _, cl1, d1 = theta_arc(a, phi)
            _, cl2, d2 = theta_arc(a + 1, phi)
            if cl1 == 1 and cl2 == 1 and d1 > Decimal("1e-20") and d2 > Decimal("1e-20"):
                break
            a += 1
        worst_a = max(worst_a, a)
        found = False
        for k in range(1, 25):
            cp = int(pow2_d(Decimal(k - 1) * THETA_L_D + s_star - phi))
            if cp <= a + 2:
                continue
            c = cp - a
            Ap = int(pow2_d(Decimal(k) * THETA_L_D + THETA_CUM_D[2] - phi))
            if log2_d(Ap) + phi >= Decimal(k) * THETA_L_D + THETA_CUM_D[2]:
                Ap -= 1
            Bp = int(pow2_d(Decimal(k) * THETA_L_D + THETA_CUM_D[3] - phi)) + 1
            if log2_d(Bp) + phi <= Decimal(k) * THETA_L_D + THETA_CUM_D[3]:
                Bp += 1
            A, B = Ap - a, Bp - a
            if not (A < B and 2 * B + 2 * c + 154 <= 3 * A and 3 * B + 434 <= 3 * c + 2 * A):
                continue
            checks = [
                (cp, 3), (cp + 1, 3),
                (2 * cp - a - 1, 1), (Ap, 1),
                (Bp, 3), (3 * cp - 2 * a + 40, 3),
            ]
            if all(theta_arc(x, phi)[0] == arc and theta_arc(x, phi)[2] > Decimal("1e-20") for x, arc in checks):
                worst_k = max(worst_k, k)
                found = True
                break
        assert found, f"No hole instance found at phase {phi}"
    print(f"[theta class 1] 216-phase exact integer check: 216/216 PASS (max anchor a={worst_a}, max first k={worst_k})")


def verify_raw_sat_k6():
    log2_3_2 = (Decimal(3) / Decimal(2)).ln() / LN2
    t_star = (THETA_CUM_D[1] + (THETA_CUM_D[4] - log2_3_2)) / Decimal(2)
    s_star = t_star + THETA_L_D - Decimal(1)

    for p_idx in (0, 2, 4, 6):
        phi = THETA_L_D * Decimal(p_idx) / Decimal(8)
        a = 1
        while not (theta_arc(a, phi)[1] == 1 and theta_arc(a + 1, phi)[1] == 1):
            a += 1
        k = 6
        cp = int(pow2_d(Decimal(k - 1) * THETA_L_D + s_star - phi))
        lo = 2 * cp - a - 1
        hi = 3 * cp - 2 * a + 12
        pts = [cp, cp + 1] + [x for x in range(lo, hi + 1) if theta_arc(x, phi)[1] == 1]
        c = cp - a
        forced = [(a + ystar(c), cp), (a + ystar(c + 1), cp + 1)]
        res = solve_and_certify(pts, forced_pairs=forced, certify_rup=True)
        assert (not res["sat"]) and res["rup_ok"], f"Raw SAT failed at phi={p_idx}/8*L"
        print(f"  k=6 phi={p_idx}/8*L: a={a:2d}, c'={cp:3d}, |P|={len(pts):3d}: "
              f"CERTIFIED UNSAT (it={res['iters']:2d}, rup_lines={res['proof_lines']})", flush=True)


def verify_comb_type_and_class0():
    w0 = [float(x) for x in THETA_ARCS]
    L0 = sum(w0)

    def comb_type(w):
        Lw = sum(w)
        c = [0.0]
        for x in w:
            c.append(c[-1] + x)
        pts = [(c[j], f"c{j}") for j in range(8)] + [((c[j] + 1.0) % Lw, f"d{j}") for j in range(8)]
        pts.sort()
        return [nm for _, nm in pts]

    w_pert = list(w0)
    w_pert[0] += 0.04
    w_pert[1] -= 0.02
    w_pert[3] -= 0.02
    assert comb_type(w_pert) == comb_type(w0)
    assert w_pert[1] + w_pert[2] + w_pert[3] < math.log2(1.5)

    # Check all 8 adjacent same-class arc pairs
    c = [0.0]
    for x in w0:
        c.append(c[-1] + x)
    log2_3_2 = math.log2(1.5)
    valid_pairs = []
    for j in range(8):
        cls = j % 2
        a1, a2, a3 = w0[j], w0[(j + 1) % 8], w0[(j + 2) % 8]
        u1, u12 = 2 ** a1, 2 ** (a1 + a2)
        rhs1 = 3 * u1 - 2 * u12
        rhs2 = (2 / 3) * (3 * u12 - 2 * u1)
        t_lo = max(0.0, math.log2(rhs2) if rhs2 > 0 else -99.0)
        t_hi = min(a1 + a2 + a3 - log2_3_2, math.log2(rhs1) if rhs1 > 0 else -99.0)
        if t_lo < t_hi:
            valid_pairs.append((j, (j + 2) % 8, cls))
    assert valid_pairs == [(1, 3, 1)], f"Unexpected valid pairs: {valid_pairs}"
    print("[theta class 1] Comb-type perturbation (delta=0.04) & Class 0 exclusion: PASS (unique pair=(1,3) class 1)")


def main():
    self_test_rup_checker()
    verify_five_inequalities()
    verify_216_phases()
    verify_comb_type_and_class0()
    print("[theta class 1] Direct raw SAT + RUP certification on actual theta integers (k=6):", flush=True)
    verify_raw_sat_k6()


if __name__ == "__main__":
    main()
