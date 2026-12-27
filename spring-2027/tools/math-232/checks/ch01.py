import numpy as np
from numpy.linalg import norm, solve, det, matrix_rank, lstsq
a=lambda *v: np.array(v,float)
proj=lambda u,d: (u@d)/(d@d)*d
inspan=lambda w,*vs: matrix_rank(np.c_[tuple(vs)+(w,)])==matrix_rank(np.c_[tuple(vs)])
par=lambda u,v: matrix_rank(np.c_[u,v])==1
L='vectors-in-rn'
num(L,'p1',(4*a(2,-1,5)-3*a(3,4,-2))[2])
P,Q=a(3,-1,2),a(1,4,2); f=lambda *v: np.allclose(Q-P,v); opts(L,'p2',a=f(2,-5,0),b=f(4,3,4),c=f(-2,5,0),d=f(-2,3,0))
num(L,'p3',solve(np.c_[a(1,3),a(2,-1)],a(8,3))[0])
w=lstsq(np.c_[a(1,0),a(0,1)],a(3,-2),rcond=None)[0]; num(L,'p4',w@a(2,-1))
tf(L,'p5',True)
num(L,'p6',solve(np.c_[a(4,0,2),a(0,6,2),a(2,2,0)],a(10,18,6))[2])
num(L,'c1',sum(2*a(1,-3,2,0)+3*a(-2,5,1,4)))
s=lambda *v: not inspan(a(*v),a(1,2,0),a(0,1,1)); opts(L,'c2',a=s(2,5,1),b=s(1,1,1),c=s(0,0,0),d=s(-1,-3,-1))
num(L,'c3',solve(np.c_[a(2,1),a(1,-3)],a(1,11))[1])
num(L,'c4',(a(2,-1,4)*2/3+a(8,5,-5)/3)[2])
L='dot-product'
num(L,'p1',norm(a(3,0,-1,2)-a(1,4,1,1)))
v=-a(2,-1,2)/norm(a(2,-1,2)); f=lambda *w: np.allclose(v,w); opts(L,'p2',a=f(-2,1,-2),b=f(-2/3,1/3,-2/3),c=f(-.4,.2,-.4),d=f(2/3,-1/3,2/3))
ang=lambda u,v: np.degrees(np.arccos(u@v/norm(u)/norm(v)))
num(L,'p3',ang(a(1,0,1),a(0,1,1))); num(L,'p4',a(4,1,-3)@a(1,2,2)/9)
u=a(5,2,1); num(L,'p5',norm(u-proj(u,a(1,1,0)))); num(L,'p6',4*9+4*-2+16)
num(L,'c1',max(np.roots([1,1,-12])))
p=proj(a(3,1,2),a(2,-2,1)); f=lambda *w: np.allclose(p,w); opts(L,'c2',a=f(4/3,-4/3,2/3),b=f(4,-4,2),c=f(9/7,3/7,6/7),d=f(5/3,7/3,4/3))
tf(L,'c3',False); num(L,'c4',norm(a(1,0)-3*a(.5,3**.5/2))); num(L,'c5',norm(proj(200*a(3,4)/5,a(1,0))))
L='lines-planes-cross'; X=np.cross
c=X(a(1,2,-1),a(3,0,2)); f=lambda *w: np.allclose(c,w); opts(L,'p1',a=f(4,5,-6),b=f(-4,5,6),c=f(3,0,-2),d=f(4,-5,-6))
num(L,'p2',a(2,-1,3)@a(4,1,-2)); num(L,'p3',norm(X(a(2,1,2),a(1,-1,0)))/2)
n=a(1,1,1); num(L,'p4',(10-n@a(1,2,-1))/(n@a(2,-1,3))); num(L,'p5',abs(a(2,3,-6)@a(1,1,1)-13)/7)
c=X(a(1,-2,1),a(3,1,-1)); f=lambda *w: par(c,a(*w)); opts(L,'p6',a=f(4,-1,0),b=f(1,4,7),c=f(1,-4,7),d=f(1,-2,1))
t=X(a(1,0,2),a(0,3,1)); num(L,'p7',-(t@a(2,3,0))/t[2])
n=X(a(-1,2,0),a(-1,0,4)); n=n*4/n[0]; assert n@a(1,0,0)==4; num(L,'c1',n[1]+n[2])
num(L,'c2',12/3); tf(L,'c4',False)
d=a(2,3,0); num(L,'c5',norm(d-proj(d,a(1,1,0))))
L='vectors-review'
num(L,'r1',a(1,2,2)@a(4,0,-3)/15); num(L,'r2',norm(X(a(3,0,4),a(1,2,2)))/2); num(L,'r3',4/2)
num(L,'r5',a(3,-1,4)@a(2,1,1)/4); w=solve(a(1,2,1,-1).reshape(2,2),a(7,1)); num(L,'r6',w@a(1,0))
n=a(1,2,2);q=a(6,2,7); e=n@q-6; num(L,'r7',abs(e)/norm(n)); num(L,'r8',(q-e/(n@n)*n)[2])
A,B=a(1,-1,2),a(3,0,1); on=lambda p,d: par(B-A,d) and (np.allclose(p,A) or par(p-A,B-A))
opts(L,'r9',a=on(A,a(2,1,-1)),b=on(B,a(-4,-2,2)),c=on(A,a(3,0,1)),d=on(a(5,1,0),a(2,1,-1)))
num(L,'r10',abs(det(np.array([a(2,0,1),a(1,3,0),a(0,1,4)])))); num(L,'r11',(25+4-36)/2)
