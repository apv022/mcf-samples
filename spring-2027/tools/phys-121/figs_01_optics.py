import math
from svglib import *
FIGS = []
def new(*a):
    f = Fig(*a); FIGS.append(f); return f
def hatch(f, x1, x2, y, up=False):
    x = x1
    while x < x2: f.line(x, y, x-8, y+(-9 if up else 9), GREY, 1.4); x += 12

f = new("reflection-law", 480, 270, "Law of reflection", "A ray strikes a horizontal mirror and leaves at the same angle to the dashed normal on the other side.")
f.line(40, 220, 440, 220, INK, 3); hatch(f, 50, 440, 222); f.line(240, 220, 240, 40, GREY, 1.8, "6 5")
f.ray([(90, 70), (240, 220)]); f.ray([(240, 220), (390, 70)]); f.arc(240, 220, 60, 90, 135, BLUE); f.arc(240, 220, 60, 45, 90, BLUE)
f.t(212, 142, "θ_i", 19, BLUE); f.t(270, 142, "θ_r", 19, BLUE); f.t(240, 30, "normal", 16, GREY); f.t(86, 62, "incident", 16, RED); f.t(392, 62, "reflected", 16, RED); f.t(410, 256, "mirror", 16)

f = new("plane-mirror-image", 480, 300, "Image in a plane mirror", "Two rays from a point object reflect into an eye. Extended backwards they meet the same distance behind the mirror.")
f.line(240, 30, 240, 280, INK, 3)
for y in range(40, 280, 13): f.line(240, y, 249, y-8, GREY, 1.4)
O, I = (90, 90), (390, 90)
for ey in (232, 252):
    ex = 70; yy = I[1]+(ey-I[1])*(I[0]-240)/(I[0]-ex); f.ray([O, (240, yy), (ex, ey)]); f.line(240, yy, *I, GREY, 1.8, "6 5")
f.circle(*O, 6, RED, 2, RED); f.circle(*I, 6, RED, 2, "#fff"); f.t(90, 74, "object", 17); f.t(390, 74, "virtual image", 17)
f.line(90, 40, 240, 40, INK, 1.4); f.line(240, 40, 390, 40, INK, 1.4); f.t(165, 34, "d_o", 17); f.t(322, 34, "|d_i| = d_o", 17); f.t(48, 270, "eye", 16)

def snell(f, x, y, th1, n1, n2, L=130, c=RED):
    th2 = math.asin(n1*math.sin(math.radians(th1))/n2); a = math.radians(th1)
    f.ray([(x-L*math.sin(a), y-L*math.cos(a)), (x, y), (x+L*math.sin(th2), y+L*math.cos(th2))], c); return math.degrees(th2)
f = new("refraction-snell", 480, 300, "Refraction at a boundary", "A ray passes from air into glass and bends toward the normal.")
f.rect(30, 150, 420, 130, BLUE, 1.6, SKY); f.line(240, 20, 240, 280, GREY, 1.8, "6 5"); t2 = snell(f, 240, 150, 50, 1, 1.52)
f.arc(240, 150, 52, 90, 140, BLUE); f.arc(240, 150, 60, 270, 270+t2, BLUE); f.t(207, 88, "θ_1", 19, BLUE); f.t(266, 232, "θ_2", 19, BLUE)
f.t(60, 60, "air, n_1", 17, a="start"); f.t(60, 262, "glass, n_2 > n_1", 17, a="start"); f.t(250, 34, "normal", 16, GREY, "start")

f = new("apparent-depth", 480, 320, "Apparent depth", "Rays from a coin under water bend away from the normal at the surface, so the coin appears shallower than it is.")
f.rect(30, 120, 420, 180, BLUE, 1.6, SKY); cx, cy = 150, 290; f.ellipse(cx, cy, 16, 4, INK, 2, ORANGE)
app = 120+(290-120)/1.33
for dx in (70, 84):
    th1 = math.atan2(dx, 170); th2 = math.asin(1.33*math.sin(th1)); 
    f.ray([(cx, cy-3), (cx+dx, 120), (cx+dx+100*math.tan(th2), 20)]); 
    f.line(cx+dx, 120, cx+dx-(app-120)*math.tan(th2)*0.96, 120+(app-120)*0.96, GREY, 1.8, "6 5")
f.ellipse(cx+dx-(app-120)*math.tan(th2)*0.96-2, 120+(app-120)*0.96, 14, 4, INK, 1.6, "#fff", "4 3")
f.t(60, 105, "air", 17); f.t(400, 150, "water", 17); f.t(196, 296, "coin", 16, a="start"); f.t(60, 232, "apparent", 16); f.t(60, 252, "position", 16)

f = new("total-internal-reflection", 480, 300, "Three rays from glass toward air", "Below the critical angle the ray escapes; at the critical angle it grazes the surface; above it, all light reflects.")
f.rect(20, 110, 440, 175, BLUE, 1.6, SKY)
import itertools
for x, th, lab in ((90, 28, "θ < θ_c"), (235, 41.1, "θ = θ_c"), (375, 58, "θ > θ_c")):
    f.line(x, 40, x, 190, GREY, 1.6, "5 5"); a = math.radians(th); L = 125 if th < 50 else 110
    st = (x-L*math.sin(a), 110+L*math.cos(a)); s = 1.52*math.sin(a)
    if s < .99: b = math.asin(s); f.ray([st, (x, 110), (x+75*math.sin(b), 110-75*math.cos(b))])
    elif th < 50: f.ray([st, (x, 110), (x+90, 107)])
    else: f.ray([st, (x, 110), (x+.8*L*math.sin(a), 110+.8*L*math.cos(a))])
    f.t(x, 272, lab, 17, BLUE)
f.t(24, 34, "air", 17, a="start"); f.t(30, 135, "glass", 17, a="start")

f = new("optical-fibre", 480, 200, "Light guided in an optical fibre", "A ray enters the core and zigzags by total internal reflection at the boundary with the cladding.")
f.rect(80, 40, 380, 120, GREY, 1.6, SAND); f.rect(80, 70, 380, 60, BLUE, 1.6, SKY); f.line(20, 100, 460, 100, GREY, 1.4, "6 5")
s = math.tan(math.radians(25)); f.ray([(24, 143), (80, 100), (80+30/s, 70), (80+90/s, 130), (80+150/s, 70), (80+175/s, 95)])
f.t(280, 60, "cladding, n_2", 16); f.t(400, 122, "core, n_1", 16); f.t(48, 95, "θ_a", 17, BLUE); f.t(40, 170, "air", 16)

def tip(f, x, y0, y1, c, lab, dash=None, side=1):
    f.arrow(x, y0, x, y1, c, 3.2, dash); f.t(x, y1+(-9 if y1 < y0 else 21), lab, 16, c)
def mirror(f, x, y, h, R, concave=True):
    pts = []
    for i in range(41):
        yy = -h+2*h*i/40; s = R-math.sqrt(R*R-yy*yy); pts.append((x-s if concave else x+s, y+yy))
    f.poly(pts, INK, 3.2)
    for p in pts[2::4]: f.line(p[0], p[1], p[0]+9, p[1]-6, GREY, 1.4)

f = new("concave-mirror-rays", 480, 300, "Concave mirror, object beyond C", "Three principal rays from the object tip meet in front of the mirror and form a real, inverted, smaller image.")
X, Y, F = 420, 150, 110; do, h = 330, 70; di = 1/(1/F-1/do); hi = -h*di/do
f.line(30, Y, 440, Y, GREY, 1.6); mirror(f, X, Y, 120, 2*F*2.2)
f.ray([(X-do, Y-h), (X-3, Y-h), (X-di, Y-hi), ((X-di)-60, Y-hi+60*(h/F))]); f.ray([(X-do, Y-h), (X-3, Y-hi), (60, Y-hi)], BLUE)
f.ray([(X-do, Y-h), (X-2, Y), (X-di-60, Y+h*(di+60)/do)], GREEN)
tip(f, X-do, Y, Y-h, INK, "object"); tip(f, X-di, Y, Y-hi, ORANGE, ""); f.t(X-di+24, Y-hi+26, "image", 16, ORANGE, "start")
for d, l in ((F, "F"), (2*F, "C")): f.circle(X-d, Y, 4, INK, 1, INK); f.t(X-d+(2 if l=="F" else 0), Y+22 if l=="F" else Y-10, l, 17)

f = new("convex-mirror-rays", 480, 290, "Convex mirror", "Reflected rays spread out; extended behind the mirror they meet at an upright, smaller, virtual image.")
X, Y, F = 260, 160, 100; do, h = 180, 90; di = 1/(-1/F-1/do); hi = -h*di/do
f.line(20, Y, 460, Y, GREY, 1.6); mirror(f, X, Y, 115, 420, False)
f.ray([(X-do, Y-h), (X+4, Y-h), (X-120, Y-h-120*h/F*.52)]) if 0 else None
sl = h/F; f.ray([(X-do, Y-h), (X, Y-h), (X-68, Y-h-68*sl)]); f.line(X, Y-h, X+F, Y, GREY, 1.8, "6 5")
f.ray([(X-do, Y-h), (X, Y), (X-do, Y+h)], GREEN); f.line(X, Y, X-di+20, Y-h*(-di+20)/do, GREY, 1.8, "6 5")
tip(f, X-do, Y, Y-h, INK, "object"); f.arrow(X-di, Y, X-di, Y-hi, ORANGE, 3.2, "5 4"); f.t(X-di+14, Y-hi-10, "virtual image", 16, ORANGE, "start")
f.circle(X+F, Y, 4, INK, 1, INK); f.t(X+F+4, Y+22, "F", 17); f.t(X-24, 276, "mirror", 16)

def lensrays(id, title, desc, do, F, h, X=240, Y=150, H=290, xe=None, lh=110):
    f = new(id, 480, H, title, desc); di = 1/(1/F-1/do); hi = -h*di/do; xe = xe or 460
    f.line(16, Y, 466, Y, GREY, 1.6); f.lens(X, Y, lh, F > 0)
    ends = lambda y0, m: (xe, y0+m*(xe-X))
    s1 = h/F; s3 = h/do                                  # slopes downwards (svg +y)
    T = (X-do, Y-h); f.ray([T, (X, Y-h), ends(Y-h, s1)]); f.ray([T, ends(Y, s3)], GREEN)
    if F > 0 and do > F: f.ray([T, (X, Y-hi), (xe, Y-hi)], BLUE)
    if di < 0:
        xi, yi = X+di, Y-hi; f.line(X, Y-h, xi, yi, GREY, 1.8, "6 5"); f.line(*T, xi, yi, GREY, 1.8, "6 5") if F > 0 else None
    for s in (-1, 1): f.circle(X+s*abs(F), Y, 4, INK, 1, INK); f.t(X+s*abs(F), Y+22, "F", 17)
    return f, di, hi, X, Y
f, di, hi, X, Y = lensrays("converging-lens-real", "Converging lens, real image", "Three principal rays from the object tip cross on the far side and form a real, inverted image.", 180, 75, 65)
tip(f, X-180, Y, Y-65, INK, "object"); tip(f, X+di, Y, Y-hi, ORANGE, ""); f.t(X+di+36, Y-12, "real image", 16, ORANGE)
f.t(150, 280, "d_o", 17); f.t(305, 280, "d_i", 17); f.line(60, 262, 240, 262, INK, 1.3); f.line(240, 262, 240+di, 262, INK, 1.3); f.line(240, 256, 240, 268); f.line(60, 256, 60, 268); f.line(240+di, 256, 240+di, 268)
f, di, hi, X, Y = lensrays("magnifier-rays", "Converging lens used as a magnifier", "With the object inside the focal length the outgoing rays diverge; traced back they meet at an upright, enlarged, virtual image.", 60, 110, 45, 260, 180, 290, 400, 88)
f.arrow(X-60, Y, X-60, Y-45, INK, 3.2); f.t(X-60, Y+22, "object", 16); f.arrow(X+di, Y, X+di, Y-hi, ORANGE, 3.2, "5 4"); f.t(X+di-8, Y-hi-10, "virtual image", 16, ORANGE)
f, di, hi, X, Y = lensrays("diverging-lens-rays", "Diverging lens", "The parallel ray bends away as if from the near focal point. The image is upright, smaller and virtual, on the object's side.", 180, -100, 85, 260, 160, 290, 340)
tip(f, X-180, Y, Y-85, INK, "object"); f.line(X, Y-85, X-100, Y, GREY, 1.8, "6 5"); f.arrow(X+di, Y, X+di, Y-hi, ORANGE, 3.2, "5 4"); f.t(X+di+6, Y+22, "", 16); f.t(X+di-2, Y+44, "virtual image", 16, ORANGE)

f = new("two-lens-system", 480, 240, "Two lenses in a row", "The image made by lens 1 is the object for lens 2. Its distance from lens 2 is the separation minus the first image distance.")
Y = 110; f.line(16, Y, 466, Y, GREY, 1.6); f.lens(140, Y, 75); f.lens(340, Y, 75)
tip(f, 40, Y, 70, INK, "object"); tip(f, 225, Y, 140, ORANGE, "image 1"); tip(f, 435, Y, 55, GREEN, "image 2")
f.t(140, 26, "lens 1", 16, BLUE); f.t(340, 26, "lens 2", 16, BLUE)
for a, b, l, y in ((40, 140, "d_{o1}", 196), (140, 225, "d_{i1}", 196), (225, 340, "d_{o2} = L − d_{i1}", 196), (340, 435, "d_{i2}", 196)):
    f.line(a+2, y, b-2, y, INK, 1.3); f.line(a, y-6, a, y+6); f.line(b, y-6, b, y+6); f.t((a+b)/2, y+24, l, 16)

f = new("eye-correction", 480, 330, "Short sight and its correction", "Above: parallel rays focus in front of the retina of a short-sighted eye. Below: a diverging lens spreads them so they focus on the retina.")
for k, y in enumerate((80, 240)):
    f.circle(350, y, 62, INK, 2, "#fff"); f.lens(298, y, 24); f.path(f"M408,{y-24} Q416,{y} 408,{y+24}", ORANGE, 5)
    for s in (-1, 1):
        if k == 0: f.ray([(40, y+s*18), (298, y+s*18), (378, y)]); f.line(378, y, 408, y-s*7, RED, 2.2)
        else: f.ray([(40, y+s*12), (180, y+s*12), (298, y+s*18), (411, y)])
    f.t(440, y+5, "retina", 15, ORANGE, "middle")
f.lens(180, 240, 34, False); f.t(20, 28, "uncorrected", 17, a="start"); f.t(20, 192, "with diverging lens", 17, a="start")

f = new("refracting-telescope", 480, 250, "Refracting telescope", "Parallel rays from a distant star are focused by the objective; the eyepiece, one focal length beyond that point, makes them parallel again at a larger angle.")
Y = 125; fo, fe = 260, 70; x1, x2 = 70, 400; f.line(16, Y, 466, Y, GREY, 1.6); f.lens(x1, Y, 85); f.lens(x2, Y, 60); yi = Y+26
for yy in (-46, 0, 46):
    y1 = Y+yy; f.ray([(16, y1-54*26/fo), (x1, y1)]); y2 = y1+(yi-y1)*(x2-x1)/fo; f.ray([(x1, y1), (x1+fo, yi)]); f.ray([(x1+fo, yi), (x2, y2)], heads=False); f.ray([(x2, y2), (466, y2-(66)*26/fe)], heads=False)
f.circle(x1+fo, yi, 4, ORANGE, 2, ORANGE); f.t(x1, 28, "objective", 16, BLUE); f.t(x2, 54, "eyepiece", 16, BLUE)
f.line(x1, 222, x1+fo, 222, INK, 1.3); f.line(x1+fo, 222, x2, 222, INK, 1.3); [f.line(x, 216, x, 228) for x in (x1, x1+fo, x2)]; f.t(200, 244, "f_o", 17); f.t(365, 244, "f_e", 17)

f = new("lens-bench", 480, 190, "Lens bench for the lab", "A lit object, a converging lens and a screen on a straight ruler, with object distance and image distance marked.")
f.rect(20, 120, 440, 14, INK, 1.8, SAND)
for i in range(23): f.line(20+20*i, 120, 20+20*i, 126 if i % 5 else 131, INK, 1.2)
f.rect(40, 66, 12, 54, INK, 2, "#fff6c9"); f.arrow(58, 108, 58, 78, RED, 3); f.lens(200, 88, 34); f.line(200, 120, 200, 122); f.rect(420, 50, 7, 70, INK, 2, "#fff"); f.arrow(414, 74, 414, 112, ORANGE, 3)
f.t(46, 56, "lit object", 16); f.t(200, 44, "lens", 16); f.t(418, 40, "screen", 16)
f.line(58, 154, 200, 154, INK, 1.3); f.line(200, 154, 420, 154, INK, 1.3); [f.line(x, 148, x, 160) for x in (58, 200, 420)]; f.t(129, 178, "d_o", 17); f.t(310, 178, "d_i", 17)
