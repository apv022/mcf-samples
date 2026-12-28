import sys; from pathlib import Path
sys.dont_write_bytecode = True; sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np
from project_data import V, FORCE, LINKS, google, rank, scene
v, F = np.array(V, float), np.array(FORCE)
def fit(cols, F=F):
    A = np.stack(cols, 1); c = np.linalg.solve(A.T @ A, A.T @ F); r = F - A @ c; return c, r, r @ r
o = np.ones(9); L = 'project-drag'; i = [0, 4, 8]
num(L, 'k1', fit([o[i], v[i]**2], F[i])[0][1]); c, r, sse = fit([o, v**2]); num(L, 'k2', c[0]); num(L, 'k3', fit([o, v])[2])
s = np.sign(fit([o, v])[1]); num(L, 'k5', 7 * (c @ [1, 49])); opts(L, 'k4', a=False, b=False, c=False, d=list(s) == [1, 1, -1, -1, -1, -1, -1, 1, 1])
full = fit([o, v, v**2]); assert abs(full[2] - 1.61) < .005 and abs(full[0][1] + .64) < .005 and abs((sse / 7)**.5 - .59) < .005 and abs((full[2] / 6)**.5 - .52) < .005
assert abs(5.9 * (c @ [1, 5.9**2]) - 100) < .5 and abs(fit([v**2])[0][0] - .4) < .001
L = 'project-pagerank'; G = google(LINKS, .85); q = rank(LINKS); assert np.allclose(G.sum(0), 1)
num(L, 'k1', G[1, 0]); num(L, 'k2', (G @ np.full(6, 1/6))[2]); top = [int(x) + 1 for x in np.argsort(-q)[:3]]
opts(L, 'k3', a=top == [1, 3, 2], b=top == [3, 1, 2], c=top == [3, 2, 1], d=top == [4, 1, 3]); tf(L, 'k4', abs(q[3] - q[5]) < 1e-12); num(L, 'k5', np.ceil(np.log(1000) / -np.log(.85)))
assert abs(sorted(abs(np.linalg.eigvals(G)))[-2] - .60) < .005 and abs(rank({**LINKS, 6: [5]})[4] - .103) < .0005 and np.allclose(rank(LINKS, 1), [.4, .2, .4, 0, 0, 0])
L = 'project-picture'; B = np.array([[8, 6, 4, 2], [6, 8, 2, 4], [4, 2, 8, 6], [2, 4, 6, 8.]]); s = np.linalg.svd(B)[1]
num(L, 'k1', s[1]); num(L, 'k2', (s[2:]@s[2:] / (s@s))**.5); num(L, 'k3', max(k for k in range(1, 61) if k * 141 < 4800))
S = scene(); s = np.linalg.svd(S)[1]; e = lambda k: (s[k:]@s[k:] / (s@s))**.5; num(L, 'k4', next(k for k in range(1, 60) if e(k) < .05)); assert (s > 1e-10).sum() == 20
rk = np.linalg.matrix_rank; y, x = np.mgrid[0:60, 0:80]
opts(L, 'k5', a=rk(1. * ((y - 30)**2 + (x - 40)**2 < 200)) == 1, b=rk(np.random.default_rng(0).random((60, 80))) == 1, c=rk(1. * np.sin(x)) == 1, d=rk(1. * (x == y)) == 1)
N = S + np.random.default_rng(232).normal(0, .05, S.shape); U, t, W = np.linalg.svd(N, full_matrices=False)
err = [np.linalg.norm((U[:, :k] * t[:k]) @ W[:k] - S) / np.linalg.norm(S) for k in range(1, 61)]; assert abs(int(np.argmin(err)) + 1 - 8) <= 1 and abs(min(err) - .05) < .001 and abs(err[-1] - .075) < .001
