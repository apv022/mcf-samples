from vlib import *
pi=math.pi; I=quad; s,c,e,L_,r=math.sin,math.cos,math.exp,math.log,math.sqrt; inf=np.inf; G=9800
def der(f,a,h=1e-6): return (f(a+h)-f(a-h))/(2*h)
def poly(f,a,b,n=20000): # length of an inscribed polygon: independent of the ds formula
    X=np.linspace(a,b,n+1); Y=np.array([f(v) for v in X]); return float(np.sum(np.hypot(np.diff(X),np.diff(Y))))
def surf(f,a,b,rad,n=20000): # frustum bands
    X=np.linspace(a,b,n+1); Y=np.array([f(v) for v in X]); R=Y if rad=='y' else X; return float(np.sum(pi*(R[1:]+R[:-1])*np.hypot(np.diff(X),np.diff(Y))))
L='arc-length'
num(L,'p1',poly(lambda v:L_(c(v)),0,pi/4)); f=lambda v:e(2*v); choice(L,'p2',near(poly(f,0,1),1e-5),dict(a=I(lambda v:r(1+2*e(4*v)),0,1),b=I(lambda v:r(1+e(4*v)),0,1),c=I(lambda v:r(1+4*e(4*v)),0,1),d=I(lambda v:1+2*e(2*v),0,1)))
num(L,'p3',poly(lambda v:v**4/8+1/(4*v*v),1,2)); num(L,'p4',poly(lambda v:2/3*(v-1)**1.5,1,9)); h=pi/4; F=[r(1+c(i*h)**2) for i in range(5)]; num(L,'p5',h/3*(F[0]+4*F[1]+2*F[2]+4*F[3]+F[4])); num(L,'p6',poly(lambda v:(1-v**(2/3))**1.5 if v<1 else 0,1/8,1))
num(L,'c1',poly(lambda v:(v*v+2)**1.5/3,0,3)); num(L,'c2',poly(math.cosh,0,L_(2))); num(L,'c3',poly(lambda v:2*v**1.5,0,1)); choice(L,'c4',lambda o:o,dict(a=12.4<math.hypot(5,12),b=12.4>=13,c=False,d=False))
L='surface-area'
num(L,'p1',surf(lambda v:3*v,0,2,'y')); num(L,'p2',surf(r,1,4,'y')); ds=lambda v:r(1+1/v**2); choice(L,'p3',near(surf(L_,1,3,'x'),1e-5),dict(a=I(lambda v:2*pi*L_(v)*ds(v),1,3),b=I(lambda v:pi*v*v*ds(v),1,3),c=I(lambda v:2*pi*v*ds(v),1e-12,L_(3)),d=I(lambda v:2*pi*v*ds(v),1,3)))
num(L,'p4',surf(lambda v:v*v/4,0,1,'x')); num(L,'p5',surf(lambda v:r(36-v*v),1,4,'y')); num(L,'c1',surf(lambda v:v**3/3,0,1,'y')); num(L,'c2',surf(lambda v:v*v/4-L_(v)/2,1,2,'x')); z=lambda a:surf(lambda v:r(max(0,1-v*v)),a,a+.1,'y',200000); choice(L,'c3',abs(z(0)-z(.9))<1e-3)
def cen(f,g,a,b): A=I(lambda v:f(v)-g(v),a,b); return A,I(lambda v:v*(f(v)-g(v)),a,b)/A,I(lambda v:(f(v)**2-g(v)**2)/2,a,b)/A
O=lambda v:0
L='centres-of-mass'
num(L,'p1',(3*-2+5+12)/10); A=cen(lambda v:v*v,O,0,2); num(L,'p2',A[1]); num(L,'p3',A[2]); num(L,'p4',I(lambda v:v*(1+v*v),0,3)/I(lambda v:1+v*v,0,3)); A=cen(lambda v:3-v/2,O,0,6); choice(L,'p5',lambda p:abs(p[0]-A[1])+abs(p[1]-A[2])<1e-9,dict(a=(3,1.5),b=(2,1),c=(2,1.5),d=(1.5,.75))); num(L,'p6',2*pi*I(lambda v:(v+2)*(v-v*v),0,1))
num(L,'c1',cen(s,O,0,pi)[2]); num(L,'c2',cen(e,O,0,1)[1]); num(L,'c3',(32-3*pi)/(16-pi)); choice(L,'c4',False)
L='hydrostatic-force'
num(L,'p1',G*2*.8**2/2); num(L,'p2',I(lambda v:G*v*4*(1-v/3),0,3)/1e3); T=G*(1+2)*9 # centroid of point-up triangle at 2/3 height below apex
choice(L,'p3',near(T),dict(a=I(lambda v:G*v*2*(v-1),1,4),b=I(lambda v:G*v*2*v,0,3),c=I(lambda v:G*v*2*(4-v),1,4),d=I(lambda v:G*v*6,1,4))); num(L,'p4',I(lambda v:G*v*2*r(4-v*v),0,2)/1e3)
num(L,'c1',I(lambda v:G*v*(30-v),0,10)/1e6); num(L,'c2',I(lambda v:G*(4+v)*2*r(.09-v*v),-.3,.3)/1e3); choice(L,'c3',near(36/4),dict(a=3,b=6,c=27,d=9))
L='probability-densities'
num(L,'p1',1/I(lambda v:v*v,0,3)); num(L,'p2',I(lambda v:v*v/9,1,2)); num(L,'p3',I(lambda v:v**3/9,0,3)); num(L,'p4',I(lambda v:e(-v/4)/4,6,inf)); choice(L,'p5',lambda o:o,dict(a=min(c(v) for v in np.linspace(0,pi,50))>=0,b=False,c=abs(5*.2-1)<1e-9,d=abs(.5-1)<1e-9))
num(L,'c1',I(lambda v:2/v**2,1,inf)); num(L,'c2',optimize.brentq(lambda T:I(lambda v:e(-v/1000)/1000,0,T)-.1,1,1000)); num(L,'c3',I(lambda v:.75*(1-v*v),.5,1))
L='further-applications-review'
num(L,'q1',poly(lambda v:v*v/2-L_(v)/4,1,math.e)); A=cen(lambda v:1/v,O,1,2); num(L,'q2',A[1]); num(L,'q3',A[2]); num(L,'q4',I(lambda v:G*v*2*(1-v/1.5),0,1.5)/1e3); num(L,'q5',I(lambda v:2*pi*e(-v)*r(1+e(-2*v)),0,inf)); num(L,'q6',2*pi*I(lambda v:v*(4-v),1,4)); num(L,'q8',optimize.brentq(lambda T:I(lambda v:2*v,0,T)-.5,.1,1)); num(L,'q9',poly(lambda v:I(lambda q:r(q*q+2*q),0,v),0,3,300)); num(L,'q10',I(lambda v:3*e(-3*v),0,1))
