#!/usr/bin/env python3
"""
e64_cut_stability.py — Round 19 (Deterministic Cut Stability, Z_m Classification,
Fourier / Quartic Identity, Sandwich Elimination, and Large-L Container Scaling)

Reproduces:
  1. zm_classify:
     - Exhaustive classification of (G_A, G_B)-acyclic partitions of Z_m (m = 2..16),
       verifying N(m) = (2/3)*(4^{v_2(m)} - 1) (0 for all odd m) and unique balanced
       parity cuts (Even|Odd, Odd|Even) for all even m.
     - Comparison with 2-cycle-only (ABBA/BAAB-free) partitions on Z_m (m = 2..16)
       and primes p <= 37 (min(|U_A|, |U_B|) <= 1), plus prime-swap cuts A_q (q=5,7,11,13)
       having girth = ord_q(2), ABBA = 0, 7-pt = 0, and exact integer UNSAT threshold L = 3q.
     - Verification of AB^{m-1}A SAT iff m = 2^k (m = 2..24), ABA/BAB positive count on
       Even < Odd vs quartic ABBA/BAAB signed-indicator identity.
  2. hypergraph:
     - Measures Fourier linear bias ||hat(1_W - p)||_inf / L, mod-m discrepancy (m <= 12),
       and hyperedge counts (#3-AP, #4-AP ABBA, #7-pt spatial, #6-pt AB^4A) on L = 64,96,128,160
       across Complete(1.0), Bern(0.713), Sturm34(0.704), Sturm_sqrt5(0.764),
       Kronecker_phi(0.713), and VdCorput3(0.713).
  3. sandwich:
     - Audits the Round 18 p=0.50, L=80 3-block parity sandwich witness (0/9 cross-mod-4
       odd midpoints in W) and tests pure parity sandwiches (E_1 < O < E_2 with |E_1|,|E_2|>=k)
       across Bern(0.50), Bern(0.713), and Sturm34 on L = 64, 96, 128, 160.
  4. scale_rstar:
     - Incremental Cadical153 + negated-ITotalizer assumption solver measuring exact
       adversarial Ferrers parity exception index r_all (on W) and r_int (on W cap [0.2L, 0.8L]),
       where r*(pi|_S) <= d_par(pi|_S) <= 2*r*(pi|_S), on L = 64, 96, 128, 160 across all 6 families,
       with independent verify_apfree_order() check on every maximal witness.
     - Also verifies interior-trimmed Theorem R39 witness densities (all b, c, 2a-e in [2.25M, 3.75M]).

Usage:
  python3 code/e64_cut_stability.py [zm_classify|hypergraph|sandwich|scale_rstar|all]
"""

import cmath
import json
import math
import os
import random
import sys
import time
from pysat.card import CardEnc, EncType, ITotalizer
from pysat.solvers import Cadical153

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(os.path.dirname(HERE), "data", "e64_cut_stability.jsonl")

THETA34 = (9.0 + math.sqrt(5.0)) / 38.0
THETA_S5 = math.sqrt(5.0) - 2.0
PHI_INV = (math.sqrt(5.0) - 1.0) / 2.0


def log_row(row):
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "a") as f:
        f.write(json.dumps(row) + "\n")


def v2(n):
    c = 0
    while (n & 1) == 0:
        n >>= 1
        c += 1
    return c


def vdc3(k):
    res, f = 0.0, 1.0 / 3.0
    while k > 0:
        res += (k % 3) * f
        k //= 3
        f /= 3.0
    return res


def verify_apfree_order(W, order):
    """Independent exact verifier that `order` is a permutation of `W` with zero monotone 3-APs."""
    assert sorted(order) == sorted(W), "order is not a permutation of W"
    pos = {x: idx for idx, x in enumerate(order)}
    n = len(W)
    for i in range(n):
        for k in range(i + 1, n):
            s = W[i] + W[k]
            if (s & 1) == 0:
                m = s >> 1
                if m in pos:
                    pa, pb, pc = pos[W[i]], pos[m], pos[W[k]]
                    assert not (pa < pb < pc or pc < pb < pa), f"Monotone 3-AP {(W[i], m, W[k])}"


# ---------------------------------------------------------------------------
# 1. Mission 2.1 + Theorems R42 & R43: Z_m classification, primes, AB^{m-1}A
# ---------------------------------------------------------------------------

def has_digraph_cycle(m, nodes, other_set, reverse_dir=False):
    adj = {u: [] for u in nodes}
    for x in nodes:
        for y in nodes:
            if x != y and ((2 * y - x) % m) in other_set:
                if not reverse_dir:
                    adj[y].append(x)
                else:
                    adj[x].append(y)
    state = {u: 0 for u in nodes}

    def dfs(u):
        state[u] = 1
        for v in adj[u]:
            if state[v] == 1 or (state[v] == 0 and dfs(v)):
                return True
        state[u] = 2
        return False

    return any(state[u] == 0 and dfs(u) for u in nodes)


def build_eager_apfree_cnf(W):
    n = len(W)
    vid = {}
    nxt = 1
    for i in range(n):
        for j in range(i + 1, n):
            vid[(i, j)] = nxt
            nxt += 1

    def lt(i, j):
        return vid[(i, j)] if i < j else -vid[(j, i)]

    clauses = []
    for i in range(n):
        for j in range(n):
            if j == i:
                continue
            for k in range(n):
                if k == i or k == j:
                    continue
                clauses.append([-lt(i, j), -lt(j, k), lt(i, k)])
    pos = {x: i for i, x in enumerate(W)}
    for i in range(n):
        for k in range(i + 1, n):
            s = W[i] + W[k]
            if (s & 1) == 0:
                j = pos.get(s >> 1)
                if j is not None:
                    clauses.append([-lt(i, j), -lt(j, k)])
                    clauses.append([-lt(k, j), -lt(j, i)])
    return clauses, vid, nxt - 1


def run_zm_classify():
    print("=== [1] Z_m Acyclic vs ABBA-Free Classification & Motif Benchmarks ===", flush=True)

    # 1a. Exhaustive Z_m classification for m = 2..16
    print("  -- 1a. Exhaustive Z_m (m=2..16): (G_A,G_B)-acyclic vs ABBA/BAAB-free --", flush=True)
    for m in range(2, 17):
        t0 = time.time()
        dag_cnt = 0
        dag_bal = []
        violates_subparity = 0
        abba_cnt = 0
        abba_bal_cnt = 0
        for mask in range(1, (1 << m) - 1):
            RA = [i for i in range(m) if (mask >> i) & 1]
            RB = [i for i in range(m) if not ((mask >> i) & 1)]
            sA, sB = set(RA), set(RB)
            # Check ABBA/BAAB-free (= 2-cycle-free in G_A and G_B!)
            abba_ok = True
            for x in range(m):
                for d in range(1, m):
                    a, b, c, e = x, (x + d) % m, (x + 2 * d) % m, (x + 3 * d) % m
                    if ((a in sA) and (b not in sA) and (c not in sA) and (e in sA)) or (
                        (a not in sA) and (b in sA) and (c in sA) and (e not in sA)
                    ):
                        abba_ok = False
                        break
                if not abba_ok:
                    break
            if abba_ok:
                abba_cnt += 1
                if len(RA) * 2 == m:
                    abba_bal_cnt += 1
                # Full DAG check only needed among 2-cycle-free partitions!
                if not has_digraph_cycle(m, RA, sB, False) and not has_digraph_cycle(m, RB, sA, True):
                    dag_cnt += 1
                    if len(RA) * 2 == m:
                        dag_bal.append(RA)
                    if not (
                        all(x % 2 == 0 for x in RA)
                        or all(x % 2 == 1 for x in RA)
                        or all(x % 2 == 0 for x in RB)
                        or all(x % 2 == 1 for x in RB)
                    ):
                        violates_subparity += 1

        formula = (2 * ((4 ** v2(m)) - 1)) // 3
        assert dag_cnt == formula, f"Mismatch at m={m}: {dag_cnt} != {formula}"
        assert violates_subparity == 0
        if m % 2 == 0:
            assert len(dag_bal) == 2
        row = dict(
            exp="zm_classify",
            m=m,
            v2_m=v2(m),
            dag_cnt=dag_cnt,
            formula_cnt=formula,
            dag_balanced_cnt=len(dag_bal),
            violates_subparity=violates_subparity,
            abba_free_cnt=abba_cnt,
            abba_balanced_cnt=abba_bal_cnt,
            sec=round(time.time() - t0, 3),
        )
        log_row(row)
        print(
            f"    m={m:2d}: DAG={dag_cnt:3d} (=2/3*(4^{v2(m)}-1)), DAG_bal={len(dag_bal)}, "
            f"subpar_viol={violates_subparity}, ABBA_free={abba_cnt:3d} (bal={abba_bal_cnt:2d})",
            flush=True,
        )

    # 1b. Odd primes p <= 37: ABBA/BAAB-free with 2 <= |U_A| <= p-2 is UNSAT
    print("  -- 1b. Odd primes p <= 37: ABBA/BAAB-free with 2 <= |U_A| <= p-2 --", flush=True)
    primes = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    prime_res = {}
    for p in primes:
        clauses = []
        for x in range(p):
            for d in range(1, p):
                a, b, c, e = x + 1, (x + d) % p + 1, (x + 2 * d) % p + 1, (x + 3 * d) % p + 1
                clauses.append([-a, b, c, -e])
                clauses.append([a, -b, -c, e])
        lits = list(range(1, p + 1))
        c1 = CardEnc.atleast(lits=lits, bound=2, top_id=p, encoding=EncType.totalizer)
        c2 = CardEnc.atmost(lits=lits, bound=p - 2, top_id=max(p, c1.nv), encoding=EncType.totalizer)
        with Cadical153(bootstrap_with=clauses + c1.clauses + c2.clauses) as s:
            sat = s.solve()
        assert not sat
        prime_res[str(p)] = sat
    log_row(dict(exp="zp_abba_singleton", primes_checked=primes, any_size2_to_pm2_sat=False))
    print(f"    Verified primes {primes}: 0/10 admit ABBA/BAAB-free partition with 2 <= |U_A| <= p-2.", flush=True)

    # 1c. Prime-swap A_q on [1..L]: ABBA=0, 7-pt=0, girth=ord_q(2), first integer UNSAT at L = 3q
    print("  -- 1c. Prime-swap balanced cuts A_q (q=5,7,11,13) --", flush=True)
    for q in [5, 7, 11, 13]:
        m = 2 * q
        ord2 = next(k for k in range(1, q) if pow(2, k, q) == 1)
        RA = {x for x in range(0, m, 2) if x != 0} | {q}
        # Verify ABBA=0 and 7-pt=0 on [1..60]
        Lchk = 60
        sA = {x for x in range(1, Lchk + 1) if (x % m) in RA}
        abba_v = sum(
            1
            for x in range(1, Lchk + 1)
            for d in range(1, (Lchk - x) // 3 + 1)
            if [(x + j * d) in sA for j in range(4)] in ([True, False, False, True], [False, True, True, False])
        )
        sev_v = 0
        for y in range(1, Lchk + 1):
            for d in range(1, (Lchk - y) // 8 + 1):
                for mult, off in [(1, 0), (-1, 8 * d)]:
                    pA = [off + y + mult * k * d for k in (0, 2, 3, 4)]
                    pB = [off + y + mult * k * d for k in (5, 6, 8)]
                    if (all(u in sA for u in pA) and all(u not in sA for u in pB)) or (
                        all(u not in sA for u in pA) and all(u in sA for u in pB)
                    ):
                        sev_v += 1
        assert abba_v == 0 and sev_v == 0
        # Verify SAT at L = 3q - 1 and UNSAT at L = 3q
        for Ltest, expected in [(3 * q - 1, True), (3 * q, False)]:
            W = list(range(1, Ltest + 1))
            cls, vid, _ = build_eager_apfree_cnf(W)
            A_idx = [i for i, x in enumerate(W) if (x % m) in RA]
            B_idx = [i for i, x in enumerate(W) if (x % m) not in RA]
            extra = [[vid[(a, b)] if a < b else -vid[(b, a)]] for a in A_idx for b in B_idx]
            with Cadical153(bootstrap_with=cls + extra) as s:
                got = s.solve()
            assert got == expected, f"q={q} L={Ltest}: got {got}, expected {expected}"
        row = dict(exp="prime_swap_Aq", q=q, mod=m, ord_q_2=ord2, abba_60=abba_v, seven_pt_60=sev_v,
                   sat_3q_minus_1=True, unsat_3q=True, first_unsat_L=3 * q)
        log_row(row)
        print(f"    q={q:2d} (mod {m:2d}, girth=ord_q(2)={ord2:2d}): ABBA=0, 7pt=0, SAT at L={3*q-1:2d}, UNSAT at L={3*q:2d}", flush=True)

    # 1d. AB^{m-1}A dyadic sandwich verification (m = 2..24) + ABA vs ABBA identity check
    print("  -- 1d. AB^{m-1}A dyadic sandwich (m=2..24) & ABA/ABBA identity check --", flush=True)
    ab_res = {}
    for m in range(2, 25):
        W = list(range(0, m + 1))
        cls, vid, _ = build_eager_apfree_cnf(W)
        extra = [[vid[(0, b)]] for b in range(1, m)] + [[-vid[(b, m)]] for b in range(1, m)]
        with Cadical153(bootstrap_with=cls + extra) as s:
            sat = s.solve()
        is_pow2 = (m & (m - 1)) == 0
        assert sat == is_pow2, f"m={m}: sat={sat} vs is_pow2={is_pow2}"
        ab_res[str(m)] = sat

    # Check ABA > 0 on Even < Odd vs ABBA = 0 on [1..100]
    L100 = 100
    aba_even_odd = sum(
        1 for x in range(1, L100 + 1) for d in range(1, (L100 - x) // 2 + 1)
        if (x % 2 == 0) and ((x + d) % 2 == 1) and ((x + 2 * d) % 2 == 0)
    )
    abba_mod4_01 = sum(
        1 for x in range(1, L100 + 1) for d in range(1, (L100 - x) // 3 + 1)
        if [(x + j * d) % 4 in (0, 1) for j in range(4)] in ([True, False, False, True], [False, True, True, False])
    )
    log_row(dict(exp="dyadic_sandwich_and_identities", m_2_to_24_pow2_exact=True,
                 L100_even_odd_ABA_pos=aba_even_odd, L100_mod4_01_ABBA=abba_mod4_01))
    print(f"    AB^{{m-1}}A m=2..24: SAT iff m=2^k (exact). On [1..100]: Even|Odd ABA={aba_even_odd} (>0!), {{0,1 mod 4}} ABBA={abba_mod4_01}", flush=True)


# ---------------------------------------------------------------------------
# 2. Mission 2.2 (Part 1): Fourier bias, mod-m discrepancy, hyperedge counts
# ---------------------------------------------------------------------------

def make_families():
    def gen_bern(L):
        rng = random.Random(64000 + L)
        return [x for x in range(1, L + 1) if rng.random() < 0.713]

    return [
        ("Complete(1.000)", 1.000, lambda L: list(range(1, L + 1))),
        ("Bern(0.713)", 0.713, gen_bern),
        ("Sturm34(0.704)", 1.0 - THETA34, lambda L: [x for x in range(1, L + 1) if ((THETA34 * (x + 64.5)) % 1.0) >= THETA34]),
        ("Sturm_sqrt5(0.764)", 1.0 - THETA_S5, lambda L: [x for x in range(1, L + 1) if ((THETA_S5 * (x + 0.5)) % 1.0) >= THETA_S5]),
        ("Kronecker_phi(0.713)", 0.713, lambda L: [x for x in range(1, L + 1) if ((PHI_INV * x + 0.123) % 1.0) < 0.713]),
        ("VdCorput3(0.713)", 0.713, lambda L: [x for x in range(1, L + 1) if vdc3(x) < 0.713]),
    ]


def measure_hypergraph(W, L):
    Wset = set(W)
    p_hat = len(W) / L
    # Linear Fourier bias max_{j=1..L-1} |sum_{x=1}^L (1_W(x) - p_hat) e^{2pi i j x / L}| / L
    w_centered = [(1.0 - p_hat) if x in Wset else (-p_hat) for x in range(1, L + 1)]
    max_fourier = 0.0
    for j in range(1, L):
        omega = -2.0 * math.pi * j / L
        s = sum(w_centered[idx] * cmath.exp(1j * omega * (idx + 1)) for idx in range(L))
        max_fourier = max(max_fourier, abs(s) / L)

    # Max mod-m residue discrepancy for m = 2..12: max_{m,r} ||W cap (r mod m)| - |W|/m| / (L/m)
    max_mod_disc = 0.0
    for m in range(2, 13):
        for r in range(m):
            cnt = sum(1 for x in W if x % m == r)
            disc = abs(cnt - len(W) / m) / (L / m)
            max_mod_disc = max(max_mod_disc, disc)

    # Hyperedge counts (unordered / forward d >= 1)
    ap3 = 0
    ap4 = 0
    pt7 = 0
    ab4a = 0
    for x in W:
        for d in range(1, L - x + 1):
            if (x + 2 * d) > L:
                break
            if (x + d) in Wset and (x + 2 * d) in Wset:
                ap3 += 1
                if (x + 3 * d) <= L and (x + 3 * d) in Wset:
                    ap4 += 1
                    if (x + 5 * d) <= L and (x + 4 * d) in Wset and (x + 5 * d) in Wset:
                        ab4a += 1
            if (x + 8 * d) <= L:
                if (
                    (x + 2 * d) in Wset and (x + 3 * d) in Wset and (x + 4 * d) in Wset
                    and (x + 5 * d) in Wset and (x + 6 * d) in Wset and (x + 8 * d) in Wset
                ):
                    pt7 += 1

    return dict(
        n=len(W),
        p_hat=round(p_hat, 4),
        fourier_bias=round(max_fourier, 4),
        mod12_disc=round(max_mod_disc, 4),
        ap3=ap3,
        ap4_abba=ap4,
        pt7_spatial=pt7,
        pt6_ab4a=ab4a,
    )


def run_hypergraph():
    print("\n=== [2] Quasirandomness & Forbidden-Cut Hypergraph Edge Scaling (L=64..160) ===", flush=True)
    for name, _, gen in make_families():
        for L in [64, 96, 128, 160]:
            W = gen(L)
            stats = measure_hypergraph(W, L)
            row = dict(exp="hypergraph_counts", family=name, L=L, **stats)
            log_row(row)
            print(
                f"  {name:20s} L={L:3d} |W|={stats['n']:3d}: fourier={stats['fourier_bias']:.3f} "
                f"mod12_disc={stats['mod12_disc']:.3f} 3AP={stats['ap3']:4d} 4AP={stats['ap4_abba']:4d} "
                f"7pt={stats['pt7_spatial']:4d} AB4A={stats['pt6_ab4a']:4d}",
                flush=True,
            )


# ---------------------------------------------------------------------------
# 3. Mission 2.2 (Part 2): 3-Block Parity Sandwich Elimination Audit
# ---------------------------------------------------------------------------

def test_pure_even_sandwich(W, min_side_size):
    """Test if W admits a 3-AP-free order of the pure sandwich form E_1 < O < E_2
    with |E_1| >= min_side_size and |E_2| >= min_side_size (all odds in the middle).
    """
    ev_idx = [i for i, x in enumerate(W) if (x & 1) == 0]
    od_idx = [i for i, x in enumerate(W) if (x & 1) == 1]
    if len(ev_idx) < 2 * min_side_size or not od_idx:
        return False

    n = len(W)
    # e1_var(i) for i in ev_idx: True iff W[i] in E_1 (before O); False iff W[i] in E_2 (after O)
    vid = {}
    nxt = n + 1
    for i in range(n):
        for j in range(i + 1, n):
            vid[(i, j)] = nxt
            nxt += 1

    def lt(i, j):
        return vid[(i, j)] if i < j else -vid[(j, i)]

    def is_e1(i):
        return i + 1

    pos = {x: i for i, x in enumerate(W)}
    clauses = []
    # E_1 < O < E_2
    for ie in ev_idx:
        for io in od_idx:
            clauses.append([-is_e1(ie), lt(ie, io)])   # ie in E_1 => ie < io
            clauses.append([is_e1(ie), lt(io, ie)])    # ie in E_2 => io < ie
        for je in ev_idx:
            if ie != je:
                clauses.append([-is_e1(ie), is_e1(je), lt(ie, je)])  # ie in E_1, je in E_2 => ie < je

    # 3-AP-free on lt
    for i in range(n):
        for k in range(i + 1, n):
            s = W[i] + W[k]
            if (s & 1) == 0:
                j = pos.get(s >> 1)
                if j is not None:
                    clauses.append([-lt(i, j), -lt(j, k)])
                    clauses.append([-lt(k, j), -lt(j, i)])

    top = nxt - 1
    ev_lits = [is_e1(i) for i in ev_idx]
    c1 = CardEnc.atleast(lits=ev_lits, bound=min_side_size, top_id=top, encoding=EncType.totalizer)
    top = max(top, c1.nv)
    c2 = CardEnc.atmost(lits=ev_lits, bound=len(ev_lits) - min_side_size, top_id=top, encoding=EncType.totalizer)
    clauses.extend(c1.clauses + c2.clauses)

    with Cadical153(bootstrap_with=clauses) as solver:
        while solver.solve():
            m = solver.get_model()
            adj = [bytearray(n) for _ in range(n)]
            outdeg = [0] * n
            for i in range(n):
                ri = adj[i]
                for j in range(i + 1, n):
                    if m[vid[(i, j)] - 1] > 0:
                        ri[j] = 1
                        outdeg[i] += 1
                    else:
                        adj[j][i] = 1
                        outdeg[j] += 1
            oidx = sorted(range(n), key=lambda i: outdeg[i], reverse=True)
            if [outdeg[i] for i in oidx] == list(range(n - 1, -1, -1)):
                order = [W[i] for i in oidx]
                verify_apfree_order(W, order)
                return True
            added = 0
            for ap in range(n):
                u = oidx[ap]
                for bp in range(ap + 1, n):
                    v = oidx[bp]
                    if adj[v][u]:
                        for w in range(n):
                            if adj[u][w] and adj[w][v]:
                                solver.add_clause([-lt(u, w), -lt(w, v), lt(u, v)])
                                added += 1
                                if added >= 800:
                                    break
                    if added >= 800:
                        break
                if added >= 800:
                    break
    return False


def run_sandwich():
    print("\n=== [3] 3-Block Parity Sandwich (E_early < O < E_late) Elimination Audit ===", flush=True)
    # 3a. Exact audit of the Round 18 p=0.50, L=80 witness (trial 1)
    rng = random.Random(1000 * 500 + 100 * 80 + 1)
    W80 = set(x for x in range(1, 81) if rng.random() < 0.50)
    E_early = [38, 8, 16, 4]
    E_late = [28, 70, 68, 50, 76, 80]
    cross_pairs = [(a, c, (a + c) // 2) for a in E_early for c in E_late if (a % 4) != (c % 4)]
    odd_mids = sorted({m for _, _, m in cross_pairs})
    present_mids = [m for m in odd_mids if m in W80]
    assert len(present_mids) == 0
    log_row(dict(exp="sandwich_p50_L80_audit", E_early=E_early, E_late=E_late,
                 cross_mod4_pairs=len(cross_pairs), distinct_odd_midpoints=odd_mids,
                 present_in_W=present_mids))
    print(f"  R18 p=0.50 L=80 witness audit: {len(cross_pairs)} cross-mod-4 pairs -> "
          f"{len(odd_mids)} distinct odd midpoints {odd_mids}, present in W: {len(present_mids)}/9!", flush=True)

    # 3b. Pure E_1 < O < E_2 sandwich survival (|E_1|, |E_2| >= k, k=5) across L=64..160
    print("  -- Pure sandwich E_1 < O < E_2 (|E_1|,|E_2| >= 5, 5 trials for Bern, det for Sturm34) --", flush=True)
    for model, p_val in [("Bern(0.500)", 0.500), ("Bern(0.713)", 0.713), ("Sturm34(0.704)", None)]:
        for L in [64, 96, 128, 160]:
            t0 = time.time()
            trials = 1 if p_val is None else 5
            sat_cnt = 0
            for tr in range(trials):
                if p_val is None:
                    W = [x for x in range(1, L + 1) if ((THETA34 * (x + 64.5)) % 1.0) >= THETA34]
                else:
                    r = random.Random(64500 + int(p_val * 1000) * 20 + L + tr * 1000)
                    W = [x for x in range(1, L + 1) if r.random() < p_val]
                if test_pure_even_sandwich(W, min_side_size=5):
                    sat_cnt += 1
            dt = round(time.time() - t0, 2)
            row = dict(exp="pure_sandwich_scaling", model=model, L=L, k=5,
                       trials=trials, sat_cnt=sat_cnt, sec=dt)
            log_row(row)
            print(f"    {model:16s} L={L:3d} (k=5): pure sandwich SAT = {sat_cnt}/{trials} [{dt}s]", flush=True)


# ---------------------------------------------------------------------------
# 4. Mission 2.2 (Part 3): Incremental Exact r_all & r_int Scaling (L=64..160)
#    + Interior-Trimmed Theorem R39 Witness Verification
# ---------------------------------------------------------------------------

def exact_r_star_incremental(W, S_indices):
    """Exact maximum Ferrers index r*(pi|_S) = min(r_EO(pi|_S), r_OE(pi|_S)) over ALL
    3-AP-free linear orders pi of W, using ONE incremental Cadical153 solver with
    negated-ITotalizer assumptions! Also verifies the maximal SAT witness.
    """
    S_ev = [i for i in S_indices if (W[i] & 1) == 0]
    S_od = [i for i in S_indices if (W[i] & 1) == 1]
    rmax = min(len(S_ev), len(S_od))
    if rmax == 0:
        return 0

    n = len(W)
    vid = {}
    nxt = 2 * n + 1
    for i in range(n):
        for j in range(i + 1, n):
            vid[(i, j)] = nxt
            nxt += 1

    def lt(i, j):
        return vid[(i, j)] if i < j else -vid[(j, i)]

    def a1(i):
        return i + 1

    def a2(i):
        return n + i + 1

    pos = {x: i for i, x in enumerate(W)}
    clauses = []
    for i in range(n):
        for j in range(n):
            if i != j:
                clauses.append([-a1(i), a1(j), lt(i, j)])
                clauses.append([-a2(i), a2(j), lt(i, j)])
    for i in range(n):
        for k in range(i + 1, n):
            s = W[i] + W[k]
            if (s & 1) == 0:
                j = pos.get(s >> 1)
                if j is not None:
                    clauses.append([-lt(i, j), -lt(j, k)])
                    clauses.append([-lt(k, j), -lt(j, i)])
    for i in range(n):
        for j in range(i + 1, n):
            d = W[j] - W[i]
            k = pos.get(W[j] + d)
            e = pos.get(W[j] + 2 * d)
            if k is not None and e is not None:
                for fn in (a1, a2):
                    clauses.append([-fn(i), fn(j), fn(k), -fn(e)])
                    clauses.append([fn(i), -fn(j), -fn(k), fn(e)])

    top = nxt - 1
    lit_groups = [
        [a1(i) for i in S_od],
        [-a1(i) for i in S_ev],
        [a2(i) for i in S_ev],
        [-a2(i) for i in S_od],
    ]
    tots = []
    for grp in lit_groups:
        neg_grp = [-x for x in grp]
        t = ITotalizer(lits=neg_grp, ubound=len(neg_grp), top_id=top)
        top = max(top, t.top_id)
        clauses.extend(t.cnf.clauses)
        tots.append((len(neg_grp), t))

    ans = 0
    try:
        with Cadical153(bootstrap_with=clauses) as solver:
            for r in range(1, rmax + 1):
                assumps = [-t.rhs[m_len - r] for m_len, t in tots]
                found_r = False
                while solver.solve(assumptions=assumps):
                    m = solver.get_model()
                    adj = [bytearray(n) for _ in range(n)]
                    outdeg = [0] * n
                    for i in range(n):
                        ri = adj[i]
                        for j in range(i + 1, n):
                            if m[vid[(i, j)] - 1] > 0:
                                ri[j] = 1
                                outdeg[i] += 1
                            else:
                                adj[j][i] = 1
                                outdeg[j] += 1
                    oidx = sorted(range(n), key=lambda i: outdeg[i], reverse=True)
                    if [outdeg[i] for i in oidx] == list(range(n - 1, -1, -1)):
                        order = [W[i] for i in oidx]
                        verify_apfree_order(W, order)
                        found_r = True
                        break
                    added = 0
                    for ap in range(n):
                        u = oidx[ap]
                        for bp in range(ap + 1, n):
                            v = oidx[bp]
                            if adj[v][u]:
                                for w in range(n):
                                    if adj[u][w] and adj[w][v]:
                                        solver.add_clause([-lt(u, w), -lt(w, v), lt(u, v)])
                                        added += 1
                                        if added >= 800:
                                            break
                            if added >= 800:
                                break
                        if added >= 800:
                            break
                if found_r:
                    ans = r
                else:
                    break
    finally:
        for _, t in tots:
            t.delete()

    return ans


def run_scale_rstar():
    print("\n=== [4] Exact Incremental Ferrers Exception Scaling r_all & r_int (L=64..160) ===", flush=True)
    for name, _, gen in make_families():
        for L in [64, 96, 128, 160]:
            t0 = time.time()
            W = gen(L)
            S_all = list(range(len(W)))
            S_int = [i for i, x in enumerate(W) if 0.2 * L <= x <= 0.8 * L]
            r_all = exact_r_star_incremental(W, S_all)
            r_int = exact_r_star_incremental(W, S_int)
            dt = round(time.time() - t0, 2)
            row = dict(
                exp="scale_rstar",
                family=name,
                L=L,
                n_all=len(W),
                n_int=len(S_int),
                r_all=r_all,
                r_all_frac=round(r_all / len(W), 4),
                r_int=r_int,
                r_int_frac=round(r_int / len(S_int), 4),
                sec=dt,
            )
            log_row(row)
            print(
                f"  {name:20s} L={L:3d} |W|={len(W):3d} |Sint|={len(S_int):2d}: "
                f"r_all={r_all:2d} ({r_all/len(W):.4f}), r_int={r_int:2d} ({r_int/len(S_int):.4f}) [{dt}s]",
                flush=True,
            )

    # Interior-trimmed Theorem R39 witness density check (all b, c, 2a-e in [2.25M, 3.75M]!)
    print("\n  -- Interior-Trimmed Theorem R39 check ([2.25M, 3.75M] subset (2M, 4M]) --", flush=True)
    for model, M in [("W_dom", 4096), ("Sturm34_A", 4096)]:
        if model == "W_dom":
            rng = random.Random(64900 + M)
            hole_lo = int(math.ceil(M * (2.0 ** (11.0 / 12.0))))
            W1 = set(x for x in range(M, hole_lo) if rng.random() < 0.285)
            W2 = set(x for x in range(2 * M + 50, 4 * M + 1) if rng.random() < 0.713)
        else:
            hole_lo = int(math.ceil(M * (2.0 ** (11.0 / 12.0))))
            W1 = set(i for i in range(M, hole_lo) if ((THETA34 * (18 + i + 0.5)) % 1.0) < THETA34)
            W2 = set(i for i in range(2 * M + 1, 4 * M + 1) if ((THETA34 * (18 + i + 0.5)) % 1.0) >= THETA34)
        stats = {}
        lo_int, hi_int = int(2.25 * M), int(3.75 * M)
        for r, e, base in [(0, 1, 3), (1, 0, 2)]:
            for s in [0, 1]:
                r_late = base + 4 * (1 - s)
                r_early = base + 4 * s
                A_star = [
                    a for a in W1
                    if int(1.35 * M) <= a <= int(1.80 * M) and (a % 2 == r)
                    and (2 * a - e) in W2 and ((2 * a - e) % 8 == r_late)
                ]
                min_p = min(
                    sum(
                        1 for b in range(int(2.30 * M), int(2.55 * M) + 1)
                        if (b % 8 == r_early) and (b in W2) and ((2 * b - a) in W2)
                        and (lo_int <= b <= hi_int) and (lo_int <= 2 * b - a <= hi_int)
                    )
                    for a in A_star
                ) if A_star else 0
                stats[f"r{r}_s{s}"] = dict(A_star_frac=round(len(A_star) / M, 4), min_P_frac=round(min_p / M, 4))
        log_row(dict(exp="r39_interior_trimmed", model=model, M=M, interior=[2.25, 3.75], stats=stats))
        s_str = " ".join(f"{k}:A*={v['A_star_frac']:.4f},P={v['min_P_frac']:.4f}" for k, v in stats.items())
        print(f"    {model:10s} M={M} interior [2.25M,3.75M]: {s_str}", flush=True)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("zm_classify", "all"):
        run_zm_classify()
    if mode in ("hypergraph", "all"):
        run_hypergraph()
    if mode in ("sandwich", "all"):
        run_sandwich()
    if mode in ("scale_rstar", "all"):
        run_scale_rstar()


if __name__ == "__main__":
    main()
