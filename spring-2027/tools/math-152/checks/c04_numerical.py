from vlib import *
import warnings; warnings.filterwarnings('ignore')
pi=math.pi; I=quad; s,c,e,L_,r=math.sin,math.cos,math.exp,math.log,math.sqrt; inf=np.inf
def T(y,h): return h*(sum(y)-(y[0]+y[-1])/2)
def S(y,h): assert len(y)%2; return h/3*sum(v*(1 if i in (0,len(y)-1) else 4 if i%2 else 2) for i,v in enumerate(y))
def g(f,a,b,n): return [f(a+(b-a)*i/n) for i in range(n+1)]
def Tn(f,a,b,n): return T(g(f,a,b,n),(b-a)/n)
def Sn(f,a,b,n): return S(g(f,a,b,n),(b-a)/n)
def Mn(f,a,b,n): h=(b-a)/n; return h*sum(f(a+(i+.5)*h) for i in range(n))
def first(ok,even=False): return next(m for m in range(2 if even else 1,10**5,2 if even else 1) if ok(m))
L='numerical-rules'
num(L,'p1',Tn(lambda v:c(v*v),0,1,4)); num(L,'p2',Sn(lambda v:c(v*v),0,1,4)); num(L,'p3',Mn(L_,1,3,4)); num(L,'p4',(2*5.504+5.480)/3); num(L,'p6',S([0,8,14,18,21,23,24],5))
f=lambda v:e(-v); A=dict(L=T(g(f,0,2,4),.5)+.25*(f(0)-f(2)),R=Tn(f,0,2,4)-.25*(f(0)-f(2)),M=Mn(f,0,2,4),T=Tn(f,0,2,4),I=I(f,0,2)); o=''.join(sorted(A,key=A.get))
choice(L,'p5',lambda z:z==o,dict(a='LTIMR',b='RMITL',c='RTIML',d='LMITR')); num(L,'c1',Sn(lambda v:e(1/v),1,3,4)); num(L,'c2',Tn(lambda v:1/(1+v**4),0,2,4)); choice(L,'c4',abs(Sn(lambda v:5*v*v-3*v+1,0,2,2)-I(lambda v:5*v*v-3*v+1,0,2))<1e-9)
L='error-bounds'
num(L,'p1',max(abs(12*v*v-12) for v in np.linspace(0,2,2001))); num(L,'p2',36*8/(12*400)); num(L,'p3',first(lambda m:e(2)*8/(24*m*m)<=.001)); num(L,'p4',first(lambda m:pi**5/(180*m**4)<=1e-5,True)); choice(L,'p5',lambda z:z==(9,81),dict(a=(3,3),b=(9,27),c=(9,81),d=(12,180)))
num(L,'c1',first(lambda m:2/(12*m*m)<=.0005)); num(L,'c2',16/(180*256)*1e4); num(L,'c4',7.214+4*27/(24*225)); assert abs(Tn(L_,1,3,82)-I(L_,1,3))<1e-4
L='improper-infinite'
num(L,'p1',I(lambda v:v**-3,2,inf)); choice(L,'p2',lambda p:p,dict(a=1.01>1,b=2/3>1,c=1.5>1,d=True,e=False)); num(L,'p3',I(lambda v:v**-2,1,inf)); num(L,'p4',I(lambda v:e(v)/(1+e(2*v)),-inf,0)); num(L,'p5',pi*I(lambda v:v**-2,1,inf)); num(L,'p6',9.8*6.37)
num(L,'c1',I(lambda v:5*v*e(-v*v),0,inf)); choice(L,'c2',I(lambda v:2*v/(1+v*v),0,1e6)<5); num(L,'c3',I(lambda v:4/(v*v-4),3,inf)); num(L,'c4',1/I(lambda v:v**-2.5,1,inf))
L='improper-comparison'
num(L,'p1',I(lambda v:v**-.5,0,9)); num(L,'p2',I(L_,0,1)); num(L,'p3',I(lambda v:v/r(4-v*v),0,2)); choice(L,'p4',lambda p:p,dict(a=.9<1,b=1.1<1,c=2<1,d=3>1,e=1<1)); num(L,'p6',I(lambda v:v**(-1/3),0,8)-I(lambda v:v**(-1/3),0,1))
num(L,'c1',I(lambda v:(5-v)**-.5,1,5)); rt=lambda p:(3*1e8+1)/r(1e40-1e8)*1e8**p; choice(L,'c2',lambda o:(.01<rt(o[0])<100) and o[1]==(o[0]>1),dict(a=(1.5,True),b=(2.5,True),c=(4,True),d=(.5,False))); num(L,'c4',I(lambda v:v**-.75,0,4)); choice(L,'c5',False)
L='project-reservoir'; A=[0,1.8,4.1,6.9,9.6,12.8,15.5,18.9,21.6]
num(L,'k1',T(A,1)); num(L,'k2',S(A,1)); num(L,'k3',S([A[i]/(.9*r(i)) for i in range(2,9)],1)*1e4/86400); num(L,'k4',4.1e4/.9*I(lambda v:v**-.5,0,2)/86400)
L='numerical-improper-review'
num(L,'q1',Sn(lambda v:s(v)/v if v else 1,0,pi,4)); num(L,'q2',first(lambda m:32/(180*m**4)<=1e-6,True)); num(L,'q3',I(lambda v:v*v*e(-v),0,inf)); num(L,'q5',I(lambda v:L_(v)/v**3,1,inf)); num(L,'q6',S([2,2.6,3.8,4.1,3.6],1)/4); num(L,'q8',I(lambda v:1/(v*v+6*v+10),0,inf)); num(L,'q9',2*I(lambda v:2/r(2-v*v),0,1)); num(L,'q11',first(lambda m:.5*27/(12*m*m)<=.01))
L0,R0=12.10,12.60; T0=(L0+R0)/2; M0=12.41; choice(L,'q7',near(0),dict(a=abs(L0-12.10)+abs(T0-12.41),b=abs(T0-12.35)+abs(M0-12.41),c=1,d=1))
choice(L,'q4',lambda p:p,dict(a=2>1,b=False,c=2>1,d=False,e=.5<1))
