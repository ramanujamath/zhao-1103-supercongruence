"""Checks of Appendix A (p = 13, 29: interval sums, S_p, L-values) and of
Lemma 5.2, eq. (5.5): Lambda_p(zeta) + Lambda_p(zeta^3) = u L(3-p, chi) mod p,
computed in F_p[x]/(x^4 + 1) with zeta = x and u = zeta + zeta^3.
Also checks p = 1103 (excluded from Chisholm-Deines-Long-Nebe-Swisher, used
for the sign in Prop. 3.3) and the constant chain 960*A*9801/(29*1820) = 4704480 and
24 z 4704480 = 5/1089.

Plain Python 3, no dependencies. Run: python3 check_appendix_and_endpoint.py
"""
from fractions import Fraction
from check_congruences import L3p_mod, primes

A, B = 26390, 1103

def appendix():
    for p, coeff in ((13, 2), (29, 27)):
        M = p ** 4
        zi = pow(pow(396, 4, M), -1, M)
        R, terms = 1, []
        for n in range(p):
            terms.append((A * n + B) * R % M)
            if n < p - 1:
                R = R * (4*n+1)*(4*n+2)*(4*n+3)*(4*n+4) % M * pow((n+1)**4, -1, M) % M * zi % M
        cuts = [0, p//4 + 1, p//2 + 1, 3*p//4 + 1, p]
        sums = [sum(terms[cuts[i]:cuts[i+1]]) % M for i in range(4)]
        S = sum(terms) % M
        rhs = (-1103 * p + coeff * p**3) % M
        print(f"p={p}: interval sums {sums}, S_p={S}, RHS={rhs}, L(3-p)={L3p_mod(p)}",
              "OK" if S == rhs else "FAIL")

def pm(a, b, p):
    c = [0] * 8
    for i in range(4):
        for j in range(4):
            c[i+j] += a[i] * b[j]
    return [(c[i] - c[i+4]) % p for i in range(4)]

def ppow(a, e, p):
    r = [1, 0, 0, 0]
    while e:
        if e & 1: r = pm(r, a, p)
        a = pm(a, a, p); e >>= 1
    return r

def pinv(a, p):
    Mx = [[0]*4 for _ in range(4)]
    for j in range(4):
        e = [0]*4; e[j] = 1; col = pm(a, e, p)
        for i in range(4): Mx[i][j] = col[i]
    aug = [Mx[i] + [1 if i == 0 else 0] for i in range(4)]
    for c in range(4):
        piv = next(r for r in range(c, 4) if aug[r][c] % p)
        aug[c], aug[piv] = aug[piv], aug[c]
        iv = pow(aug[c][c], -1, p); aug[c] = [x * iv % p for x in aug[c]]
        for r in range(4):
            if r != c and aug[r][c]:
                f = aug[r][c]; aug[r] = [(x - f*y) % p for x, y in zip(aug[r], aug[c])]
    return [aug[i][4] for i in range(4)]

def endpoint(lo=17, hi=300):
    ok = True
    for p in primes(lo, hi):
        def Lam(x):
            l = [0]*4; xn = [1, 0, 0, 0]
            for n in range(1, p):
                xn = pm(xn, x, p)
                l = [(a + b * pow(n, -2, p)) % p for a, b in zip(l, xn)]
            d = [(-c) % p for c in ppow(x, p, p)]; d[0] = (d[0] + 1) % p
            return pm(l, pinv(d, p), p)
        zeta = [0, 1, 0, 0]
        lhs = [(a + b) % p for a, b in zip(Lam(zeta), Lam(ppow(zeta, 3, p)))]
        L = L3p_mod(p)
        ok &= lhs == [c * L % p for c in [0, 1, 0, 1]]
    print(f"(5.5) for {lo} <= p <= {hi}:", "OK" if ok else "FAIL")

def prime_1103():
    from check_congruences import S_mod, chi
    p = 1103; M = p**4
    S = S_mod(p); L = L3p_mod(p)
    rhs = (B*chi(p)*p - 5*pow(1089, -1, M)*p**3*L) % M
    print(f"p=1103: S_p={S}, RHS={rhs}, L(3-p)={L},", "OK" if S == rhs else "FAIL",
          "| S_p mod p^3 = -p^2:", S % p**3 == (-p*p) % p**3)

if __name__ == "__main__":
    appendix()
    prime_1103()
    endpoint()
    print("960*A*9801/(29*1820) =", Fraction(960 * A * 9801, 29 * 1820))
    print("24 z * 4704480 == 5/1089:", Fraction(24 * 4704480, 396**4) == Fraction(5, 1089))
