from sympy import *
M=lambda *r: Matrix(r)
v=lambda *x: Matrix(x)
def pr(y,*u):
    """projection onto span(u) from the normal equations, so it needs no orthogonality"""
    A=Matrix.hstack(*[v(*z) for z in u]); y=v(*y); return A*(A.T*A).inv()*A.T*y
def ls(A,b): A,b=Matrix(A),v(*b); return (A.T*A).LUsolve(A.T*b)
err=lambda A,b: v(*b)-Matrix(A)*ls(A,b)
line=lambda pts: ls([[1,t] for t,y in pts],[y for t,y in pts])
L='orthogonal-projections'
num(L,'p1',Matrix.hstack(v(2,1,0),v(-1,2,1),v(1,-2,5)).LUsolve(v(1,2,3))[2]); p=pr((6,1,-1,3),(1,1,1,1),(1,-1,-1,1)); e=lambda *w: p==v(*w); h=Rational(1,2)
opts(L,'p2',a=e(9,0,0,9),b=e(3*h,1,-1,-3*h),c=e(9*h,0,0,9*h),d=e(*[Rational(9,4)]*4)); num(L,'p3',(v(4,3,8)-pr((4,3,8),(1,0,1),(1,2,-1))).norm()); num(L,'p4',M([1,-2,0,0,1],[0,0,1,-1,0]).rank()); tf(L,'p5',True)
n=M([1,1,2],[2,3,1]).nullspace()[0]; num(L,'c1',3*n[0]/n[1]); B=M([1,2,-2]).nullspace(); num(L,'c2',pr((5,3,1),*[tuple(b) for b in B])[0]); num(L,'c4',sqrt(13**2-5**2))
L='gram-schmidt-qr'
gs=lambda *a: GramSchmidt([v(*x) for x in a])
w=gs((2,1,2),(4,1,0))[1]; e=lambda *q: w==v(*q); opts(L,'p1',a=e(2,0,-2),b=e(-2,-2,-6),c=e(6,2,2),d=e(2,1,2)); num(L,'p2',gs((1,1,1,1),(3,1,3,1),(5,1,-1,-1))[2][0])
q,r=M([3,1],[4,7]).QRdecomposition(); num(L,'p3',r[0,1]); o=lambda *z: M(*z).rows==M(*z).cols and M(*z).T*M(*z)==eye(M(*z).cols); R=Rational
opts(L,'p4',a=o([R(3,5),-R(4,5)],[R(4,5),R(3,5)]),b=o([1,1],[1,-1]),c=o([0,0,1],[1,0,0],[0,1,0]),d=o([1,0],[0,1],[0,0])); tf(L,'p5',True); num(L,'p6',pr((9,0,0),(1,2,2),(2,-2,1))[0])
num(L,'c1',sum(gs((1,0,1),(3,2,1))[1])); x=symbols('x'); num(L,'c2',solve(2*6+3*2+6*x,x)[0]); tf(L,'c4',True)
L='least-squares'
num(L,'p1',line([(0,1),(1,3),(2,4),(3,4)])[1]); num(L,'p2',ls([[1,2],[1,0],[0,1]],(3,2,-1))[0]); T_=[[1,sin(t)] for t in (0,pi/2,pi,3*pi/2)]; e=lambda *z: Matrix(T_)==M(*z)
opts(L,'p3',a=e([1,0],[1,pi/2],[1,pi],[1,3*pi/2]),b=e([1,1],[1,4],[1,2],[1,-1]),c=False,d=e([1,0],[1,1],[1,0],[1,-1])); num(L,'p4',ls(T_,(1,4,2,-1))[1]); num(L,'p5',ls([[2],[3],[5]],(4,7,9))[0]); tf(L,'p6',True)
c=line([(-1,3),(0,2),(1,2),(2,-1)]); num(L,'c1',c[0]+3*c[1]); num(L,'c2',err([[1,1],[1,2],[1,3]],(2,3,7)).norm())
assert list(line([(0,1),(1,1),(2,3),(3,3),(4,5)]))==[R(3,5),1]; assert list(ls([[1,t,t*t] for t in (-2,-1,0,1,2)],(5,2,1,3,9)))==[1,R(9,10),R(3,2)]
L='orthogonality-review'
num(L,'r1',gs((1,1,0),(1,3,2))[1][0]); num(L,'r2',line([(1,2),(2,2),(3,5),(4,7)])[1]); num(L,'r3',err([[1,0],[0,1],[1,1]],(1,2,6)).norm())
B=M([1,-1,1,-1]).nullspace(); num(L,'r4',(v(1,2,3,4)-pr((1,2,3,4),*[tuple(b) for b in B])).norm()); num(L,'r5',7-3); tf(L,'r6',True); num(L,'r7',v(1,2,1).norm()); num(L,'r8',pr((1,0,0),(1,1,0),(1,-1,1))[0])
num(L,'r9',M([1,2],[0,1],[1,0]).QRdecomposition()[1][1,1]); num(L,'r10',line([(0,1),(1,2),(2,2)])[1])
A=Matrix(5,2,[1,0,2,1,0,1,1,1,3,0]); P=A*(A.T*A).inv()*A.T; opts(L,'r11',a=P*P==P,b=P.rank()==2,c=P.T*P==eye(5),d=P.trace()==2)
m=ls([[1]]*4,(1,2,3,10))[0]; opts(L,'r12',a=m==R(5,2),b=m==10,c=m==4,d=m==sqrt(R(114,4)))
