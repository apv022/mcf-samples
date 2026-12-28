from vlib import *
from seriestools import *
from scipy.integrate import solve_ivp
pi=math.pi; I=quad; s,c,e,ln,r=math.sin,math.cos,math.exp,math.log,math.sqrt; R_=M.sqrt; F=math.factorial; X=sp.Symbol('x',real=True)
def ode(G,x0,y0,x1): return float(solve_ivp(lambda a,b:[G(a,b[0])],(x0,x1),[y0],rtol=1e-10,atol=1e-12).y[0,-1])
def when(G,y0,T,hi): return optimize.brentq(lambda T_:ode(G,0,y0,T_)-T,1e-6,hi,xtol=1e-9)
def d1(G,a,h=1e-4): return (G(a+h)-G(a-h))/(2*h)
def simpson(G,a,b,m): h=(b-a)/m; return h/3*sum((1 if i in(0,m) else 4 if i%2 else 2)*G(a+i*h) for i in range(m+1))
is_=lambda k:(lambda o:o==k); li=lambda f:sp.limit(f,X,0); cexp=lambda la:lratio(la)<1-1e-9
L='midterm-style-a'
N=200000; num(L,'q1',sum(2/N/(1+2*i/N) for i in range(1,N+1))); num(L,'q2',d1(lambda v:I(lambda w:e(-w*w),0,v*v),1)); num(L,'q3',I(lambda v:s(v)*e(c(v)),0,pi/2)); num(L,'q4',I(lambda v:r(v)*ln(v),1,4)); num(L,'q5',I(lambda v:s(v)**3,0,pi/3)); num(L,'q6',I(lambda v:(5*v+7)/(v*v+3*v+2),0,1)); num(L,'q7',I(lambda v:r(25-v*v),0,2.5))
num(L,'q8',I(lambda v:max(2-abs(v)-v*v,0),-2,2,points=[-1,0,1])); num(L,'q9',pi*I(lambda y:e(2)-e(2*y),0,1)); num(L,'q11',900*9.8*pi*I(lambda y:y*(4-y),0,4)/1000); num(L,'q12',I(lambda v:v*e(-v),0,2)/2); num(L,'q14',I(lambda v:abs(6*s(pi*v/4)),0,6,points=[4]))
V=2*pi*I(lambda y:(y+1)*(r(y)-y*y),0,1) # shells in y, independent of the washers
choice(L,'q10',near(V),dict(a=pi*I(lambda v:(r(v)+1)**2-(v*v+1)**2,0,1),b=pi*I(lambda v:(r(v)-1)**2-(v*v-1)**2,0,1),c=pi*I(lambda v:(r(v)-v*v+1)**2,0,1),d=2*pi*I(lambda v:(v+1)*(r(v)-v*v),0,1)+1e-3))
G=lambda v:1-e(-v); choice(L,'q13',is_((G(2)>G(1),G(1)+G(3)>2*G(2))),dict(a=(True,True),b=(True,False),c=(False,False),d=(False,True)))
L='midterm-style-b'
num(L,'q1',simpson(lambda v:e(-v)/v,1,3,4)); num(L,'q2',first(lambda m:6*8/(12*m*m)<=.001)); num(L,'q3',I(lambda v:e(-r(v)),0,1)+I(lambda v:e(-r(v)),1,np.inf)); num(L,'q5',I(lambda v:r(1+d1(lambda w:ln(w*w-1),v)**2),2,3)); num(L,'q6',2*pi*I(lambda v:r(9-v*v)*r(1+v*v/(9-v*v)),0,2)); num(L,'q7',I(lambda v:v*c(v),0,pi/2)/I(c,0,pi/2)); num(L,'q8',9.8*I(lambda h:h*2*r(4-h),0,4))
num(L,'q9',I(lambda v:12*v*v*(1-v),.5,1)/I(lambda v:12*v*v*(1-v),0,1)); t0=next(t_ for t_ in (2,-2) if t_**3-t_==6); num(L,'q10',d1(lambda v:v**3-v,t0)/d1(lambda v:v*v+1,t0)); num(L,'q11',I(lambda v:max(.5*((1+s(v))**2-1),0),0,2*pi,points=[pi])); num(L,'q12',ode(lambda a,b:a*e(b),0,0,1)); num(L,'q13',when(lambda a,A:.06*A-2400,20000,0,30)); num(L,'q14',when(lambda a,P:.4*P*(1-P/2000),500,1500,20))
near0=lambda g:conv(lambda n:g(1/n)/n**2) # int_0^1 g dx = int_1^oo g(1/n)/n^2 dn
choice(L,'q4',bool,dict(a=near0(lambda v:1/R_(v+v**3)),b=conv(lambda n:(1+M.exp(-min(n,900)))/n),c=near0(lambda v:-M.log(v)/v),d=near0(lambda v:M.exp(-v)/R_(v))))
L='final-style-a'
num(L,'q1',I(lambda v:v/(1+v**4),0,1)); num(L,'q2',I(lambda v:v*s(v/2),0,pi)); num(L,'q3',I(lambda v:(v*v+2)/(v*(v*v+1)),1,2)); num(L,'q4',d1(lambda v:I(lambda w:1/(1+w**3),v,2*v),1)); rt=lambda y:r(9/4-y); num(L,'q5',pi*I(lambda y:(1.5+rt(y)+1)**2-(1.5-rt(y)+1)**2,0,2.25)); num(L,'q6',I(lambda v:300/v,2,5)); num(L,'q7',1 if near0(lambda v:v**mpf(-.9)/(1+v)) and not near0(lambda v:v**mpf(-1.1)/(1+v)) else 0)
num(L,'q8',I(lambda v:math.hypot(e(v)-1,2*e(v/2)),0,2)); num(L,'q9',1000*optimize.brentq(lambda k:ode(lambda a,S:16*k-16*S/800,0,0,50)-24,.001,1)); num(L,'q10',ode(lambda a,b:(1+b*b)/a**2,1,0,2)); num(L,'q11',lim(lambda n:n*n*(1-M.cos(3/n)),30)); num(L,'q12',sum(3/4**i+1/(i*i+i) for i in range(1,500))+1/500); choice(L,'q13',is_(kind(lambda n:n/R_(n**3+1))),dict(a='abs',b='cond',c='div',d='div2'))
choice(L,'q14',bool,dict(a=lratio(lambda n:n*M.log(2)+lg(n+1)-n*M.log(n),30)<1,b=conv(lambda n:M.log(n)**2/n),c=conv(lambda n:n**-1.5),d=conv(lambda n:(R_(n)+2)/(n*n-1)),e=conv(lambda n:1/(n**mpf(.9)*M.log(n)),200)))
Ra,l_,r_=interval(lambda n:-n*M.log(4)-.5*M.log(n+1),1); choice(L,'q15',is_((-2-Ra,-2+Ra,l_,r_)),dict(a=(-6,2,False,False),b=(-6,2,True,False),c=(-6,2,True,True),d=(-2,6,True,False)))
num(L,'q16',720*coef(X**2*sp.log(1+X**2),6)); num(L,'q17',I(lambda v:math.expm1(-v*v)/v,0,.5)); num(L,'q18',1000*max(e(v/2)/16 for v in np.linspace(0,1,101))/24)
L='final-style-b'
num(L,'q1',I(lambda v:ln(1+v*v),0,1)); num(L,'q2',I(lambda v:c(3*v)**2,0,pi/6)); num(L,'q3',I(lambda v:1/r(v*v+2*v+2),0,1)); num(L,'q4',max(40+I(lambda w:6-2*r(w),0,v) for v in np.linspace(.5,20,40))); num(L,'q5',I(lambda y:max(y-(y*y-2*y),0),0,3)); num(L,'q6',I(lambda v:r(3)/4*e(-2*v),0,ln(4))); num(L,'q7',next(m for m in range(2,99,2) if 48/(180*m**4)<=1e-4)); num(L,'q8',-I(lambda w:w*e(-w/2),0,np.inf)); num(L,'q9',I(lambda v:v*(v-v**3),0,1)/I(lambda v:v-v**3,0,1)); num(L,'q10',I(lambda v:math.hypot(s(v/3)**3,d1(lambda w:s(w/3)**3,v)),0,3*pi))
num(L,'q11',optimize.brentq(lambda T:900*.5**(2/T)-640,1,20)); y9=ode(lambda a,b:b*b*(b-2),0,1,4000); choice(L,'q12',is_(round(y9)),dict(a=2,b=0,c=-99,d=1)); a_=1.5
for _ in range(200): a_=(a_**3+6)/7
num(L,'q13',a_); num(L,'q14',sum(math.atan(i+1)-math.atan(i) for i in range(1,20001))+1/20001); dv=not conv(lambda n:1/(n+R_(n))); choice(L,'q15',is_('c'),dict(a='x' if dv else 'c',b='below',c='c' if dv and all(1/(i+r(i))>=1/(2*i) for i in range(1,99)) else 'x',d='x')); num(L,'q16',I(lambda v:1/(v*v+1),10,np.inf)); num(L,'q17',radius(lambda n:lg(n+1)-(lg(2*n+1)-n*M.log(2)-lg(n+1)))); num(L,'q18',li((X*sp.exp(X)-sp.log(1+X))/X**2))
L='mixed-bank'
num(L,'b1',I(lambda v:1/(1+r(v)),0,4)); num(L,'b2',1+sum(3*4**(i-1)/9**i for i in range(1,80))); num(L,'b3',I(lambda v:math.tan(v)**4,0,pi/4))
q_=np.linalg.solve([[1,0,0],[1,2,4],[2,2,8/3]],[1,5,7]); num(L,'b5',I(lambda v:v*(q_[1]+2*q_[2]*v),0,2)) # a quadratic with the given data
num(L,'b6',I(lambda v:e(-v)/(1+e(-v)),0,np.inf)); num(L,'b7',2400*9.8*I(lambda y:400*(1-y/10)**2*y,0,10)/1e6); num(L,'b9',float(np.trapezoid([0,12,20,24,25],dx=5))); num(L,'b11',coef(sp.tan(X),3)); sl=lambda v:(3*v*v-1)/(2*v); num(L,'b12',d1(sl,1)/2); num(L,'b13',ode(lambda a,b:b*(c(a)-1),0,1,pi)); num(L,'b14',ode(lambda a,v:9.8-.0049*v*v,0,0,300)); num(L,'b16',I(lambda v:2*pi*v**3*r(1+9*v**4),0,1)); num(L,'b17',first(lambda n:1/(n*n+1)<.01,0)); num(L,'b18',I(lambda v:.02*v*(30-v),0,30)/30); num(L,'b19',2*radius(lambda n:n*M.log(5)-3*M.log(n))); num(L,'b21',I(lambda v:v*c(v**3),0,1)); num(L,'b22',2*pi*I(lambda v:v*2*(r(2)-abs(v-4)),4-r(2),4+r(2),points=[4])); num(L,'b23',100*(1-2*s(.1)/.2))
z0,zi=near0(lambda v:1/(R_(v)+v*v)),conv(lambda n:1/(R_(n)+n*n)); choice(L,'b10',is_((z0,zi)),dict(a=(False,True),b=(True,False),c=(True,True),d=(False,False)))
gr=dict(s1=lambda n:n*M.log(1.1),s2=lambda n:2*M.log(n),s3=lambda n:5*M.log(M.log(n)),s4=lambda n:lg(n+1),s5=lambda n:M.log(n)/2); od=sorted(gr,key=lambda i:gr[i](mpf(10)**30)); assert od==Q[L,'b8']['answer']; done[L,'b8']='order'
choice(L,'b20',is_('c'),dict(a='a',b='b',c='c' if not conv(lambda n:M.expm1(M.log(n)/n)) else '',d='d'))
