#!/usr/bin/env python3
"""Independent exact threshold-level checks; NOT a proof of PDE claims."""
import sympy as sp

q = sp.symbols('q', positive=True)
D = 2*q**4 + q**3 + 12*q**2 + q + 2
Nm = q**4 + 2*q**3 + 2*q + 1
Rm = 6*Nm/(q*(1-q**2)*D)
Rf = 9*(q**2 + 4*q + 1)/(q*D)
P10 = (3*q**10 + 9*q**9 + 8*q**8 + 32*q**7 + 17*q**6
       + 44*q**5 + 29*q**4 - 16*q**3 - 16*q**2 - q - 1)
P6 = 3*q**6 + 17*q**5 + 17*q**4 + 50*q**3 + 19*q**2 + q + 1

assert sp.simplify(sp.diff(Rm, q) - 12*P10/(q**2*(1-q**2)**2*D**2)) == 0
assert sp.simplify(sp.diff(Rf, q) + 18*P6/(q**2*D**2)) == 0
assert sp.limit(Rf, q, 0, dir='+') == sp.oo
assert sp.limit(Rf, q, 1, dir='-') == 3
assert sp.limit(Rm, q, 0, dir='+') == sp.oo
assert sp.limit(Rm, q, 1, dir='-') == sp.oo
sturm = sp.sturm(P10, q)
def variations(point):
    signs = [sp.sign(s.subs(q, point)) for s in sturm]
    nonzero = [s for s in signs if s]
    return sum(a != b for a,b in zip(nonzero,nonzero[1:]))
assert variations(0) - variations(1) == 1
low = sp.Rational(63651056784173490941, 10**20)
high = sp.Rational(63651056784173490942, 10**20)
assert P10.subs(q, low) < 0 < P10.subs(q, high)
assert sp.count_roots(P10, 0, 1) == 1
# Rational enclosure, obtained from positive-factor monotonic bounds.
N = lambda x: 6*(x**4 + 2*x**3 + 2*x + 1)
G = lambda x: 2*x**4 + x**3 + 12*x**2 + x + 2
rlo = N(low)/(high*(1-low**2)*G(high))
rhi = N(high)/(low*(1-high**2)*G(low))
assert rlo < Rm.subs(q,low) < rhi
assert rlo < Rm.subs(q,high) < rhi
print('PASS: threshold identities, rational root bracket, Sturm count, endpoint limits')
print('R_min enclosed by',sp.N(rlo,26),'and',sp.N(rhi,26))
