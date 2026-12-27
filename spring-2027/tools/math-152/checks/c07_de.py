from vlib import *
from scipy.integrate import solve_ivp
pi=math.pi; I=quad; s,c,e,L_,r=math.sin,math.cos,math.exp,math.log,math.sqrt
def ode(F,x0,y0,x1): return float(solve_ivp(lambda a,b:[F(a,b[0])],(x0,x1),[y0],rtol=1e-10,atol=1e-12).y[0,-1]) # numerical solution, independent of the algebra
def when(F,y0,target,hi): return optimize.brentq(lambda T_:ode(F,0,y0,T_)-target,1e-6,hi,xtol=1e-9)
def euler(F,x0,y0,h,m):
    for _ in range(m): y0+=h*F(x0,y0); x0+=h
    return y0
L='modelling-rates'
Y=sp.exp(-2*x),sp.sin(4*x),3*sp.sin(2*x),4*x; choice(L,'p2',lambda y:same(0)(sp.diff(y,x,2)+4*y),dict(zip('abcd',Y)))
num(L,'p3',max(np.roots([1,-1,-6]))); g=lambda y:y*(3-y)*(y+1); choice(L,'p4',lambda y:abs(g(y))<1e-12 and g(y-.01)>0>g(y+.01),dict(a=-1,b=0,c=1,d=3)); num(L,'p5',euler(lambda a,b:a+b*b,0,1,.1,2)); num(L,'p6',ode(lambda a,v:9.8-.2*v,0,0,200))
num(L,'c1',euler(lambda a,b:2*a*b,1,1,.1,3)); num(L,'c2',ode(lambda a,b:(3*a*a-b)/a,1,5,2)); choice(L,'c3',lambda F:F(20.)==0 and F(50.)<0 and F(5.)>0,dict(a=lambda T_:.1*(T_-20),b=lambda T_:-.1*(T_-20),c=lambda T_:-.1*T_+20,d=lambda T_:-.1*(20-T_)))
assert abs(ode(lambda a,b:a-b,0,1,1)-2/math.e)<1e-7 and abs(euler(lambda a,b:a-b,0,1,.25,4)-.6328125)<1e-12
L='separable-equations'
num(L,'p1',ode(lambda a,b:6*a*a*b,0,2,1)); num(L,'p3',ode(lambda a,b:e(a-b),0,L_(2),1)); num(L,'p4',I(lambda y:1/(1+y*y),1,np.inf)); num(L,'p5',ode(lambda a,b:a/b,0,-2,3)); k_=(6-2*r(4))/20; num(L,'p6',2*r(9)/k_)
num(L,'c1',ode(lambda a,b:b*c(a),0,3,pi/2)); num(L,'c2',ode(lambda a,b:b*b/a,1,1,r(math.e))); num(L,'c4',ode(lambda a,b:2*a*r(b),0,9,2)); choice(L,'c3',lambda v:v==2,dict(a=0,b=None,c=2,d='none'))
def sepable(f): # F separable iff F*F_xy = F_x*F_y
    y=sp.symbols('y'); f=f(x,y); return sp.simplify(f*sp.diff(f,x,y)-sp.diff(f,x)*sp.diff(f,y))==0
choice(L,'p2',sepable,dict(a=lambda x,y:sp.exp(x+y),b=lambda x,y:x+x*y,c=lambda x,y:x-y,d=lambda x,y:sp.sin(x*y),e=lambda x,y:(y**2+1)/x))
L='growth-decay'
num(L,'p1',L_(2)/3.5); num(L,'p2',optimize.brentq(lambda H:.5**(10/H)-.85,1,500)); cool=lambda k,Ts:(lambda a,T_:-k*(T_-Ts)); k1=optimize.brentq(lambda k:ode(cool(k,22),0,4,15)-10,.001,1); num(L,'p3',ode(cool(k1,22),0,4,40))
k1=optimize.brentq(lambda k:ode(cool(k,18),0,31,1)-29,.001,2); num(L,'p4',when(cool(k1,18),37,31,10)); num(L,'p5',L_(.01)/L_(.7)); choice(L,'p6',lambda f:all(abs(f(i)-v)<1e-6 for i,v in enumerate((80,56,39.2))),dict(a=lambda q:80-24*q,b=lambda q:80*e(L_(.7)*q),c=lambda q:80*e(-.7*q),d=lambda q:80*e(-.3*q)))
num(L,'c1',optimize.brentq(lambda H:.5**(12/H)-.3,1,50)); num(L,'c2',1000/((4000/1000)**(1/2))); num(L,'c3',ode(lambda a,v:9.8-.25*v,0,0,4)); k1=L_(60/45)/5; tm=when(cool(k1,20),80,50,60); choice(L,'c4',lambda o:o,dict(a=abs(tm-10)<.01,b=tm<9.99,c=False,d=abs(tm-12)<.1))
L='mixing-problems'
num(L,'p1',ode(lambda a,S:.25*6-6*S/300,0,0,50)); num(L,'p3',ode(lambda a,S:.5-5*S/250,0,10,60)); num(L,'p4',when(lambda a,S:20-.4*S,0,45,30)); num(L,'p5',when(lambda a,S:.8-8*S/500,20,30,200)); num(L,'c1',when(lambda a,S:-4e4*S/2e6,1,.05,500)); num(L,'c2',when(lambda a,S:.2-10*S/500,25,12,500)); num(L,'c3',.05*4-6/100*4)
lim=lambda q:.1*100; choice(L,'c4',lambda v:v==(1,2),dict(a=(2,2),b=(1,2),c=(1,1),d=(.5,2)))
F=lambda c_,q,V:(lambda S:c_*q-S*q/V); choice(L,'p2',lambda p:abs(p[0](20)-F(.1,8,500)(20))+abs(p[0](7)-F(.1,8,500)(7))<1e-9 and p[1]==20,dict(a=(lambda S:.1-8*S/500,20),b=(lambda S:.8-8*S,20),c=(lambda S:.8-8*S/500,.04),d=(lambda S:.8-8*S/500,20)))
L='logistic-growth'; lg=lambda k,M:(lambda a,P:k*P*(1-P/M))
num(L,'p1',ode(lambda a,P:.12*P-.0003*P*P,0,10,400)); num(L,'p2',ode(lg(.3,1200),0,150,10)); num(L,'p3',when(lg(.3,1200),150,600,30)); num(L,'p5',max(.4*P*(1-P/5000) for P in range(0,5001))); num(L,'p6',ode(lambda a,P:.5*P*(1-P/800)-75,0,700,200))
num(L,'c1',max(.6*P-.002*P*P for P in range(0,301))); num(L,'c2',when(lg(.6,300),60,240,30)); choice(L,'c3',abs(when(lg(1,1),.25,.5,9)-when(lg(1,1),.5,.75,9))<1e-6)
L='project-cooling'; D=[82.0,66.2,55.4,48.1,42.5,38.3,35.2]; k1=L_((D[0]-21)/(D[6]-21))/60
num(L,'k1',k1); num(L,'k2',21+61*e(-20*k1)); num(L,'k3',L_((D[0]-21)/(D[1]-21))/10); num(L,'k4',L_((D[5]-21)/(D[6]-21))/10)
ki=[L_((D[i]-21)/(D[i+1]-21))/10 for i in range(6)]; m,b=np.polyfit([(D[i]+D[i+1])/2-21 for i in range(6)],ki,1); assert abs(b-.016)<.002 and abs(m-.0003)<.00006 and all(ki[i]>ki[i+1] for i in range(5))
L='de-review'
num(L,'q1',ode(lambda a,b:b*L_(a)/a,1,2,math.e**2)); num(L,'q2',400*.5**(10/6)); num(L,'q4',ode(lambda a,b:a*b/(1+a*a),0,3,r(3))); num(L,'q5',ode(lambda a,S:.06*20-20*S/1200,0,48,60)/12); num(L,'q6',euler(lambda a,b:1-2*a*b,0,0,.5,2)); num(L,'q7',ode(lg(.25,900),0,90,8))
k1=L_(155/90)/10; num(L,'q8',when(cool(k1,20),175,30,200)); g=lambda y:(y-1)*(4-y); choice(L,'q9',lambda o:o,dict(a=g(3.9)>0>g(4.1),b=g(2)>0,c=max(np.linspace(1,4,3001),key=g).round(3)==2.5,d=g(.5)>0,e=g(6)<0)); num(L,'q10',r((4+4)/4)); num(L,'q11',when(lambda a,A:.04*A+3000,0,60000,60))
