from vlib import *
from seriestools import *
x=sp.Symbol('x',real=True); S=sp.sin; C=sp.cos; E_=sp.exp; Ln=sp.log; At=sp.atan; I=quad; pi=math.pi; ln=M.log
def val(txt): return lambda o:o==txt
def close(f,pts,tol=1e-6):
    """test: option (a term function n->value(x)) sums to f at the sample points"""
    def t(g):
        try: return all(abs(sum(g(n_,p) for n_ in range(0,120))-f(p))<tol for p in pts)
        except (OverflowError,ZeroDivisionError): return False
    return t
L='power-series-intro'
num(L,'p1',radius(lambda n:-2*ln(n)-n*ln(5))); R,l,r=interval(lambda n:-ln(n)-n*ln(2),-1); choice(L,'p2',lambda o:o==(1-R,1+R,l,r),dict(a=(-1.,3.,False,False),b=(-1.,3.,True,False),c=(-1.,3.,False,True),d=(-1.,3.,True,True)))
num(L,'p3',radius(lambda n:2*lg(n+1)-lg(2*n+1))); rad=lambda v:'r1' if abs(v-3)<1e-6 else 'r2' if abs(v-1/3)<1e-6 else 'r3' if v<1e-6 else 'r4'
match(L,'p4',dict(m1=rad(radius(lambda n:n*ln(n))),m2=rad(radius(lambda n:n*ln(5)-lg(n+1))),m3=rad(radius(lambda n:n*ln(3)-ln(n))),m4=rad(radius(lambda n:-n*ln(9),2)))); choice(L,'p5',lambda v:abs(v-1)<3,dict(a=3,b=-1,c=-2,d=6,e=8))
R,l,r=interval(lambda n:-2*ln(n),1); assert l and r; num(L,'p6',(-R-1)/4); R,l,r=interval(lambda n:-.5*ln(n)-n*ln(4),1); num(L,'p7',sum(1 for i in range(-20,20) if abs(i+1)<R or (l and i==-1-round(R)) or (r and i==-1+round(R))))
num(L,'c1',radius(lambda n:3*ln(n)-n*ln(7))); R,l,r=interval(lambda n:-2*ln(n)-n*ln(2),1); choice(L,'c2',lambda o:o==(round(-3-R,9),round(-3+R,9),l,r),dict(a=(-5,-1,True,True),b=(-5,-1,False,False),c=(1,5,True,True),d=(-5,-1,True,False))); num(L,'c3',radius(lambda n:-ln(n)-n*ln(16),2)); choice(L,'c4',False); num(L,'c5',radius(lambda n:lg(2*n+1)-lg(n+1)-n*ln(n)))
assert interval(lambda n:-ln(n)-n*ln(3),1)==(3.0,True,False) or abs(interval(lambda n:-ln(n)-n*ln(3),1)[0]-3)<1e-9 and interval(lambda n:-ln(n)-n*ln(3),1)[1:]==(True,False)
L='functions-as-power-series'
f=lambda v:1/(1+9*v*v); choice(L,'p1',lambda o:close(f,(.1,.2,-.25))(o[0]) and o[1]==1/3,dict(a=(lambda n_,v:(-9)**n_*v**(2*n_),1/3),b=(lambda n_,v:(-9)**n_*v**(2*n_),1/9),c=(lambda n_,v:9**n_*v**(2*n_),1/3),d=(lambda n_,v:(-1)**n_*9*v**(2*n_),1)))
num(L,'p2',sp.solve(5-2*x,x)[0]); num(L,'p3',coef(1/(2+x),3)); num(L,'p4',sum(i/3**i for i in range(1,200))); g=lambda n_:max(n_,1)
choice(L,'p5',close(lambda v:math.log(1+v*v),(.3,.6)),dict(a=lambda n_,v:(-1)**(n_+1)*v**(2*n_)/n_ if n_ else 0,b=lambda n_,v:(-1)**(n_+1)*v**(2*n_)/(2*n_) if n_ else 0,c=lambda n_,v:(-1)**n_*v**(2*n_+1)/(2*n_+1),d=lambda n_,v:math.log(1+v)**2 if n_==0 else 0))
num(L,'p6',I(lambda v:1/(1+v**4),0,.5)); num(L,'p7',coef(1/(1-x)**3,5)); num(L,'c1',sum(1/(i*4**i) for i in range(1,80))); k_=interval(lambda n:-ln(n),1); choice(L,'c2',lambda o:o==(k_[1],k_[2]),dict(a=(True,True),b=(True,False),c=(False,False),d=(False,True))); num(L,'c3',coef(3/((1-2*x)*(1+x)),4)); num(L,'c5',sum((-1)**i/((2*i+1)*3**i) for i in range(80)))
choice(L,'c4',close(lambda v:v/(4+v*v),(.5,1.1)),dict(a=lambda n_,v:(-1)**n_*v**(2*n_+1)/4**n_,b=lambda n_,v:(-1)**n_*v**(2*n_+1)/4**(n_+1),c=lambda n_,v:v**(2*n_+1)/4**(n_+1),d=lambda n_,v:(-1)**n_*v**(2*n_)/4**(n_+1)))
assert abs(I(lambda v:1/(1+v**5),0,.4)-.399321)<6e-7
L='taylor-maclaurin'
num(L,'p1',coef(C(2*x),6)); F=math.factorial; choice(L,'p2',close(lambda v:v*math.exp(-v*v),(.4,.9)),dict(a=lambda n_,v:(-1)**n_*v**(2*n_+1)/F(n_),b=lambda n_,v:(-1)**n_*v**(2*n_+1)/F(2*n_+1) if n_<60 else 0,c=lambda n_,v:(-1)**n_*v**(n_+2)/F(n_),d=lambda n_,v:(-1)**n_*v**(2*n_)/F(n_)))
num(L,'p3',120*coef(x**2*S(x**3),5)); num(L,'p4',coef(1/x,3,2)); num(L,'p6',coef((1+x)**sp.Rational(-1,3),2)); num(L,'p7',coef(E_(x)*S(x),3))
fs=dict(m1=S(x)/x,m2=Ln(1+x)/x,m3=sp.sqrt(1+x),m4=(E_(x)-1)/x); rs=dict(r1=(1/2,1/6),r2=(0,-1/6),r3=(-1/2,1/3),r4=(1/2,-1/8)); v_=1e-3
def fit(f): # value at two small points determines a1, a2 numerically
    g=sp.lambdify(x,f,'mpmath'); h=mpf(10)**-20; a1=(g(h)-g(-h))/(2*h); a2=(g(h)+g(-h)-2)/(2*h*h); return next(r for r,(p,q) in rs.items() if abs(a1-p)<1e-9 and abs(a2-q)<1e-9)
match(L,'p5',{m:fit(f) for m,f in fs.items()})
num(L,'c1',coef(C(x),2,sp.pi)); num(L,'c2',sum((-1)**i*(pi/3)**(2*i)/F(2*i) for i in range(30))); num(L,'c3',F(8)*coef(C(x**2),8)); st=[0,1,-1/2,1/6]; tr=[coef(Ln(1+x),i) for i in range(4)]; bad_=next(i for i in range(4) if abs(st[i]-tr[i])>1e-9); choice(L,'c4',lambda v:v==bad_,dict(a=1,b=2,c=3,d=0)); num(L,'c5',coef((1+x**2)/(1-x),4))
assert abs(coef(x**2*E_(-3*x),4)*24-108)<1e-9 and abs(coef(E_(x)*C(x),3)+1/3)<1e-9 and abs(coef(1/sp.sqrt(1-x**2),4)-3/8)<1e-9 and abs(coef(sp.sqrt(x),3,4)-1/512)<1e-12
L='taylor-error'
sup=lambda f,m,a,b:max(abs(float(sp.diff(f,x,m).subs(x,a+(b-a)*i/200))) for i in range(201))
num(L,'p1',taylor(Ln(x),2,1)(1.1)); num(L,'p2',sup(Ln(x),3,1,1.1)/6*.1**3); num(L,'p3',first(lambda i:2*.5**(i+1)/F(i+1)<1e-5)); num(L,'p4',.5**6/F(6)*1e5); num(L,'p6',optimize.brentq(lambda v:v**4/24-.0005,.01,2))
d4=lambda v:abs(float(sp.diff(sp.cbrt(x),x,4).subs(x,v))); m4=sup(sp.cbrt(x),4,7,8); choice(L,'p5',lambda o:o,dict(a=False,b=d4(8)>=m4,c=abs(d4(7)-m4)<1e-12,d=False))
num(L,'c1',taylor(sp.cbrt(x),1,8)(8.3)); num(L,'c2',sup(sp.cbrt(x),2,8,8.3)/2*.09*1e4); num(L,'c4',next(m for m in range(1,30,2) if 1/F(m+2)<1e-6)); er=[abs(sum((-1)**(i+1)*1.5**i/i for i in range(1,m+1))-math.log(2.5)) for m in (20,50)]; choice(L,'c3',lambda o:o,dict(a=er[0]<.1,b=er[0]>10,c=er[0]<.1,d=er[1]<.1)); choice(L,'c5',False)
assert first(lambda i:3/F(i+1)<1e-4)==7 and abs(.12**.2-.654)<5e-4 and abs(sup(sp.sqrt(x),3,4,4.2)/6*.008-1.6e-5)<1e-6
L='series-applications'
li=lambda f:sp.limit(f,x,0); num(L,'p1',li((x-At(x))/x**3)); num(L,'p2',li((C(x)-1+x**2/2)/x**4)); num(L,'p3',I(lambda v:math.sin(v*v),0,1)); num(L,'p4',sum((-1)**i/(2**(2*i+1)*F(2*i+1)) for i in range(20))); num(L,'p6',100*(1-(1+10/6371)**-2),); num(L,'p7',I(lambda v:math.log(1+v*v)/v,0,.5))
z=1000.; choice(L,'p5',lambda g:abs(g(z)-1/math.sqrt(z*z+1))<1e-13,dict(a=lambda z:(1-1/(2*z*z))/z,b=lambda z:(1+1/(2*z*z))/z,c=lambda z:1-z*z/2,d=lambda z:(1-1/z)/z))
num(L,'c1',li((E_(2*x)-1-2*x)/(x*Ln(1+x)))); num(L,'c2',I(lambda v:.5*(math.sin(v/2)/(v/2))**2 if v else .5,0,1)); num(L,'c3',1000*float(M.sqrt(2500+mpf(1)/4)-50)); num(L,'c4',sum(3**i/F(i) for i in range(1,60))); h=1e-3; dv=math.sqrt(1+h)-math.sqrt(1-h); choice(L,'c5',lambda v:abs(v-dv)<1e-8,dict(a=0,b=h,c=h/2,d=-h*h/4))
assert li((E_(x)-1-x-x**2/2)/(x-S(x)))==1 and abs(I(lambda v:math.exp(-v*v),0,1)-.74684)<1e-4
L='project-sine'
num(L,'k1',max(10**m/F(m) for m in range(1,40,2))); q=pi/4; num(L,'k2',next(m for m in range(1,20,2) if q**(m+2)/F(m+2)<5e-7)); num(L,'k3',next(m for m in range(0,20,2) if q**(m+2)/F(m+2)<5e-7)); kk=round(100/(pi/2)); num(L,'k4',100-kk*pi/2); num(L,'k5',kk/2*(3.1416-pi))
P=lambda r_:sum((-1)**i*r_**(2*i+1)/F(2*i+1) for i in range(4)); K=lambda r_:sum((-1)**i*r_**(2*i)/F(2*i) for i in range(5))
def dsin(v): j=round(v/(pi/2)); r_=v-j*pi/2; return (P(r_),K(r_),-P(r_),-K(r_))[j%4]
assert all(abs(dsin(v)-math.sin(v))<5e-7 for v in np.linspace(-120,120,5001)) and abs(math.sin(100)+.5063656)<1e-7 and abs(math.sin(5)+.9589243)<1e-7
L='power-series-review'
R,l,r=interval(lambda n:-ln(n),1); choice(L,'q1',lambda o:max(abs(o[0]-(6-R)/3),abs(o[1]-(6+R)/3))<1e-9 and o[2:]==(l,r),dict(a=(5/3,7/3,True,False),b=(-1,1,True,False),c=(5,7,True,False),d=(5/3,7/3,False,True)))
num(L,'q2',radius(lambda n:lg(3*n+1)-3*lg(n+1))); num(L,'q3',coef(x/(1-2*x)**2,4)); num(L,'q4',F(7)*coef(x**3*E_(x**2),7)); num(L,'q5',li((S(x)-x*C(x))/x**3)); num(L,'q6',I(lambda v:math.cos(math.sqrt(v)),0,.3)); num(L,'q8',coef(x*Ln(x),3,1)); num(L,'q9',sup(1/sp.sqrt(x),2,1,1.2)/2*.04); num(L,'q11',next(i for i in range(1,20) if .2**(2*i+1)/(2*i+1)<1e-6)); num(L,'q12',100*math.radians(20)**2/16)
sv=dict(r1=1,r2=pi/4,r3=3,r4=math.log(2)); ss=dict(m1=sum(math.log(3)**i/F(i) for i in range(60)),m2=sum(1/(i*2**i) for i in range(1,90)),m3=sum((-1)**i*(pi/2)**(2*i+1)/F(2*i+1) for i in range(40)),m4=float(M.nsum(lambda n:(-1)**int(n)/(2*n+1),[0,M.inf])))
match(L,'q7',{m:next(r for r,w in sv.items() if abs(w-v)<1e-6) for m,v in ss.items()})
choice(L,'q13',close(lambda v:math.log(5-v),(1.,-2.)),dict(a=lambda n_,v:math.log(5) if n_==0 else -(v/5)**n_/n_,b=lambda n_,v:0 if n_==0 else -(v/5)**n_/n_,c=lambda n_,v:math.log(5) if n_==0 else (-1)**(n_+1)*(v/5)**n_/n_,d=lambda n_,v:5 if n_==0 else -v**n_/n_))
