import math
from svglib import *
FIGS = []
def new(*a):
    f = Fig(*a); FIGS.append(f); return f

f = new("charging-by-induction", 480, 250, "Charging by induction", "A charged rod pushes electrons to the far side of a metal sphere, a wire lets them leave, and the sphere keeps a net positive charge.")
for k, (x, lab) in enumerate(((85, "1. separate"), (240, "2. ground"), (395, "3. result"))):
    f.circle(x, 120, 38, INK, 2, "#f3f4f6"); f.line(x, 158, x, 200, INK, 2); f.line(x-20, 200, x+20, 200, INK, 2)
    if k < 2:
        f.rect(x-70, 112, 28, 16, BLUE, 2, SKY); f.t(x-56, 125, "−−", 14, BLUE)
        for dy in (-18, 0, 18): f.t(x-26, 126+dy, "+", 17, RED, b=True)
        if k == 0:
            for dy in (-18, 0, 18): f.t(x+26, 125+dy, "−", 17, BLUE, b=True)
        else: f.wire((x+38, 120), (x+62, 120), (x+62, 190)); [f.line(x+62-w, 190+i*6, x+62+w, 190+i*6) for i, w in enumerate((14, 9, 4))]; f.arrow(x+50, 104, x+50, 82, BLUE, 1); f.out.pop(); f.out.pop(); f.t(x+52, 108, "e^−", 16, BLUE)
    else:
        for a in range(0, 360, 60): f.t(x+26*math.cos(math.radians(a)), 126+26*math.sin(math.radians(a)), "+", 17, RED, b=True)
    f.t(x, 236, lab, 16)

f = new("coulomb-superposition", 480, 300, "Forces on a charge at a right-angle corner", "Charge q3 sits at the corner of a right triangle. Positive q1 pushes it along +x and negative q2 pulls it up, and the two forces add to the net force.")
f.line(80, 210, 260, 210, GREY, 1.6, "6 5"); f.line(260, 210, 260, 70, GREY, 1.6, "6 5")
f.charge(80, 210, "+", 16, "q_1", 0, 40); f.charge(260, 70, "-", 16, "q_2", -34, 6); f.charge(260, 210, "+", 16, "q_3", 0, 40)
f.arrow(276, 210, 390, 210, RED); f.arrow(260, 194, 260, 120, BLUE); f.arrow(272, 202, 392, 124, INK, 3); f.t(388, 234, "F_1", 18, RED); f.t(238, 146, "F_2", 18, BLUE); f.t(408, 120, "F", 18)
f.t(165, 200, "0.300 m", 16); f.t(326, 92, "0.200 m", 16, a="middle")

def trace(ch, x, y, sgn, stop=11, step=2.5, box=(0, 0, 480, 300), nmax=900):
    pts = [(x, y)]
    for _ in range(nmax):
        ex = ey = 0
        for q, cx, cy in ch:
            dx, dy = x-cx, y-cy; r3 = (dx*dx+dy*dy)**1.5; ex += q*dx/r3; ey += q*dy/r3
        n = math.hypot(ex, ey); 
        if n < 1e-9: break
        x += sgn*step*ex/n; y += sgn*step*ey/n; pts.append((x, y))
        if not (box[0] < x < box[2] and box[1] < y < box[3]): break
        if any(math.hypot(x-cx, y-cy) < stop for q, cx, cy in ch if q*sgn < 0): break
    return pts
def fieldlines(f, ch, start, n, sgn=1, off=0, R=15, box=None, c=INK):
    q, cx, cy = ch[start]
    for i in range(n):
        a = 2*math.pi*(i+off)/n; p = trace(ch, cx+R*math.cos(a), cy+R*math.sin(a), sgn, box=box or (6, 6, f.w-6, f.h-6))
        f.poly(p, c, 1.8); k = min(len(p)-2, max(18, int(len(p)*.45)) if len(p) < 200 else 40); k = max(1, k); dx, dy = p[k+1][0]-p[k-1][0], p[k+1][1]-p[k-1][1]; f.head(*p[k], math.atan2(dy, dx) if sgn > 0 else math.atan2(-dy, -dx), c, 10)
f = new("field-lines-point", 480, 240, "Field lines of single charges", "Field lines point straight out from a positive charge and straight in to a negative charge, and spread apart with distance.")
for x, s in ((125, 1), (355, -1)):
    for i in range(12):
        a = math.pi*i/6+.13; c, d = math.cos(a), math.sin(a); f.line(x+16*c, 120+16*d, x+100*c, 120+100*d, INK, 1.8); r = 66 if s > 0 else 54; f.head(x+r*c, 120+r*d, a if s > 0 else a+math.pi, INK, 11)
    f.charge(x, 120, "+" if s > 0 else "-", 16)
f = new("field-lines-dipole", 480, 300, "Field lines of a dipole", "Lines leave the positive charge and end on the negative charge. The field at the midpoint points from plus to minus.")
ch = [(1, 170, 150), (-1, 310, 150)]; fieldlines(f, ch, 0, 16, 1, .5); fieldlines(f, ch, 1, 16, -1, .5) if 0 else None
for a in (-22.5*.5, 22.5*.5, 33.75, -33.75, 56.25, -56.25):
    p = trace(ch, 310+15*math.cos(math.radians(a)), 150+15*math.sin(math.radians(a)), -1, box=(6, 6, 474, 294))
    if not (6 < p[-1][0] < 474 and 6 < p[-1][1] < 294): f.poly(p, INK, 1.8); k = min(30, len(p)-2); f.head(*p[k], math.atan2(p[k-1][1]-p[k+1][1], p[k-1][0]-p[k+1][0]), INK, 10)
f.charge(170, 150, "+", 16); f.charge(310, 150, "-", 16)
f = new("field-lines-equal", 480, 300, "Field lines of two equal positive charges", "Lines from the two charges bend away from each other. The field is zero at the midpoint.")
ch = [(1, 170, 150), (1, 310, 150)]; fieldlines(f, ch, 0, 14, 1, .5); fieldlines(f, ch, 1, 14, 1, .5); f.charge(170, 150, "+", 16); f.charge(310, 150, "+", 16); f.t(240, 158, "E = 0", 15, RED)

f = new("rod-on-axis", 480, 200, "Field on the axis of a charged rod", "A thin rod from x = 0 to x = L. The slice dx at x is a distance L + a − x from the point P.")
f.rect(50, 90, 210, 16, RED, 2, PINK); f.rect(120, 90, 14, 16, INK, 2, RED); f.circle(400, 98, 4, INK, 1, INK); f.t(400, 82, "P", 18); f.line(262, 98, 396, 98, GREY, 1.4, "5 5"); f.arrow(406, 98, 460, 98, INK, 3); f.t(446, 84, "dE", 17)
f.t(127, 78, "dq = λ dx", 16)
for a, b, l, y in ((50, 120, "x", 130), (134, 400, "r = L + a − x", 130), (50, 260, "L", 166), (260, 400, "a", 166)): f.line(a+1, y, b-1, y, INK, 1.3); f.line(a, y-5, a, y+5); f.line(b, y-5, b, y+5); f.t((a+b)/2, y+20, l, 16)

f = new("ring-on-axis", 480, 270, "Field on the axis of a charged ring", "Every element dq of the ring is a distance r from P. Sideways parts cancel in opposite pairs, leaving only the part along the axis.")
f.ellipse(120, 140, 34, 95, RED, 7); f.line(120, 140, 460, 140, GREY, 1.6, "6 5"); f.circle(120, 45, 7, INK, 2, RED); f.circle(120, 235, 7, INK, 2, RED); f.line(120, 45, 340, 140, INK, 1.8); f.line(120, 235, 340, 140, INK, 1.4, "4 4"); f.line(120, 140, 120, 50, INK, 1.4)
a = math.atan2(95, 220); f.arrow(340, 140, 340+80*math.cos(a), 140+80*math.sin(a), BLUE); f.arrow(340, 140, 340+80*math.cos(a), 140-80*math.sin(a), GREEN); f.arrow(340, 140, 462, 140, RED, 3); f.circle(340, 140, 4, INK, 1, INK)
f.t(336, 164, "P", 18, a="end"); f.t(134, 38, "dq", 17, a="start"); f.t(108, 100, "R", 17, a="end"); f.t(244, 82, "r", 18); f.t(230, 158, "x", 18); f.t(438, 124, "E", 18, RED, "start"); f.t(270, 134, "θ", 17)

f = new("plates-deflection", 480, 270, "Electron between charged plates", "An electron enters a uniform downward field and curves up toward the positive plate, then travels in a straight line.")
f.rect(110, 50, 200, 12, RED, 2, PINK); f.rect(110, 200, 200, 12, BLUE, 2, SKY)
for x in range(125, 306, 30): f.t(x, 44, "+", 17, RED, b=True); f.t(x, 230, "−", 17, BLUE, b=True)
for x in (150, 210, 270): f.arrow(x, 66, x, 196, GREEN, 1.8)
pts = [(110+200*i/30, 140-46*(i/30)**2) for i in range(31)]; f.ray([(30, 140), (110, 140)], INK); f.poly(pts, INK, 2.6); m = 92/200; f.ray([(310, 94), (440, 94-130*m)], INK); f.circle(30, 140, 6, BLUE, 2, SKY)
f.line(110, 140, 320, 140, GREY, 1.4, "5 5"); f.t(40, 124, "v_0", 18); f.t(286, 188, "E", 18, GREEN, "start"); f.line(110, 246, 310, 246, INK, 1.3); f.line(110, 240, 110, 252); f.line(310, 240, 310, 252); f.t(210, 264, "L", 17)

f = new("dipole-torque", 480, 230, "Dipole in a uniform field", "The two forces qE are equal and opposite but act at different points, so they turn the dipole toward the field direction.")
for y in (18, 46, 192, 216): f.arrow(20, y, 460, y, GREEN, 1.4)
f.t(446, 66, "E", 18, GREEN); a = math.radians(38); x1, y1, x2, y2 = 240-75*math.cos(a), 118+75*math.sin(a), 240+75*math.cos(a), 118-75*math.sin(a)
f.line(x1, y1, x2, y2, INK, 4); f.arrow(x2+15, y2, x2+95, y2, RED); f.arrow(x1-15, y1, x1-95, y1, BLUE); f.charge(x2, y2, "+", 14); f.charge(x1, y1, "-", 14); f.line(240, 118, 330, 118, GREY, 1.4, "5 5"); f.arc(240, 118, 42, 0, 38, INK, 1.6); f.t(294, 110, "θ", 18); f.t(x2+58, y2-9, "qE", 17, RED); f.t(x1-58, y1+22, "qE", 17, BLUE); f.t(222, 104, "p", 18, b=True)
