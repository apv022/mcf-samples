from vlib import *
pi=math.pi; I=quad; s,c,e,L_,r=math.sin,math.cos,math.exp,math.log,math.sqrt; S,Co,E,Ln,At=sp.sin,sp.cos,sp.exp,sp.log,sp.atan
L='integration-by-parts'
choice(L,'p1',anti(x*Co(4*x)),dict(a=x/4*S(4*x)+Co(4*x)/16,b=x/4*S(4*x)-Co(4*x)/16,c=x**2/8*S(4*x),d=4*x*S(4*x)+16*Co(4*x)))
num(L,'p2',I(lambda v:v*e(-v),0,1)); num(L,'p3',I(math.atan,0,1)); num(L,'p4',I(lambda v:v*v*s(v),0,pi)); num(L,'p5',I(lambda v:L_(v)/r(v),1,4)); num(L,'p7',I(lambda v:e(v)*c(v),0,pi/2))
# p8: f = 2 + v + q v(v-3) has f(0)=2, f(3)=5; choose q so that the integral is 8
q=(8-I(lambda v:2+v,0,3))/I(lambda v:v*(v-3),0,3); num(L,'p8',I(lambda v:v*(1+q*(2*v-3)),0,3))
num(L,'c1',I(lambda v:v*e(v/2),0,2)); choice(L,'c2',anti(x**3*Ln(x)),dict(a=x**4/4*Ln(x)-x**3/3,b=x**4/4*Ln(x)+x**4/16,c=x**4/4/x,d=x**4/4*Ln(x)-x**4/16)); num(L,'c3',2*pi*I(lambda v:v*s(v),0,pi)); num(L,'c4',I(lambda v:L_(v)**2,1,math.e))
L='trig-integrals'
choice(L,'p1',anti(Co(x)**3),dict(a=Co(x)**4/4,b=S(x)-S(x)**3/3,c=S(x)+S(x)**3/3,d=-S(x)+S(x)**3/3))
num(L,'p2',I(lambda v:s(v)**2*c(v)**3,0,pi/2)); num(L,'p3',I(lambda v:c(v)**2,0,pi/4)); num(L,'p4',I(lambda v:math.tan(v)**2,0,pi/4)); num(L,'p5',I(lambda v:math.tan(v)**3/c(v),0,pi/3)); num(L,'p6',I(lambda v:s(4*v)*c(2*v),0,pi/6))
num(L,'c1',I(lambda v:s(v)**5,0,pi)); num(L,'c2',I(lambda v:s(v)**4,0,pi/2)); sec=1/Co(x); choice(L,'c3',anti(sp.tan(x)*sec**4),dict(a=sec**5/5,b=sp.tan(x)**2/2,c=sec**4/4,d=Ln(sec)*sec**5/5)); num(L,'c4',pi*I(lambda v:s(v)**2,0,pi))
L='trig-substitution'
num(L,'p2',I(lambda v:v*v/r(16-v*v),0,2)); w=sp.sqrt(9-x**2); choice(L,'p3',anti(1/w**3),dict(a=x/(9*w),b=x/w,c=w/(9*x),d=-2/w)); num(L,'p4',I(lambda v:1/r(v*v+9),0,4)); num(L,'p5',I(lambda v:r(v*v-4)/v,2,4)); num(L,'p6',2*I(lambda v:2*r(1-v*v/25),-5,5))
num(L,'c1',I(lambda v:1/(v*v+1)**2,0,1)); T=I(lambda v:r(36-v*v)/v**2,3,6); ct=lambda v:(c(v)/s(v))**2
choice(L,'c2',near(T),dict(a=1e9,b=I(ct,pi/6,pi/2),c=I(lambda v:c(v)/(6*s(v)**2),pi/6,pi/2),d=I(ct,pi/3,pi/2))); num(L,'c3',I(lambda v:1/r(9+4*v*v),0,1.5)); num(L,'c4',s(2*math.atan(10/5)))
L='partial-fractions'
a_,b_=np.linalg.solve([[1,1],[-2,3]],[7,-4]); num(L,'p2',a_); num(L,'p3',I(lambda v:4/(v*v-4),3,6)); num(L,'p4',I(lambda v:(v*v+2)/(v+1),0,1)); num(L,'p5',I(lambda v:(3*v+2)/(v*(v+1)**2),1,2)); num(L,'p6',I(lambda v:(2*v*v+v+1)/((v+1)*(v*v+1)),0,1)); num(L,'p7',I(lambda v:r(v)/(v-4),9,16))
cs=sp.symbols('A B C D F'); A,B,Cc,D,F=cs; f=(x+7)/(x**2*(x-3)*(x**2+9))
def solvable(form): return bool(sp.solve(sp.Poly(sp.together(form-f).as_numer_denom()[0],x).coeffs(),[z for z in cs if form.has(z)],dict=True))
forms=dict(a=A/x**2+B/(x-3)+Cc/(x**2+9),b=A/x+B/x**2+Cc/(x-3)+D/(x+3)+F/(x**2+9),c=A/x+B/x**2+Cc/(x-3)+(D*x+F)/(x**2+9),d=A/x+B/(x-3)+(Cc*x+D)/(x**2+9)); choice(L,'p1',solvable,forms)
num(L,'c1',I(lambda v:(v+7)/(v*v-v-6),4,6)); choice(L,'c2',anti(1/(x*(x**2+1))),dict(a=Ln(x)-Ln(x**2+1)/2,b=Ln(x)-At(x),c=Ln(x)+Ln(x**2+1),d=Ln(x**3+x))); num(L,'c3',I(lambda v:v**3/(v*v+4),0,2))
f=(x+1)/(x**2*(x+2)); choice(L,'c4',lambda o:o,dict(a=False,b=solvable(A/x**2+B/(x+2)),c=False,d=(not solvable(A/x**2+B/(x+2))) and solvable(Cc/x+A/x**2+B/(x+2))))
L='integration-strategy'
num(L,'p3',I(lambda v:s(r(v)),0,pi**2/4)); num(L,'p4',I(lambda v:1/(1+e(v)),0,L_(2))); num(L,'p5',I(lambda v:v*math.atan(v),0,1)); num(L,'p6',I(lambda v:1/(v*L_(v)),math.e,math.e**2)); num(L,'p7',I(lambda v:e(-4*v*v),0,1)); num(L,'p8',I(lambda v:c(v)/(4+s(v)**2),0,pi/2))
elem=lambda f:not sp.integrate(f,x).has(sp.erfi); choice(L,'p2',lambda f:not elem(f),dict(a=x*E(x**2),b=x**2*E(x),c=x**3*E(x**2),d=x**2*E(x**2)))
num(L,'c1',I(lambda v:v**3*e(v*v),0,1)); Si=sp.Si; choice(L,'c2',anti(Si(x)),dict(a=S(x)/x,b=x*Si(x)+Co(x),c=x*Si(x)-Co(x),d=Si(x)**2/2)); num(L,'c3',I(lambda v:v/(v+3)**2,0,3)); num(L,'c5',I(lambda v:s(v)/(1+c(v)**2),0,pi/2))
L='techniques-review'
for q_,f,a,b in [('q1',lambda v:v*v*e(2*v),0,1),('q2',lambda v:1/(c(v)*(2+math.tan(v)))**2,0,pi/4),('q3',lambda v:(v*v+v-1)/(v*v-1),2,3),('q4',lambda v:c(v)**5,0,pi/2),('q5',lambda v:v*v/r(4-v*v),0,r(3)),('q7',lambda v:(L_(v)/v)**2,1,math.e),('q8',lambda v:1/((v+1)*(v+2)*(v+3)),0,1),('q9',lambda v:math.tan(v)/c(v)**3,0,pi/3),('q10',math.asin,0,.5),('q11',lambda v:1/(r(v)*(1+r(v))**2),1,9),('q13',lambda v:pi*L_(v)**2,1,math.e),('q14',lambda v:(v+4)/(v*v+2*v+5),0,1)]: num(L,q_,I(f,a,b))
choice(L,'q6',anti((2*x+3)/(x**2+9)),dict(a=Ln(x**2+9)+3*At(x/3),b=Ln(x**2+9),c=2*Ln(x**2+9)+At(x/3),d=Ln(x**2+9)+At(x/3)))
ok=anti(S(x)*Co(x)); A1,A2=ok(S(x)**2/2),ok(-Co(2*x)/4); choice(L,'q12',lambda o:o,dict(a=A1 and not A2,b=A1 and A2,c=A2 and not A1,d=ok(-Co(x)**2/2+S(x))))
# worked examples in the notes whose antiderivatives are quoted later
assert anti(sp.sqrt(x**2+4)/x**4)(-(x**2+4)**sp.Rational(3,2)/(12*x**3))
