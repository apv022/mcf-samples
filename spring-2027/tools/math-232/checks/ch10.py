from sympy import *
import random
M = lambda *r: Matrix(r); v = lambda *x: Matrix(x); R = Rational
def ev(A): return sorted([e for e, m in Matrix(A).eigenvals().items() for _ in range(m)], key=lambda z: (N(re(z)), N(im(z))))
def P(*c): A = Matrix.hstack(*[v(*x) for x in c]); return A * (A.T*A).inv() * A.T
def ls(A, b): return (A.T*A).inv() * A.T * b
def diagable(A): return A.is_diagonalizable(reals_only=True)
k, h, t, a, b, c = symbols('k h t a b c')

L = 'midterm-a'
num(L, 'q1', solve(v(k,2,-1).dot(v(3,k,10)), k)[0]); num(L, 'q2', abs(2*3-1-4-4)/sqrt(9)); p = v(1,0,2)+t*v(2,1,-1); num(L, 'q3', p.subs(t, solve(sum(p)-6, t)[0])[0])
A, B = M([1,2,-1,1],[2,4,-1,4]), v(3,8); ok = lambda p, *hs: A*v(*p) == B and all(A*v(*x) == zeros(2,1) for x in hs) and Matrix([list(x) for x in hs]).rank() == 4-A.rank()
opts(L, 'q4', a=ok((5,0,2,0),(-2,1,0,0),(-3,0,-2,1)), b=ok((5,0,2,0),(2,1,0,0),(3,0,2,1)), c=ok((3,0,0,0),(-2,1,0,0),(-3,0,-2,1)), d=ok((5,0,2,0),(-2,1,0,0)))
A = M([1,2,-1],[2,5,1],[1,4,k]); s = solve(A.det(), k)[0]; assert A.subs(k,s).row_join(v(1,4,6)).rank() == 3; num(L, 'q5', s); tf(L, 'q6', 5 > 4)
A, B = M([2,1],[1,3]), M([1,4],[4,-1]); w = (A*B).T.inv(); opts(L, 'q7', a=w==B.inv()*A.inv(), b=w==A*B, c=w==A.inv()*B.inv(), d=w==(A.inv()*B.inv()).T)
A = M([1,0,1],[2,1,1],[1,1,1]); num(L, 'q8', A.inv()[1,0]); assert A.inv() == M([0,1,-1],[-1,0,1],[1,-1,1])
num(L, 'q9', (M([1,0,0],[-1,1,0],[2,3,1])*M([2,1,-1],[0,3,1],[0,0,-2])).solve(v(5,0,27))[1]); num(L, 'q10', M([2,1,0,0],[1,2,1,0],[0,1,2,1],[0,0,1,2]).det())
A, B = diag(1,1,2), diag(1,-5,1); num(L, 'q11', (2*A.T*B.inv()).det()); num(L, 'q13', (eye(2)-M([R(1,5),R(2,5)],[R(3,10),R(1,10)])).solve(v(36,27))[0]); num(L, 'q14', abs(M([3,1],[1,5]).det())/2)
A = M([1,1,1],[1,2,3],[1,3,5]); assert A*v(2,1,0) == v(3,4,5) and A*v(1,-2,1) == zeros(3,1); assert M([R(1,2)]*2,[R(1,2)]*2)**2 == M([R(1,2)]*2,[R(1,2)]*2)

L = 'midterm-b'
num(L, 'q2', solve(M([1,2,0],[2,5,k],[1,0,3]).det(), k)[0]); A = M([1,2,0,1,3],[2,4,1,3,8],[3,6,1,4,11]); num(L, 'q3', 5-A.rank())
def colb(*x): X = Matrix.hstack(*[v(*y) for y in x]); return X.rows == 3 and X.rank() == len(x) == A.rank() and A.row_join(X).rank() == A.rank()
opts(L, 'q4', a=colb((1,2,3),(2,4,6)), b=colb((1,0,0),(0,1,0)), c=colb((1,2,0,1,3),(0,0,1,1,2)), d=colb((1,2,3),(0,1,1)))
num(L, 'q5', (M([2,-1],[1,3])*v(4,2))[0]); tf(L, 'q6', False); num(L, 'q7', solve([a+b-4,a+c-3,b+c-5],[a,b,c])[b])
T = Matrix([[cos(pi/6),-sin(pi/6)],[sin(pi/6),cos(pi/6)]]); s3 = sqrt(3)/2; hf = R(1,2); w = T*diag(1,0)
opts(L, 'q8', a=w==M([s3,-hf],[0,0]), b=w==M([s3,0],[hf,0]), c=w==T, d=w==M([s3,0],[-hf,0])); num(L, 'q9', (M([4,1],[1,1])*M([1,3],[2,5]).inv())[0,1]); num(L, 'q10', max(ev(M([4,1,0],[2,3,0],[5,7,-1]))))
A = M([3,1,-1],[1,3,-1],[1,1,1])-2*eye(3); eb = lambda *x: all(A*v(*y) == zeros(3,1) for y in x) and Matrix([list(y) for y in x]).rank() == len(x) == 3-A.rank()
opts(L, 'q11', a=eb((1,1,1)), b=eb((1,1,-1)), c=eb((1,0,1),(0,1,1)), d=eb((1,-1,0))); Q = M([1,1],[2,1]); A = Q*diag(2,-1)*Q.inv(); num(L, 'q12', (A**5*v(3,4))[1])
opts(L, 'q13', a=diagable(M([1,5],[0,1])), b=diagable(M([1,5],[0,2])), c=diagable(M([0,2],[-2,0])), d=diagable(M([3,0,0],[0,3,1],[0,0,4]))); tf(L, 'q14', True)
A = Matrix.hstack(*[v(1,2,2).cross(e) for e in (v(1,0,0),v(0,1,0),v(0,0,1))]); assert A == M([0,-2,2],[2,0,-1],[-2,1,0]) and A.rank() == 2

L = 'final-a'
q = v(4,2,0); num(L, 'q1', (q-P((1,1,0))*q).norm()); A = M([1,1,2,3],[1,2,k,5],[2,3,7,h]); A[1,:] -= A[0,:]; A[2,:] -= 2*A[0,:]; A[2,:] -= A[1,:]; s = solve(list(A[2,:]), [k,h]); num(L, 'q2', s[k]+10*s[h])
num(L, 'q3', (M([1,0],[4,1])*M([2,1],[5,3]).inv())[1,0]); X = diag(1,1,3); num(L, 'q4', Matrix.vstack(X[0,:]+2*X[1,:], X[1,:], 5*X[2,:]-X[0,:]).det()); num(L, 'q5', 8-(5-2))
A = M([1,2,1,0],[1,2,2,3]); nb = lambda *x: all(A*v(*y) == zeros(2,1) for y in x) and Matrix([list(y) for y in x]).rank() == len(x) == 4-A.rank()
opts(L, 'q6', a=nb((-2,1,0,0),(3,0,-3,1)), b=nb((1,2,0,-3),(0,0,1,3)), c=nb((-2,1,0,0),(-3,0,3,1)), d=nb((-2,1,0,0))); num(L, 'q7', im((1+2*I)/(3-I))); num(L, 'q8', (M([2,-5],[1,-2])**2027)[0,1])
y = [2,1]
for _ in range(9): y.append(y[-1]+2*y[-2])
num(L, 'q9', y[10]); n = (M([.5,.25,0],[.5,.5,.5],[0,.25,.5]).applyfunc(nsimplify)-eye(3)).nullspace()[0]; num(L, 'q10', n[1]/sum(n))
num(L, 'q11', N((M([0,1],[-2,-3]).exp()*v(1,0))[0])); q = v(4,2,0,6); num(L, 'q12', (q-P((1,0,1,0),(0,1,0,1))*q).norm()); x = ls(M([1,-3],[1,-1],[1,1],[1,3]), v(1,2,4,9)); num(L, 'q13', x[0]+5*x[1])
tf(L, 'q14', M([1,0],[0,1],[0,0])*M([1,0],[0,1],[0,0]).T == eye(3)); match(L, 'q16', idem='zo', nil='z', orth='one', sym='real'); num(L, 'q17', 9*min(ev(M([3,-4],[-4,-3]))))
A = M([3,0,4],[0,5,0],[4,0,-3]); s = 1/sqrt(5); Q = M([0,2*s,s],[1,0,0],[0,s,-2*s]); assert simplify(Q*diag(5,5,-5)*Q.T-A) == zeros(3) and Q.T*Q == eye(3) and A.inv() == A/25; assert ev(M([3,6],[1,2])) == [0,5]

L = 'final-b'
num(L, 'q1', v(-1,2,0).cross(v(-1,0,2)).norm()/2); pl = lambda f: all(simplify(f(*p)) == 0 for p in ((0,0,1),(1,2,0),(1,1,1)))
opts(L, 'q2', a=pl(lambda x,y,z: x+2*y-z-2), b=pl(lambda x,y,z: x-y-z+1), c=pl(lambda x,y,z: x-y-z-1), d=pl(lambda x,y,z: x+y-2)); num(L, 'q3', solve([a-b-c, 2*a+4*b-12, 4*b-2*c],[a,b,c])[c])
A = (M([0,1],[1,0])*M([1,0],[-3,1])).inv(); opts(L, 'q4', a=A==M([-3,1],[1,0]), b=A==M([1,0],[3,1]), c=A==M([3,1],[1,0]), d=A==M([0,1],[1,3])); tf(L, 'q5', True); num(L, 'q6', M([1,1,1],[1,2,5],[1,4,25]).det())
num(L, 'q7', 4-M([1,1,1,1],[1,-1,1,-1]).rank()); num(L, 'q8', 9-M([0,1,0,-1,0,0,0,0,0],[0,0,1,0,0,0,-1,0,0],[0,0,0,0,0,1,0,-1,0],[1,0,0,0,1,0,0,0,1]).rank()); num(L, 'q9', ((eye(3)-2*P((1,2,2)))*v(9,0,0))[1]); tf(L, 'q10', True)
num(L, 'q11', min(solve([a+b+3-3, 3*a*b+12],[a,b])[0]+(3,))); num(L, 'q12', (4-2)+(4-3)); A = M([R(1,2),R(3,10)],[R(-1,5),R(6,5)]); n = (A-max(ev(A))*eye(2)).nullspace()[0]; num(L, 'q13', n[1]/n[0]); num(L, 'q14', log(2)/-re(ev(M([-1,-2],[2,-1]))[0]))
num(L, 'q15', ls(M([1,1],[R(1,2),2],[-1,-1]), v(3,3,-1))[1]); e = ev(M([2,1,0],[1,2,1],[0,1,2])); opts(L, 'q17', a=min(e)>0, b=min(e)==0, c=min(e)<0<max(e), d=max(e)<0)
num(L, 'q18', sqrt(min(ev(M([8,-6],[3,4]).T*M([8,-6],[3,4]))))); num(L, 'q19', sqrt(max(ev(M([2,3,6]).T*M([2,3,6]))))); assert ls(M([1,0,0],[1,1,0],[1,0,1],[1,1,1]), v(1,3,2,8)) == v(0,4,3)

L = 'bank-computations'
q = v(3,0,6); num(L, 'b1', (q-P((1,1,1))*q)[1]); d = v(1,1,-1).cross(v(2,-1,3)); par = lambda *x: Matrix.hstack(d, v(*x)).rank() == 1; opts(L, 'b2', a=par(3,0,2), b=par(2,5,-3), c=par(2,-5,-3), d=par(1,1,-1))
A = M([1,4],[R(1,2),0]); n = (A-2*eye(2)).nullspace()[0]; assert max(ev(A)) == 2; num(L, 'b3', n[0]/sum(n)); n = M([1,-1,2],[2,1,1],[4,-1,5]).T.nullspace()[0]; num(L, 'b4', -n[0]/n[2]); num(L, 'b5', M([0,0,1,2],[0,0,3,4],[5,6,9,9],[7,8,9,9]).det())
num(L, 'b6', 4-M([1,1,1,1],[1,-1,0,0],[0,0,1,0]).rank()); num(L, 'b7', ls(M([1,0],[0,1],[1,1]), v(3,R(41,10),R(74,10)))[0]); num(L, 'b8', M([1,1,0],[0,0,2],[0,0,0]).rank()); num(L, 'b9', (M([1,2],[2,1])**5).trace())
A = M([3,4],[4,-3])/5; refl = lambda *x: A == 2*P(x)-eye(2); opts(L, 'b10', a=refl(2,1), b=A.det()==1, c=A==P((2,1)), d=refl(1,2)); num(L, 'b11', M([1,-2,-1],[0,1,-3],[0,0,1]).inv()[0,2])
A = M([1,2],[3,2]); dec = lambda *x: (A+eye(2))*v(*x) == zeros(2,1); assert ev(A) == [-1,4]; opts(L, 'b12', a=dec(2,3), b=False, c=dec(1,0) and dec(0,1), d=dec(1,-1)); num(L, 'b13', Poly(((t+1)**2).expand(), t).coeff_monomial(t)); _, r = M([3,5],[4,10]).QRdecomposition(); num(L, 'b14', r[1,1])
num(L, 'b15', max(j for j in range(-9,10) if 16-j*j > 0)); num(L, 'b16', 2*cos(pi/4)-1); match(L, 'b17', many='lu', power='pdp', ls='qr', low='svd'); num(L, 'b18', 6/v(3,2,1).norm()); A = ones(3,2); num(L, 'b19', sqrt(max(ev(A.T*A))))
nr = lambda A: any(abs(N(im(z))) > 1e-9 for z in Poly(A.charpoly().as_expr()).nroots()); opts(L, 'b20', a=nr(M([1,-3],[1,1])), b=nr(M([1,3],[1,1])), c=nr(M([0,0,1],[1,0,0],[0,1,0])), d=nr(M([5,-1,2],[-1,0,7],[2,7,-4])))

# True or false: False is confirmed by the stated counterexample, True is a theorem (tested on random matrices where that makes sense).
L = 'bank-true-false'; rnd = random.Random(232); rm = lambda m, n: Matrix(m, n, lambda i, j: rnd.randint(-3, 3)); E, F, J = diag(1,0), diag(0,1), M([1,1],[0,1])
samecol = lambda A, B: A.rank() == B.rank() == A.row_join(B).rank()
tf(L, 't1', True); tf(L, 't2', samecol(E, M([0,0],[1,0]))); A = rm(3,4); X = M([1,2,0],[0,1,0],[3,0,1]); tf(L, 't3', all(X*A*n == zeros(3,1) for n in A.nullspace()))
tf(L, 't4', (-eye(2)).det() == -1); tf(L, 't5', all((lambda A: (A*A.T).det() == 0)(rm(4,3)) for _ in range(20))); tf(L, 't6', M([1,1,1,0],[0,0,0,1]).rank() == 4); tf(L, 't7', 3+3 > 5); tf(L, 't8', M([1,1,1,0],[1,1,1,1]).rank() == 1)
tf(L, 't9', True); w = v(1,0); A = M([1,1],[0,2]); assert A*w == w; tf(L, 't10', Matrix.hstack(A.T*w, w).rank() == 1); tf(L, 't11', 2 in (E+F).eigenvals()); assert eye(2).charpoly() == J.charpoly(); tf(L, 't12', diagable(J)); tf(L, 't13', all((2*P(x)-eye(2))**2 == eye(2) for x in ((1,2),(3,-1))))
tf(L, 't14', v(1,0,0).dot(v(1,0,0)) == 0); A = M([1,1],[0,0]); assert A*A == A; tf(L, 't15', A.is_symmetric())
def err2(A, b): r = b-A*ls(A, b); return r.dot(r)
tf(L, 't16', all(err2(M([1,0],[1,1],[1,2],[1,4]), y) >= err2(M([1,0,0],[1,1,1],[1,2,4],[1,4,16]), y) for y in [rm(4,1) for _ in range(20)])); tf(L, 't17', True); tf(L, 't18', True); A = M([.5,.25],[.5,.75]).applyfunc(nsimplify); tf(L, 't19', list(ones(1,2)*A**2) == [1,1]); tf(L, 't20', True)
A = M([0,1],[0,0]); assert diagable(A**2); tf(L, 't21', diagable(A))
