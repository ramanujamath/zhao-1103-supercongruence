"""Exact checks, for primes in a range, of:
  thm   Theorem 1.1 modulo p^4
  Wg0=0, D2=0   the vanishing statements of Prop. 3.3
  6.1   D_{3,p}/a(z) = 4704480 L(3-p, chi) in F_p (Prop. 6.1)
and whether the truncated period g0(z) vanishes mod p (Remark 6.2).
L(3-p, chi) mod p is computed from generalized Bernoulli numbers, independently
of the formulas in the paper.

Plain Python 3, no dependencies. Run: python3 check_congruences.py 13 400
"""
import sys
from math import comb

def primes(lo, hi):
    out = []
    for n in range(lo, hi + 1):
        if n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1)):
            out.append(n)
    return out

def chi(n):
    return {1: 1, 3: 1, 5: -1, 7: -1}.get(n % 8, 0)

A, B = 26390, 1103

def S_mod(p, k=4):
    M = p ** k
    zinv = pow(396, 4, M)
    zi = pow(zinv, -1, M)
    R, S = 1, 0
    for n in range(p):
        S = (S + (A * n + B) * R) % M
        if n == p-1: break
        num = (4*n+1)*(4*n+2)*(4*n+3)*(4*n+4)
        R = R * num % M * pow((n+1)**4, -1, M) % M * zi % M
    return S

def bern_mod(p, N):
    Bn = [1]
    for n in range(1, N + 1):
        s = sum(comb(n+1, k) * Bn[k] for k in range(n)) % p
        Bn.append((-s * pow(n+1, -1, p)) % p)
    return Bn

def L3p_mod(p):
    # L(1-m, chi) = -B_{m,chi}/m, m = p-2; B_{m,chi} = f^{m-1} sum chi(a) B_m(a/f)
    m = p - 2
    Bn = bern_mod(p, m)
    inv8 = pow(8, -1, p)
    tot = 0
    for a in range(1, 9):
        c = chi(a)
        if not c: continue
        x = a * inv8 % p
        Bm = sum(comb(m, k) * Bn[k] * pow(x, m-k, p) for k in range(m+1)) % p
        tot += c * Bm
    Bmchi = pow(8, m-1, p) * tot % p
    return (-Bmchi * pow(m, -1, p)) % p

def to_mod(fr_num, fr_den, M):
    return fr_num * pow(fr_den, -1, M) % M

# polynomials in v mod p truncated at degree 3: lists of length 4
def pmul(a, b, p):
    c = [0]*4
    for i in range(4):
        if a[i]:
            for j in range(4 - i):
                c[i+j] = (c[i+j] + a[i]*b[j]) % p
    return c

def pinv(a, p):
    # inverse of power series with unit constant term
    a0inv = pow(a[0], -1, p)
    b = [a0inv, 0, 0, 0]
    for n in range(1, 4):
        s = sum(a[k]*b[n-k] for k in range(1, n+1)) % p
        b[n] = (-s * a0inv) % p
    return b

def gj_coeffs(p):
    # returns list over n<p of [coef v^0..v^3] of r_n(v) mod p
    out = []
    r = [1, 0, 0, 0]
    out.append(r[:])
    for n in range(1, p):
        for j in range(4*(n-1)+1, 4*n+1):
            r = pmul(r, [j % p, 4 % p, 0, 0], p)
        d = [n % p, 1, 0, 0]
        d4 = pmul(pmul(d, d, p), pmul(d, d, p), p)
        r = pmul(r, pinv(d4, p), p)
        out.append(r[:])
    return out

def checks(p):
    res = {}
    M = p**4
    S = S_mod(p)
    L = L3p_mod(p)
    # RHS mod p^4: B chi p - 5/1089 p^3 L
    rhs = (B * chi(p) * p - 5 * pow(1089, -1, M) * p**3 * L) % M
    res['thm'] = (S == rhs)
    res['mod_p3_only'] = (S % p**3 == (B*chi(p)*p) % p**3)
    if p in (13, 29):
        return res, S, L
    z = pow(pow(396, 4, p), -1, p)
    coeffs = gj_coeffs(p)
    def g(j, x):
        return sum(coeffs[n][j] * pow(x, n, p) for n in range(p)) % p
    def thg(j, x):
        return sum(n * coeffs[n][j] * pow(x, n, p) for n in range(p)) % p
    def W(j):
        return (A * thg(j, z) + B * g(j, z)) % p
    h2 = sum(pow(j, -2, p**2) for j in range(1, p)) % p**2
    assert h2 % p == 0
    sigma = (h2 // p) % p
    zp2 = pow(pow(396, 4, p**2), -1, p**2)
    qp = ((pow(zp2, p-1, p**2) - 1) // p) % p
    i2 = pow(2, -1, p); i6 = pow(6, -1, p)
    Wg0 = W(0)
    D2 = (W(2) + A*g(1, z) + qp*(W(1) + A*g(0, z)) + qp*qp*i2*Wg0) % p
    D3 = (W(3) + A*g(2, z) + qp*(W(2) + A*g(1, z)) + qp*qp*i2*(W(1) + A*g(0, z))
          + (qp**3 * i6 - 10*sigma) * Wg0) % p
    az = (1 - 256*z) % p
    res['Wg0=0'] = (Wg0 == 0)
    res['D2=0'] = (D2 == 0)
    res['6.1'] = (D3 * pow(az, -1, p) % p == 4704480 * L % p)
    res['g0(z)!=0'] = (g(0, z) != 0)
    return res, S, L

if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for p in primes(lo, hi):
        res, S, L = checks(p)
        print(p, 'chi=%+d' % chi(p), 'L=%d' % L, res)
