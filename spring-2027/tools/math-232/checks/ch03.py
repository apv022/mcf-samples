from sympy import *
M=lambda *r: Matrix(r)
k,x=symbols('k x')
def lu(A):
    """Doolittle factorization from its defining equations, independent of row-operation wording."""
    n=A.rows; L,U=eye(n),zeros(n)
    for i in range(n):
        for j in range(i,n): U[i,j]=A[i,j]-sum(L[i,t]*U[t,j] for t in range(i))
        for j in range(i+1,n): L[j,i]=(A[j,i]-sum(L[j,t]*U[t,i] for t in range(i)))/U[i,i]
    assert L*U==A; return L,U
Ls='matrix-operations'
P=M([1,3],[-2,0])*M([2,1],[4,-1]); e=lambda *r: P==M(*r); opts(Ls,'p1',a=e([2,3],[-8,0]),b=e([0,6],[6,12]),c=e([14,-2],[-4,-2]),d=e([14,4],[-4,-2]))
num(Ls,'p2',3*5); A=M([2,1,0],[-1,3,4]); num(Ls,'p3',(A*A.T)[1,1]); num(Ls,'p4',(M([1,2],[0,1])**10)[0,1])
import random; random.seed(1)
def always(f,n=2,t=30): return all(f(*[Matrix(n,n,lambda i,j: random.randint(-3,3)) for _ in range(2)]) for _ in range(t))
opts(Ls,'p5',a=always(lambda A,B:(A+B).T==A.T+B.T),b=always(lambda A,B:(A-B)*(A+B)==A**2-B**2),c=always(lambda A,B:(A*B*A).T==A.T*B.T*A.T),d=always(lambda A,B:(A*B)**2==A**2*B**2))
A=M([1,2],[3,4]); B=M([2,2],[3,k]); num(Ls,'p6',solve(list(A*B-B*A),k)[k])
num(Ls,'c1',(M([1,0,2],[3,-1,1])*M([2,1],[0,4],[-1,3])).trace()); tf(Ls,'c2',False)
I2=eye(2); opts(Ls,'c3',a=always(lambda A,B:A*(A-3*I2)*B==A**2*B-3*A*B),b=False,c=always(lambda A,B:(A-3*I2)*B*A==A**2*B-3*A*B),d=always(lambda A,B:A*B*(A-3*I2)==A**2*B-3*A*B))
num(Ls,'c4',(M([0,1,1,0],[0,0,1,1],[1,0,0,1],[1,0,0,0])**2)[0,3])
Ls='inverse-matrices'
V=M([3,5],[1,4]).inv(); R=Rational; e=lambda c,*r: V==c*M(*r); opts(Ls,'p1',a=e(R(1,7),[3,-5],[-1,4]),b=e(R(1,7),[4,-5],[-1,3]),c=e(R(1,17),[4,-5],[-1,3]),d=e(R(1,7),[4,5],[1,3]))
num(Ls,'p2',sum(M([1,1,0],[2,3,1],[1,2,2]).inv())); num(Ls,'p3',solve(M([k,6],[2,3]).det(),k)[0])
A,B,X=M([1,2],[3,5]),M([2,1],[1,1]),M([1,4],[0,2]); Cc=A*X*B; opts(Ls,'p4',a=A.inv()*B.inv()*Cc==X,b=B.inv()*Cc*A.inv()==X,c=Cc*A.inv()*B.inv()==X,d=A.inv()*Cc*B.inv()==X)
A=Matrix(3,3,range(1,10)); T_=A.copy(); T_[2,:]=A[2,:]+4*A[0,:]; opts(Ls,'p5',a=M([1,0,0],[0,1,0],[4,0,1])*A==T_,b=M([1,0,4],[0,1,0],[0,0,1])*A==T_,c=diag(4,1,1)*A==T_,d=M([1,0,0],[0,1,0],[-4,0,1])*A==T_)
tf(Ls,'p6',True); A=M([0,-1],[1,3]); assert A**2-3*A+eye(2)==zeros(2); num(Ls,'p7',(A.inv()+A)[0,0])
num(Ls,'c1',(M([1,-1],[0,2])*M([2,1],[5,3]))[0,0]); num(Ls,'c2',M([1,0,2],[2,1,3],[1,1,2]).inv()[0,1]); tf(Ls,'c4',False)
assert M([1,2,1],[2,5,1],[1,2,2]).inv()==M([8,-2,-3],[-3,1,1],[-1,0,1])
Ls='lu-factorization'
num(Ls,'p1',lu(M([3,1],[-6,4]))[0][1,0]); A=M([1,2,3],[2,6,10],[-1,4,14]); num(Ls,'p2',lu(A)[0][2,1])
num(Ls,'p3',sum((M([1,0,0],[2,1,0],[-1,3,1])*M([1,2,3],[0,2,4],[0,0,5])).LUsolve(M([1],[4],[15]))))
ks=[v for v in solve(M([1,2],[3,k]).det(),k) if M([1,2,1],[3,v,4],[2,5,3]).det()!=0]; num(Ls,'p5',ks[0])
G=lu(M([1,3,2],[2,4,1],[3,1,-1])); e=lambda *r: G[0]==M(*r); opts(Ls,'c1',a=e([1,0,0],[-2,1,0],[-3,-4,1]),b=e([1,0,0],[2,1,0],[3,R(1,3),1]),c=e([1,3,2],[0,-2,-3],[0,0,5]),d=e([1,0,0],[2,1,0],[3,4,1]))
num(Ls,'c2',(M([1,0,0],[2,1,0],[3,2,1])*M([2,-1,3],[0,3,-4],[0,0,6])).LUsolve(M([4],[7],[22]))[2]); tf(Ls,'c3',False)
Ls='determinants'
D=lambda *r: M(*r).det()
num(Ls,'p1',D([1,3,-2],[2,1,4],[0,5,1])); num(Ls,'p2',D([2,0,0,1],[5,3,0,2],[1,4,-1,7],[3,0,0,4]))
A=diag(1,2,3); assert A.det()==6; r=[A[i,:] for i in range(3)]; num(Ls,'p3',Matrix.vstack(r[2],2*r[1],r[0]+3*r[2]).det()); num(Ls,'p4',(2*diag(3,1,1,1).inv()).det())
d=solve(10-R(1,3)*-1*x,x)[0]; opts(Ls,'p5',a=d==-30,b=d==-R(10,3),c=d==30,d=d==120); tf(Ls,'p6',True); num(Ls,'p7',max(solve(D([4-x,2],[1,3-x]),x)))
num(Ls,'c1',D([1,2,3],[2,3,1],[3,1,2])); num(Ls,'c2',D([1,2,3,4],[1,3,3,4],[2,4,7,8],[1,2,3,6]))
A,B=diag(2,1,1),M([3,1,0],[0,1,2],[0,0,1]); opts(Ls,'c3',a=(A*B.inv()).det()==R(2,3),b=(A+B).det()==5,c=(-A).det()==-2,d=(2*B).det()==6)
num(Ls,'c4',solve(D([1,2,1],[3,k,1],[0,4,1]),k)[0])
Ls='determinant-uses'
num(Ls,'p1',abs(D([4,3],[-2,4]))/2); num(Ls,'p2',6*abs(D([1,4],[2,3]))); num(Ls,'p3',M([3,5],[2,4]).LUsolve(M([4],[6]))[1]); num(Ls,'p4',M([2,0,1],[1,1,0],[3,2,4]).inv()[0,1]); tf(Ls,'p5',True)
a=D([2,1],[0,3])*pi; opts(Ls,'p6',a=a==36*pi,b=a==5*pi,c=a==6*pi,d=a==6)
num(Ls,'c1',solve(D([1,0,2],[3,1,0],[0,2,k])-17,k)[0]); num(Ls,'c2',M([4,-1,1],[1,2,3],[2,0,-1]).LUsolve(M([6],[6],[-1]))[0]); v=(-4)**3; opts(Ls,'c3',a=v==64,b=v==-12,c=v==-4,d=v==-64); tf(Ls,'c4',True)
Ls='matrices-review'
num(Ls,'r1',D([1,2,0,1],[2,5,1,0],[0,1,2,3],[1,2,1,4])); num(Ls,'r2',M([1,-1,2],[2,-1,3],[1,1,1]).LUsolve(M([1],[2],[4]))[2])
A,B=M([1,2],[3,5]),M([2,1],[1,1]); V=(A*B.inv()).inv()*A; opts(Ls,'r3',a=V==B,b=V==A.inv()*B*A,c=V==B.inv(),d=V==A**2*B)
A=M([2,1,3],[4,4,7],[-2,3,1]); L_=lu(A)[0]; num(Ls,'r4',L_[1,0]+L_[2,0]+L_[2,1]); num(Ls,'r5',A.LUsolve(M([1],[5],[3]))[1])
num(Ls,'r6',prod([r for r in solve(D([k,1,0],[1,k,1],[0,1,k]),k) if r!=0])); tf(Ls,'r7',True); num(Ls,'r8',R(40,8)); num(Ls,'r9',abs(D([5,2],[1,3])))
num(Ls,'r11',M([1,2,1],[2,3,4],[1,1,2]).inv()[1,2]); num(Ls,'r13',(M([1,1],[0,2])**5)[0,1])
