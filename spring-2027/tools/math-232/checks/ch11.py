from sympy import *
L = 'ref-methods'
match(L, 'p1', q1='mult', q2='cons', q3='proj', q4='multv')
D = diag(4, 4, 1); J = Matrix([[4, 1, 0], [0, 4, 0], [0, 0, 1]])
r = lambda A, l: (A - l*eye(3)).rank()
opts(L, 'p2', a=False, b=r(D, 4) == 1 and r(J, 4) != 1, c=r(D, 1) != r(J, 1), d=not D.is_diagonalizable())
A = Matrix([[2, -5], [1, -2]]); opts(L, 'p3', a=False, b=False, c=False, d=A**50 == -eye(2))
