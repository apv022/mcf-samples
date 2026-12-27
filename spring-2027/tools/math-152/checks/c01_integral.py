from vlib import *
pi=math.pi
def rsum(f,a,b,N,s):
    h=(b-a)/N; return h*sum(f(a+(i+s)*h) for i in range(N))
def rich(f,a,b,s=1): # limit of right sums by Richardson-type extrapolation
    A,B=rsum(f,a,b,20000,.5),rsum(f,a,b,40000,.5); return (4*B-A)/3
L='riemann-sums'
num(L,'p1',rsum(lambda v:12/v,1,4,3,1)); num(L,'p2',rsum(lambda v:v*v-2*v,1,7,3,.5)); num(L,'p3',5*(31+24+20+18)); num(L,'p4',sum(3*i*i-4*i+2 for i in range(1,21)))
N=7; R=rsum(math.sqrt,2,5,N,1); S=lambda g,w:sum(g(i) for i in range(1,N+1))*w
choice(L,'p5',near(R),dict(a=S(lambda i:math.sqrt(3*i/N),3/N),b=S(lambda i:math.sqrt(2+5*i/N),5/N),c=S(lambda i:math.sqrt(2+3*i/N),1),d=S(lambda i:math.sqrt(2+3*i/N),3/N)))
num(L,'p6',quad(lambda v:3*v*v+2*v,0,1)); num(L,'p7',next(m for m in range(1,5000) if (math.e**2-1)*2/m<.01))
num(L,'c1',rsum(math.sqrt,0,8,4,0)); num(L,'c3',rsum(lambda v:v*v,0,3,10,1)-9); num(L,'c4',quad(lambda v:v,1,3))
f=lambda v:math.exp(-v); choice(L,'c2',lambda o:o,dict(a=rsum(f,0,2,5,1)<=quad(f,0,2)<=rsum(f,0,2,5,0),b=rsum(f,0,2,5,0)<=quad(f,0,2),c=abs(rsum(f,0,2,5,.5)-(rsum(f,0,2,5,0)+rsum(f,0,2,5,1))/2)<1e-9,d=rsum(f,0,2,5,1)>quad(f,0,2)))
L='definite-integral-def'
num(L,'p1',quad(lambda v:abs(v-2),0,5,points=[2])); num(L,'p2',2*(10+3)-5*2)
lim=rich(lambda v:math.cos(1+v),0,3); I=lambda f,a,b:quad(f,a,b)
choice(L,'p3',near(lim),dict(a=I(math.cos,0,3),b=I(math.cos,1,4),c=I(math.cos,1,3),d=I(lambda v:math.cos(1+v),1,4)))
num(L,'p4',quad(lambda v:v**3*math.cos(v)+3*math.sqrt(4-v*v),-2,2)); num(L,'p5',quad(lambda v:abs(6-2*v),0,5,points=[3]))
num(L,'c1',quad(lambda v:3-2*v,-1,4)); lim=rich(lambda v:(4+v)**3,0,2)
choice(L,'c2',near(lim),dict(a=I(lambda v:v**3,0,2),b=I(lambda v:(4+v)**3,4,6),c=I(lambda v:v**3,4,6),d=I(lambda v:v**3,2,4)))
num(L,'c3',-(12-5+2*4)); num(L,'c4',6/(1+1)*2); choice(L,'c5',abs(quad(lambda v:v*math.cos(v),-3,3))<1e-9)
L='fundamental-theorem'
num(L,'p1',quad(lambda v:6*v*v-4/v**2,1,3)); num(L,'p2',quad(lambda v:2*math.cos(v)+1/math.cos(v)**2,0,pi/3))
D=lambda F,a,h=1e-4:(F(a+h)-F(a-h))/(2*h); G=lambda X:quad(lambda v:math.sqrt(1+v*v),2,X**3); X=1.3
choice(L,'p3',near(D(G,X),1e-5),dict(a=3*X*X*math.sqrt(1+X**6),b=math.sqrt(1+X**6),c=3*X*X*math.sqrt(1+X*X),d=math.sqrt(1+X**6)-5**.5))
num(L,'p4',D(lambda X:quad(lambda v:math.exp(v*v/4),X,3),2)); num(L,'p5',max(12*v-v**3 for v in np.linspace(0,6,60001))); num(L,'p7',D(lambda X:quad(lambda v:math.sqrt(5+v),4,X),4))
choice(L,'p6',lambda sing:not sing,dict(a=False,b=0<2<3,c=0<pi/2<pi,d=False))
num(L,'c1',quad(lambda v:4/(1+v*v)-math.exp(v),0,1)); G=lambda X:quad(lambda v:v**4,math.cos(X),5); X=.7;cx,sx=math.cos(X),math.sin(X)
choice(L,'c2',near(D(G,X),1e-5),dict(a=-cx**4,b=-sx*cx**4,c=625-cx**4,d=sx*cx**4)); num(L,'c3',D(lambda v:v**1.5+3*v,4)); num(L,'c4',quad(lambda v:abs(v*v-1),0,3,points=[1]))
L='net-change'
choice(L,'p1',anti((x-1)**2/x),dict(a=(x-1)**3/(3*sp.log(x)),b=x**2/2-2*x+sp.log(x),c=1-1/x**2,d=x**2/2-2+sp.log(x)))
num(L,'p2',1+quad(lambda v:6*math.sin(2*v),0,pi/2)); vv=lambda T:30+quad(lambda s:-6+.6*s,0,T)
num(L,'p3',min(np.roots([.3,-6,30]).real)); num(L,'p4',quad(lambda v:30-6*v+.3*v*v,0,10)); num(L,'p5',quad(lambda v:abs(v*v-4*v+3),0,4,points=[1,3])); num(L,'p7',5+quad(lambda v:3+math.cos(pi*v/6),0,3))
choice(L,'c1',anti(5/(x**2+9)),dict(a=sp.Rational(5,3)*sp.atan(x/3),b=5*sp.log(x**2+9),c=5*sp.atan(x/3),d=sp.Rational(5,9)*sp.atan(x/9)))
num(L,'c2',1500+quad(lambda v:120*math.exp(.3*v)-200,0,5)); num(L,'c3',quad(lambda v:abs(4-2*v),0,5,points=[2])-quad(lambda v:4-2*v,0,5)); num(L,'c4',quad(lambda v:3+6/(v+1),0,2))
L='substitution'; E=sp.exp
choice(L,'p1',anti(x**2*E(-x**3)),dict(a=-3*E(-x**3),b=x**3/3*E(-x**3),c=E(-x**3)/3,d=-E(-x**3)/3))
num(L,'p2',quad(lambda v:v*math.sqrt(2*v*v+1),0,2)); num(L,'p4',quad(lambda v:math.log(v)**3/v,1,math.e**2)); num(L,'p5',quad(math.tan,0,pi/4))
def rel(F,f): return all(abs(float(sp.diff(F,x).subs(x,p))/float(f.subs(x,p))-1)<1e-9 for p in (.3,.7,1.1))
choice(L,'p6',lambda F:rel(F,x*(x+3)**10),dict(a=x**2/2*(x+3)**11/11,b=(x+3)**12/12,c=(x+3)**12/12-3*(x+3)**11/11,d=x*(x+3)**11/11))
num(L,'p7',quad(lambda v:1/(v*v+2*v+5),-1,1)); num(L,'p8',quad(lambda v:v*2.5*1,0,2)*1) # f = 30/12 constant has the stated integral
choice(L,'c1',anti((x+1)/(x**2+2*x+7)),dict(a=sp.log(x**2+2*x+7),b=sp.log(x**2+2*x+7)/2,c=sp.atan(x**2+2*x+7)/2,d=-1/(2*(x**2+2*x+7)**2)))
num(L,'c2',quad(lambda v:math.cos(v)/(1+math.sin(v))**2,0,pi/2)); num(L,'c3',quad(lambda v:v/math.sqrt(v+1),0,3)); num(L,'c5',quad(lambda v:v/math.cos(v*v)**2,0,math.sqrt(pi)/2))
L='definite-integral-review'
num(L,'q1',4*3600*(52+86+64)/1e6); num(L,'q2',quad(math.sqrt,0,1)); num(L,'q3',D(lambda X:quad(lambda v:1/(1+math.exp(v)),math.log(X),X),2)); num(L,'q4',quad(lambda v:(1+v**.5)**2/v**.5,1,4))
num(L,'q6',quad(lambda v:abs(v*v-5*v+4),0,6,points=[1,4])); num(L,'q7',quad(lambda v:(v*v*math.sin(v)+math.cos(v))/(1+math.sin(v)**2),-pi/2,pi/2))
g=lambda v:math.exp(v)-2
choice(L,'q8',lambda ok:not ok,dict(a=abs(I(g,0,2)-I(lambda v:g(2-v),0,2))<1e-9,b=abs(I(g,0,2)-2*I(lambda v:g(2*v),0,1))<1e-9,c=abs(I(g,0,2))<=I(lambda v:abs(g(v)),0,2),d=abs(I(lambda v:g(v)**2,0,2)-I(g,0,2)**2)<1e-9))
num(L,'q9',quad(lambda v:v**3/(1+v*v),0,1)); num(L,'q10',optimize.brentq(lambda T:quad(lambda v:12*math.exp(-.4*v),0,T)-24,.1,20)); num(L,'q11',optimize.brentq(lambda K:quad(lambda v:6*v-v*v,0,K),5,15))
choice(L,'q12',anti(1/(x*sp.sqrt(1+sp.log(x))),(1.2,2,3)),dict(a=2*sp.sqrt(1+sp.log(x)),b=sp.log(sp.sqrt(1+sp.log(x))),c=sp.sqrt(1+sp.log(x))/2,d=sp.log(x)/sp.sqrt(1+sp.log(x))))
