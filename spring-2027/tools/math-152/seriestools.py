"""Numerical tools for series checks: classify the growth of positive terms, evaluate limits, count terms. Independent of the written solutions."""
from mpmath import mp, mpf
import mpmath as M
mp.dps = 260
def conv(a, N=30):
    """Does the series of positive terms a(n) converge? Uses the local decay exponent p = -d ln a / d ln n near n = 10^N and, if p is near 1, the exponent of ln n."""
    m = mpf(10)**N; A, B = M.log(a(m)), M.log(a(4*m)); p = -(B-A)/M.log(4)
    if p > 1.05: return True
    if p < 0.95: return False
    q = (p-1)*M.log(2*m)  # terms like 1/(n (ln n)^q)
    assert abs(q-1) > .02 or abs(q-1) < 1e-2, float(q)
    return q > 1.02
def lim(a, N=60): return float(a(mpf(10)**N))
def ratio(a, N=40): m = mpf(10)**N; return float(a(m+1)/a(m))
def lratio(la, N=40): m = mpf(10)**N; return float(M.exp(la(m+1)-la(m)))  # la = ln of the term
def alt(a, N=30):
    """sizes tend to 0 and decrease near n = 10^N (hypotheses of the alternating series test)"""
    m = mpf(10)**N; return bool(a(m) > a(4*m) and a(mpf(10)**(N*8)) < 0.02)
def kind(a): return 'abs' if conv(a) else 'cond' if alt(a) else 'div'
def total(a, lo, hi=M.inf): return float(M.nsum(a, [lo, hi]))
def psum(a, lo, hi): return float(sum(a(mpf(i)) for i in range(lo, hi+1)))
def first(test, lo=1, hi=10**6): return next(i for i in range(lo, hi) if test(i))
fac = M.factorial; lg = M.loggamma
import sympy as _sp
_x = _sp.Symbol('x', real=True)
def coef(f, k, c=0):
    """coefficient of (x-c)^k from the k-th derivative (limit for removable points), independent of series manipulation"""
    d = _sp.diff(_sp.sympify(f), _x, k); return float(_sp.limit(d, _x, c)/_sp.factorial(k))
def taylor(f, n, c=0): return lambda v: float(sum(_sp.diff(f, _x, k).subs(_x, c)/_sp.factorial(k)*(_sp.nsimplify(v)-c)**k for k in range(n+1)))
def radius(la, step=1, N=30):
    """radius of convergence from ln|coefficient|; step = spacing of the powers of x"""
    return 1/lratio(la, N)**(1/step) if lratio(la, N) else M.inf
def interval(la, sign, step=1):
    """(R, left endpoint converges, right endpoint converges) for sum sign(n) exp(la(n)) x^n with |terms| algebraic at the ends"""
    R = mpf(M.nstr(1/M.exp(la(mpf(10)**30+1)-la(mpf(10)**30)), 14)); size = lambda n: M.exp(la(n)+n*M.log(R))
    k = kind(lambda n: size(n)); same = lambda alternating: k == 'abs' or (k == 'cond' and alternating)
    return float(R), same(sign > 0), same(sign < 0)   # x=-R flips the sign pattern; sign=+1 means all coefficients positive, -1 alternating
