from sympy import *
M=lambda *r: Matrix(r)
def rr(m): return M(*m).rref()
def sol(m): m=M(*m); return m[:,:-1].LUsolve(m[:,-1])
def isrref(m): return M(*m).rref()[0]==M(*m)
L='row-reduction'
opts(L,'p1',a=isrref([[1,3,0],[0,1,2],[0,0,0]]),b=isrref([[1,0,2],[0,0,0],[0,1,1]]),c=isrref([[1,4,0],[0,0,1],[0,0,0]]),d=isrref([[1,0,0],[0,2,0],[0,0,1]]))
s=sol([[1,1,1,6],[2,-1,1,3],[1,2,-1,2]]); num(L,'p2',s[0]+10*s[1]+100*s[2])
def count(m):
    p=rr(m)[1]; n=len(m[0])-1
    return 'none' if n in p else ('unique' if len(p)==n else 'inf')
match(L,'p3',one=count([[1,2,3],[0,1,4],[0,0,0]]),two=count([[1,2,3],[0,0,4]]),three=count([[1,0,2,3],[0,1,5,4]]))
num(L,'p4',4-len(rr([[1,3,-2,0,2],[2,6,-5,-2,3],[0,0,5,10,5]])[1])); tf(L,'p5',count([[1,0,0,1],[0,0,0,1],[0,0,0,0]])=='inf')
h,k,a=symbols('h k a'); num(L,'p6',-10 if count([[2,-6,5],[-4,12,-10]])=='inf' else 0)
num(L,'c1',sum(sol([[1,-2,3,-1],[2,-3,5,0],[-1,4,-4,4]])))
num(L,'c3',rr([[1,2,0,3],[1,3,1,5],[2,5,1,8]])[0][0,3])
f=5-3; opts(L,'c4',a=f==2,b=f==0,c=f==3,d=False)
L='solution-sets'
num(L,'p1',sum(M([2,-1,4],[0,3,1])*M([3],[-2],[1])))
A=M([1,0,3],[0,1,-1]); b=M([2],[4]); ok=lambda p,d: A*Matrix(p)==b and A*Matrix(d)==zeros(2,1) and any(d)
opts(L,'p2',a=ok([2,4,0],[3,-1,1]),b=ok([2,4,0],[-3,1,1]),c=ok([2,4,1],[-3,1,0]),d=ok([0,0,0],[-3,1,1]))
num(L,'p3',solve(M([1,2],[3,k]).det(),k)[0])
c=count([[1,1,1,2],[0,1,2,1],[0,0,0,0]]); opts(L,'p4',a=c=='none',b=c=='unique',c=False,d=c=='inf')
n=M([1,2],[1,3],[2,7]).T.nullspace()[0]; num(L,'p5',-n[1]/n[2]); tf(L,'p6',False)
d=M([2,1,-1]); num(L,'p7',2+Rational(9-1,2)*-1)
num(L,'c1',solve(6-2*k,k)[0])
num(L,'c3',M([1,1,2],[1,2,3]).nullspace()[0][0]); tf(L,'c5',False)
L='systems-applications'
x=symbols('x1:5')
t=symbols('t'); s=solve([x[0]+t-100,x[0]-x[1]-30],x[:2]); num(L,'p1',min(solve(s[x[0]],t)[0],solve(s[x[1]],t)[0]))
def circ(V1,R1,V2,R2,R3): return sol([[1,1,-1,0],[R1,0,R3,V1],[0,R2,R3,V2]])
assert list(circ(14,2,18,3,4))==[1,2,3]
num(L,'p2',circ(19,1,17,2,3)[0])
def bal(m):
    v=M(*m).nullspace()[0]; v=v*ilcm(*[e.q for e in v]); return v/igcd(*v)
assert list(bal([[2,0,-1,0],[6,0,0,-2],[0,2,-2,-1]]))==[2,7,4,6]
num(L,'p3',sum(bal([[1,0,-1,0],[3,0,0,-2],[0,2,-1,-1]])))
def interp(pts): return sol([[t**i for i in range(len(pts))]+[y] for t,y in pts])
assert list(interp([(1,2),(2,3),(3,6)]))==[3,-2,1]
num(L,'p4',interp([(0,2),(1,3),(2,8)])[2]); num(L,'p5',sol([[4,-1,80],[-1,4,130]])[1])
num(L,'c1',80+25-50); num(L,'c2',bal([[2,0,-1,0],[3,1,0,-2],[0,1,0,-1]])[1]); num(L,'c3',interp([(-1,7),(1,1),(2,1)])[0]); tf(L,'c4',False)
L='systems-review'
num(L,'r1',sol([[1,2,1,3],[2,5,3,5],[1,3,4,0]])[0])
A=M([1,2,-1,3],[2,4,1,0],[1,2,2,-3]); b=M([1],[5],[4]); r=lambda p,*D: A*Matrix(p)==b and all(A*Matrix(d)==zeros(3,1) for d in D) and len(D)==2
opts(L,'r2',a=r([2,0,1,0],[-2,1,0,0],[-1,0,2,1]),b=r([2,0,1,0],[2,1,0,0],[1,0,-2,1]),c=r([2,1,0,0],[-2,1,0,0],[-1,2,0,1]),d=r([2,0,1,0],[-1,0,2,1]))
rk=[v for v in solve(M([1,1,k],[1,k,1],[k,1,1]).det(),k) if count([[1,1,v,1],[1,v,1,1],[v,1,1,1]])=='none']; assert len(rk)==1; num(L,'r3',rk[0])
n=M([1,2,1],[2,5,3],[1,1,0]).T.nullspace()[0]; num(L,'r4',-(2*n[0]+n[1])/n[2])
num(L,'r5',solve(M([1,2,3],[2,5,a],[1,1,5]).det(),a)[0]); num(L,'r6',bal([[4,0,-1,0],[10,0,0,-2],[0,2,-2,-1]])[1])
q=interp([(1,1),(2,-1),(3,1)]); num(L,'r7',q[0]+4*q[1]+16*q[2]); tf(L,'r8',False); num(L,'r9',2+3); opts(L,'r10',a=3<=3,b=3<=5,c=5<=3,d=4<=3)
num(L,'r11',circ(22,4,12,1,2)[2]); num(L,'r12',4+9)
