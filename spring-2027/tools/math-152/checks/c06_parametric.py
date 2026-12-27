from vlib import *
pi=math.pi; I=quad; s,c,e,L_,r=math.sin,math.cos,math.exp,math.log,math.sqrt
def d(f,a,h=1e-5): return (f(a+h)-f(a-h))/(2*h)
def slope(X,Y,a): return d(Y,a)/d(X,a)
def plen(X,Y,a,b,n=40000): q=np.linspace(a,b,n+1); return float(np.sum(np.hypot(np.diff([X(v) for v in q]),np.diff([Y(v) for v in q]))))
def shoelace(X,Y,a,b,n=40000): q=np.linspace(a,b,n+1); x_,y_=np.array([X(v) for v in q]),np.array([Y(v) for v in q]); return abs(float(np.sum(x_[:-1]*y_[1:]-x_[1:]*y_[:-1]))/2)
def pol(R): return (lambda v:R(v)*c(v)),(lambda v:R(v)*s(v))
L='parametric-slopes'
num(L,'p2',slope(lambda v:v*v+v,lambda v:v**3+2*v,1)); num(L,'p3',max(w**3-12*w for w in np.roots([3,0,-12]))); num(L,'p5',math.hypot(12,16-9.8*2))
Y=sp.symbols('Y'); 
def sec(X,Yy,at): m=sp.diff(Yy,t)/sp.diff(X,t); return (sp.diff(m,t)/sp.diff(X,t)).subs(t,at)
num(L,'p4',sec(t**2,t**3+t,1)); num(L,'p6',0+slope(e,lambda v:v*e(-v),0)*(4-1)); num(L,'c1',slope(lambda v:2*c(v),lambda v:s(2*v),pi/6))
P=lambda X,Yy:[(X(v),Yy(v)) for v in (0,.5,1)]; choice(L,'c2',lambda p:p==[(1,4),(3,1),(5,-2)],dict(a=P(lambda v:1+5*v,lambda v:4-2*v),b=P(lambda v:5-4*v,lambda v:-2+6*v),c=P(lambda v:1+4*v,lambda v:4+6*v),d=P(lambda v:1+4*v,lambda v:4-6*v)))
num(L,'c3',min(w**3-3*w*w for w in np.roots([3,-6,0]))); choice(L,'c4',same(sec(t**3,t**2,t),var=t),dict(a=1/(3*t),b=-2/(9*t**4),c=-2/(3*t**2),d=2/(3*t)))
f=lambda v:(3*c(v),2*s(v)); choice(L,'p1',lambda o:o,dict(a=False,b=False,c=f(0)[0]>0>f(pi)[0] and f(1)[1]>0,d=f(0)[0]<0))
L='parametric-area-length'
num(L,'p1',plen(lambda v:3*v*v,lambda v:2*v**3,0,r(3))); num(L,'p2',shoelace(lambda v:5*c(v),lambda v:3*s(v),0,2*pi)); num(L,'p3',plen(lambda v:c(v)**2,lambda v:s(v)**2,0,pi)); num(L,'p4',plen(lambda v:c(v)+v*s(v),lambda v:s(v)-v*c(v),0,pi)); num(L,'p5',plen(lambda v:c(v)**3,lambda v:s(v)**3,0,2*pi)); num(L,'p6',shoelace(lambda v:c(v)**3,lambda v:s(v)**3,0,2*pi))
num(L,'c1',plen(lambda v:v**3,lambda v:1.5*v*v,0,1)); num(L,'c2',shoelace(lambda v:3-v*v,lambda v:3*v-v**3,-r(3),r(3))); num(L,'c3',max(math.hypot(20*(1-c(v)),20*s(v)) for v in np.linspace(0,2*pi,2001)))
# c4: test the integrals on a quarter turn scaled, where only the true speed works
sp_=lambda v:math.hypot(d(lambda w:4*c(w),v),d(s,v)); choice(L,'c4',lambda o:o,dict(a=abs(sp_(.4)-r(16*s(.4)**2+c(.4)**2))<1e-6,b=abs(sp_(.4)-r(4*s(.4)**2+c(.4)**2))<1e-6,c=False,d=abs(plen(lambda v:4*c(v),s,0,pi)-plen(lambda v:4*c(v),s,0,2*pi))<1e-6))
assert abs(plen(lambda v:4*c(v),s,0,2*pi)-17.16)<.01
L='polar-coordinates'
num(L,'p1',math.atan2(2*r(3),-2)); num(L,'p3',shoelace(*pol(lambda v:3+2*c(v)),0,2*pi)); num(L,'p4',shoelace(*pol(lambda v:2*c(2*v)),-pi/4,pi/4)); num(L,'p5',plen(*pol(lambda v:e(v/2)),0,2*pi)); num(L,'p6',slope(*pol(lambda v:1+s(v)),0))
X,Yp=pol(lambda v:6*s(v)); on=lambda h,k_,R:all(abs(math.hypot(X(v)-h,Yp(v)-k_)-R)<1e-9 for v in (.3,1,2)); choice(L,'p2',lambda o:o,dict(a=on(0,0,6),b=on(3,0,3),c=abs(Yp(1)-6)<1e-9,d=on(0,3,3)))
num(L,'c1',shoelace(*pol(lambda v:2+s(v)),0,2*pi)); num(L,'c2',I(lambda v:max(0,(36*c(v)**2-9))/2,-pi/2,pi/2,points=[-pi/3,pi/3])); choice(L,'c3',lambda o:o,dict(a=abs(shoelace(*pol(lambda v:4*s(v)),0,pi)-4*pi)<1e-4,b=False,c=False,d=False)); num(L,'c4',plen(*pol(lambda v:3*(1+c(v))),0,2*pi))
L='parametric-review'
num(L,'q1',slope(lambda v:v*v-1,lambda v:v**3-9*v,3)); num(L,'q2',plen(lambda v:v*v/2,lambda v:(2*v+1)**1.5/3,0,4)); num(L,'q4',I(lambda v:2*r(v),1,9)); num(L,'q5',shoelace(*pol(lambda v:2*(1+s(v))),0,2*pi)); num(L,'q6',I(lambda v:min(2,4*c(v))**2/2,-pi/2,pi/2,points=[-pi/3,pi/3]))
num(L,'q7',optimize.brentq(lambda v:s(v)-1+c(v),.5,3)); choice(L,'q8',lambda o:o[0]==8 and abs(o[1]-I(lambda v:12.5*s(4*v)**2,0,2*pi))<1e-6,dict(a=(4,25*pi/4),b=(8,25*pi/4),c=(8,25*pi/2),d=(8,25*pi))); num(L,'q9',min(math.hypot(2*v-4,3) for v in np.linspace(0,9,9001))); num(L,'q10',plen(*pol(lambda v:v*v),0,r(5)))
