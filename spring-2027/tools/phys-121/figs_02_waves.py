import math
from svglib import *
FIGS = []
def new(*a):
    f = Fig(*a); FIGS.append(f); return f
def curve(f, x0, y0, w, amp, fn, c, n=240, wd=2.4, dash=None): f.poly([(x0+w*i/n, y0-amp*fn(i/n)) for i in range(n+1)], c, wd, dash=dash)

f = new("superposition", 480, 338, "Constructive and destructive interference", "Left: two waves in step add to a wave of double amplitude. Right: two waves half a wavelength apart cancel.")
s = lambda ph: (lambda u: math.sin(4*math.pi*u+ph))
for x0, ph, l1, l2 in ((25, 0, "in step", "Δr = mλ"), (255, math.pi, "opposite", "Δr = (m + ½)λ")):
    curve(f, x0, 80, 200, 24, s(0), BLUE); curve(f, x0, 150, 200, 24, s(ph), GREEN); f.line(x0, 260, x0+200, 260, GREY, 1.2)
    if ph == 0: curve(f, x0, 260, 200, 48, s(0), RED)
    else: f.line(x0, 260, x0+200, 260, RED, 3)
    f.t(x0+100, 30, l1, 17); f.t(x0+100, 325, l2, 17); f.t(x0+100, 194, "sum", 16, RED)

f = new("double-slit-geometry", 480, 310, "Double-slit geometry", "Two slits a distance d apart send light to a point P at height y on a distant screen. The lower path is longer by d sin θ.")
sx, s1, s2, px, py, my = 110, 120, 180, 440, 60, 150
for a, b in ((20, s1-5), (s1+5, s2-5), (s2+5, 280)): f.line(sx, a, sx, b, INK, 5)
for y in (70, 105, 195, 230): f.arrow(24, y, 80, y, RED, 1.8)
f.line(98, s1, 98, s2, INK, 1.2)
f.line(px, 20, px, 280, INK, 3); f.line(sx, my, px, my, GREY, 1.6, "6 5"); f.line(sx, my, px, py, GREY, 1.6, "6 5"); f.ray([(sx, s1), (px, py)], heads=False); f.ray([(sx, s2), (px, py)], BLUE, heads=False)
th = math.atan2(my-py, px-sx); k = 60*math.sin(th); f.line(sx, s1, sx+k*math.cos(th), s2-k*math.sin(th), INK, 1.8); f.line(sx, s2, sx+k*math.cos(th), s2-k*math.sin(th), ORANGE, 5)
f.t(162, 206, "Δr = d sin θ", 16, ORANGE, "start"); f.t(92, 156, "d", 18, a="end"); f.t(222, 143, "θ", 18); f.t(456, 66, "P", 18); f.line(454, 78, 454, 150, INK, 1.4); f.t(466, 120, "y", 18)
f.line(sx, 296, px, 296, INK, 1.4); f.t(275, 290, "L (much larger than d)", 16); f.t(394, 34, "screen", 16)

f = new("double-slit-intensity", 480, 230, "Double-slit pattern", "Equal bright fringes spaced λL/d apart, for slits so narrow that the single-slit envelope can be ignored.")
f.axes(30, 170, 462, 24, "", "I"); curve(f, 30, 170, 420, 110, lambda u: math.cos(math.pi*(u-.5)*5)**2, RED, 500)
for m in range(-2, 3): f.line(240+84*m, 170, 240+84*m, 176); f.t(240+84*m, 194, f"m = {m}".replace("-", "−"), 14)
f.t(240, 220, "position y on the screen", 16); f.line(240, 46, 324, 46, INK, 1.4); f.t(282, 38, "Δy = λL/d", 16)

f = new("thin-film", 480, 290, "Reflections from a thin film", "Ray 1 reflects from the top of the film and ray 2 from the bottom. Ray 2 travels an extra 2t inside the film.")
f.rect(20, 120, 440, 70, BLUE, 1.6, SKY); f.rect(20, 190, 440, 85, GREY, 1.6, SAND)
f.ray([(120, 20), (185, 120), (250, 20)]); f.ray([(185, 120), (222, 190), (259, 120), (324, 20)], BLUE)
f.t(258, 34, "1", 18, RED, "start"); f.t(332, 34, "2", 18, BLUE, "start"); f.t(30, 60, "air, n_1", 16, a="start"); f.t(30, 160, "film, n_f", 16, a="start"); f.t(30, 236, "base, n_s", 16, a="start")
f.line(430, 122, 430, 188, INK, 1.4); f.head(430, 121, -math.pi/2, INK, 9); f.head(430, 189, math.pi/2, INK, 9); f.t(412, 161, "t", 18)

f = new("single-slit", 480, 300, "Single-slit diffraction", "A slit of width a. For the first dark fringe, each ray from the top half cancels one from the bottom half a distance a/2 below it.")
sx = 90
f.line(sx, 20, sx, 85, INK, 6); f.line(sx, 205, sx, 280, INK, 6)
for y in (95, 145, 195): f.arrow(24, y, 72, y, RED, 1.8)
th = math.radians(24)
for i, y in enumerate((88, 145, 202)): f.ray([(sx, y), (sx+190, y-190*math.tan(th))], [RED, GREEN, BLUE][i])
k = 57*math.sin(th); f.line(sx, 88, sx+2*k*math.cos(th), 202-2*k*math.sin(th), GREY, 1.6); f.line(sx, 202, sx+2*k*math.cos(th), 202-2*k*math.sin(th), ORANGE, 5); f.t(140, 212, "a sin θ", 16, ORANGE, "start")
f.t(66, 126, "a", 18, a="end"); f.line(76, 88, 76, 202, INK, 1.2)
x0, y0 = 310, 150; f.line(x0, 24, x0, 276, INK, 2)
sinc = lambda b: 1 if abs(b) < 1e-9 else (math.sin(b)/b)**2
f.poly([(x0+120*sinc((y-y0)/38*math.pi), y) for y in range(26, 275)], RED, 2.4); f.t(330, 116, "first dark fringe", 14, a="start"); f.t(372, 290, "intensity", 16)

f = new("rayleigh", 480, 240, "Two point images and the Rayleigh criterion", "Left: well separated images. Middle: just resolved, the centre of one on the first dark ring of the other. Right: not resolved.")
for x0, sep, lab in ((15, 2.2, "resolved"), (170, 1.0, "just resolved"), (325, .5, "not resolved")):
    g = lambda u, c: sinc(math.pi*(u-c)); w = 140; F1 = lambda t: g((t-.5)*5, -sep/2); F2 = lambda t: g((t-.5)*5, sep/2)
    f.line(x0, 180, x0+w, 180, INK, 1.6); curve(f, x0, 180, w, 78, F1, BLUE, wd=1.6, dash="5 4"); curve(f, x0, 180, w, 78, F2, GREEN, wd=1.6, dash="5 4"); curve(f, x0, 180, w, 78, lambda t: F1(t)+F2(t), RED); f.t(x0+w/2, 212, lab, 16)
