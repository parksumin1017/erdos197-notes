"""w_common.py -- Round 9 (Theorem W): lower Wythoff set A = {floor(n*phi)}, Zeckendorf tools, exact checker."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
PHI = (1 + 5 ** 0.5) / 2
FIB = [1, 2]
while FIB[-1] < 10 ** 7: FIB.append(FIB[-1] + FIB[-2])


def inA(n):  # exact: n in A iff n = floor(k*phi) for k = ceil(n/phi) ... use integer test
    k = math.ceil((n + 1) / PHI) - 1          # largest k with k*phi < n+1
    return k >= 1 and math.floor(k * PHI) == n


def zeck(n):
    out = []; i = len(FIB) - 1
    while n:
        while FIB[i] > n: i -= 1
        out.append(i); n -= FIB[i]; i -= 1
    s = ['0'] * (out[0] + 1)
    for i in out: s[out[0] - i] = '1'
    return ''.join(s)                       # most significant first; positions F2=1, F3=2, ...


def trailing_zeros_even(n): z = zeck(n); return (len(z) - len(z.rstrip('0'))) % 2 == 0


def window(M, c): return [x for x in range(M + 1, int(c * M) + 1) if inA(x)]
