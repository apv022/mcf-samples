from vlib import *
pi=math.pi; I=quad; G=9800; r=math.sqrt
L='area-between-curves'
num(L,'p1',I(lambda v:max(0,4*v-v*v-v),0,3)); T=I(lambda v:r(v)-v/2,0,4)
choice(L,'p2',near(T),dict(a=I(lambda v:v*v-2*v,0,2),b=I(lambda v:2*v-v*v,0,4),c=I(lambda v:2*v-v*v,0,2),d=I(lambda v:r(v)-v/2,0,2)))
num(L,'p3',I(lambda v:2*math.sinh(v),0,math.log(3))); num(L,'p4',I(lambda v:abs(v**3-4*v),-2,2,points=[0])); num(L,'p5',I(lambda v:6*r(v)-2*v,0,9))
num(L,'p6',optimize.brentq(lambda m:I(lambda v:6*v-v*v-m*v,0,6-m)-18,0,5)); num(L,'c1',I(lambda v:v-1/v,1,3)); num(L,'c2',I(lambda v:8-2*v*v,-2,2)); num(L,'c3',I(lambda v:abs(math.sin(v)-math.sin(2*v)),0,pi,points=[pi/3]))
choice(L,'c4',near(3+abs(-4-3)),dict(a=4,b=7,c=1,d=10))
L='volumes-slicing'
num(L,'p1',I(lambda v:pi*math.exp(2*v),0,1)); T=2*pi*I(lambda y:(5-y)*(r(y)-y/2),0,4) # shells in y as the independent route
choice(L,'p2',near(T),dict(a=pi*I(lambda v:(5-v*v)**2-(5-2*v)**2,0,2),b=pi*I(lambda v:-(5-v*v)**2+(5-2*v)**2,0,2),c=pi*I(lambda v:4*v*v-v**4,0,2),d=pi*I(lambda v:(2*v-v*v)**2,0,2)))
num(L,'p3',I(lambda v:pi/8*(4-v*v)**2,-2,2)); num(L,'p4',2*pi*I(lambda v:v*(4-v*v),0,2)); num(L,'p5',pi*16*(30-4)/3); num(L,'p6',25*12/3); num(L,'p7',2*pi*I(lambda v:v*2*r(25-v*v),3,5))
num(L,'c1',2*pi*I(lambda y:y*(2*y-y*y),0,2)); num(L,'c2',2*pi*I(lambda v:(2-v)*v**3,0,2)); num(L,'c3',I(lambda v:(6-2*v)**2,0,3))
choice(L,'c4',lambda o:o,dict(a=abs((3-1)**2-(9-1))<1e-9,b=(3-1)**2>9-1,c=all((R-q)**2<R*R-q*q for R in (1,2,3) for q in (.1,.5,.9)),d=False))
L='cylindrical-shells'
num(L,'p1',2*pi*I(lambda v:v/(1+v*v),0,2)); T=pi*I(lambda y:(5-r(y))**2-4,0,9)
choice(L,'p2',near(T),dict(a=2*pi*I(lambda v:v**3,0,3),b=2*pi*I(lambda v:(5-v)*v*v,0,3),c=2*pi*I(lambda v:(5-v*v)*v,0,3),d=pi*I(lambda v:(5-v)**2*v*v,0,3)))
num(L,'p3',T); num(L,'p4',2*pi*I(lambda v:v*(3*v-v*v),0,3)); num(L,'p5',pi*I(lambda v:v,0,9)); num(L,'c1',2*pi*I(lambda v:v*math.exp(v*v),0,1)); num(L,'c2',pi*I(lambda y:y**(2/3),0,8)); num(L,'c3',2*pi*I(lambda v:v*(9-(v-5)**2),2,8))
match(L,'p6',{'m1':'s2','m2':'s1','m3':'s3','m4':'s4'}); choice(L,'c4',near(abs(2.5+2)),dict(a=.5,b=2.5,c=-.5,d=4.5))
L='work'; g=9.8
num(L,'p1',I(lambda v:25*2/.25*v,.5,.8)); num(L,'p2',g*1.5*(30*10+10*5)) # lower 30 m rise 10 m, top 10 m rise 5 m on average
num(L,'p3',I(lambda y:g*(22-5*y/25),0,25)); num(L,'p4',G*pi*2.25*4*2/1e3); choice(L,'p5',near(5-1.0),dict(a=2.,b=6.,c=4.,d=7.)); num(L,'p6',I(lambda y:G*5*2*y/1.5*(1.5-y),0,1.5)/1e3); num(L,'p7',I(lambda v:12/(1+v)**2,0,3))
num(L,'c1',I(lambda v:15/.05*v,.05,.10)); num(L,'c2',I(lambda y:G*pi*(4-y*y)*y,0,2)/1e3); num(L,'c3',(100*20+3*40*20+3*20*10)*g/1e3)
T=I(lambda y:G*pi*(2*y/5)**2*(5-y),0,3); choice(L,'c4',near(T),dict(a=I(lambda y:G*pi*(2*y/5)**2*(5-y),0,5),b=T,c=I(lambda y:G*pi*(2*y/5)**2*(3-y),0,3),d=I(lambda y:G*pi*(2*y/3)**2*(5-y),0,3)))
L='average-value'; av=lambda f,a,b,**k:I(f,a,b,**k)/(b-a)
num(L,'p1',av(r,0,9)); num(L,'p2',r(av(lambda v:v*v+1,0,3)-1)); num(L,'p3',(6*4+9*2)/6); num(L,'p4',av(lambda v:8*(math.exp(-.2*v)-math.exp(-v)),0,10))
num(L,'c1',av(lambda v:v*math.exp(-v*v),0,2)); num(L,'c2',optimize.brentq(lambda b:av(lambda v:3*v*v-4*v,0,b)-3,1,9)); f=lambda v:3*v*v-12; num(L,'c3',av(lambda v:abs(f(v)),0,3,points=[2])-abs(av(f,0,3))); choice(L,'c4',av(r,0,9)>1.5)
L='applications-review'
num(L,'q1',I(lambda v:4-v*v-(v*v-2*v),-1,2)); num(L,'q2',2*pi*I(lambda y:(3-y)*y*y,0,3)); num(L,'q4',g*(100*7.5+40/15*(7.5*7.5+7.5*3.75))); num(L,'q5',av(lambda v:1/(1+v*v),0,r(3))); num(L,'q6',I(lambda v:16*(1-v*v/9),-3,3))
T=2*pi*I(lambda v:v*(v**4+2*v),0,1); xy=lambda y:optimize.brentq(lambda v:v**4+2*v-y,0,1)
choice(L,'q3',near(pi*I(lambda y:1-xy(y)**2,0,3)),dict(a=pi*I(lambda y:xy(y)**2,0,3),b=pi*I(lambda v:(v**4+2*v)**2,0,1),c=2*pi*I(lambda v:v**4+2*v,0,1),d=T))
num(L,'q7',I(lambda y:G*6*2*r(1-y*y)*y,0,1)/1e3); num(L,'q8',I(lambda y:abs(y-y**3),-1,1,points=[0])); num(L,'q9',pi*I(lambda y:(2-y)**2-(2-r(y))**2,0,1)); num(L,'q10',I(lambda y:pi*(4+math.sin(pi*y/10))**2,0,20))
choice(L,'q12',lambda v:5*2*pi*2<=v<=5*2*pi*3,dict(a=30,b=80,c=120,d=15))
