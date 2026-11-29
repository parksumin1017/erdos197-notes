"""Explicit infinite evader W(rho, g, ell, s) for the lem:orbit + Lopez-gadget pincer.

Octave I_m = (A, 2A], A = N 2^m.  Minority team U_m = Y (m even) / X (m odd).
In I_m the minority set S_m is:
  * empty on the window E_m = relative [phi, phi+g) (mod 1), phi = (j * s) mod 1, j = number of
    previous minority octaves of the same team (each team's window sweeps the octave);
  * elsewhere: mod-3 lattice segments: ell points at spacing 3, then a step of 4, repeat.
Majority = complement.  Prefix [1, N]: Y = {v : v mod 4 in {1, 2}} (both teams, both parities).
Parameters: g < 1 - 3 rho and ell/(3 ell + 1) * (1 - g) >= rho  (density), ell >= 8 (HSPLIT).
"""
import numpy as np


def build(N, K, g, ell, s, aperiodic=None, seed=1):
    rng = np.random.default_rng(seed)
    maxv = N * 2 ** K
    Y = np.zeros(maxv + 1, dtype=bool)
    for v in range(1, N + 1):
        Y[v] = v % 4 in (1, 2)
    j = {'Y': 0, 'X': 0}
    info = []
    for m in range(K):
        A = N * 2 ** m
        lo, hi = A + 1, 2 * A
        U = 'Y' if m % 2 == 0 else 'X'
        phi = (j[U] * s) % 1.0
        j[U] += 1
        rel = (np.arange(lo, hi + 1) - lo) / A
        ingap = ((rel - phi) % 1.0) < g
        S = np.zeros(hi - lo + 1, dtype=bool)
        i = 0; run = 0; L = hi - lo + 1
        cur = ell if aperiodic is None else int(rng.integers(aperiodic[0], aperiodic[1] + 1))
        while i < L:
            if ingap[i]:
                i += 1; run = 0
                continue
            # keep gap>=3 to the previous chosen point
            if S[max(0, i - 2):i].any():
                i += 1
                continue
            S[i] = True; run += 1
            lim = ell if aperiodic is None else cur
            if run >= lim:
                i += 4 if aperiodic is None else int(rng.integers(4, 6))
                run = 0
                if aperiodic is not None:
                    cur = int(rng.integers(aperiodic[0], aperiodic[1] + 1))
            else:
                i += 3
        if U == 'Y':
            Y[lo:hi + 1] = S
        else:
            Y[lo:hi + 1] = ~S
        info.append(dict(m=m, minority=U, phi=round(phi, 3), dens=round(S.mean(), 4)))
    return Y, info
