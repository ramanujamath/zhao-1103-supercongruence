"""Checks of the analytic identities used in the paper:
M4 = F0^2 s and dt/t = F0 s dq/q as q-expansions (Sec. 3.1, 4.2); the CM point
and its Fricke image (Sec. 3.2, Prop. 5.1); L(2,chi29) and r D(tau0) = 12 L(2,chi_-8)
(eq. 5.4); and the matrix relation theta J + M^T J + J M = 0 (eq. 2.16).

Plain Python 3, no dependencies. Run: python3 check_identities.py
"""
from fractions import Fraction as Fr
from math import factorial, pi, sqrt, exp, sin
import cmath

N = 14  # q-series precision

def mul(a, b):
    c = [0]*N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i):
                c[i+j] += x*b[j]
    return c

def inv(a):
    b = [0]*N; b[0] = Fr(1, 1)/a[0]
    for n in range(1, N):
        b[n] = -sum(a[k]*b[n-k] for k in range(1, n+1))/a[0]
    return b

def compose(f, g):  # f(g(q)), g[0]=0
    res = [0]*N; pw = [1] + [0]*(N-1)
    for k in range(N):
        if k: pw = mul(pw, g)
        res = [r + f[k]*x for r, x in zip(res, pw)]
    return res

def deriv_theta(a):
    return [n*x for n, x in enumerate(a)]

# h = q prod (1+q^n)^24
P = [1] + [0]*(N-1)
for n in range(1, N):
    f = [0]*N; f[0] = 1; f[n] = 1
    for _ in range(24): P = mul(P, f)
h = [0] + P[:N-1]
one = [1] + [0]*(N-1)
h64 = [64*x for x in h]
den = mul([o + x for o, x in zip(one, h64)], [o + x for o, x in zip(one, h64)])
t = mul(h, inv(den))
s = mul([o - x for o, x in zip(one, h64)], inv([o + x for o, x in zip(one, h64)]))
F0coef = [Fr(factorial(4*n), factorial(n)**4) for n in range(N)]
F0q = compose(F0coef, t)

def sigma3(n): return sum(d**3 for d in range(1, n+1) if n % d == 0)
E4 = [1] + [240*sigma3(n) for n in range(1, N)]
E4q2 = [0]*N
for i in range(0, N, 2): E4q2[i] = E4[i//2]
M4 = [Fr(4*a - b, 3) for a, b in zip(E4q2, E4)]
print('M4 == F0^2 s :', mul(mul(F0q, F0q), s) == M4)
# dt/t = F0 s dq/q  <=> theta_q t / t = F0 s
tt = t[1:] + [0]  # t/q
lhs = [a + b for a, b in zip(one, mul(deriv_theta(tt), inv(tt)))]  # theta_q log t = 1 + theta log(t/q)
print('theta_q log t == F0 s :', lhs[:N-1] == mul(F0q, s)[:N-1])

# numeric: s at tau0 = i sqrt(58)/2 and at Fricke image i/sqrt(58)
def s_num(y):
    q = exp(-2*pi*y)
    prod = 1.0
    for n in range(1, 400): prod *= (1 + q**n)**24
    hh = q*prod
    return (1 - 64*hh)/(1 + 64*hh), hh/(1 + 64*hh)**2
r = sqrt(29)
sz = 1820*r/9801
s0, t0 = s_num(sqrt(58)/2)
s1, t1 = s_num(1/sqrt(58))
print('s(tau0)=%.15f  s_z=%.15f  t(tau0)=%.6e  z=%.6e' % (s0, sz, t0, 396**-4))
print('s(-1/(2tau0))=%.15f  t=%.6e' % (s1, t1))

# (5.4): r D(tau0) = 12 L(2,chi_-8);  via (5.3) need L(2,chi29) = 12 pi^2/(29 r)
def chi8(n): return {1:1,3:1,5:-1,7:-1}.get(n % 8, 0)
def leg29(n):
    n %= 29
    if n == 0: return 0
    return 1 if pow(n, 14, 29) == 1 else -1
L2_29 = sum(leg29(n)/n**2 for n in range(1, 2000000))
print('L(2,chi29)=%.10f  12pi^2/(29r)=%.10f' % (L2_29, 12*pi**2/(29*r)))
# direct D(tau0) via Epstein sums
def Z(a, b, c, Nmax=600):
    tot = 0.0
    for m in range(-Nmax, Nmax+1):
        for n in range(-Nmax, Nmax+1):
            if m or n: tot += (a*m*m + b*m*n + c*n*n)**-2
    return tot
y2 = 29/2
D = y2/pi**2*(Z(1, 0, 58) - Z(2, 0, 29))
L2_8 = sum(chi8(n)/n**2 for n in range(1, 2000000))
print('r D(tau0)=%.8f  12 L(2,chi-8)=%.8f' % (r*D, 12*L2_8))

# (2.16) theta J + M^T J + J M = 0 at random t
def mats(tv):
    a = 1 - 256*tv
    J = [[-48*tv, -128*tv, a], [-128*tv, -a, 0], [a, 0, 0]]
    thJ = [[-48*tv, -128*tv, -256*tv], [-128*tv, 256*tv, 0], [-256*tv, 0, 0]]
    M = [[0, 1, 0], [0, 0, 1], [24*tv/a, 176*tv/a, 384*tv/a]]
    return J, thJ, M
def mm(X, Y): return [[sum(X[i][k]*Y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def tr(X): return [list(r) for r in zip(*X)]
tv = Fr(3, 7)
J, thJ, M = mats(tv)
R = [[thJ[i][j] + mm(tr(M), J)[i][j] + mm(J, M)[i][j] for j in range(3)] for i in range(3)]
print('theta J + M^T J + J M =', R)

# F_{4,phi} = M4/80 by direct lattice summation (Sec. 4.2), KLZ prefactor 3/(8 pi^4)
def c_phi(m, n):
    return (2 if m % 2 == 0 else 0) - 1/3 - (8/3 if (m % 2 == 0 and n % 2 == 0) else 0)
for tau in (1j, 0.3 + 1.1j):
    Nn = 200
    s4 = sum(c_phi(m, n)/(m*tau + n)**4 for m in range(-Nn, Nn+1) for n in range(-Nn, Nn+1) if m or n)
    q = cmath.exp(2j*pi*tau)
    def E4c(q): return 1 + 240*sum(sum(d**3 for d in range(1, k+1) if k % d == 0)*q**k for k in range(1, 60))
    print('tau=%s  F4phi=%s  M4/80=%s' % (tau, 3/(8*pi**4)*s4, (4*E4c(q*q) - E4c(q))/3/80))
