import sympy as sp
from math import *
x,y,k=sp.symbols('x y k')
s=sp.solve([x+y-6,3*x+9*y-36],[x,y]); num('welcome','p1',s[x]*100)
num('diagnostic','d1',sp.Rational(2,3)-sp.Rational(5,4)*sp.Rational(2,5))
e=sp.expand(-3*(2*x-y)+2*(x-4*y))
opts('diagnostic','d2',a=e==-4*x-11*y,b=e==-4*x-5*y,c=e==8*x-5*y,d=e==-4*x+11*y)
num('diagnostic','d3',sp.solve([3*x+2*y-4,5*x-y-11],[x,y])[x])
num('diagnostic','d4',max(sp.solve(x**2-4*x-12)))
v=cos(2*pi/3); opts('diagnostic','d5',a=isclose(v,.5),b=isclose(v,-sqrt(3)/2),c=isclose(v,sqrt(3)/2),d=isclose(v,-.5))
num('diagnostic','d6',hypot(3,4))
f=3*sp.exp(-2*x); d=sp.diff(f,x)
opts('diagnostic','d7',a=sp.simplify(d+6*f)==0,b=sp.simplify(d-3*f)==0,c=sp.simplify(d+2*f)==0,d=sp.simplify(d+2*x*f)==0)
num('diagnostic','d8',len([r for r in sp.solve(k**2-4) if r!=2]))
