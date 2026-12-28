from vlib import *
from seriestools import *
R=M.sqrt; E=M.e; mpi=M.pi
def rec(f,a,m=200):
    for _ in range(m): a=f(a)
    return a
L='sequences'
num(L,'p1',lim(lambda n:(7*n*n-4)/(2*n*n+9*n))); num(L,'p2',lim(lambda n:(1+2/(5*n))**n)); num(L,'p4',rec(lambda a:.5*(a+10/a),3.)); num(L,'p5',lim(lambda n:R(n*n+8*n)-n)); num(L,'p7',first(lambda n:abs((3*n+1)/(2*n+5)-1.5)<.01))
def settles(a): v=[a(10**5+i) for i in range(6)]; return max(v)-min(v)<.02 and abs(v[0])<1e3
choice(L,'p3',settles,dict(a=lambda n:(-1)**n/n**.5,b=lambda n:(-1)**n*(n+1)/n,c=lambda n:float(min(mpf('1.01')**n,1e9)),d=lambda n:float(M.exp(n*M.log(5)-lg(n+1))),e=lambda n:float(M.cos(n*mpi)),f=lambda n:n*math.sin(1/n)))
num(L,'c1',lim(lambda n:M.log(6*n+1)-M.log(2*n+5))); num(L,'c3',rec(lambda a:.8*a+30,0.)); num(L,'c4',float((4*mpf(3)**900+mpf(2)**1801)/(mpf(4)**900+mpf(3)**900))); choice(L,'c5',False)
assert abs(rec(lambda a:math.sqrt(6+a),1.)-3)<1e-9 and first(lambda k:abs(rec(lambda a:.4*a+100,100.,k-1)-500/3)<1)==6
L='series-geometric'
num(L,'p1',total(lambda n:6*mpf(-.25)**(n-1),1)); num(L,'p2',total(lambda n:(mpf(2)**n+mpf(3)**n)/mpf(6)**n,1)); num(L,'p4',psum(lambda n:4/(n*n-1),2,4000)+2*2/4000.5); s_=lambda n:(4*n-1)/(2*n+3); num(L,'p5',s_(3)-s_(2))
num(L,'p6',optimize.brentq(lambda z:sum(z**i for i in range(1,900))-3,.1,.95)); T0=math.sqrt(2*1.5/9.8); num(L,'p7',T0+sum(2*math.sqrt(2*1.5*.64**i/9.8) for i in range(1,300)))
choice(L,'p3',lambda a:abs(a)>1e-6,dict(a=lim(lambda n:n/(2*n+1)),b=lim(lambda n:1/n),c=lim(lambda n:M.cos(1/n)),d=0,e=lim(lambda n:(1+1/n)**n)))
choice(L,'c1',near(.1+sum(.036*.01**i for i in range(9)),1e-9),dict(a=136/999,b=4/11,c=3/22,d=34/250)); num(L,'c4',total(lambda n:mpf(3)**n/mpf(4)**(n+1),2)); num(L,'c5',sum(40*.75**i for i in range(300)))
S=sum(math.log(i/(i+1)) for i in range(1,1001)); choice(L,'c3',lambda o:o,dict(a=False,b=abs(S+math.log(1001))<1e-9,c=False,d=False))
assert abs(total(lambda n:3*mpf(2)**(n+1)/mpf(5)**n,2)-1.6)<1e-9 and abs(47/110-.4272727272727)<1e-12 and abs(M.harmonic(10**6)-14.4)<.05
L='integral-test'
choice(L,'p1',conv,dict(a=lambda n:n**mpf(-1.5),b=lambda n:n**mpf('-.99'),c=lambda n:n**(2-mpi),d=lambda n:3/n,e=lambda n:R(n)/n**2))
num(L,'p2',quad(lambda v:v/(v*v+1)**2,1,np.inf)); num(L,'p3',first(lambda n:quad(lambda v:v**-4.,n,np.inf)<1e-4)); num(L,'p4',psum(lambda n:1/n**2,1,10)+(1/10+1/11)/2); num(L,'p6',1/(2*math.log(2)**2)+quad(lambda w:w**-2.,math.log(2),np.inf))
d=lambda f:(lambda c:any(f(i+c*1e-3)>f(i)+1e-12 for i in np.arange(50,80,.25)))(1); choice(L,'p5',d,dict(a=lambda v:1/(v*v+1),b=lambda v:math.log(v)/v,c=lambda v:(2+math.cos(v))/v**2,d=lambda v:v*math.exp(-v)))
num(L,'c1',quad(lambda v:v**-5.,5,np.inf)); choice(L,'c2',not conv(lambda n:1/(n*R(M.log(n)))) and (lambda o:o=='b')); choice(L,'c3',abs(total(lambda n:1/n**2,1)-1)<1e-6); num(L,'c4',round(optimize.brentq(lambda n:2/math.sqrt(n)-.01,1,1e7))); num(L,'c5',1+math.log(1e9))
assert abs(psum(lambda n:1/n**3,1,10)-1.197532)<1e-6 and abs(M.zeta(3)-1.2020569)<1e-6 and abs(psum(lambda n:n*M.exp(-n*n),1,20)-.405)<.0005
L='series-comparison'
num(L,'p4',lim(lambda n:n**2*(5*n+1)/R(4*n**6+n))); num(L,'p6',sum(5.**-i for i in range(5,60))); choice(L,'p2',conv,dict(a=lambda n:6/n**mpf(1.1),b=lambda n:(n-1)/(n*n+3),c=lambda n:1/R(n**3+n),d=lambda n:M.log(n)/R(n),e=lambda n:M.exp(5*M.log(n)-n*M.log(2))))
al=lim(lambda n:n**2*(1-M.cos(1/n)),30); choice(L,'p5',lambda o:o,dict(a=False,b=False,c=abs(al-.5)<1e-9,d=False))
fate=dict(m1=lambda n:(n+4)/(n**3-n+1)*n**2,m2=lambda n:R(n)/(n+10)*R(n),m4=lambda n:n**2/R(n**6+1)*n); assert all(abs(lim(f)-1)<1e-9 for f in fate.values()) and abs((2**60+60)/3**60*1.5**60-1)<1e-9
num(L,'c1',1.5 if conv(lambda n:R(n)/(n**mpf(1.6)+1)) and not conv(lambda n:R(n)/(n**mpf(1.4)+1)) else 0); choice(L,'c2',lambda o:o,dict(a=False,b=abs(lim(lambda n:n**(-1/n))-1)<1e-9,c=False,d=False)); num(L,'c4',lim(lambda n:n*M.tan(3/n))); choice(L,'c5',False)
choice(L,'c3',lambda f:not conv(f),dict(a=lambda n:(2*n+1)/(n*n*M.log(n)),b=lambda n:M.exp(1/n)/n,c=lambda n:M.atan(n)/(n*n+1),d=lambda n:M.exp(min(n,10**6)*mpf(.4)),e=lambda n:M.log(n)/n**mpf(1.5)))
L='alternating-series'
num(L,'p1',1-1/4+1/9-1/16); num(L,'p2',first(lambda n:1/(n+1)**3<5e-4)); num(L,'p6',M.cos(1)); num(L,'p7',max(range(1,200),key=lambda n:n*n/(n**3+500)))
choice(L,'p4',lambda o:o,dict(a=alt(lambda n:M.log(n)/n),b=alt(lambda n:1/R(n)),c=all((-1)**i*math.cos(i)>0 for i in range(1,9)) or all((-1)**i*math.cos(i)<0 for i in range(1,9)),d=alt(lambda n:M.sin(1/n)),e=alt(lambda n:mpf(2)**(1/n))))
gap=math.log(2)-psum(lambda n:(-1)**(int(n)+1)/n,1,6); choice(L,'p5',lambda o:o,dict(a=0<gap<1/7,b=gap<0,c=False,d=gap<0)); choice(L,'p3',lambda o:o,dict(a=False,b=False,c=abs(lim(lambda n:n/(3*n+1))-1/3)<1e-9,d=False))
num(L,'c1',1/math.sqrt(10)); num(L,'c3',first(lambda n:1/(math.factorial(n)*2**n)<1e-4,0)); choice(L,'c4',False); choice(L,'c2',lambda o:o,dict(a=M.log(10**40)<M.log(10**41),b=False,c=False,d=False))
assert abs(sum((-1)**i/math.factorial(i) for i in range(7))-.368056)<1e-6
L='absolute-ratio-root'
num(L,'p1',ratio(lambda n:M.exp(n*M.log(mpf(5)/9))/n)); kn=dict(abs='r1',cond='r2',div='r3'); match(L,'p2',dict(m1=kn[kind(lambda n:n**(-mpf(1)/3))],m2=kn['abs' if conv(lambda n:n**-3) else 'div'],m3=kn['div' if 3**60/60**2>3**59/59**2>1 else 'abs']))
num(L,'p3',float((lambda n:(2*n+2)*(2*n+1)/(n+1)**2/5)(mpf(10)**30)) if abs(fac(22)/fac(20)-22*21)<1e-9 else 0); num(L,'p5',lim(lambda n:(1-2/n)**n,40)); num(L,'p7',1/lratio(lambda n:lg(2*n+1)-2*lg(n+1)))
choice(L,'p4',lambda o:o,dict(a=False,b=abs(ratio(lambda n:(n+1)/n**3)-1)<1e-9 and conv(lambda n:(n+1)/n**3),c=False,d=False))
def cexp(la): return lratio(la)<1-1e-9
choice(L,'p6',lambda v:v,dict(a=conv(lambda n:1/(n*M.log(n))),b=cexp(lambda n:n*M.log(10)-lg(n+1)),c=conv(lambda n:n/(n**3+2)),d=conv(lambda n:M.atan(n)/n),e=cexp(lambda n:-n*M.log(2))))
num(L,'c1',lratio(lambda n:10*M.log(n)-n*M.log(2))); choice(L,'c2',lambda o:o==kind(lambda n:n/(n*n+1)),dict(a='abs',b='cond',c='div',d='div2')); num(L,'c3',lratio(lambda n:n*M.log(n)-lg(n+1)-n*M.log(3),30)); choice(L,'c4',lambda o:o,dict(a=False,b=False,c=lratio(lambda n:lg(n+1)-n*M.log(100),10)>1e6,d=False)); choice(L,'c5',conv(lambda n:R(n)**-2))
assert abs(lratio(lambda n:lg(n+1)-n*M.log(n),30)-1/math.e)<1e-9
L='series-strategy'
choice(L,'p2',lambda v:v,dict(a=conv(lambda n:1/n-1/n**2),b=conv(lambda n:1/((n+2)*(n+3)*(n+4))),c=conv(lambda n:mpf(2)**(1/n)),d=alt(lambda n:M.log(n)/n),e=conv(lambda n:M.atan(n)/n**mpf(1.2))))
T=lambda k_:conv(lambda n:n**mpf(k_)*(R(n**4+1)-n*n)); num(L,'p3',1 if T(.9) and not T(1.1) else 0); choice(L,'p6',lambda v:v,dict(a=False,b=abs(lim(lambda n:n**2*(M.exp(1/n)-1)**2)-1)<1e-9,c=False,d=False)); choice(L,'p4',lambda o:o,dict(a=False,b=not conv(lambda n:M.log(n)/n),c=False,d=conv(lambda n:M.log(n)/n)))
match(L,'c2',dict(m1='r3' if cexp(lambda n:2*M.log(n)-n) else '',m2=dict(cond='r2')[kind(lambda n:n**-mpf(.75))],m3='r1' if lim(lambda n:M.cos(1/n))==1 else ''))
choice(L,'c3',lambda v:abs(v-1)<1e-9,dict(a=ratio(lambda n:R(n)/(n**3+1)),b=lratio(lambda n:M.log(n)-n*M.log(2)),c=ratio(lambda n:1/(n*M.log(n)**2)),d=lratio(lambda n:lg(n+1)-lg(n+3)),e=lratio(lambda n:2*lg(n+1)-lg(2*n+1))))
num(L,'c4',1/lratio(lambda n:lg(n+1)-n*M.log(n),30)); choice(L,'c5',lambda v:not v,dict(a=conv(lambda n:M.log(n)/n**2),b=conv(lambda n:M.log(1+1/n**2)),c=conv(lambda n:M.log(1+1/n)),d=alt(lambda n:1/R(n)))); choice(L,'c1',lambda o:o,dict(a=9/8>1,b=False,c=False,d=False))
assert conv(lambda n:(R(n+1)-R(n))/n) and kind(lambda n:1/(n-M.log(n)))=='cond'
L='series-review'
num(L,'q1',lim(lambda n:((n+3)/(n+1))**n)); num(L,'q2',sum((5+(-2)**i)/3**i for i in range(1,200))); num(L,'q4',sum(1/(4*i*i-1) for i in range(1,200001))+1/800004); num(L,'q5',rec(lambda a:(a+80)*.25,0.)); num(L,'q7',first(lambda n:1/(n+1)**4<5e-5)); num(L,'q8',first(lambda n:2/3*n**-1.5<.001)); num(L,'q9',lratio(lambda n:lg(3*n+1)-3*lg(n+1)-n*M.log(30))); num(L,'q11',rec(lambda a:3-1/a,5.)); num(L,'q13',psum(lambda n:n**-4,1,5)+(1/375+1/648)/2)
choice(L,'q3',lambda v:v,dict(a=conv(lambda n:(n*n+3*n)/(n**4+7)),b=conv(lambda n:n/R(n**3+2)),c=cexp(lambda n:2*lg(n+1)-lg(2*n+1)),d=conv(lambda n:(1-1/n)**n),e=True)); choice(L,'q6',lambda o:o==kind(lambda n:R(n)/(n+5)),dict(a='abs',b='cond',c='div',d='div2')); choice(L,'q10',lambda o:o,dict(a=False,b=True,c=False,d=False))
assert conv(lambda n:1/(n*M.log(n)**1.5))
assert abs(sum((-1)**(i+1)/(i*3**i) for i in range(1,6))-0.287860)<1e-6 and abs(sum((-1)**(i+1)/(i*3**i) for i in range(1,60))-math.log(4/3))<1e-12 and math.log(4/3)>0.287631 # worked example, alternating series
