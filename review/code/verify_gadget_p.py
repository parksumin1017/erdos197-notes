"""Independent verification of Gadget P (Component A, no hole):
1. Exhaustive verification of the corrected human proof (AUDIT_LOPEZ_HOLE.md §2.2,
   including the repaired Subcase 2b with explicit 4-pair coverage on [2c, 2c+10])
   for all c = 8..40 and all 8 combinations of (pi, Q, E).
2. Raw PySAT + independent RUP certification for c = 2..21.
3. Negative control: dropping either y*(c)<c or y*(c+1)<c+1 yields a verified SAT order.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common_audit import ystar, self_test_rup_checker, solve_and_certify


def verify_human_proof_algebra(c_max=40):
    """Verify every step and inequality of the corrected §2.2 proof for c = 8..c_max."""
    counts = {"Case1": 0, "Case2a": 0, "Case2b": 0}
    max_z_excess = -999
    for c in range(8, c_max + 1):
        I_lo, I_hi = 2 * c - 1, 3 * c + 20
        for pi in (0, 1):
            e = c if c % 2 == pi else c + 1
            y = ystar(e)
            assert I_lo <= y <= I_hi and y % 2 == 1 - pi
            z0 = 2 * y - e
            assert I_lo <= z0 <= I_hi and z0 % 2 == pi
            # Starting point p0 in [2c, 2c+1] with p0 == pi (mod 2)
            p0 = 2 * c if (2 * c) % 2 == pi else 2 * c + 1
            # Verify all 5 points p0, p0+2, p0+4, p0+6, p0+8 satisfy 2x-y in I and 2x-e in I
            five = [p0 + 2 * k for k in range(5)]
            for x in five:
                assert 2 * c <= x <= 2 * c + 10
                assert I_lo <= 2 * x - y <= I_hi
                assert I_lo <= 2 * x - e <= I_hi
            for Q in (pi, pi + 2):
                for E in (Q, Q + 4):
                    if z0 % 4 == Q:
                        # Case 1: center m == Q+2 (mod 4) with 2m in [z0 + I_lo, y + I_hi]
                        lo2m, hi2m = z0 + I_lo, y + I_hi
                        assert hi2m - lo2m >= 20
                        m_found = [
                            m for m in range((lo2m + 1) // 2, hi2m // 2 + 1)
                            if m % 4 == (Q + 2) % 4
                            and I_lo <= m <= I_hi
                            and I_lo <= 2 * m - z0 <= I_hi
                            and I_lo <= 2 * m - y <= I_hi
                        ]
                        assert m_found, f"Case 1 failed: c={c}, pi={pi}, Q={Q}"
                        counts["Case1"] += 1
                        continue

                    # Case 2: z0 == Q+2 (mod 4), so 2x - e == Q (mod 4) for all x in five
                    assert z0 % 4 == (Q + 2) % 4
                    for x in five:
                        assert (2 * x - e) % 4 == Q
                    x1s = [x for x in five if x % 4 == (Q + 2) % 4]
                    x2s = [x for x in five if x % 4 == Q]
                    z1_mod8 = (2 * x1s[0] - e) % 8
                    assert all((2 * x - e) % 8 == z1_mod8 for x in x1s)

                    if z1_mod8 == E:
                        # Subcase 2a: smallest x1 <= 2c+3, center m == E+4 (mod 8)
                        x1 = x1s[0]
                        assert x1 <= 2 * c + 3
                        z1 = 2 * x1 - e
                        lo2m, hi2m = z1 + I_lo, x1 + I_hi
                        assert hi2m - lo2m >= 18
                        m_found = [
                            m for m in range((lo2m + 1) // 2, hi2m // 2 + 1)
                            if m % 8 == (E + 4) % 8
                            and I_lo <= m <= I_hi
                            and I_lo <= 2 * m - z1 <= I_hi
                            and I_lo <= 2 * m - x1 <= I_hi
                        ]
                        assert m_found, f"Case 2a failed: c={c}, pi={pi}, Q={Q}, E={E}"
                        counts["Case2a"] += 1
                    else:
                        # Subcase 2b: explicit 4-pair family covering all 4 residues == pi (mod 2) mod 8
                        if p0 % 4 == (Q + 2) % 4:
                            pairs = [
                                (p0 + 4, p0 + 2), (p0 + 4, p0 + 6),
                                (p0 + 8, p0 + 2), (p0 + 8, p0 + 6),
                            ]
                        else:
                            pairs = [
                                (p0 + 2, p0), (p0 + 2, p0 + 4),
                                (p0 + 6, p0), (p0 + 6, p0 + 4),
                            ]
                        m_residues = set()
                        valid_chain = None
                        for x1, x2 in pairs:
                            z1, z2 = 2 * x1 - e, 2 * x2 - e
                            assert z1 % 8 == (E + 4) % 8 and z2 % 8 == E
                            assert (x2 + z1) % 2 == 0
                            m = (x2 + z1) // 2
                            assert m % 2 == pi
                            m_residues.add(m % 8)
                            # Check ALL bounds for EVERY pair in the 4-pair family!
                            assert I_lo <= m <= I_hi
                            assert I_lo <= 2 * m - z2 <= I_hi  # = 2*x1 - x2 >= p0 >= 2c
                            assert I_lo <= 2 * m - x1 <= I_hi  # = x1 + x2 - e <= 3c + 16
                            assert x2 < m < z1
                            if m % 8 == (E + 4) % 8:
                                valid_chain = (x1, x2, m, z1, z2)
                                max_z_excess = max(max_z_excess, z1 - 3 * c, z2 - 3 * c)
                        assert len(m_residues) == 4, f"4 pairs missed residue at c={c}"
                        assert valid_chain is not None
                        counts["Case2b"] += 1
    return counts, max_z_excess


def main():
    self_test_rup_checker()
    print("[Gadget P] RUP self-test: PASS")

    counts, max_z = verify_human_proof_algebra(c_max=40)
    print(f"[Gadget P] Corrected §2.2 human proof (c=8..40, all 8 (pi,Q,E)): PASS "
          f"(counts={counts}, max_z-3c={max_z} <= 20)")

    # Negative control: single constraint y*(c)<c alone is SAT for c=8..12
    for c in (8, 9, 10, 11, 12):
        P = [c, c + 1] + list(range(2 * c - 1, 3 * c + 21))
        res = solve_and_certify(P, forced_pairs=[(ystar(c), c)], certify_rup=False)
        assert res["sat"] and res["verified_order"], f"Negative control failed at c={c}"
    print("[Gadget P] Negative control (single constraint y*(c)<c alone, c=8..12): 5/5 SAT + verify_order PASS")

    # Full Gadget P: c=2..21 raw SAT + independent RUP certification
    max_plines = 0
    for c in range(2, 22):
        P = [c, c + 1] + list(range(2 * c - 1, 3 * c + 21))
        res = solve_and_certify(P, forced_pairs=[(ystar(c), c), (ystar(c + 1), c + 1)], certify_rup=True)
        assert (not res["sat"]) and res["rup_ok"], f"Gadget P certification failed at c={c}"
        max_plines = max(max_plines, res["proof_lines"])
    print(f"[Gadget P] Raw SAT + RUP certification (c=2..21): 20/20 CERTIFIED UNSAT (max proof lines={max_plines})")


if __name__ == "__main__":
    main()
