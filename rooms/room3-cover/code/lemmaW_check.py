"""lemmaW_check.py — standalone, dependency-free checker for Lemma W instances (docs/lemmaW.md §5).
Instance: integers N < T, reflectors P = {p, q} (p, q < N), optional holes: list of (half, alpha, width) with half in
{'lo','lo6','hi'}; V = {n : N < n ≤ T} minus {n in the given region : (log2 n mod 1 − alpha) mod 1 < width}
('lo' = n ≤ 2N, 'lo6' = n ≤ 2N + 6 (the form R23 needs, docs/lemmaW.md §2), 'hi' = n > 2N).
Claim checked: no linear order of P ∪ V with P before V and no monotone 3-AP among elements of P ∪ V exists.
Method (sound): derive relations a ≺ b by three rules valid in every such order —
  SEED  z in P, x in V, y = 2x − z in V, y ≠ x      ⇒ y ≺ x   ((z, x, y) is a 3-AP and z comes first)
  AP    (e, m, f) 3-AP inside V:  e ≺ m ⇒ f ≺ m ;  m ≺ e ⇒ m ≺ f   (the middle is first or last)
  TR    a ≺ b, b ≺ c ⇒ a ≺ c
until a pair a ≺ b, b ≺ a appears (instance proved) or nothing new follows (instance NOT proved by this method).
Pure Python sets; meant for N ≤ ~300.  usage: python3 lemmaW_check.py N T p q [half alpha width ...]"""
import sys, math

def build(N, T, holes):
    def bad(n):
        for half, al, w in holes:
            inreg = (n <= 2 * N) if half == 'lo' else (n <= 2 * N + 6) if half == 'lo6' else (n > 2 * N)
            if inreg and ((math.log2(n) % 1.0) - al) % 1.0 < w:
                return True
        return False
    return [n for n in range(N + 1, T + 1) if not bad(n)]

def check(N, T, P, holes=()):
    V = build(N, T, holes); Vs = set(V)
    before = {v: set() for v in V}          # before[b] = {a : a ≺ b}
    queue = []
    def add(a, b):
        if a in before[b]: return False
        if b in before[a]: raise StopIteration((a, b))
        before[b].add(a); queue.append((a, b)); return True
    try:
        for x in V:
            for z in P:
                y = 2 * x - z
                if y in Vs and y != x: add(y, x)
        while queue:
            a, b = queue.pop()
            # AP rule with the new pair (a ≺ b)
            f = 2 * b - a                    # (a, b, f): b is the middle, a ≺ b ⇒ f ≺ b
            if f in Vs and f != b: add(f, b)
            f = 2 * a - b                    # (b, a, f): a is the middle, a ≺ b ⇒ a ≺ f
            if f in Vs and f != a: add(a, f)
            # transitivity with the new pair
            for c in list(before[a]):        # c ≺ a ≺ b
                add(c, b)
            for d in V:                      # a ≺ b ≺ d
                if b in before[d]: add(a, d)
    except StopIteration as e:
        return True, e.value
    return False, None

if __name__ == '__main__':
    N, T, p, q = (int(a) for a in sys.argv[1:5]); rest = sys.argv[5:]
    holes = [(rest[i], float(rest[i + 1]), float(rest[i + 2])) for i in range(0, len(rest), 3)]
    ok, pair = check(N, T, [p, q], holes)
    print(f'N={N} T={T} P={{{p},{q}}} holes={holes}: ' + (f'CONTRADICTION (both {pair[0]}≺{pair[1]} and reverse)' if ok else 'no contradiction derived'))
