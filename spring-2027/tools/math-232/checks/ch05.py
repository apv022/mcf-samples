from sympy import *
M=lambda *r: Matrix(r)
v=lambda *x: Matrix(x)
R=lambda deg: M([cos(rad(deg)),-sin(rad(deg))],[sin(rad(deg)),cos(rad(deg))])
P=lambda *d: v(*d)*v(*d).T/v(*d).dot(v(*d))
H=lambda *d: 2*P(*d)-eye(len(d))
rowm=lambda *r: M(*r)
L='standard-matrix'
e=lambda *r: R(-90)==M(*r); opts(L,'p2',a=e([0,-1],[1,0]),b=e([0,1],[1,0]),c=e([0,1],[-1,0]),d=e([-1,0],[0,-1]))
num(L,'p3',(R(60)*v(4,2))[0]); num(L,'p4',P(1,3)[0,1])
A=Matrix.hstack(v(5,1),v(2,-1))*Matrix.hstack(v(1,2),v(0,1)).inv(); num(L,'p5',(A*v(3,1))[0])
ms=dict(one=M([1,0],[0,-1]),two=M([0,-1],[1,0]),three=M([1,0],[3,1]),four=M([0,0],[0,1]))
kind=lambda m: 'rot' if m==R(90) else 'refl' if m==H(1,0) else 'proj' if m==P(0,1) else 'shear'
match(L,'c1',**{k:kind(m) for k,m in ms.items()})
num(L,'c2',(H(3,1)*v(10,0))[1]); num(L,'c3',-1+5); tf(L,'c4',False); t=2*cos(rad(60)); opts(L,'c5',a=t==sqrt(3),b=t==Rational(1,2),c=t==2,d=t==1)
L='composition-kernel-range'
A=H(1,1)*diag(2,1); e=lambda *r: A==M(*r); opts(L,'p1',a=e([0,1],[2,0]),b=e([0,2],[1,0]),c=e([2,1],[1,1]),d=e([2,0],[0,1]))
num(L,'p2',4-M([1,-1,0,0],[0,0,1,2],[1,-1,1,2]).rank()); num(L,'p4',40-25-25); tf(L,'p5',P(3,7)**2==P(3,7)); num(L,'p6',(eye(3)-P(1,2,2))[0,0])
num(L,'c1',(M([1,3],[0,1])*R(90)*v(2,1))[0]); d=6-4; opts(L,'c3',a=d==4,b=d==2,c=d==0,d=d==6); tf(L,'c4',True)
L='matrix-in-basis'
sim=lambda A,*b: Matrix.hstack(*[v(*x) for x in b]).inv()*A*Matrix.hstack(*[v(*x) for x in b])
num(L,'p1',sim(M([2,1],[1,2]),(1,1),(1,0))[0,1]); tf(L,'p3',M([3,1],[2,4]).det()==M([5,3],[1,2]).det())
A=Matrix.hstack(v(3,3),v(-1,1))*Matrix.hstack(v(1,1),v(1,-1)).inv(); num(L,'p4',A[0,1]); num(L,'p5',8*6)
B=sim(P(2,3),(2,3),(-3,2)); e=lambda m: B==m; opts(L,'c1',a=e(diag(1,-1)),b=e(P(2,3)),c=e(M([2,-3],[3,2])),d=e(diag(1,0)))
B=sim(M([5,-2],[1,2]),(1,1),(2,1)); assert B.is_diagonal(); num(L,'c2',B[1,1]); tf(L,'c3',True); num(L,'c4',deg(acos(Rational(0-1,2))))
L='transformations-review'
A=Matrix.hstack(v(2,-1,4),v(3,3,0))*Matrix.hstack(v(1,0),v(1,1)).inv(); num(L,'r1',(A*v(2,5))[2])
A=H(1,0)*H(1,1); opts(L,'r2',a=A==R(90),b=A==R(-90),c=A==H(1,-1),d=A==eye(2)); num(L,'r3',(P(2,-1)*v(5,5))[0])
n=M([1,2,1],[1,3,3],[2,5,4]).nullspace()[0]; num(L,'r5',n[0]/n[2]); tf(L,'r6',True); num(L,'r7',(H(1,2)*H(1,2)*H(1,2)).det())
A=M([1,3],[4,2]); B=sim(A,(1,-1),(3,4)); assert B.is_diagonal(); num(L,'r8',B[0,0]); num(L,'r9',(A**3*v(4,3))[0]); num(L,'r10',M([0,1,0,0],[0,0,2,0],[0,0,0,3],[0,0,0,0]).rank())
num(L,'r12',(diag(3,1)*R(30))[0,1])
