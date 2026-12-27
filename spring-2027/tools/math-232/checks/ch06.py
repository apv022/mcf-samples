from sympy import *
M=lambda *r: Matrix(r)
v=lambda *x: Matrix(x)
Q=Rational
k,t=symbols('k t'); x=symbols('x')
ev=lambda A: [e for e,m in A.eigenvals().items() for _ in range(m)]
iseig=lambda A,l,w: any(w) and simplify(A*v(*w)-l*v(*w))==zeros(A.rows,1)
def steady(P):
    n=(P-eye(P.rows)).nullspace(); assert len(n)==1; return n[0]/sum(n[0])
L='complex-numbers'
num(L,'p1',im(expand((3-2*I)*(1+4*I)))); z=radsimp(5/(2+I)); e=lambda w: simplify(z-w)==0
opts(L,'p2',a=e(2+I),b=e(Q(5,2)-5*I),c=e((10-5*I)/3),d=e(2-I)); num(L,'p3',(deg(arg(-2-2*I)))%360); num(L,'p4',re(expand((sqrt(3)+I)**6))); num(L,'p5',expand((3-2*I)*(3+2*I))); tf(L,'p6',True)
num(L,'c1',Abs((3+4*I)*(1-I)/(sqrt(2)*I))); num(L,'c2',max(im(r) for r in roots(x**3-5*x**2+17*x-13))); w=(1+sqrt(3)*I)/2; opts(L,'c3',a=False,b=Abs(w)==1 and arg(w)==pi/3,c=arg(w)==pi/6,d=False); num(L,'c4',I**2028)
L='eigenvalues-eigenvectors'
r=M([3,1,2],[-1,2,-1],[2,0,2])*v(1,-1,1); assert r==r[0]*v(1,-1,1); num(L,'p1',r[0]); A=M([7,-2],[4,1]); num(L,'p2',max(ev(A)))
opts(L,'p3',a=iseig(A,3,(1,2)),b=iseig(A,3,(1,1)),c=iseig(A,3,(2,1)),d=iseig(A,3,(0,0))); num(L,'p4',min(e for e in (4,0,6-4-0) if e)); num(L,'p5',3-(M([2,2,-1],[1,3,-1],[-1,-2,2])-eye(3)).rank()); tf(L,'p7',False)
num(L,'c1',min(ev(M([1,3],[2,2])))); num(L,'c2',solve((6+k)-2*3,k)[0])
A=M([1,2,1],[0,3,1],[0,0,3]); g=3-(A-3*eye(3)).rank(); bs=lambda *w: len(w)==g and all(iseig(A,3,u) for u in w); opts(L,'c4',a=bs((1,1,0),(0,0,1)),b=bs((1,0,0)),c=bs((1,1,0)),d=bs((-2,2,0),(1,1,0)))
L='diagonalization'
A0=M([2,1],[1,1])*diag(3,2)*M([2,1],[1,1]).inv(); ok=lambda P,D: D.is_diagonal() and P*D*P.inv()==A0
opts(L,'p1',a=ok(M([2,1],[1,1]),diag(2,3)),b=ok(M([2,1],[1,1]),M([3,1],[0,2])),c=ok(diag(3,2),M([2,1],[1,1])),d=ok(M([1,2],[1,1]),diag(2,3)))
num(L,'p2',(M([2,2],[1,3])**4)[0,0]); dz=lambda *r: M(*r).is_diagonalizable(reals_only=True)
opts(L,'p3',a=dz([1,5],[0,2]),b=dz([4,1],[0,4]),c=dz([0,-1],[1,0]),d=dz([3,0,0],[-1,2,0],[1,1,2]),e=dz([5,0,0],[0,0,0],[0,0,5])); num(L,'p4',(diag(1,1,1,4,4,-2)-eye(6)).rank())
num(L,'p5',(M([1,1],[1,-1])*diag(2,4)*M([1,1],[1,-1]).inv())[0,1]); tf(L,'p6',True); num(L,'c1',(M([5,-3],[6,-4])**10)[0,1]); num(L,'c2',0 if not dz([2,1],[0,2]) and dz([2,0],[0,2]) else 9); opts(L,'c3',a=False,b=(4-2)+1+1==4,c=False,d=False); tf(L,'c4',True)
assert simplify(M([4,1],[2,3])**7-Q(1,3)*M([2*5**7+2**7,5**7-2**7],[2*5**7-2*2**7,5**7+2*2**7]))==zeros(2)
L='complex-eigenvalues'
A=M([2,-1],[5,4]); num(L,'p1',max(im(e) for e in ev(A))); l=3+2*I; opts(L,'p2',a=iseig(A,l,(1,-1+2*I)),b=iseig(A,l,(1,1+2*I)),c=iseig(A,l,(1,-1-2*I)),d=iseig(A,l,(1,-5)))
num(L,'p3',deg(atan2(1,sqrt(3)))); m=sqrt(Q(6,10)**2+Q(8,10)**2); opts(L,'p4',a=m==1,b=m<1,c=m>1,d=False); num(L,'p5',sqrt(0.81)); tf(L,'p6',True)
num(L,'c1',Abs(ev(M([3,-5],[1,-1]))[0])); num(L,'c2',solve(4**2-4*(3+k),k)[0]); A=M([1,-2],[1,3]); l=2+I; opts(L,'c3',a=iseig(A,l,(1+I,-1)),b=iseig(A,l,(-1+I,1)),c=iseig(A,l,(1,-1-I)),d=iseig(A,l,(-1-I,-1))); num(L,'c4',next(n for n in range(1,100) if n*30%360==0))
P=M([-1,-1],[1,0]); assert A*P==P*M([2,-1],[1,2]); assert M([3,-5],[2,-3])**102==-eye(2)
L='discrete-dynamics'
num(L,'p1',steady(M([Q(9,10),Q(4,10)],[Q(1,10),Q(6,10)]))[0]); num(L,'p2',(M([Q(8,10),Q(3,10)],[Q(2,10),Q(7,10)])**2)[0,0])
def rec(a,b,y0,y1,n):
    y=[y0,y1]
    while len(y)<=n: y.append(a*y[-1]+b*y[-2])
    return y[n]
num(L,'p3',rec(5,-6,1,4,6)); P=M([Q(6,10),Q(1,10),Q(1,10)],[Q(2,10),Q(8,10),Q(3,10)],[Q(2,10),Q(1,10),Q(6,10)]); num(L,'p5',steady(P)[1]); tf(L,'p6',True)
num(L,'c1',steady(M([Q(95,100),Q(15,100)],[Q(5,100),Q(85,100)]))[0]); A=M([Q(1,2),Q(4,10)],[-Q(1,8),Q(11,10)]); num(L,'c2',N((A**200*v(20,17))[0]))
def nonreg(P): return all(sum(P[:,j])==1 for j in range(2)) and not all(e>0 for e in P**8)
opts(L,'c3',a=nonreg(M([Q(1,2),Q(1,2)],[Q(1,5),Q(4,5)])),b=nonreg(M([0,Q(1,2)],[1,Q(1,2)])),c=nonreg(M([1,Q(3,10)],[0,Q(7,10)])),d=nonreg(M([Q(9,10),Q(1,10)],[Q(1,10),Q(9,10)]))); num(L,'c4',1.3-1)
assert steady(M([0,Q(1,2),1],[Q(1,2),0,0],[Q(1,2),Q(1,2),0]))==v(4,2,3)/9
L='linear-ode-systems'
num(L,'p1',M([2,-2],[1,1]).LUsolve(v(4,0))[0]); assert iseig(M([1,4],[1,1]),3,(2,1)) and iseig(M([1,4],[1,1]),-1,(-2,1))
def kind(l):
    a,b=[re(z) for z in l]; 
    if im(l[0])!=0: return 'centre' if a==0 else 'spout' if a>0 else 'spin'
    return 'saddle' if a*b<0 else 'sink' if a<0 else 'source'
match(L,'p2',one=kind([-3,-.2]),two=kind([2,-5]),three=kind([Q(1,10)+4*I,Q(1,10)-4*I]),four=kind([3*I,-3*I]))
A=M([-3,2],[1,-2]); w=(A-max(ev(A))*eye(2)).nullspace()[0]; num(L,'p3',w[0]/w[1]); opts(L,'p4',a=min(.5,.9)>0,b=max(.5,.9)<0,c=False,d=False); num(L,'p5',max(im(r) for r in roots(x**2+2*x+10)))
num(L,'c1',N(((M([-2,1],[1,-2])).exp()*v(5,1))[0])); tf(L,'c2',True); c=M([0,1],[6,1]); opts(L,'c3',a=M([0,1],[-6,-1])==c,b=M([1,6],[0,1])==c,c=M([0,1],[1,6])==c,d=M([0,1],[6,1])==c); num(L,'c4',solve(k-1,k)[0])
s=2*exp(-t/50)+4*exp(-t/20); u=4*exp(-t/50)-4*exp(-t/20); assert simplify(diff(s,t)-(-s*4+u)/100)==0 and simplify(diff(u,t)-(2*s-3*u)/100)==0
L='eigen-review'
num(L,'r1',min(ev(M([6,-1],[2,3])))); num(L,'r2',(M([1,1],[-2,4])**5*v(2,3))[0]); num(L,'r3',expand((1-I)**8)); tf(L,'r4',dz([2,0,1],[0,3,0],[0,0,3])); num(L,'r5',sum(len(b) for _,_,b in M([2,0,0],[0,2,1],[1,0,2]).eigenvects()))
num(L,'r6',solve(k*Q(2,3)-Q(4,10)/3,k)[0]); num(L,'r7',N(sqrt(sum(re(c)**2 for c in (M([1,-3],[3,1]).exp()*v(1,0)))))); num(L,'r8',prod(roots(x**3-4*x**2+x+6).keys())); tf(L,'r9',False)
A=diag(0,1,2); opts(L,'r10',a=True,b=A.rank()==2,c=A.det()==2,d=(A+eye(3)).det()!=0); num(L,'r11',rec(2,3,1,7,5)); num(L,'r12',1+3+2); w=(M([-1,3],[2,0])+3*eye(2)).nullspace()[0]; num(L,'r13',4*w[0]/w[1]); a=cos(pi/3)/2; opts(L,'r14',a=a==Q(1,4),b=a==Q(1,2),c=a==sqrt(3)/4,d=a==1)
