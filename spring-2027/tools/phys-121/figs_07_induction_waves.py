import math
from svglib import *
FIGS = []
def new(*a):
    f = Fig(*a); FIGS.append(f); return f
def curve(f, x0, y0, w, amp, fn, c, n=240, wd=2.6, dash=None): f.poly([(x0+w*i/n, y0-amp*fn(i/n)) for i in range(n+1)], c, wd, dash=dash)

f = new("lenz-magnet", 480, 240, "Magnet approaching a ring", "A magnet's north pole moves toward a ring. The induced current makes a field that points back toward the magnet and pushes it away.")
f.rect(40, 96, 70, 40, BLUE, 2, SKY); f.rect(110, 96, 70, 40, RED, 2, PINK); f.t(75, 123, "S", 20, BLUE, b=True); f.t(145, 123, "N", 20, RED, b=True); f.arrow(70, 74, 150, 74, INK, 3); f.t(110, 62, "v", 19)
for y, e in ((104, 52), (116, 104), (128, 180)): f.arrow(184, y, 262, e+0 if y != 116 else 116, GREEN, 1.8)
f.ellipse(320, 116, 26, 84, ORANGE, 5); f.head(294.5, 128, math.pi/2 if 0 else -math.pi/2, ORANGE, 15); f.arrow(376, 116, 250+20, 116, BLUE, 2.6) if 0 else None
f.arrow(440, 116, 350, 116, BLUE, 3.2); f.t(402, 102, "B_{ind}", 18, BLUE); f.t(222, 48, "B (growing)", 16, GREEN); f.t(320, 226, "induced current", 16, ORANGE)

f = new("sliding-rod", 480, 262, "Rod sliding on rails", "A rod of length ℓ moves right on rails joined by a resistor, in a field into the page. The induced current runs counter-clockwise and the magnetic force on the rod opposes its motion.")
f.crosses(90, 72, 440, 190, 44); f.line(60, 40, 450, 40, INK, 4); f.line(60, 212, 450, 212, INK, 4); f.R(60, 40, 60, 212, "R", -16); f.rect(290, 30, 12, 192, INK, 2, "#cbd5e1"); f.arrow(302, 100, 372, 100, BLUE, 3.4); f.t(384, 94, "v", 19, BLUE); f.arrow(290, 160, 222, 160, RED, 3.4); f.t(214, 150, "F", 19, RED); f.arrow(296, 150, 296, 108, ORANGE, 3); f.t(280, 128, "I", 19, ORANGE); f.arrow(190, 28, 130, 28, ORANGE, 2.6); f.t(160, 20, "I", 17, ORANGE); f.line(424, 44, 424, 208, INK, 1.3); f.rect(414, 114, 20, 24, "#fff", 0, "#fff"); f.t(424, 133, "ℓ", 18); f.line(66, 234, 288, 234, INK, 1.3); f.t(176, 248, "x", 17)

f = new("generator", 480, 230, "Rotating coil generator", "A coil turning in a uniform field gives a flux that varies as a cosine and an emf that varies as a sine, largest when the flux is zero.")
for y in (50, 95, 140): f.arrow(16, y, 176, y, GREEN, 1.8)
f.t(166, 34, "B", 18, GREEN); a = math.radians(40); f.line(96-52*math.sin(a), 95-52*math.cos(a), 96+52*math.sin(a), 95+52*math.cos(a), INK, 6); f.arrow(96, 95, 96+48*math.cos(a), 95-48*math.sin(a), RED, 3); f.t(148, 62, "A", 18, RED, b=True); f.arc(96, 95, 62, 130, 178, BLUE, 2.4); f.head(96-62, 95+2, math.pi/2, BLUE, 11); f.t(22, 74, "ω", 19, BLUE); f.t(96, 200, "coil seen from the side", 15)
f.arrow(210, 105, 468, 105, INK, 2); f.arrow(210, 200, 210, 20, INK, 2); f.t(466, 126, "t", 17); curve(f, 210, 105, 235, 62, lambda u: math.cos(4*math.pi*u), GREEN, dash="8 5"); curve(f, 210, 105, 235, 62, lambda u: math.sin(4*math.pi*u), RED); f.t(226, 34, "Φ", 18, GREEN, "start"); f.t(256, 34, "ε", 19, RED, "start")

f = new("transformer", 480, 230, "Transformer", "Two coils share an iron core, so the same changing flux passes through every turn of both.")
f.rect(150, 30, 180, 160, INK, 2.4, "#e5e7eb"); f.rect(190, 66, 100, 88, INK, 2.4, "#fff")
for i in range(6): y = 68+15*i; f.path(f"M144,{y+7} L196,{y}", RED, 3.2)
for i in range(3): y = 84+22*i; f.path(f"M284,{y} L336,{y+7}", BLUE, 3.2)
f.wire((144, 75), (90, 75), (60, 75)); f.wire((144, 150), (60, 150)); f.wire((336, 91), (420, 91)); f.wire((336, 135), (420, 135)); f.M(60, 75, 60, 150, "~", "", 20); f.t(38, 118, "V_1", 18, a="end"); f.R(420, 80, 420, 146, "", 16); f.t(446, 118, "V_2", 18); f.t(106, 118, "N_1", 18, RED); f.t(370, 118, "N_2", 18, BLUE); f.t(240, 216, "iron core carries Φ", 16)

f = new("rl-circuit", 480, 270, "RL circuit and its current", "After the switch closes the current rises toward ε/R with time constant L/R.")
f.B(40, 90, 40, 180, "ε", 22); f.wire((40, 90), (40, 50)); f.S(40, 50, 110, 50); f.R(110, 50, 200, 50, "R", 16); f.wire((200, 50), (210, 50), (210, 80)); f.L(210, 80, 210, 190, "L", -20); f.wire((210, 190), (210, 220), (40, 220), (40, 180))
f.axes(270, 220, 466, 40, "t", "I"); curve(f, 270, 220, 180, 130, lambda u: 1-math.exp(-4.2*u), RED); f.line(270, 90, 456, 90, GREY, 1.6, "6 5"); f.t(456, 82, "ε/R", 16, a="end"); X = 270+180/4.2; f.line(X, 220, X, 220-130*.632, GREY, 1.5, "4 4"); f.line(270, 220-130*.632, X, 220-130*.632, GREY, 1.5, "4 4"); f.t(X, 242, "L/R", 16); f.t(X+8, 150, "63%", 15, a="start")

f = new("lc-oscillation", 480, 250, "LC oscillation", "Charge and current vary as cosine and sine. Energy moves back and forth between the capacitor and the inductor.")
f.arrow(30, 80, 466, 80, INK, 2); curve(f, 30, 80, 410, 50, lambda u: math.cos(4*math.pi*u), BLUE); curve(f, 30, 80, 410, 50, lambda u: -math.sin(4*math.pi*u), RED, dash="8 5"); f.t(40, 24, "Q", 18, BLUE, "start"); f.t(180, 24, "I", 18, RED); 
f.arrow(30, 220, 466, 220, INK, 2); curve(f, 30, 220, 410, 60, lambda u: math.cos(4*math.pi*u)**2, BLUE); curve(f, 30, 220, 410, 60, lambda u: math.sin(4*math.pi*u)**2, RED, dash="8 5"); f.t(36, 152, "U_C", 17, BLUE, "start"); f.t(88, 152, "U_L", 17, RED); f.t(464, 242, "t", 17)

f = new("phasor-triangle", 480, 240, "Phasors and the impedance triangle", "Resistor voltage lies along the current. Inductor voltage leads by 90 degrees and capacitor voltage lags by 90 degrees. Their sum gives impedance Z at phase angle φ.")
ox, oy = 90, 140; f.arrow(ox, oy, ox+110, oy, INK, 3); f.t(ox+126, oy+6, "R", 18); f.arrow(ox, oy, ox, oy-110, BLUE, 3); f.t(ox-10, oy-96, "X_L", 18, BLUE, "end"); f.arrow(ox, oy, ox, oy+55, ORANGE, 3); f.t(ox-10, oy+52, "X_C", 18, ORANGE, "end"); f.t(130, 226, "current along R", 15)
ox, oy = 290, 180; f.arrow(ox, oy, ox+120, oy, INK, 3); f.arrow(ox+120, oy, ox+120, oy-90, GREEN, 3); f.arrow(ox, oy, ox+120, oy-90, RED, 3.4); f.t(ox+60, oy+22, "R", 18); f.t(ox+126, oy-40, "X_L−X_C", 16, GREEN, "start"); f.rect(ox+124, oy-56, 0, 0); f.t(ox+44, oy-56, "Z", 20, RED); f.arc(ox, oy, 40, 0, 37, INK, 1.6); f.t(ox+54, oy-12, "φ", 18)

f = new("resonance-curve", 480, 240, "Resonance curves", "Current amplitude against frequency for a small and a large resistance. Both peak at the resonance frequency, and the small resistance gives a tall narrow peak.")
f.axes(44, 200, 462, 22, "ω", "I"); cur = lambda R: (lambda u: 1/math.hypot(R, 3*((.25+u*1.5)-1/(.25+u*1.5))))
curve(f, 60, 200, 385, 52, cur(.35), RED); curve(f, 60, 200, 385, 52, cur(1.0), BLUE, dash="8 5"); x = 60+385*.5; f.line(x, 200, x, 40, GREY, 1.5, "4 4"); f.t(x, 222, "ω_0 = 1/√(LC)", 16); f.t(x+22, 66, "small R", 16, RED, "start"); f.t(x-70, 146, "large R (dashed)", 16, BLUE, "end")

f = new("displacement-current", 480, 240, "Charging capacitor and Ampère's law", "A wire charges a capacitor. Between the plates no charge flows, but the growing electric field acts as a displacement current.")
f.line(20, 120, 180, 120, RED, 5); f.arrow(60, 120, 120, 120, RED, 5, s=15); f.line(300, 120, 460, 120, RED, 5); f.arrow(350, 120, 410, 120, RED, 5, s=15); f.rect(180, 50, 10, 140, INK, 2, PINK); f.rect(290, 50, 10, 140, INK, 2, SKY); f.t(90, 104, "I", 19, RED); f.t(380, 104, "I", 19, RED)
for y in (68, 94, 120, 146, 172): f.arrow(194, y, 286, y, GREEN, 2)
f.t(240, 40, "E growing", 16, GREEN); f.ellipse(140, 120, 12, 60, BLUE, 2.4, "none", "6 4"); f.t(134, 208, "path in Ampère's law", 16, BLUE); f.t(240, 232, "", 14)

f = new("em-wave", 480, 260, "Electromagnetic wave", "Electric field E along y and magnetic field B along z vary in step and at right angles to each other while the wave moves along x.")
f.arrow(30, 130, 466, 130, INK, 2); f.t(462, 154, "x, c", 17); W = 390
for i in range(0, 53):
    u = i/52; e = 80*math.sin(4*math.pi*u); x = 30+W*u; f.line(x, 130, x, 130-e, "#f0a79d", 1.4); f.line(x, 130, x-e*.38, 130+e*.42, "#a5c4ef", 1.4)
curve(f, 30, 130, W, 80, lambda u: math.sin(4*math.pi*u), RED, wd=3); f.poly([(30+W*i/240-80*math.sin(4*math.pi*i/240)*.38, 130+80*math.sin(4*math.pi*i/240)*.42) for i in range(241)], BLUE, 3)
f.t(100, 38, "E", 20, RED, "start"); f.t(38, 180, "B", 20, BLUE); f.line(78.75, 236, 273.75, 236, INK, 1.4); f.line(78.75, 230, 78.75, 242); f.line(273.75, 230, 273.75, 242); f.t(176, 256, "λ", 18)

f = new("polarizers", 480, 230, "Light through two polarizers", "Unpolarized light loses half its intensity at the first polarizer. The second passes the fraction cos squared of the angle between the axes.")
for x, ang, lab in ((150, 0, "axis 1"), (310, 35, "axis 2")):
    f.ellipse(x, 105, 26, 72, INK, 2.2, "#eef2ff"); a = math.radians(ang); f.line(x-.36*60*math.sin(a)*1, 105+60*math.cos(a), x+.36*60*math.sin(a), 105-60*math.cos(a), RED, 3.2); f.t(x, 206, lab, 16, RED)
f.arrow(16, 105, 118, 105, ORANGE, 3); f.arrow(180, 105, 278, 105, ORANGE, 3); f.arrow(340, 105, 450, 105, ORANGE, 3); f.t(64, 92, "I_0", 18); f.t(230, 92, "I_0/2", 18); f.t(398, 90, "(I_0/2)cos^2θ", 17); 
for d in (0, 60, 120): b = math.radians(d); f.line(64-22*math.cos(b), 140-22*math.sin(b), 64+22*math.cos(b), 140+22*math.sin(b), INK, 1.8)
