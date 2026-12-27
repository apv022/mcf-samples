from sympy import *
M=lambda *r: Matrix(r)
k,h,t=symbols('k h t')
rk=lambda *v: Matrix.hstack(*[Matrix(x) for x in v]).rank()
null=lambda *r: M(*r).cols-M(*r).rank()
L='subspaces'
opts(L,'p1',a=True,b=False,c=True,d=False)
s=solve(list(M([1,1,-2],[2,4,-2])*M([3],[-1],[k])),k); num(L,'p2',s[k])
n=M([1,3],[2,5],[4,9]).T.nullspace()[0]; num(L,'p3',-n[0]/n[2]); num(L,'p5',74); tf(L,'c1',False)
same=lambda A,B: rk(*A)==rk(*B)==rk(*A,*B)
S=[(2,1,0),(1,0,-1)]; opts(L,'c2',a=same(S,[(2,1,-1)]),b=same(S,[(2,1,0),(1,0,-1)]),c=False,d=same(S,[(2,1,0),(1,0,1)]))
A=M([1,0,2],[2,1,3],[1,1,1]); n=A.T.nullspace()[0]; num(L,'c3',solve(n.dot(M([1],[k],[3])),k)[0]); tf(L,'c4',True)
L='linear-independence'
ind=lambda *v: rk(*v)==len(v)
opts(L,'p1',a=ind((1,2,3),(2,4,7)),b=ind((1,0,2),(0,0,0),(3,1,1)),c=ind((1,2),(3,4),(5,6)),d=ind((1,5,2),(0,2,9),(0,0,3)))
num(L,'p2',solve(M([1,2,1],[1,0,3],[3,2,h]).det(),h)[0]); num(L,'p3',(-M([1],[2],[1])+2*M([0],[1],[1]))[1]); tf(L,'p4',False); num(L,'p6',4-1)
v=M([1,2,1],[1,3,2],[2,5,3]).nullspace()[0]; num(L,'c1',v[1]/v[0])
U,V,W=(1,0,0),(0,1,0),(0,0,1); dep=lambda *v: not ind(*v); opts(L,'c2',a=dep((1,0,0),(1,1,0),(1,1,1)),b=dep((1,0,0),(0,2,0),(0,0,3)),c=dep((1,-1,0),(0,1,-1),(-1,0,1)),d=dep((1,1,0),(0,1,1),(1,0,1)))
tf(L,'c3',True); num(L,'c4',max(solve(k**2-16)))
L='basis-dimension'
A=M([1,3,2,0],[2,6,5,1],[1,3,3,1]); col=[tuple(A[:,j]) for j in range(4)]; bas=lambda *v: len(v[0])==3 and ind(*v) and same(col,list(v)); opts(L,'p1',a=bas((1,0,0),(0,1,0)),b=False,c=bas((1,2,1),(3,6,3)),d=bas((1,2,1),(2,5,3)))
num(L,'p2',rk((1,1,2),(2,3,5),(1,2,3),(3,4,7))); num(L,'p3',null([1,1,-1,0],[0,1,0,-2]))
b3=lambda *v: len(v)==3 and ind(*v); opts(L,'p4',a=b3((1,0,1),(0,1,1),(1,1,0)),b=b3((1,2,3),(0,1,4)),c=b3((1,2,3),(4,5,6),(7,8,9)),d=b3((2,0,0),(3,1,0),(5,4,-1))); tf(L,'p5',True)
A=M([1,-1,2,0,3],[2,-2,5,1,8],[-1,1,-1,1,-1]); a,b=symbols('a b'); num(L,'p6',solve(list(A*M([a],[0],[b],[1],[0])),[a,b])[a])
num(L,'c1',null([1,2,1,0],[0,1,1,1],[2,3,1,-1],[1,1,0,-1])); pl=lambda *v: all(x+2*y-z==0 for x,y,z in v) and len(v)==2 and ind(*v); opts(L,'c2',a=pl((1,2,-1)),b=pl((1,0,1),(0,1,2)),c=pl((1,0,1),(2,0,2)),d=pl((1,0,1),(0,1,2),(1,1,3))); tf(L,'c3',False); num(L,'c4',solve(M([1,1,0],[0,1,1],[1,k,1]).det(),k)[0])
L='rank-nullity'
num(L,'p1',10-4); num(L,'p2',7-6); num(L,'p3',M([1,0,2,-1],[2,1,3,0],[1,1,1,1],[3,1,5,-1]).rank()); opts(L,'p4',a=8-5==0,b=8-5==5,c=8-5==3,d=False); tf(L,'p5',False)
num(L,'c1',[v for v in range(-20,21) if M([1,2,3],[2,4,v],[-1,-2,-3]).rank()==1][0]); num(L,'c3',max(r for r in range(1,4) if r<=3-r)); tf(L,'c4',False)
L='coordinates'
cd=lambda B,x: Matrix.hstack(*[Matrix(b) for b in B]).LUsolve(Matrix(x))
num(L,'p1',cd([(2,1),(-1,1)],(1,5))[1]); num(L,'p2',3*2-2*1+0)
P=M([2,1],[1,1]).inv()*M([1,1],[1,2]); e=lambda *r: P==M(*r); opts(L,'p3',a=e([3,1],[-1,0]),b=e([0,-1],[1,3]),c=e([3,2],[4,3]),d=e([1,1],[1,2]))
num(L,'p4',(M([2,1],[5,3]).inv()*M([1],[1]))[0]); s=solve(list(a*M([1],[2],[0])+b*M([1],[0],[1])-M([1],[6],[-2])),[a,b]); num(L,'p5',s[a]); tf(L,'p6',True)
num(L,'c1',sum(cd([(1,3),(2,5)],(4,9)))); P=M([2,1],[3,-1]); e=lambda m: P==m; opts(L,'c2',a=e(M([2,3],[1,-1])),b=e(M([1,1],[3,-2])/5),c=e(M([1,2],[-1,3])),d=e(M([2,1],[3,-1]))); num(L,'c3',(P*M([4],[-2]))[1]); tf(L,'c4',True)
L='abstract-spaces'
num(L,'p2',sum(1 for i in range(3) for j in range(i,3))); num(L,'p3',solve(M([1,1,0],[0,1,1],[2,3,k]).det(),k)[0])
x,y,z=symbols('x y z'); s=solve(Poly(x+y*(t-1)+z*(t-1)**2-t**2,t).coeffs(),[x,y,z]); num(L,'p4',s[y]); tf(L,'p5',simplify(sin(t+pi/4)-(sin(t)+cos(t))*sqrt(2)/2)==0 or expand_trig(sin(t+pi/4))==expand((sin(t)+cos(t))*sqrt(2)/2))
num(L,'c1',null([1,0,0,0,0],[1,1,1,1,1])); s=solve(Poly(x*(1+t)+y*(1-t)+z*t**2-5-t-4*t**2,t).coeffs(),[x,y,z]); num(L,'c3',s[x]); tf(L,'c4',False)
L='spaces-review'
R=[[1,1,0,2],[1,2,1,5],[2,3,1,7]]; num(L,'r1',null(*R)); num(L,'r2',M(*R).rref()[0][1,3]); num(L,'r3',[v for v in range(-9,10) if M(*R,[1,0,v,-1]).rank()==2][0])
num(L,'r5',solve(M([1,2,1],[2,3,0],[1,3,k]).det(),k)[0]); num(L,'r6',sum(cd([(1,1),(0,1)],3*M([1],[1])+4*M([2],[3])))); num(L,'r8',null([0,2,0,2])); tf(L,'r9',True); tf(L,'r10',False)
num(L,'r11',max(r for r in range(6) if r<=5-r)); num(L,'r13',4*3/2)
match(L,'r7',col='three',nul={5:'five'}[8-3],left={2:'two'}[5-3])
