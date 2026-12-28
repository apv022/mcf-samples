"""Data for the MATH 232 projects. The force readings were generated once with
round(6.5 + 0.30*v**2 + default_rng(232).normal(0, 0.45, 9), 1) and are listed so that nothing depends on a random generator."""
import numpy as np
V = [2, 3, 4, 5, 6, 7, 8, 9, 10]                                     # m/s
FORCE = [8.2, 9.4, 10.9, 13.9, 16.4, 21.3, 25.2, 31.8, 36.6]         # N
LINKS = {1: [2, 3], 2: [3], 3: [1], 4: [1, 3, 5], 5: [4, 6], 6: []}  # page: pages it links to

def link_matrix(links):
    n = len(links); L = np.zeros((n, n))
    for j, out in links.items():
        if out: L[[i - 1 for i in out], j - 1] = 1 / len(out)
        else: L[:, j - 1] = 1 / n
    return L

def google(links, d): n = len(links); return d * link_matrix(links) + (1 - d) / n

def rank(links, d=0.85):
    w, X = np.linalg.eig(google(links, d)); x = X[:, np.argmax(w.real)].real; return x / x.sum()

def scene():
    i, j = np.mgrid[0:60, 0:80]                       # row and column numbers
    img = 0.90 - 0.006 * i                            # sky, darker towards the bottom
    img[(i - 18)**2 + (j - 58)**2 <= 81] = 1.0        # sun
    img[i >= 42 + 6 * np.sin(j / 12)] = 0.25          # hills
    img[(j >= 12) & (j < 20) & (i >= 22)] = 0.05      # tower
    return img
