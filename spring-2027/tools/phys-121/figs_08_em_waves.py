import math
from svglib import *
FIGS = []
def new(*a):
    f = Fig(*a); FIGS.append(f); return f

f = new("wave-loops", 480, 260, "Two thin loops for deriving the wave equation", "Along the x axis, one narrow loop stands in the x-y plane with E along its sides, and another lies in the x-z plane with B along its sides.")
f.arrow(20, 130, 466, 130, INK, 2); f.t(460, 154, "x", 18)
f.rect(110, 40, 46, 90, INK, 2, PINK); f.arrow(110, 122, 110, 62, RED, 3.2); f.arrow(156, 122, 156, 46, RED, 3.2); f.t(98, 84, "E(x)", 17, RED, "end"); f.t(166, 72, "E(x+dx)", 17, RED, "start"); f.t(133, 152, "dx", 16); f.t(133, 28, "loop in the xy plane (Faraday)", 15)
f.poly([(320, 130), (366, 130), (330, 206), (284, 206)], INK, 2, SKY, close=True); f.arrow(317, 137, 293, 187, BLUE, 3.2); f.arrow(363, 137, 332.5, 201, BLUE, 3.2); f.t(290, 164, "B(x)", 17, BLUE, "end"); f.t(360, 180, "B(x+dx)", 17, BLUE, "start"); f.t(343, 120, "dx", 16); f.t(310, 236, "loop in the xz plane (Ampère-Maxwell)", 15)

f = new("em-spectrum", 480, 200, "The electromagnetic spectrum", "Kinds of electromagnetic wave in order of falling wavelength, from radio to gamma rays. Visible light is a very narrow band.")
X = lambda lg: 20+(3-lg)*440/15     # log10 of wavelength in m, 3 .. -12
bands = [("radio", 3, 0, "#e5e7eb"), ("micro-", 0, -3, "#dbe9fb"), ("infrared", -3, -6.15, "#fbe3df"), ("", -6.15, -6.4, "#7bc47f"), ("UV", -6.4, -8, "#e9dcf8"), ("X-ray", -8, -11, "#dff3e6"), ("γ", -11, -12, "#f7ecd5")]
for n, a, b, c in bands:
    f.rect(X(a), 60, X(b)-X(a), 50, INK, 1.6, c)
    if n and n != "micro-": f.t((X(a)+X(b))/2, 91, n, 16)
f.t((X(0)+X(-3))/2, 82, "micro-", 16); f.t((X(0)+X(-3))/2, 100, "wave", 16)
f.line((X(-6.15)+X(-6.4))/2, 58, (X(-6.15)+X(-6.4))/2, 40, INK, 1.6); f.t((X(-6.15)+X(-6.4))/2, 32, "visible, 400 to 700 nm", 16)
for lg, s in ((3, "1 km"), (0, "1 m"), (-3, "1 mm"), (-6, "1 µm"), (-9, "1 nm"), (-12, "1 pm")):
    f.line(X(lg), 110, X(lg), 120, INK, 1.8); f.t(X(lg), 138, s, 15, a="start" if lg == 3 else "end" if lg == -12 else "middle")
f.arrow(20, 162, 460, 162, INK, 2); f.t(240, 186, "shorter wavelength, higher frequency", 16)

f = new("brewster", 480, 270, "Polarization by reflection at Brewster's angle", "At Brewster's angle the reflected and refracted rays are perpendicular, and the reflected light is polarized perpendicular to the plane of the page.")
tb = math.radians(56.3); t2 = math.radians(33.7); ox, oy = 230, 130
f.rect(20, oy, 440, 130, "#fff", 0, SKY); f.line(20, oy, 460, oy, INK, 2.4); f.line(ox, 16, ox, 250, GREY, 1.6, "6 5")
L = 170; f.ray([(ox-L*math.sin(tb), oy-L*math.cos(tb)), (ox, oy)], ORANGE, 2.8); f.ray([(ox, oy), (ox+L*math.sin(tb), oy-L*math.cos(tb))], RED, 2.8); f.ray([(ox, oy), (ox+140*math.sin(t2), oy+140*math.cos(t2))], ORANGE, 2.8)
f.arc(ox, oy, 46, 90, 90+56.3, INK, 1.8); f.t(ox-30, oy-52, "θ_B", 18); f.arc(ox, oy, 46, 90-56.3, 90, INK, 1.8); f.t(ox+30, oy-52, "θ_B", 18)
a = (math.sin(tb), -math.cos(tb)); b = (math.sin(t2), math.cos(t2)); s = 18; f.poly([(ox+s*a[0], oy+s*a[1]), (ox+s*(a[0]+b[0]), oy+s*(a[1]+b[1])), (ox+s*b[0], oy+s*b[1])], INK, 1.8); f.t(ox+50, oy+26, "90°", 17, a="start")
for q in (.42, .78): f.circle(ox+L*q*a[0], oy+L*q*a[1], 4.5, INK, 1, INK); f.circle(ox-L*q*a[0], oy+L*q*a[1], 4.5, INK, 1, INK)
for q in (.3, .9):
    x, y = ox-L*q*a[0], oy+L*q*a[1]; n = (math.cos(tb), -math.sin(tb)); f.line(x-13*n[0], y-13*n[1], x+13*n[0], y+13*n[1], INK, 2.4)
f.t(390, 62, "• E out of page", 15, a="middle") if 0 else None
f.t(462, 24, "reflected: E ⟂ page only", 15, RED, "end"); f.t(26, 24, "both directions", 15, ORANGE, "start"); f.t(32, 246, "glass or water, n_2", 16, a="start"); f.t(32, 122, "air, n_1", 16, a="start")

f = new("sail-tilt", 480, 250, "Forces on a tilted solar sail", "Sunlight comes from the left. The sail's normal makes angle alpha with the light. The force on a reflecting sail points along the normal and has a part along the orbit.")
for y in (60, 100, 140, 180): f.arrow(20, y, 130, y, ORANGE, 2.4)
f.t(74, 44, "sunlight", 16, ORANGE); al = math.radians(35); cx, cy = 210, 140; t = (math.sin(al), math.cos(al)); f.line(cx-84*t[0], cy-84*t[1], cx+84*t[0], cy+84*t[1], INK, 7); f.t(272, 226, "sail", 16, a="start")
n = (math.cos(al), -math.sin(al)); f.arrow(cx, cy, cx+140*n[0], cy+140*n[1], RED, 3.6); f.t(cx+140*n[0]+10, cy+140*n[1]-4, "F", 21, RED, "start"); f.line(cx, cy, cx+190, cy, GREY, 1.6, "6 5"); f.arc(cx, cy, 58, 0, 35, INK, 1.8); f.t(cx+74, cy-14, "α", 19)
X1 = cx+140*n[0]; f.arrow(X1, cy, X1, cy+140*n[1]+12, GREEN, 3); f.t(X1+10, cy-26, "F sin α", 17, GREEN, "start"); f.t(X1+10, cy-8, "along the orbit", 14, GREEN, "start")
f.t(340, 164, "away from the Sun", 14, GREY)
