"""Generates the synthetic data sets of the two labs (fixed seed) and prints the reference analysis."""
import numpy as np, os, math
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../phys-121/assets/data")
rng = np.random.default_rng(121)
# Lens lab: true f = 15.2 cm; u(d_o)=0.2 cm, u(d_i) grows with depth of focus
do = np.array([20.0, 22.0, 25.0, 28.0, 32.0, 38.0, 45.0, 60.0]); di = 1/(1/15.2-1/do); ud = np.array([1.5, 1.0, .7, .5, .4, .3, .3, .3])
dm = np.round(di+rng.normal(0, ud*.7), 1)
with open(f"{D}/lens-lab.csv", "w") as f:
    f.write("d_o_cm,d_i_cm,u_d_i_cm\n"); [f.write(f"{a:.1f},{b:.1f},{u:.1f}\n") for a, b, u in zip(do, dm, ud)]
x, y = 1/do, 1/dm; uy = np.hypot(ud/dm**2, .2/do**2); w = 1/uy**2
def wfit(x, y, w):
    S, Sx, Sy, Sxx, Sxy = w.sum(), (w*x).sum(), (w*y).sum(), (w*x*x).sum(), (w*x*y).sum(); d = S*Sxx-Sx**2
    return (S*Sxy-Sx*Sy)/d, (Sxx*Sy-Sx*Sxy)/d, math.sqrt(S/d), math.sqrt(Sxx/d)
print("lens", list(zip(do, dm, ud))); print("1/do", x.round(5), "1/di", y.round(5), "u", uy.round(5))
print("unweighted slope,int", np.polyfit(x, y, 1)); print("weighted", wfit(x, y, w))
fi = 1/(x+y); uf = fi**2*uy; print("f_i", fi.round(2), "u", uf.round(2)); print("mean", fi.mean(), fi.std(ddof=1), fi.std(ddof=1)/8**.5, "wmean", (fi/uf**2).sum()/(1/uf**2).sum(), (1/(1/uf**2).sum())**.5)
print("unweighted fit errors", np.sqrt(np.diag(np.polyfit(x, y, 1, cov=True)[1])))
# RC lab: V0=9.0, R=98.6k (meas), C nominal 470 uF, true 455 uF -> with meter 10 Mohm negligible
R, C = 98.6e3, 452e-6; tau = R*C; t = np.arange(0, 151, 15.); V = 8.94*np.exp(-t/tau); Vm = np.round(V+rng.normal(0, .02, len(t)), 2)
with open(f"{D}/rc-lab.csv", "w") as f:
    f.write("t_s,V_volts\n"); [f.write(f"{a:.0f},{b:.2f}\n") for a, b in zip(t, Vm)]
L = np.log(Vm); uv = .03; print("rc", list(zip(t, Vm))); print("lnV", L.round(3), "u", (uv/Vm).round(4))
print("unweighted", np.polyfit(t, L, 1), "tau", -1/np.polyfit(t, L, 1)[0], np.sqrt(np.diag(np.polyfit(t, L, 1, cov=True)[1])))
s, b, us, ub = wfit(t, L, (Vm/uv)**2); print("weighted", s, b, us, ub, "tau", -1/s, us/s**2, "C", -1/s/R)
