from sympy import *
M=lambda *r: Matrix(r)
v=lambda *x: Matrix(x)
R=Rational
ev=lambda A: sorted([e for e,m in Matrix(A).eigenvals().items() for _ in range(m)],key=N)
sv=lambda A: sorted([sqrt(e) for e in ev(A.T*A)],key=N,reverse=True)
unit=lambda *w: v(*w)/v(*w).norm()
pj=lambda *w: unit(*w)*unit(*w).T
k=symbols('k')
L='spectral-theorem'
A=M([3,1],[1,3]); ok=lambda Q: simplify(Q.T*Q-eye(2))==zeros(2) and simplify(Q*diag(4,2)*Q.T-A)==zeros(2); s=1/sqrt(2)
opts(L,'p1',a=ok(M([1,-1],[1,1])),b=ok(s*M([-1,1],[1,1])),c=ok(s*M([1,-1],[1,1])),d=ok(M([1,-1],[1,1])/2)); num(L,'p2',solve(2+2*k-2,k)[0]); num(L,'p3',(5*pj(1,-2))[0,1])
e=ev(M([0,1,1],[1,0,1],[1,1,0])); num(L,'p6',[x for x in e if e.count(x)>1][0]); num(L,'c1',max(ev(M([8,-2],[-2,5])))); tf(L,'c2',False); num(L,'c3',simplify(3*pj(3,1)-7*pj(-1,3))[0,0])
E=Matrix.hstack(v(1,0,1),v(0,1,1)); g=lambda a,b: v(*a).dot(v(*b))==0 and E.row_join(v(*a)).row_join(v(*b)).rank()==2
opts(L,'c4',a=g((1,0,1),(0,1,1)),b=g((1,0,1),(-1,2,1)),c=g((1,0,1),(1,0,-1)),d=g((1,0,1),(1,1,-1)))
Q=Matrix.hstack(unit(1,1,1),unit(-1,1,0),unit(-1,-1,2)); assert simplify(Q*diag(4,1,1)*Q.T-M([2,1,1],[1,2,1],[1,1,2]))==zeros(3)
L='quadratic-forms'
def kind(es):
    p,n,z=any(e>0 for e in es),any(e<0 for e in es),any(e==0 for e in es)
    return 'ind' if p and n else ('psd' if z else 'pd') if p else ('nsd' if z else 'nd')
num(L,'p1',R(-7,2)); c=kind(ev(M([1,2],[2,-2]))); opts(L,'p2',a=c=='pd',b=c=='nd',c=c=='psd',d=c=='ind'); e=ev(M([6,2],[2,3])); num(L,'p3',max(e)); num(L,'p4',sqrt(R(14)/min(e))); num(L,'p5',solve(3*k-9,k)[0])
e=ev(M([1,3],[3,1])); opts(L,'c1',a=e[0]*e[1]<0,b=min(e)>0,c=e[0]==e[1],d=0 in e); num(L,'c2',min(ev(M([8,-2],[-2,5])))); tf(L,'c3',True); match(L,'c4',one=kind([1,3,5]),two=kind([0,2,2]),three=kind([-1,4,6]),four=kind([-3,-2,-1]))
L='svd'
num(L,'p1',sv(M([2,1],[-2,2]))[0]); num(L,'p2',sv(M([1,2],[2,4]))[0]); A=M([4,0],[3,-5]); u=A*unit(1,-1)/sqrt(40); e=lambda w: simplify(u-w)==zeros(2,1); opts(L,'p3',a=e(unit(1,-1)),b=e(unit(1,2)),c=e(unit(-1,-2)),d=e(unit(2,-1)))
num(L,'p4',3); num(L,'p5',10*(500+300+1)); tf(L,'p6',True); a=sv(M([5,5],[-1,7])); num(L,'c1',a[0]/a[1])
def same(A):
    try: x=ev(A)
    except TypeError: return False
    return all(im(z)==0 for z in x) and x==sorted(sv(A),key=N)
opts(L,'c2',a=same(diag(-2,1)),b=same(M([1,1],[0,1])),c=False,d=same(M([3,1],[1,3]))); num(L,'c3',abs(M([1,4,2],[0,-3,7],[0,0,2]).det())); tf(L,'c4',True)
A=M([3,0],[4,5]); assert sv(A)==[3*sqrt(5),sqrt(5)] and simplify(3*sqrt(5)*unit(1,3)*unit(1,1).T-M([R(3,2),R(3,2)],[R(9,2),R(9,2)]))==zeros(2)
L='symmetric-review'
num(L,'r1',(10*pj(1,3))[1,1]); num(L,'r2',max(ev(M([7,3],[3,-1])))); num(L,'r3',sv(M([1,-1],[2,2]))[1]); tf(L,'r4',False); num(L,'r5',pi*21/sqrt(M([5,2],[2,5]).det())); num(L,'r6',sorted([6,2,1])[1])
num(L,'r8',max(ev(M([1,0,-1],[0,1,0],[-1,0,1])))); num(L,'r9',next(j for j in range(-9,99) if j>0 and M([j,2],[2,1]).det()>0)); tf(L,'r10',True); d=3*-2; opts(L,'r11',a=d==6,b=d==1,c=d==-6,d=False)
