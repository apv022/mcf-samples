import math
from svglib import *
FIGS = []
def new(*a):
    f = Fig(*a); FIGS.append(f); return f

f = new("flux-tilt", 480, 230, "Flux through a flat surface at three angles", "The flux is largest when the area vector is parallel to the field, smaller when tilted, and zero when the surface lies along the field.")
for x0, th, lab in ((85, 0, "θ = 0: Φ = EA"), (240, 50, "Φ = EA cos θ"), (395, 90, "θ = 90°: Φ = 0")):
    for y in (50, 80, 110, 140, 170): f.arrow(x0-66, y, x0+68, y, GREEN, 1.5, s=9)
    a = math.radians(th); s, co = math.sin(a), math.cos(a); L = 52
    f.poly([(x0-L*s-8*0, 110-L*co), (x0-L*s+12, 110-L*co-10), (x0+L*s+12, 110+L*co-10), (x0+L*s, 110+L*co)], INK, 2, SKY, close=True); f.arrow(x0+4, 108, x0+4+46*co, 108-46*s, RED, 3.2); f.t(x0+4+58*co+(10 if th else -4), 108-58*s+(20 if not th else 0), "A", 17, RED, b=True); f.t(x0, 212, lab, 15.5)

f = new("closed-surface-flux", 480, 250, "Flux through closed surfaces", "Left: a surface around a charge has only outward lines, so net flux. Right: with the charge outside, every line that enters also leaves.")
for x, inside in ((120, True), (350, False)):
    cx = x if inside else x-92; f.path(f"M{x-55},{125} C{x-62},{60} {x+20},{45} {x+58},{85} C{x+80},{130} {x+50},{200} {x},{195} C{x-40},{192} {x-52},{165} {x-55},{125}Z", INK, 2, SKY, "6 4")
    if inside:
        for i in range(10): a = math.pi*i/5+.2; f.arrow(cx+15*math.cos(a), 125+15*math.sin(a), cx+98*math.cos(a), 125+98*math.sin(a), GREEN, 1.8)
    else:
        for a in (-32, -18, -5, 9, 23): b = math.radians(a); f.arrow(cx+15*math.cos(b), 125+15*math.sin(b), cx+198*math.cos(b), 125+198*math.sin(b), GREEN, 1.8)
    f.charge(cx, 125, "+", 14)
f.t(120, 244, "net flux q/ε_0", 16); f.t(350, 244, "net flux zero", 16)

f = new("gauss-sphere", 480, 270, "Gaussian spheres for a charged ball", "A uniformly charged ball of radius R with one Gaussian sphere inside it and one outside. The field is radial and has the same size everywhere on each sphere.")
f.circle(150, 135, 72, RED, 2, PINK); f.circle(150, 135, 40, INK, 2, "none", "6 4"); f.circle(150, 135, 112, INK, 2, "none", "6 4")
for i in range(8): a = math.pi*i/4+.39; f.arrow(150+112*math.cos(a), 135+112*math.sin(a), 150+134*math.cos(a), 135+134*math.sin(a), GREEN, 2)
f.line(150, 135, 150+72*math.cos(.6), 135-72*math.sin(.6), INK, 1.6); f.t(190, 96, "R", 17); f.t(150, 150, "+Q", 17, RED)
f.arrow(330, 90, 192, 120, GREY, 1.4); f.t(336, 86, "r < R: encloses", 16, a="start"); f.t(336, 106, "Q r^3/R^3", 16, a="start"); f.arrow(330, 192, 264, 170, GREY, 1.4); f.t(336, 188, "r > R:", 16, a="start"); f.t(336, 208, "encloses Q", 16, a="start")

f = new("ball-field-graph", 480, 260, "Field of a uniformly charged ball", "The field grows in proportion to r inside the ball, peaks at the surface, and falls as 1/r squared outside.")
f.axes(50, 210, 460, 24, "r", "E"); X = lambda r: 50+110*r; Y = lambda e: 210-150*e
f.poly([(X(0), Y(0)), (X(1), Y(1))], RED, 3); f.poly([(X(1+i/40*2.6), Y(1/(1+i/40*2.6)**2)) for i in range(41)], RED, 3); f.line(X(1), Y(0), X(1), Y(1), GREY, 1.6, "5 5"); f.line(X(0), Y(1), X(1), Y(1), GREY, 1.6, "5 5"); f.t(X(1), 232, "R", 17); f.t(172, 48, "kQ/R^2", 16, a="start"); f.t(118, 170, "E ∝ r", 16, a="start"); f.t(290, 150, "E ∝ 1/r^2", 16, a="start")

f = new("gauss-cylinder", 480, 230, "Gaussian cylinder around a charged line", "A cylinder of radius r and length ℓ around a long charged line. Field lines cross only the curved side.")
f.line(14, 115, 466, 115, RED, 4); [f.t(x, 108, "+", 15, RED, b=True) for x in range(30, 470, 28)]
f.ellipse(130, 115, 20, 62, INK, 2, "none", "6 4"); f.ellipse(350, 115, 20, 62, INK, 2, "none", "6 4"); f.line(130, 53, 350, 53, INK, 2, "6 4"); f.line(130, 177, 350, 177, INK, 2, "6 4")
for x in (165, 240, 315): f.arrow(x, 53, x, 18, GREEN); f.arrow(x, 177, x, 212, GREEN)
f.line(350, 115, 350, 55, INK, 1.4); f.t(344, 88, "r", 17, a="end"); f.t(332, 34, "E", 18, GREEN); f.line(130, 196, 350, 196, INK, 1.3); f.line(130, 190, 130, 202); f.line(350, 190, 350, 202); f.t(200, 214, "ℓ", 18)

f = new("gauss-pillbox", 480, 250, "Gaussian pillbox through a charged sheet", "A short box pokes through a large charged sheet. The field leaves through both end faces and none crosses the sides.")
f.poly([(215, 20), (265, 50), (265, 235), (215, 205)], RED, 2, PINK, close=True); [f.t(240, y, "+", 16, RED, b=True) for y in (55, 80, 185, 212)]
f.ellipse(140, 128, 14, 34, INK, 2, "none", "6 4"); f.ellipse(340, 128, 14, 34, INK, 2, "none", "6 4"); f.line(140, 94, 340, 94, INK, 2, "6 4"); f.line(140, 162, 340, 162, INK, 2, "6 4")
for y in (112, 128, 144): f.arrow(354, y, 430, y, GREEN); f.arrow(126, y, 50, y, GREEN)
f.t(440, 100, "E", 18, GREEN); f.t(44, 100, "E", 18, GREEN); f.t(340, 84, "area A", 16); f.t(290, 224, "σ", 18, RED)

f = new("conductor-cavity", 480, 260, "Charge inside a conducting shell", "A charge +q in the cavity draws −q to the inner surface. The neutral shell is left with +q on its outer surface.")
f.circle(150, 130, 108, INK, 2, "#e5e7eb"); f.circle(150, 130, 62, INK, 2, "#fff"); f.circle(150, 130, 85, INK, 1.8, "none", "6 4"); f.charge(150, 130, "+", 15, "+q", 30, 6)
for i in range(8):
    a = math.pi*i/4+.2; f.t(150+70*math.cos(a), 135+70*math.sin(a), "−", 18, BLUE, b=True); f.t(150+100*math.cos(a), 135+100*math.sin(a), "+", 17, RED, b=True)
f.arrow(300, 66, 214, 92, GREY, 1.4); f.t(306, 62, "Gaussian surface in the", 15, a="start"); f.t(306, 81, "metal: E = 0, so it", 15, a="start"); f.t(306, 100, "encloses zero charge", 15, a="start"); f.t(290, 170, "inner surface: −q", 16, BLUE, "start"); f.t(290, 196, "outer surface: +q", 16, RED, "start")

f = new("conductor-in-field", 480, 230, "Conducting ball in a uniform field", "Charges move until the field inside is zero. Outside, field lines bend to meet the surface at right angles.")
R, cx, cy = 48, 240, 115
def path(y0):
    x, y = 12.0, y0; pts = [(x, y)]
    for _ in range(400):
        dx, dy = x-cx, y-cy; r = math.hypot(dx, dy)
        if r < R+1: break
        ex = 1+R**3*(3*dx*dx/r**5-1/r**3); ey = R**3*3*dx*dy/r**5; n = math.hypot(ex, ey); x += 2*ex/n; y += 2*ey/n; pts.append((x, y))
        if x > 468: break
    return pts
f.circle(cx, cy, R, INK, 2, "#e5e7eb")
for y0 in (14, 40, 66, 92, 115, 138, 164, 190, 216):
    p = path(y0); f.poly(p, GREEN, 1.8); f.head(*p[30], 0, GREEN, 9)
    if p[-1][0] < 460: m = [(2*cx-x, y) for x, y in p]; f.poly(m, GREEN, 1.8); f.head(*m[30], 0, GREEN, 9)
for dy in (-20, 0, 20): f.t(cx-34, cy+6+dy, "−", 18, BLUE, b=True); f.t(cx+34, cy+6+dy, "+", 17, RED, b=True)
f.t(cx, cy+6, "E = 0", 15)

f = new("equipotentials", 480, 250, "Equipotentials and field lines", "Left: around a point charge the equipotentials are circles, closer together near the charge. Right: in a uniform field they are evenly spaced parallel lines at right angles to the field.")
for i, V in enumerate((60, 45, 30, 22.5, 18)): f.circle(125, 120, 1350/V+0, BLUE, 1.8, "none", "6 4")
for i in range(8): a = math.pi*i/4+.39; f.arrow(125+14*math.cos(a), 120+14*math.sin(a), 125+94*math.cos(a), 120+94*math.sin(a), GREEN, 1.6)
f.charge(125, 120, "+", 13)
for i, x in enumerate((290, 330, 370, 410, 450)): f.line(x, 30, x, 205, BLUE, 1.8, "6 4"); f.t(x, 224, f"{40-10*i} V", 14, BLUE)
for y in (55, 95, 135, 175): f.arrow(276, y, 470, y, GREEN, 1.8)
f.t(125, 246, "point charge", 16); f.t(370, 246, "uniform field", 16)

f = new("ball-potential-graph", 480, 280, "Field and potential of a charged conducting ball", "Inside the ball the field is zero and the potential is constant. Outside, the field falls as 1/r squared and the potential as 1/r.")
f.axes(50, 230, 460, 24, "r", ""); X = lambda r: 50+110*r
f.poly([(X(0), 90), (X(1), 90)]+[(X(1+i*.065), 230-140/(1+i*.065)) for i in range(41)], BLUE, 3); f.poly([(X(0), 229), (X(1), 229), (X(1), 60)]+[(X(1+i*.065), 230-170/(1+i*.065)**2) for i in range(41)], RED, 3, dash="8 5"); f.t(X(1), 252, "R", 17); f.t(100, 80, "V = kQ/R", 16, BLUE); f.t(300, 148, "V ∝ 1/r", 16, BLUE, "start"); f.t(174, 66, "E = kQ/R^2", 16, RED, "start"); f.t(240, 218, "E ∝ 1/r^2", 16, RED, "start")

f = new("potential-slope-graph", 480, 270, "Potential against position", "Potential rises from 0 to 40 V over 2 m, stays flat to 4 m, then falls to −20 V at 7 m.")
f.arrow(50, 180, 465, 180, INK, 2); f.arrow(50, 250, 50, 20, INK, 2); X = lambda x: 50+55*x; Y = lambda v: 180-3.2*v
for i in range(1, 8): f.line(X(i), 176, X(i), 184); f.t(X(i), 202 if i != 7 else 170, str(i), 15)
for v in (-20, 20, 40): f.line(46, Y(v), 54, Y(v)); f.t(40, Y(v)+5, str(v).replace("-", "−"), 15, a="end"); f.line(54, Y(v), 455, Y(v), "#d1d5db", 1)
f.poly([(X(0), Y(0)), (X(2), Y(40)), (X(4), Y(40)), (X(7), Y(-20))], BLUE, 3.2); f.t(60, 32, "V (volts)", 16, a="start"); f.t(462, 222, "x (m)", 16, a="end")

f = new("capacitor-dielectric", 480, 230, "Capacitor without and with a dielectric", "The dielectric's surfaces carry bound charge opposite to the plates, which weakens the field between them.")
for x0, d in ((30, False), (270, True)):
    f.rect(x0, 40, 180, 10, RED, 2, PINK); f.rect(x0, 170, 180, 10, BLUE, 2, SKY)
    if d: f.rect(x0+4, 58, 172, 104, ORANGE, 1.6, SAND)
    for k in range(7): f.t(x0+18+24*k, 34, "+", 17, RED, b=True); f.t(x0+18+24*k, 198, "−", 17, BLUE, b=True)
    if d:
        for k in range(4): f.t(x0+30+40*k, 76, "−", 16, BLUE); f.t(x0+30+40*k, 158, "+", 16, RED)
    for k in range(6 if not d else 3): x = x0+(18+29*k if not d else 40+50*k); f.arrow(x, 54 if not d else 84, x, 166 if not d else 140, GREEN, 2)
f.t(120, 222, "vacuum: E_0", 16); f.t(360, 222, "dielectric: E_0/κ", 16); f.t(236, 114, "d", 17); f.line(224, 50, 224, 170, INK, 1.3); f.line(218, 50, 230, 50); f.line(218, 170, 230, 170)

f = new("capacitor-network", 480, 250, "Capacitor network", "A 12 V battery across C1 in series with a parallel pair, C2 and C3.")
f.B(50, 70, 50, 190, "12.0 V", 22); f.wire((50, 70), (50, 40), (110, 40)); f.C(110, 40, 250, 40, "C_1 = 6.0 µF", -36); f.wire((250, 40), (410, 40), (410, 70)); f.wire((290, 40), (290, 70)); f.C(290, 70, 290, 190, "C_2 = 2.0", -22); f.C(410, 70, 410, 190, "C_3 = 4.0", -22); f.wire((290, 190), (290, 220)); f.wire((410, 190), (410, 220), (50, 220), (50, 190)); f.node(290, 40); f.node(290, 220)
