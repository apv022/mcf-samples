#!/usr/bin/env python3
"""Draws every SVG of CHEM 121 into chem-121/assets/images. Run: python3 figures.py"""
import math, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'chem-121', 'assets', 'images')
INK, GREY, BLUE, RED, GREEN, GOLD, PALE = '#1b1f24', '#6b7280', '#1d5fae', '#b3261e', '#21704a', '#9a6700', '#e8eef7'
TITLES = {}
def esc(s): return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
class S:
    def __init__(s, name, title, w=360, h=240):
        s.n, s.t, s.w, s.h, s.b, s.halo = name, title, w, h, [], ''; TITLES[name] = title
    def raw(s, x): s.b.append(x); return s
    def line(s, x1, y1, x2, y2, c=INK, w=1.5, d='', a=''): return s.raw(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else '') + (f' marker-end="url(#{a}{c[1:]})"' if a else '') + '/>')
    def arrow(s, x1, y1, x2, y2, c=INK, w=1.6, d=''): return s.line(x1, y1, x2, y2, c, w, d, 'a')
    def text(s, x, y, t, sz=13, c=INK, an='middle', wt='normal', it=False): return s.raw(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" fill="{c}" text-anchor="{an}" font-weight="{wt}"' + (' font-style="italic"' if it else '') + s.halo + f'>{esc(t)}</text>')
    def circ(s, x, y, r, f='none', c=INK, w=1.5, o=1): return s.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{w}" fill-opacity="{o}"/>')
    def ell(s, x, y, rx, ry, f='none', c=INK, w=1.5, o=1, rot=0): return s.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{c}" stroke-width="{w}" fill-opacity="{o}" transform="rotate({rot} {x:.1f} {y:.1f})"/>')
    def rect(s, x, y, w, h, f='none', c=INK, sw=1.5, r=0, o=1): return s.raw(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}" fill-opacity="{o}"/>')
    def path(s, d, c=INK, f='none', w=1.8, da='', o=1): return s.raw(f'<path d="{d}" stroke="{c}" fill="{f}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" fill-opacity="{o}"' + (f' stroke-dasharray="{da}"' if da else '') + '/>')
    def poly(s, pts, c=INK, f='none', w=1.8, close=False, da='', o=1): return s.path('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ('Z' if close else ''), c, f, w, da, o)
    def save(s):
        mk = ''.join(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0,0L10,5L0,10Z" fill="{c}"/></marker>' for c in (INK, GREY, BLUE, RED, GREEN, GOLD))
        os.makedirs(OUT, exist_ok=True)
        open(os.path.join(OUT, s.n + '.svg'), 'w', encoding='utf8').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" font-family="Inter, Arial, Helvetica, sans-serif" role="img"><title>{esc(s.t)}</title><defs>{mk}</defs><rect width="{s.w}" height="{s.h}" fill="#ffffff"/>' + ''.join(s.b) + '</svg>\n')
HALO = ' paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"'
class Ax:
    """Axes box with data -> pixel mapping."""
    def __init__(s, g, x0, y0, w, h, xr, yr, xl, yl, xt=(), yt=(), fx=str, fy=str):
        s.g, s.x0, s.y0, s.w, s.h, s.xr, s.yr = g, x0, y0, w, h, xr, yr
        g.line(x0, y0+h, x0+w, y0+h).line(x0, y0, x0, y0+h)
        for t in xt: x = s.X(t); g.line(x, y0+h, x, y0+h+4); g.text(x, y0+h+17, fx(t), 12)
        for t in yt: y = s.Y(t); g.line(x0-4, y, x0, y); g.text(x0-7, y+4, fy(t), 12, an='end')
        g.text(x0+w/2, y0+h+33, xl, 13)
        g.raw(f'<text transform="translate({x0-(17+7.4*max(len(fy(t)) for t in yt) if yt else 10):.0f} {y0+h/2:.0f}) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">{esc(yl)}</text>')
    def X(s, v): return s.x0+(v-s.xr[0])/(s.xr[1]-s.xr[0])*s.w
    def Y(s, v): return s.y0+s.h-(v-s.yr[0])/(s.yr[1]-s.yr[0])*s.h
    def curve(s, f, a, b, c=INK, w=2.2, d='', n=160):
        s.g.poly([(s.X(a+(b-a)*i/n), s.Y(f(a+(b-a)*i/n))) for i in range(n+1)], c, w=w, da=d)
    def pts(s, P, c=BLUE, r=3.5):
        for x, y in P: s.g.circ(s.X(x), s.Y(y), r, c, c)

# ---------- laboratory ----------
def whmis():
    g = S('whmis-pictograms', 'The nine WHMIS pictograms, simplified', 360, 400)
    N = [('Flame', 'catches fire'), ('Flame over circle', 'oxidizer'), ('Gas cylinder', 'gas under pressure'), ('Corrosion', 'burns skin, metal'), ('Exploding bomb', 'explosive reaction'),
         ('Skull, crossbones', 'poison, fast acting'), ('Health hazard', 'long-term harm'), ('Exclamation mark', 'irritant, harmful'), ('Biohazard', 'infectious')]
    def flame(x, y, k=1):
        g.path(f'M{x},{y+13*k}C{x-13*k},{y+12*k} {x-12*k},{y-1*k} {x-5*k},{y-6*k}C{x-5*k},{y-1*k} {x-2*k},{y} {x-1*k},{y-2*k}C{x-3*k},{y-9*k} {x+1*k},{y-14*k} {x+4*k},{y-17*k}C{x+3*k},{y-9*k} {x+12*k},{y-3*k} {x+10*k},{y+5*k}C{x+9*k},{y+10*k} {x+5*k},{y+13*k} {x},{y+13*k}Z', INK, INK, 1)
    for i, (a, b) in enumerate(N):
        x, y = 62+118*(i % 3), 48+132*(i//3)
        if i == 8: g.circ(x, y, 34, '#fff', INK, 2.5)
        else: g.poly([(x, y-40), (x+40, y), (x, y+40), (x-40, y)], RED, '#fff', 4, True)
        if i == 0: flame(x, y+2, 1.15); g.line(x-13, y+20, x+13, y+20, w=3)
        if i == 1: flame(x, y-7, .85); g.circ(x, y+13, 8, 'none', INK, 3); g.line(x-13, y+25, x+13, y+25, w=2.5)
        if i == 2: g.raw(f'<g transform="rotate(-25 {x} {y})"><rect x="{x-22}" y="{y-6}" width="34" height="12" rx="5" fill="{INK}"/><rect x="{x+12}" y="{y-3}" width="8" height="6" fill="{INK}"/></g>')
        if i == 3:
            g.raw(f'<g transform="rotate(28 {x-8} {y-14})"><rect x="{x-20}" y="{y-18}" width="16" height="6" fill="{INK}"/></g><g transform="rotate(-28 {x+10} {y-14})"><rect x="{x+4}" y="{y-18}" width="16" height="6" fill="{INK}"/></g>')
            for dx in (-7, 9):
                for dy in (-6, 0): g.circ(x+dx, y+dy, 1.4, INK)
            g.rect(x-19, y+9, 15, 5, INK); g.path(f'M{x+2},{y+12}q8,-5 16,0l0,4l-16,0Z', INK, INK, 1)
        if i == 4:
            g.circ(x-4, y+8, 9, INK); g.line(x+1, y+1, x+7, y-6, w=3)
            for t in range(0, 360, 45): g.line(x+9+6*math.cos(math.radians(t)), y-9+6*math.sin(math.radians(t)), x+9+13*math.cos(math.radians(t)), y-9+13*math.sin(math.radians(t)), w=2)
        if i == 5:
            g.ell(x, y-9, 11, 10, INK); g.rect(x-6, y-2, 12, 8, INK); g.circ(x-4, y-9, 2.8, '#fff', '#fff'); g.circ(x+4, y-9, 2.8, '#fff', '#fff')
            g.line(x-15, y+9, x+15, y+20, w=4); g.line(x+15, y+9, x-15, y+20, w=4)
        if i == 6:
            g.circ(x, y-16, 7, INK); g.path(f'M{x-17},{y+20}L{x-15},{y-3}Q{x},{y-12} {x+15},{y-3}L{x+17},{y+20}Z', INK, INK, 1)
            g.poly([(x, y-5), (x+3, y+3), (x+11, y+1), (x+5, y+7), (x+9, y+15), (x, y+10), (x-9, y+15), (x-5, y+7), (x-11, y+1), (x-3, y+3)], '#fff', '#fff', 1, True)
        if i == 7: g.poly([(x-4.5, y-22), (x+4.5, y-22), (x+2.5, y+6), (x-2.5, y+6)], INK, INK, 2, True); g.circ(x, y+15, 4, INK)
        if i == 8:
            for t in (90, 210, 330):
                cx, cy = x+11*math.cos(math.radians(t)), y+1-11*math.sin(math.radians(t)); g.circ(cx, cy, 9, 'none', INK, 3)
            g.circ(x, y+1, 5, '#fff', INK, 2.5)
        g.text(x, y+57, a, 12, wt='bold'); g.text(x, y+72, b, 11.5, GREY)
    g.save()
def meniscus():
    g = S('buret-reading', 'Reading a buret at the bottom of the meniscus', 360, 230)
    x0, x1 = 70, 130
    def Yv(v): return 30+(v-23)*100
    g.path(f'M{x0},{Yv(23.62)}Q{(x0+x1)/2},{Yv(23.62)+22} {x1},{Yv(23.62)}L{x1},215L{x0},215Z', BLUE, PALE, 1.5)
    g.line(x0, 10, x0, 215, w=2); g.line(x1, 10, x1, 215, w=2)
    for i in range(0, 19):
        v = 23+i/10; L = 30 if i % 10 == 0 else (18 if i % 5 == 0 else 11)
        g.line(x1-L, Yv(v), x1, Yv(v), w=1.6 if i % 5 == 0 else 1)
        if i % 10 == 0: g.text(x1+8, Yv(v)+5, f'{v:.0f}', 14, an='start', wt='bold')
    yb = Yv(23.62)+11
    g.line(20, yb, 200, yb, RED, 1.3, '5 4'); g.text(206, yb-6, 'eye level with the', 13, RED, 'start'); g.text(206, yb+10, 'bottom of the curve', 13, RED, 'start'); g.text(206, yb+30, 'reading: 23.73 mL', 14, INK, 'start', 'bold')
    g.text(206, 36, 'numbers increase', 13, GREY, 'start'); g.text(206, 52, 'downward', 13, GREY, 'start'); g.arrow(192, 24, 192, 58, GREY)
    g.save()
def targets():
    g = S('accuracy-precision', 'Accuracy and precision shown as target patterns', 360, 215)
    P = [('accurate, precise', [(0, 3), (-4, -2), (4, -3), (2, 5), (-3, 4)]), ('precise only', [(17, -15), (21, -18), (18, -21), (23, -14), (15, -19)]), ('accurate on average', [(-20, 8), (18, 16), (6, -24), (-14, -14), (12, 13)])]
    for i, (t, p) in enumerate(P):
        x, y = 62+118*i, 70
        for r in (48, 32, 16): g.circ(x, y, r, 'none', GREY, 1.3)
        g.circ(x, y, 2, GREY, GREY)
        for a, b in p: g.circ(x+a, y+b, 3.6, BLUE, BLUE)
        g.text(x, 140, t, 11.5, wt='bold')
    g.text(62, 172, 'small random,', 12, GREY); g.text(62, 187, 'small systematic', 12, GREY); g.text(180, 172, 'small random,', 12, GREY); g.text(180, 187, 'large systematic', 12, GREY); g.text(298, 172, 'large random,', 12, GREY); g.text(298, 187, 'small systematic', 12, GREY)
    g.save()
def titration():
    g = S('titration-setup', 'Titration apparatus', 360, 330)
    g.line(60, 20, 60, 305, GREY, 5); g.line(30, 306, 200, 306, GREY, 6); g.line(60, 70, 122, 70, GREY, 4)
    g.path('M118,15L118,195L124,205L124,226', INK, w=2); g.path('M140,15L140,195L134,205L134,226', INK, w=2); g.path('M118,45L140,45L140,195L134,205L134,214L124,214L124,205L118,195Z', 'none', PALE, 0)
    for i in range(8): g.line(133, 40+i*20, 140, 40+i*20, w=1.1)
    g.rect(116, 207, 26, 7, INK); g.circ(129, 234, 2.6, BLUE, BLUE)
    g.path('M118,240L118,258L88,300L170,300L140,258L140,240', INK, w=2); g.path('M103,279L155,279L170,300L88,300Z', BLUE, PALE, 1.2)
    L = [(60, 'buret: titrant of known', 'concentration, ±0.02 mL', 142, 80), (205, 'stopcock: dropwise', 'near the end point', 144, 210), (275, 'flask: measured aliquot', 'plus indicator, swirl', 160, 285)]
    for y, a, b, tx, ty in L:
        g.text(192, y, a, 12.5, an='start'); g.text(192, y+16, b, 12.5, an='start'); g.line(188, y+3, tx, ty, GREY, 1)
    g.save()
def beer():
    g = S('beer-law', 'Light passing through a cuvette', 360, 180)
    g.rect(150, 40, 60, 90, PALE, BLUE, 2)
    g.line(30, 85, 130, 85, GOLD, 7); g.poly([(128, 74), (147, 85), (128, 96)], GOLD, GOLD, 1, True); g.arrow(214, 85, 320, 85, GOLD, 2.4)
    g.text(80, 64, 'I₀ (incident)', 13); g.text(272, 68, 'I (transmitted)', 13)
    g.arrow(180, 148, 151, 148, INK); g.arrow(180, 148, 209, 148, INK); g.text(180, 168, 'path length b', 13); g.text(180, 30, 'solution, concentration c', 13)
    g.text(270, 115, 'T = I / I₀', 13); g.text(270, 133, 'A = −log T = εbc', 13, wt='bold'); g.save()
NIC = [(0.0, 0.002), (0.020, 0.105), (0.040, 0.207), (0.060, 0.309), (0.080, 0.414), (0.100, 0.513)]
def calib():
    import numpy as np
    m, b = np.polyfit([p[0] for p in NIC], [p[1] for p in NIC], 1)
    g = S('calibration-line', 'Calibration line and reading an unknown', 360, 260)
    a = Ax(g, 58, 15, 285, 190, (0, .11), (0, .6), 'c(Ni²⁺) / mol L⁻¹', 'absorbance A', (0, .02, .04, .06, .08, .10), (0, .1, .2, .3, .4, .5), lambda t: f'{t:.2f}', lambda t: f'{t:.1f}')
    a.curve(lambda x: m*x+b, 0, .108, BLUE); a.pts(NIC); u = (.352-b)/m
    g.line(a.X(0), a.Y(.352), a.X(u), a.Y(.352), RED, 1.5, '5 4'); g.arrow(a.X(u), a.Y(.352), a.X(u), a.Y(0)-1, RED, 1.5, '5 4'); g.text(a.X(.012), a.Y(.352)-7, 'unknown A = 0.352', 12.5, RED, 'start'); g.text(a.X(.072), a.Y(.10), 'c = 0.0683', 12.5, RED, 'start'); g.save()
def coolcurve():
    g = S('calorimeter-extrapolation', 'Temperature record with extrapolation to the time of mixing', 360, 260)
    a = Ax(g, 58, 15, 285, 190, (0, 10), (20, 29), 'time / min', 'temperature / °C', range(0, 11, 2), range(20, 30, 2))
    a.pts([(0, 21.0), (1, 21.0), (2, 21.0), (3, 21.0)]); a.pts([(t, 27.90-0.10*(t-4)) for t in range(5, 11)]); a.pts([(4.4, 27.0)])
    a.curve(lambda t: 21, 0, 4, BLUE); a.curve(lambda t: 27.9-.1*(t-4), 4, 10, RED, d='6 4'); g.line(a.X(4), a.Y(20), a.X(4), a.Y(28.6), GREY, 1.2, '3 3')
    g.arrow(a.X(4), a.Y(21), a.X(4), a.Y(27.8), INK, 2); g.text(a.X(3.8), a.Y(24.4), 'ΔT', 14, an='end', wt='bold'); g.text(a.X(4.2), a.Y(20.5), 'mixing at 4.0 min', 12, GREY, 'start'); g.text(a.X(6), a.Y(28.4), 'fit the cooling points, extend back', 11.5, RED, 'middle'); g.save()

# ---------- stoichiometry and gases ----------
def limiting():
    g = S('limiting-particles', 'Particle picture of a limiting reactant: N2 + 3 H2', 360, 210)
    def nn(x, y): g.circ(x-6, y, 8, BLUE, INK, 1); g.circ(x+6, y, 8, BLUE, INK, 1)
    def hh(x, y): g.circ(x-4, y, 5, '#fff', INK, 1.3); g.circ(x+4, y, 5, '#fff', INK, 1.3)
    def nh(x, y):
        for t in (90, 210, 330): g.circ(x+10*math.cos(math.radians(t)), y+10*math.sin(math.radians(t)), 5, '#fff', INK, 1.3)
        g.circ(x, y, 8, BLUE, INK, 1)
    for x, t in ((10, 'before: 3 N₂ and 6 H₂'), (200, 'after: 4 NH₃ and 1 N₂')): g.rect(x, 25, 150, 120, '#fff', INK, 1.5, 4); g.text(x+75, 17, t, 12.5, wt='bold')
    for p in ((35, 50), (90, 85), (45, 125)): nn(*p)
    for p in ((75, 45), (125, 55), (35, 88), (130, 95), (90, 122), (128, 128)): hh(*p)
    for p in ((230, 55), (315, 60), (235, 115), (285, 110)): nh(*p)
    nn(325, 120); g.arrow(166, 85, 195, 85)
    g.text(180, 168, 'H₂ runs out first, so it is limiting. N₂ is left over', 13); g.text(180, 186, 'even though there were fewer N₂ molecules to start with.', 13); g.save()
def combustion():
    g = S('combustion-train', 'Combustion analysis apparatus', 360, 150)
    g.rect(70, 45, 90, 34, PALE, INK, 1.6, 4); g.rect(178, 45, 72, 34, '#fff', INK, 1.6, 4); g.rect(268, 45, 72, 34, '#fff', INK, 1.6, 4)
    g.arrow(20, 62, 68, 62); g.line(160, 62, 178, 62); g.line(250, 62, 268, 62); g.arrow(340, 62, 357, 62)
    g.text(40, 52, 'O₂', 13); g.text(115, 60, 'sample, hot', 12); g.text(115, 73, 'furnace', 12); g.text(214, 66, 'H₂O trap', 12); g.text(304, 66, 'CO₂ trap', 12)
    g.text(214, 100, 'mass gain', 12.5, GREY); g.text(214, 116, 'gives H', 12.5, GREY); g.text(304, 100, 'mass gain', 12.5, GREY); g.text(304, 116, 'gives C', 12.5, GREY); g.text(115, 100, 'O by difference', 12.5, GREY); g.text(115, 116, 'if present', 12.5, GREY); g.save()
def overwater():
    g = S('gas-over-water', 'Collecting a gas over water', 360, 220)
    g.path('M30,130L30,200L230,200L230,130', INK, w=2); g.rect(31, 145, 198, 54, PALE, 'none', 0)
    g.path('M130,170L130,40Q130,30 140,30L180,30Q190,30 190,40L190,170', INK, '#fff', 2); g.rect(131, 145, 58, 28, PALE, 'none', 0)
    g.path('M10,60L70,60Q85,60 85,80L85,185L155,185L155,165', GREY, w=4)
    for p in ((157, 158), (152, 150), (160, 140)): g.circ(p[0], p[1], 3, '#fff', INK, 1)
    g.line(130, 145, 190, 145, BLUE); g.line(31, 145, 129, 145, BLUE); g.line(191, 145, 229, 145, BLUE)
    g.text(245, 60, 'gas + H₂O vapour', 12.5, an='start'); g.line(242, 56, 175, 75, GREY, 1); g.text(245, 100, 'levels equal, so', 13, an='start'); g.text(245, 116, 'P(gas) + P(H₂O)', 13, an='start', wt='bold'); g.text(245, 132, '= P(barometer)', 13, an='start', wt='bold'); g.text(38, 50, 'gas in', 12.5, GREY); g.save()
def mb():
    g = S('maxwell-boltzmann', 'Molecular speed distributions', 360, 250)
    a = Ax(g, 32, 12, 310, 185, (0, 1600), (0, 2.25), 'speed / m s⁻¹', 'fraction of molecules', (0, 400, 800, 1200, 1600))
    def f(Mm, T): k = Mm/1000/(2*8.314*T); return lambda v: 1e3*4*math.pi*(k/math.pi)**1.5*v*v*math.exp(-k*v*v)
    a.curve(f(28, 300), 0, 1600, BLUE); a.curve(f(28, 900), 0, 1600, RED); a.curve(f(4, 300), 0, 1600, GREEN, d='6 4')
    g.text(a.X(530), a.Y(1.9), 'N₂, 300 K', 13, BLUE, 'start'); g.text(a.X(830), a.Y(1.13), 'N₂, 900 K', 13, RED, 'start'); g.text(a.X(1200), a.Y(.79), 'He, 300 K', 13, GREEN, 'start'); g.save()
def zfac():
    g = S('compressibility', 'Compressibility factor against pressure', 360, 250)
    a = Ax(g, 58, 12, 285, 185, (0, 800), (0, 2.2), 'P / bar', 'PV / nRT', (0, 200, 400, 600, 800), (0, .5, 1, 1.5, 2))
    def vdw(A, B, T, col, da=''):
        P = []; R = .083145
        for i in range(400):
            V = B*1.6+ (24-B*1.6)*(i/399)**3 if False else B*(1.25+ (600)*(i/399)**4)
            p = R*T/(V-B)-A/V/V
            if 0 < p < 800: P.append((a.X(p), a.Y(p*V/R/T)))
        g.poly(P, col, w=2.2, da=da)
    g.line(a.X(0), a.Y(1), a.X(800), a.Y(1), GREY, 1.5, '4 3'); vdw(.2452, .02651, 300, BLUE); vdw(2.303, .04310, 300, RED)
    g.text(a.X(560), a.Y(.86), 'ideal gas: 1', 12.5, GREY, 'start'); g.text(a.X(500), a.Y(1.60)-6, 'CH₄', 13, RED, 'end'); g.text(a.X(690), a.Y(1.33), 'H₂', 13, BLUE); g.text(a.X(60), a.Y(.45), 'attractions: below 1', 12, INK, 'start'); g.text(a.X(100), a.Y(2.03), 'molecular volume: above 1', 12, INK, 'start'); g.text(a.X(780), a.Y(.15), 'van der Waals model, 300 K', 11.5, GREY, 'end'); g.save()
# ---------- energetics ----------
def hess():
    g = S('hess-cycle', 'Enthalpy diagram for burning carbon in two steps', 360, 230)
    for y, t, x1, x2 in ((30, 'C(s) + O₂(g)', 90, 330), (87, 'CO(g) + ½O₂(g)', 190, 330), (200, 'CO₂(g)', 90, 330)): g.line(x1, y, x2, y, w=2.4); g.text(272, y-7, t, 13)
    g.arrow(110, 31, 110, 198, BLUE, 2); g.text(106, 120, '−393.5', 13, BLUE, 'end'); g.arrow(215, 31, 215, 85, RED, 2); g.text(222, 60, '−110.5', 13, RED, 'start'); g.arrow(215, 88, 215, 198, RED, 2); g.text(222, 150, '−283.0', 13, RED, 'start')
    g.arrow(25, 205, 25, 25); g.raw(f'<text transform="translate(17 115) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">enthalpy / kJ mol⁻¹</text>'); g.save()
def cup():
    g = S('coffee-cup', 'Constant-pressure calorimeter', 360, 220)
    g.path('M40,60L55,205L165,205L180,60', INK, '#fff', 3); g.path('M52,60L66,195L154,195L168,60', GREY, w=2); g.path('M56,100L66,194L154,194L164,100Z', BLUE, PALE, 1.2); g.rect(32, 48, 156, 13, '#fff', INK, 2, 3)
    g.rect(92, 10, 7, 150, '#fff', INK, 1.5, 3); g.line(95.5, 158, 95.5, 90, RED, 3); g.circ(95.5, 163, 6, RED, INK, 1.5); g.line(130, 18, 130, 170, GREY, 3); g.path('M118,172Q130,182 142,172', GREY, w=3)
    for y, t, tx, ty in ((25, 'thermometer', 100, 30), (60, 'lid with stirrer', 185, 55), (110, 'reacting solution', 160, 125), (165, 'two nested foam cups', 172, 170)): g.text(212, y+4, t, 13, an='start'); g.line(208, y, tx, ty, GREY, 1)
    g.text(212, 195, 'open to air: q = ΔH', 13, INK, 'start', 'bold'); g.save()
# ---------- atoms ----------
def spectrum():
    g = S('em-spectrum', 'The electromagnetic spectrum', 360, 190)
    B = [('γ', 10), ('X-ray', 58), ('UV', 116), ('visible', 164), ('IR', 216), ('micro-', 262), ('radio', 308), ('', 352)]
    for i in range(7): g.rect(B[i][1], 50, B[i+1][1]-B[i][1], 34, '#fff', INK, 1.4); g.text((B[i][1]+B[i+1][1])/2, 72 if i != 5 else 66, B[i][0], 12)
    g.text(285, 79, 'wave', 12)
    g.arrow(340, 25, 20, 25, RED, 2); g.text(180, 18, 'higher frequency, more energy per photon', 12.5, RED); g.arrow(20, 105, 340, 105, BLUE, 2); g.text(180, 121, 'longer wavelength', 12.5, BLUE)
    cols = ['#5b2a86', '#2f4fa8', '#1f7a8c', '#2e7d32', '#c9a200', '#d2691e', '#a61c1c']
    for i, c in enumerate(cols): g.rect(40+40*i, 138, 40, 18, c, c, 0)
    for i, t in enumerate(('400', '500', '600', '700')): g.text(40+280*i/3, 172, t, 12)
    g.text(180, 187, 'visible range, wavelength / nm', 12); g.line(164, 84, 40, 138, GREY, 1); g.line(216, 84, 320, 138, GREY, 1); g.save()
def photo():
    g = S('photoelectric', 'Photoelectron kinetic energy against light frequency', 360, 260)
    a = Ax(g, 50, 15, 295, 190, (0, 12), (-3, 3.2), 'frequency / 10¹⁴ Hz', 'max kinetic energy / eV', (0, 2, 4, 6, 8, 10, 12), (-2, -1, 0, 1, 2, 3))
    hh = .41357; W = 2.28; a.curve(lambda v: hh*v-W, W/hh, 12, BLUE); a.curve(lambda v: hh*v-W, 0, W/hh, BLUE, 1.6, '4 4'); g.line(a.X(0), a.Y(0), a.X(12), a.Y(0), GREY, 1)
    a.pts([(W/hh, 0)], RED, 4); g.text(a.X(5.7), a.Y(-.42), 'threshold ν₀ = Φ/h', 13, RED, 'start'); g.text(a.X(6.6), a.Y(1.75), 'slope = h', 13, BLUE, 'middle'); g.text(a.X(.9), a.Y(-2.5), 'intercept = −Φ', 13, BLUE, 'start'); g.text(a.X(1), a.Y(1.2), 'no electrons', 12.5, GREY, 'start'); g.text(a.X(1), a.Y(.8), 'below ν₀', 12.5, GREY, 'start'); g.save()
def hlevels():
    g = S('hydrogen-levels', 'Energy levels and spectral series of hydrogen', 360, 330)
    def Y(E): return 300+(-13.6-E)*19.5
    for n in (1, 2, 3, 4, 5): E = -13.606/n/n; g.line(70, Y(E), 300, Y(E), w=1.8); g.text(306, Y(E)+(4 if n < 3 else 9), f'n = {n}', 12.5, an='start') if n < 4 else None
    g.line(70, Y(0), 300, Y(0), GREY, 1.4, '5 3'); g.text(306, Y(0)-6, 'n = ∞', 12.5, GREY, 'start'); g.text(306, Y(-.72)+3, 'n = 4, 5', 12.5, an='start')
    for n, e in ((1, '−13.6'), (2, '−3.40'), (3, '−1.51'), (99, '0')): g.text(64, Y(float(e.replace('−', '-')))+4, e, 12.5, an='end')
    for i, n in enumerate((2, 3, 4)): g.arrow(95+18*i, Y(-13.606/n/n), 95+18*i, Y(-13.6)-1, BLUE, 1.7)
    for i, n in enumerate((3, 4, 5)): g.arrow(170+18*i, Y(-13.606/n/n), 170+18*i, Y(-3.4)-1, RED, 1.7)
    for i, n in enumerate((4, 5)): g.arrow(250+18*i, Y(-13.606/n/n), 250+18*i, Y(-1.512)-1, GREEN, 1.7)
    g.text(113, 200, '', 12); g.text(150, 235, 'Lyman (UV)', 13, BLUE, 'start'); g.text(188, Y(-3.4)+17, 'Balmer (visible)', 13, RED); g.text(262, Y(-1.51)+16, 'Paschen (IR)', 12.5, GREEN); g.text(20, 180, 'E / eV', 13); g.save()
def orbitals():
    g = S('orbital-shapes', 'Shapes of s, p and d orbitals', 360, 330)
    def lobe(x, y, L, W, ang, f): 
        r = math.radians(ang); g.ell(x+L/2*math.cos(r), y-L/2*math.sin(r), L/2, W, f, INK, 1.2, 1, -ang)
    A, B = '#9dbbe3', '#f3c6b8'
    g.circ(60, 60, 26, A); g.text(60, 105, 's: sphere', 13)
    for i, (t, an) in enumerate((('p z', 90), ('p x', 0), ('p y', 45))):
        x = 150+80*i; g.line(x-38, 60, x+38, 60, GREY, .8); g.line(x, 22, x, 98, GREY, .8); lobe(x, 60, 30, 10, an, A); lobe(x, 60, 30, 10, an+180, B); g.text(x, 113, t.replace(' z', '₍z₎').replace(' x', '₍x₎').replace(' y', '₍y₎').replace('₍', '').replace('₎', ''), 13)
    g.text(230, 132, 'three p orbitals: two lobes, one nodal plane', 12, GREY)
    D = [('dxy', 45), ('dxz', 45), ('dyz', 45), ('dx²−y²', 0)]
    for i, (t, o) in enumerate(D):
        x, y = 48+72*i, 195
        for k in range(4): lobe(x, y, 27, 9, o+90*k, A if k % 2 == 0 else B)
        g.text(x, 245, t, 12.5)
    x, y = 325, 195; g.ell(x, y, 24, 7, B, INK, 1.2); lobe(x, y, 34, 9, 90, A); lobe(x, y, 34, 9, 270, A); g.text(x, 245, 'dz²', 12.5)
    g.text(180, 270, 'five d orbitals: two angular nodes each', 12, GREY); g.text(180, 296, 'Shading shows the sign (phase) of the wavefunction,', 12, GREY); g.text(180, 312, 'not electric charge.', 12, GREY); g.save()
def radial():
    g = S('radial-distribution', 'Radial distribution functions for hydrogen 1s, 2s and 2p', 360, 250)
    a = Ax(g, 32, 12, 310, 185, (0, 14), (0, .58), 'distance from nucleus r / a₀', 'r² R(r)²', (0, 2, 4, 6, 8, 10, 12, 14))
    a.curve(lambda r: 4*r*r*math.exp(-2*r), 0, 14, BLUE); a.curve(lambda r: r*r/8*(2-r)**2*math.exp(-r), 0, 14, RED); a.curve(lambda r: r**4/24*math.exp(-r), 0, 14, GREEN, d='6 4')
    g.text(a.X(1.6), a.Y(.5), '1s', 14, BLUE, 'start'); g.text(a.X(6.9), a.Y(.165), '2s', 14, RED); g.text(a.X(3.1), a.Y(.185), '2p', 14, GREEN); g.arrow(a.X(3.9), a.Y(.33), a.X(.95), a.Y(.06), GREY); g.text(a.X(4), a.Y(.34), 'inner 2s peak: penetration', 12.5, GREY, 'start'); g.save()
def orbE():
    g = S('orbital-energies', 'Orbital energies in hydrogen and in a many-electron atom', 360, 280)
    g.arrow(18, 262, 18, 20); g.raw(f'<text transform="translate(12 145) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">energy</text>')
    def bx(x, y, n, lab, c):
        for i in range(n): g.line(x+i*15, y, x+i*15+12, y, c, 3)
        g.text(x+n*7.5, y+15, lab, 12, c)
    for y, L in ((245, [('1s', 1)]), (120, [('2s', 1), ('2p', 3)]), (75, [('3s', 1), ('3p', 3), ('3d', 5)])):
        x = 30
        for t, n in L: bx(x, y, n, t, BLUE); x += n*15+7
    g.text(95, 18, 'hydrogen: only n matters', 12.5, BLUE)
    for x, y, n, t in ((205, 252, 1, '1s'), (205, 190, 1, '2s'), (235, 165, 3, '2p'), (205, 128, 1, '3s'), (235, 104, 3, '3p'), (205, 70, 1, '4s'), (285, 55, 5, '3d'), (235, 38, 3, '4p')): bx(x, y, n, t, RED)
    g.text(275, 18, 'many electrons: n and ℓ', 12.5, RED); g.line(187, 25, 187, 265, GREY, 1, '4 4'); g.save()
IE = [13.598, 24.587, 5.392, 9.323, 8.298, 11.260, 14.534, 13.618, 17.423, 21.565, 5.139, 7.646, 5.986, 8.152, 10.487, 10.360, 12.968, 15.760, 4.341, 6.113, 6.561, 6.828, 6.746, 6.767, 7.434, 7.902, 7.881, 7.640, 7.726, 9.394, 5.999, 7.899, 9.789, 9.752, 11.814, 14.000]
def ie():
    g = S('ionization-trend', 'First ionization energy against atomic number', 360, 260)
    a = Ax(g, 58, 15, 288, 190, (0, 37), (0, 2600), 'atomic number Z', 'I₁ / kJ mol⁻¹', (1, 10, 18, 30, 36), (0, 500, 1000, 1500, 2000, 2500))
    P = [(i+1, v*96.485) for i, v in enumerate(IE)]; g.poly([(a.X(x), a.Y(y)) for x, y in P], BLUE, w=1.6); a.pts(P, BLUE, 2.4)
    for z, t, dx, dy in ((2, 'He', 10, 4), (3, 'Li', 0, 15), (7, 'N', -7, -4), (8, 'O', 8, 10), (10, 'Ne', 11, 0), (11, 'Na', 0, 15), (18, 'Ar', 0, -7), (19, 'K', 0, 15), (30, 'Zn', 0, -7), (31, 'Ga', 2, 15), (36, 'Kr', -4, -7)): g.text(a.X(z)+dx, a.Y(IE[z-1]*96.485)+dy, t, 12, wt='bold')
    g.save()
def bh():
    g = S('born-haber', 'Born-Haber cycle for sodium chloride', 360, 325)
    def Y(H): return 205-H*0.243
    v = [0, 107.5, 107.5+121.3, 107.5+121.3+495.8, 107.5+121.3+495.8-348.6]
    names = ['Na(s) + ½Cl₂(g)', 'Na(g) + ½Cl₂(g)', 'Na(g) + Cl(g)', 'Na⁺(g) + Cl(g) + e⁻', 'Na⁺(g) + Cl⁻(g)']
    for i, (H, t) in enumerate(zip(v, names)):
        x1, x2 = (30, 190) if i < 4 else (200, 345); g.line(x1, Y(H), x2, Y(H), w=2.2); g.text(x1+4, Y(H)+(14 if i in (0, 4) else -5), t, 12, an='start')
    g.line(30, Y(-411.2), 345, Y(-411.2), w=2.2); g.text(110, Y(-411.2)+15, 'NaCl(s)', 13, wt='bold')
    st = [(0, 1, '+107.5 sublime Na'), (1, 2, '+121.3 ½ bond of Cl₂'), (2, 3, '+495.8 ionize Na')]
    for a, b, t in st: g.arrow(175, Y(v[a]), 175, Y(v[b])+1, RED, 1.8)
    g.text(170, (Y(v[2])+Y(v[3]))/2+4, '+495.8 (I₁)', 12, RED, 'end'); g.text(196, Y(v[1])+22, '+107.5', 12, RED, 'start'); g.text(196, Y(v[2])+20, '+121.3', 12, RED, 'start')
    g.arrow(215, Y(v[3]), 215, Y(v[4])-1, GREEN, 1.8); g.line(190, Y(v[3]), 225, Y(v[3]), GREY, 1, '3 3'); g.text(221, (Y(v[3])+Y(v[4]))/2+4, '−348.6 (Cl gains e⁻)', 12, GREEN, 'start')
    g.arrow(300, Y(v[4]), 300, Y(-411.2)-1, BLUE, 2.4); g.text(294, 215, 'lattice', 12.5, BLUE, 'end'); g.text(294, 231, 'formation', 12.5, BLUE, 'end'); g.text(294, 247, '−787.2', 13, BLUE, 'end', 'bold')
    g.arrow(140, Y(0), 140, Y(-411.2)-1, INK, 2); g.text(134, 262, 'ΔfH° = −411.2', 12.5, INK, 'end'); g.save()
# ---------- bonding ----------
def pecurve():
    g = S('bond-energy-curve', 'Potential energy of two hydrogen atoms against distance', 360, 250)
    a = Ax(g, 66, 15, 277, 185, (0, 350), (-500, 300), 'internuclear distance / pm', 'energy / kJ mol⁻¹', (0, 74, 150, 225, 300), (-400, -200, 0, 200))
    f = lambda r: 436*((1-math.exp(-0.0194*(r-74)))**2-1); a.curve(f, 41, 350, BLUE); g.line(a.X(0), a.Y(0), a.X(350), a.Y(0), GREY, 1, '4 4'); g.line(a.X(74), a.Y(-436), a.X(74), a.Y(-500), RED, 1.3, '3 3')
    g.arrow(a.X(74), a.Y(0), a.X(74), a.Y(-425), RED, 1.6); g.text(a.X(80), a.Y(-150), 'bond', 12.5, RED, 'start') if False else None
    g.text(a.X(150), a.Y(-330), 'depth ≈ bond energy, 436', 12.5, RED, 'start'); g.line(a.X(148), a.Y(-315), a.X(77), a.Y(-300), GREY, 1); g.text(a.X(66), a.Y(200), 'nuclei repel', 12.5, INK, 'start'); g.text(a.X(190), a.Y(40), 'separate atoms', 12.5, GREY, 'start'); g.save()
def dots(g, x, y, ang, d=17, c=INK):
    r = math.radians(ang); X, Y = x+d*math.cos(r), y-d*math.sin(r); px, py = -math.sin(r)*4, -math.cos(r)*4
    g.circ(X+px, Y+py, 2, c, c, 0); g.circ(X-px, Y-py, 2, c, c, 0)
def bond(g, x1, y1, x2, y2, n=1, gap=13):
    L = math.hypot(x2-x1, y2-y1); ux, uy = (x2-x1)/L, (y2-y1)/L
    for k in range(n):
        o = (k-(n-1)/2)*5; g.line(x1+ux*gap-uy*o, y1+uy*gap+ux*o, x2-ux*gap-uy*o, y2-uy*gap+ux*o, w=2)
def lewis():
    g = S('lewis-examples', 'Lewis structures of five small species', 360, 260)
    A = lambda x, y, t: g.text(x, y+6, t, 17, wt='bold')
    A(60, 45, 'O'); A(25, 75, 'H'); A(95, 75, 'H'); bond(g, 60, 45, 25, 75); bond(g, 60, 45, 95, 75); dots(g, 60, 45, 60); dots(g, 60, 45, 120); g.text(60, 110, 'H₂O: 8 e⁻', 12.5)
    A(180, 45, 'N'); A(145, 45, 'H'); A(215, 45, 'H'); A(180, 82, 'H'); bond(g, 180, 45, 145, 45); bond(g, 180, 45, 215, 45); bond(g, 180, 45, 180, 82); dots(g, 180, 45, 90); g.text(180, 110, 'NH₃: 8 e⁻', 12.5)
    A(300, 50, 'C'); A(262, 50, 'O'); A(338, 50, 'O'); bond(g, 300, 50, 262, 50, 2, 12); bond(g, 300, 50, 338, 50, 2, 12)
    for x, s in ((262, 1), (338, -1)): dots(g, x, 50, 90); dots(g, x, 50, 270)
    g.text(300, 110, 'CO₂: 16 e⁻', 12.5)
    A(65, 175, 'C'); A(105, 175, 'N'); bond(g, 65, 175, 105, 175, 3); dots(g, 65, 175, 180); dots(g, 105, 175, 0); g.path('M38,150L30,150L30,200L38,200', w=1.5); g.path('M132,150L140,150L140,200L132,200', w=1.5); g.text(150, 156, '−', 16); g.text(85, 230, 'CN⁻: 10 e⁻', 12.5)
    A(265, 180, 'S'); A(220, 180, 'F'); A(310, 180, 'F'); A(265, 140, 'F'); A(265, 220, 'F'); 
    for p in ((220, 180), (310, 180), (265, 140), (265, 220)): bond(g, 265, 180, *p)
    dots(g, 265, 180, 45, 19, RED); g.text(252, 250, 'SF₄: 34 e⁻ (lone pairs on F not drawn)', 11); g.save()
def nitrate():
    g = S('nitrate-resonance', 'Three resonance structures of the nitrate ion', 360, 190)
    for i in range(3):
        cx, cy = 62+118*i, 70; g.text(cx, cy+6, 'N', 16, wt='bold'); g.text(cx+11, cy-5, '+', 13, RED, wt='bold')
        for k, an in enumerate((90, 210, 330)):
            r = math.radians(an); x, y = cx+38*math.cos(r), cy-38*math.sin(r); db = k == i; bond(g, cx, cy, x, y, 2 if db else 1, 11); g.text(x, y+6, 'O', 16, wt='bold')
            for q in ((an-60, an+60) if db else (an-80, an, an+80)): dots(g, x, y, q, 14)
            if not db: g.text(x+(14 if k != 1 else -14)+ (0), y-9 if k else y-10, '−', 14, RED, wt='bold')
        if i < 2: g.arrow(cx+40, 128, cx+78, 128); g.arrow(cx+78, 128, cx+40, 128)
    g.text(180, 155, 'Real ion: three identical N–O bonds,', 13); g.text(180, 173, 'bond order 4/3, each O carrying −2/3', 13); g.save()
def vsepr():
    g = S('vsepr-shapes', 'VSEPR shapes grouped by steric number', 360, 540)
    def atom(x, y, r=7, f=BLUE): g.circ(x, y, r, f, INK, 1.2)
    def lp(x, y, an, d=17): r = math.radians(an); g.ell(x+d*math.cos(r), y-d*math.sin(r), 9, 5.5, '#f3c6b8', RED, 1.2, 1, -an)
    def mol(x, y, plain, lone, nm, ex, wedge=(), dash=()):
        for an in lone: lp(x, y, an)
        for an, L in dash: r = math.radians(an); g.line(x, y, x+L*math.cos(r), y-L*math.sin(r), INK, 4, '2 2.5'); atom(x+L*math.cos(r), y-L*math.sin(r), 6, '#fff')
        for an, L in plain: r = math.radians(an); g.line(x, y, x+L*math.cos(r), y-L*math.sin(r), INK, 2); atom(x+L*math.cos(r), y-L*math.sin(r), 6, '#fff')
        for an, L in wedge:
            r = math.radians(an); X, Y = x+L*math.cos(r), y-L*math.sin(r); px, py = 4*math.sin(r), 4*math.cos(r); g.poly([(x, y), (X+px, Y+py), (X-px, Y-py)], INK, INK, 1, True); atom(X, Y, 6, '#fff')
        atom(x, y); g.text(x, y+50, nm, 11.5, wt='bold'); g.text(x, y+64, ex, 11.5, GREY)
    L = 30
    rows = [('2', 35, [(180, [(180, L), (0, L)], [], 'linear', 'CO₂', (), ())]),
            ('3', 130, [(110, [(90, L), (210, L), (330, L)], [], 'trigonal planar', 'BF₃', (), ()), (240, [(210, L), (330, L)], [90], 'bent', 'SO₂', (), ())]),
            ('4', 232, [(82, [(90, L), (200, L)], [], 'tetrahedral', 'CH₄', [(320, L)], [(350, L)]), (190, [(200, L)], [90], 'trigonal pyramidal', 'NH₃', [(320, L)], [(350, L)]), (305, [(215, L), (325, L)], [55, 125], 'bent', 'H₂O', (), ())]),
            ('5', 337, [(70, [(90, L), (270, L), (180, L)], [], 'trig. bipyramidal', 'PCl₅', [(330, L)], [(20, L)]), (155, [(90, L), (270, L)], [180], 'seesaw', 'SF₄', [(330, L)], [(20, L)]), (235, [(90, L), (270, L), (180, L)], [30, 330], 'T-shaped', 'ClF₃', (), ()), (315, [(90, L), (270, L)], [180, 30, 330], 'linear', 'XeF₂', (), ())]),
            ('6', 445, [(85, [(90, L), (270, L)], [], 'octahedral', 'SF₆', [(205, L), (335, L)], [(25, L), (155, L)]), (195, [(90, L)], [270], 'square pyramidal', 'BrF₅', [(205, L), (335, L)], [(25, L), (155, L)]), (305, [], [90, 270], 'square planar', 'XeF₄', [(205, L), (335, L)], [(25, L), (155, L)])])]
    for sn, y, ms in rows:
        g.text(16, y+5, sn, 17, GOLD, wt='bold')
        for x, p, lo, nm, ex, w, d in ms: mol(x, y, p, lo, nm, ex, w, d)
    g.text(180, 532, 'wedge: toward you, dashes: away, pink: lone pair', 12, GREY); g.save()
def polar():
    g = S('polarity', 'Bond dipoles cancel in carbon dioxide and add in water', 360, 190)
    A = lambda x, y, t: g.text(x, y+6, t, 18, wt='bold')
    A(90, 60, 'C'); A(40, 60, 'O'); A(140, 60, 'O'); bond(g, 90, 60, 40, 60, 2); bond(g, 90, 60, 140, 60, 2); g.arrow(78, 38, 42, 38, RED, 2); g.arrow(102, 38, 138, 38, RED, 2); g.text(90, 110, 'dipoles cancel', 13); g.text(90, 128, 'μ = 0', 13, wt='bold')
    A(270, 50, 'O'); A(225, 85, 'H'); A(315, 85, 'H'); bond(g, 270, 50, 225, 85); bond(g, 270, 50, 315, 85); g.arrow(222, 65, 250, 43, RED, 2); g.arrow(318, 65, 290, 43, RED, 2); g.arrow(270, 100, 270, 68, BLUE, 3.2); g.text(270, 122, 'dipoles add', 13); g.text(270, 140, 'μ = 1.85 D', 13, BLUE, wt='bold'); g.text(180, 172, 'arrows point toward the more electronegative atom', 12.5, GREY); g.save()
def hybrid():
    g = S('hybrid-orbitals', 'sp, sp2 and sp3 hybrid orbital sets', 360, 190)
    def lob(x, y, an, L=38, W=10): r = math.radians(an); g.ell(x+L/2*math.cos(r), y-L/2*math.sin(r), L/2, W, '#9dbbe3', INK, 1.2, 1, -an)
    for x, an, t, u, v in ((62, (0, 180), 'sp', '180°, two', '2 p left over'), (180, (90, 210, 330), 'sp²', '120°, three', '1 p left over'), (298, (90, 200, 305, 345), 'sp³', '109.5°, four', 'no p left')):
        for a in an: lob(x, 70, a, 38 if len(an) < 4 else 40, 10)
        g.circ(x, 70, 3, INK); g.text(x, 128, t, 15, wt='bold'); g.text(x, 147, u, 12.5); g.text(x, 164, v, 12.5, GREY)
    g.save()
def ethene():
    g = S('sigma-pi', 'Sigma and pi bonds in ethene', 360, 200)
    x1, x2, y = 130, 230, 95
    g.path(f'M{x1-20},{y-26}Q180,{y-62} {x2+20},{y-26}Q180,{y-34} {x1-20},{y-26}Z', INK, '#9dbbe3', 1.2); g.path(f'M{x1-20},{y+26}Q180,{y+62} {x2+20},{y+26}Q180,{y+34} {x1-20},{y+26}Z', INK, '#f3c6b8', 1.2)
    g.ell(180, y, 42, 9, '#e2e8d5', INK, 1.2); g.text(180, y+5, 'σ', 15); g.text(x1, y+6, 'C', 18, wt='bold'); g.text(x2, y+6, 'C', 18, wt='bold'); g.text(180, y-31, 'π', 15); g.text(180, y+42, 'π', 15)
    for x, s in ((x1, -1), (x2, 1)):
        for d in (-1, 1): bond(g, x, y, x+s*48, y+d*34); g.text(x+s*50, y+d*34+6, 'H', 16, wt='bold')
    g.text(180, 175, 'σ: head-on overlap of sp² orbitals', 12.5); g.text(180, 192, 'π: sideways overlap of p, above and below the plane', 12.5); g.save()
def modiag(name, title, n, order, at, note):
    g = S(name, title, 360, 330); g.halo = HALO; up = lambda x, y, k: (g.arrow(x-(3 if k == 2 else 0), y+9, x-(3 if k == 2 else 0), y-9, RED, 1.4), g.arrow(x+3, y-9, x+3, y+9, RED, 1.4) if k == 2 else None)
    left = n//2
    def ao(x, y, cnt, orb, lab):
        occ = [0]*orb
        for i in range(cnt): occ[i % orb] += 1
        for i in range(orb):
            X = x+(i-(orb-1)/2)*20; g.line(X-8, y, X+8, y, w=2.4)
            if occ[i]: up(X, y-1, occ[i])
        g.text(x, y+22, lab, 12.5)
    for x in (42, 318): ao(x, 262, 2, 1, '2s'); ao(x, 130, left-2, 3, '2p'); g.text(x, 318, at, 14, wt='bold')
    ys = {'σ2s': 290, 'σ*2s': 236, 'σ2p': 160 if order == 'O' else 148, 'π2p': 186 if order == 'N' else 143, 'π*2p': 82, 'σ*2p': 40}
    if order == 'O': ys['σ2p'] = 184
    seq = ['σ2s', 'σ*2s'] + (['π2p', 'σ2p'] if order == 'N' else ['σ2p', 'π2p']) + ['π*2p', 'σ*2p']
    k = n
    for o in seq:
        orb = 2 if 'π' in o else 1; c = min(k, 2*orb); k -= c; occ = [0]*orb
        for i in range(c): occ[i % orb] += 1
        y = ys[o]; src = 262 if '2s' in o else 130
        for X, s in ((42, 1), (318, -1)): e = 9 if '2s' in o else 30; g.line(X+s*e, src, 180-s*(28 if orb == 2 else 14), y, GREY, .9, '3 3')
        for i in range(orb):
            X = 180+(i-(orb-1)/2)*30; g.line(X-12, y, X+12, y, BLUE, 2.6)
            if occ[i]: up(X, y-1, occ[i])
        g.text(180+(34 if orb == 2 else 18), y-6, o, 12.5, BLUE, 'start')
    g.text(180, 318, note, 13, wt='bold'); g.text(180, 14, 'energy increases upward', 11.5, GREY); g.save()
def moh2():
    g = S('mo-h2', 'Molecular orbital diagram for H2 and He2', 360, 200)
    for x0, at, n, t in ((90, 'H', 2, 'H₂: bond order 1'), (270, 'He', 4, 'He₂: bond order 0')):
        for x in (x0-60, x0+60):
            g.line(x-14, 100, x+14, 100, w=2.4); g.text(x, 122, '1s '+at, 12.5); g.arrow(x-3, 108, x-3, 90, RED, 1.4)
            if n == 4: g.arrow(x+4, 90, x+4, 108, RED, 1.4)
        for y, lab, c in ((145, 'σ1s', 2), (50, 'σ*1s', n-2)):
            g.line(x0-15, y, x0+15, y, BLUE, 2.6); g.text(x0+19, y-5, lab, 12.5, BLUE, 'start')
            if c: g.arrow(x0-3, y+8, x0-3, y-10, RED, 1.4); g.arrow(x0+4, y-10, x0+4, y+8, RED, 1.4)
            for s in (-1, 1): g.line(x0+s*45, 100, x0+s*16, y, GREY, .9, '3 3')
        g.text(x0, 185, t, 13, wt='bold')
    g.save()
def bands():
    g = S('bands', 'Energy bands in a metal, semiconductor and insulator', 360, 230)
    for x, t, v, cc, note in ((60, 'metal', 60, None, 'band partly full'), (180, 'semiconductor', 60, 100, 'small gap'), (300, 'insulator', 60, 60, 'large gap')):
        if cc is None: g.rect(x-38, 70, 76, 115, '#fff', INK, 1.6); g.rect(x-38, 125, 76, 60, '#9dbbe3', INK, 1.6); g.text(x, 160, 'filled', 12.5); g.text(x, 102, 'empty', 12.5)
        else:
            gap = 25 if cc == 100 else 75; g.rect(x-38, 140, 76, 45, '#9dbbe3', INK, 1.6); g.rect(x-38, 140-gap-35, 76, 35, '#fff', INK, 1.6); g.text(x, 167, 'filled', 12.5); g.text(x, 140-gap-13, 'empty', 12.5); g.arrow(x, 139, x, 140-gap+1, RED, 1.5); g.text(x+8, 140-gap/2+5, 'gap', 12, RED, 'start')
        g.text(x, 205, t, 13, wt='bold'); g.text(x, 221, note, 12, GREY)
    g.text(180, 16, 'electron energy increases upward', 12, GREY); g.save()
# ---------- condensed phases ----------
def hbond():
    g = S('hydrogen-bond', 'Hydrogen bonds between water molecules', 360, 250)
    def w(x, y, a1, a2, L=34):
        P = []
        for a in (a1, a2): r = math.radians(a); X, Y = x+L*math.cos(r), y-L*math.sin(r); g.line(x, y, X, Y, w=2.4); P.append((X, Y))
        for X, Y in P: g.circ(X, Y, 9, '#fff'); g.text(X, Y+4.5, 'H', 12, wt='bold')
        g.circ(x, y, 13, '#f3c6b8'); g.text(x, y+5, 'O', 14, wt='bold'); return P
    P = w(180, 100, 215, 325); w(80, 165, 250, 145); w(280, 165, 290, 35); Q = w(180, 25, 180, 284)
    g.line(P[0][0]-9, P[0][1]+6, 92, 156, BLUE, 2.4, '3 4'); g.line(P[1][0]+9, P[1][1]+6, 268, 156, BLUE, 2.4, '3 4'); g.line(Q[1][0]-2, Q[1][1]+9, 181, 86, BLUE, 2.4, '3 4')
    g.text(225, 60, 'δ+ on H, δ− on O', 13, INK, 'start'); g.text(180, 224, 'dashed: hydrogen bond', 13, BLUE); g.text(180, 242, 'O–H···O close to a straight line, about 20 kJ/mol', 12, GREY); g.save()
def bp():
    g = S('hydride-boiling-points', 'Boiling points of group 14 to 17 hydrides', 360, 270)
    a = Ax(g, 58, 15, 235, 200, (1.8, 5.2), (-180, 120), 'period', 'boiling point / °C', (2, 3, 4, 5), (-150, -100, -50, 0, 50, 100))
    D = [('group 16', BLUE, [100, -60, -41, -2], ('H₂O', 'H₂Te')), ('group 17', RED, [20, -85, -67, -35], ('HF', 'HI')), ('group 15', GREEN, [-33, -88, -62, -17], ('NH₃', 'SbH₃')), ('group 14', GREY, [-161, -112, -89, -52], ('CH₄', 'SnH₄'))]
    for i, (n, c, v, (s, e)) in enumerate(D):
        P = [(j+2, t) for j, t in enumerate(v)]; g.poly([(a.X(x), a.Y(y)) for x, y in P], c, w=2, da='6 4' if i == 2 else ''); a.pts(P, c, 3.2); g.text(a.X(2)+8, a.Y(v[0])+(5 if i else 4)+(4 if i == 3 else -2), s, 12.5, c, 'start', 'bold'); g.text(a.X(5)+8, a.Y(v[3])+(-1, 8, 3, 10)[i], e, 12.5, c, 'start', 'bold')
    g.save()
def heating():
    g = S('heating-curve', 'Heating curve of 1.00 mol of ice from −20 °C', 360, 260)
    a = Ax(g, 58, 15, 285, 185, (0, 58), (-40, 140), 'heat added / kJ', 'temperature / °C', (0, 10, 20, 30, 40, 50), (0, 50, 100))
    s = [(0, -20), (.754, 0), (6.764, 0), (14.30, 100), (54.96, 100), (56.3, 140)]; g.poly([(a.X(x), a.Y(y)) for x, y in s], BLUE, w=2.6)
    g.text(a.X(6), a.Y(-20), 'melting, 6.01 kJ/mol', 12.5, INK, 'start'); g.text(a.X(34), a.Y(108), 'boiling, 40.7 kJ/mol', 12.5); g.text(a.X(13), a.Y(45), 'liquid warms', 12.5, INK, 'start'); g.save()
def phase(name, title, lab, tp, cp, lines, notes, neg):
    g = S(name, title, 360, 270); g.halo = HALO; x0, y0, W, H = 40, 20, 305, 205; g.line(x0, y0, x0, y0+H); g.line(x0, y0+H, x0+W, y0+H); g.text(x0+W/2, y0+H+30, 'temperature (not to scale)', 13); g.raw(f'<text transform="translate(26 {y0+H/2}) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">pressure (not to scale)</text>')
    T = (150, 160); C = (300, 62); g.path(f'M{x0+4},{y0+H-4}Q115,212 {T[0]},{T[1]}', BLUE, w=2.4); g.path(f'M{T[0]},{T[1]}Q250,130 {C[0]},{C[1]}', BLUE, w=2.4)
    top = (T[0]-22, y0+4) if neg else (T[0]+34, y0+4); g.line(T[0], T[1], *top, BLUE, 2.4); g.circ(*T, 4, RED, RED); g.circ(*C, 4, RED, RED)
    g.text(T[0]+8, T[1]+18, 'triple point', 12.5, RED, 'start'); g.text(T[0]+8, T[1]+33, tp, 12, RED, 'start'); g.text(C[0]+3, C[1]-22, 'critical point', 12.5, RED); g.text(C[0]+3, C[1]-8, cp, 12, RED)
    g.text(90, 95, 'solid', 15, wt='bold'); g.text(222, 85, 'liquid', 15, wt='bold'); g.text(285, 195 if neg else 150, 'gas', 15, wt='bold')
    yl = lines; g.line(x0, yl, x0+W, yl, GREY, 1.2, '5 4'); g.text(x0+W, yl-4, notes[0], 12, GREY, 'end')
    for x, t in notes[1:]: g.line(x, yl, x, y0+H, GREY, 1.2, '2 3'); g.text(x, y0+H+14, t, 12, GREY)
    g.save()
def cells():
    g = S('unit-cells', 'Simple, body-centred and face-centred cubic unit cells', 360, 220)
    s, d = 58, (22, -18)
    def P(x, y, u, v, w): return x+u*s+w*d[0], y-v*s+w*d[1]
    for x, nm, kind, z in ((20, 'simple cubic', 'sc', '1 atom'), (138, 'body-centred', 'bcc', '2 atoms'), (256, 'face-centred', 'fcc', '4 atoms')):
        y = 115
        for u, v, w, u2, v2, w2 in [(0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1), (1, 0, 0, 1, 1, 0), (1, 0, 0, 1, 0, 1), (0, 1, 0, 1, 1, 0), (0, 1, 0, 0, 1, 1), (0, 0, 1, 1, 0, 1), (0, 0, 1, 0, 1, 1), (1, 1, 0, 1, 1, 1), (1, 0, 1, 1, 1, 1), (0, 1, 1, 1, 1, 1)]:
            hid = (u, v, w, u2, v2, w2) in ((0, 0, 0, 0, 0, 1), (0, 0, 1, 1, 0, 1), (0, 0, 1, 0, 1, 1)); g.line(*P(x, y, u, v, w), *P(x, y, u2, v2, w2), GREY, 1.2, '3 3' if hid else '')
        for w in (1, 0):
            for u in (0, 1):
                for v in (0, 1): g.circ(*P(x, y, u, v, w), 6.5, BLUE, INK, 1)
        if kind == 'bcc': g.circ(*P(x, y, .5, .5, .5), 7, RED, INK, 1)
        if kind == 'fcc':
            for q in ((.5, .5, 0), (.5, .5, 1), (0, .5, .5), (1, .5, .5), (.5, 0, .5), (.5, 1, .5)): g.circ(*P(x, y, *q), 6, RED, INK, 1)
        cx = x+40; g.text(cx, 145, nm, 12.5, wt='bold'); g.text(cx, 162, z+' per cell', 12.5); g.text(cx, 179, {'sc': 'a = 2r', 'bcc': '√3 a = 4r', 'fcc': '√2 a = 4r'}[kind], 12.5); g.text(cx, 196, 'fills '+{'sc': '52%', 'bcc': '68%', 'fcc': '74%'}[kind], 12.5, GREY)
    g.save()
def colig():
    g = S('colligative-shift', 'A solute lowers the vapour pressure and widens the liquid range', 360, 260)
    a = Ax(g, 45, 15, 298, 190, (0, 10), (0, 10), 'temperature', 'pressure'); 
    g.poly([(a.X(x), a.Y(.45+.9*(x/3)**1.5)) for x in [i*.1 for i in range(6, 31)]], INK)
    f = lambda x: .45+.9*(x/3)**1.5+.13*(x-3)**2.0*.9 if x > 3 else .45+.9*(x/3)**1.5
    h = lambda x: f(x)*.80
    a.curve(f, 3, 9.3, BLUE); g.line(a.X(3), a.Y(f(3)), a.X(2.7), a.Y(9.6), BLUE, 2.2)
    xs = 2.35; ys = .45+.9*(xs/3)**1.5; a.curve(lambda x: ys+(h(x)-h(xs)) if x > 0 else 0, xs, 9.9, RED, d='6 4'); g.line(a.X(xs), a.Y(ys), a.X(xs-.3), a.Y(9.6), RED, 2.2, '6 4')
    g.line(a.X(0), a.Y(6.2), a.X(10), a.Y(6.2), GREY, 1.1, '3 3'); g.text(a.X(5.0), a.Y(6.45), '1 atm', 12, GREY); g.text(a.X(1.1), a.Y(7.5), 'solid', 13); g.text(a.X(4.6), a.Y(4.6), 'liquid', 13); g.text(a.X(8.6), a.Y(1.6), 'gas', 13)
    g.text(a.X(3.0), a.Y(8.6), 'solvent', 12.5, BLUE, 'start'); g.text(a.X(3.0), a.Y(7.8), 'dashed: solution', 12.5, RED, 'start'); g.save()
def periodic():
    E = json.load(open(os.path.join(HERE, 'elements.json')))
    def cell(g, x, y, w, h, e, f):
        g.rect(x, y, w, h, f, GREY, .8); g.text(x+w/2, y+12, e['Z'], 10.5, GREY); g.text(x+w/2, y+28, e['s'], 15.5, wt='bold')
        g.text(x+w/2, y+40, e['aw'], 10.5 if w > 38 else 9.6)
    g = S('periodic-main', 'Main-group elements, periods 1 to 6', 360, 322); w, h = 42, 44; G = [1, 2, 13, 14, 15, 16, 17, 18]
    for i, k in enumerate(G): g.text(23+w*i+w/2-1, 14, k, 12, BLUE, wt='bold')
    for p in range(1, 7): g.text(10, 20+h*(p-1)+27, p, 12, BLUE, wt='bold')
    for e in E:
        if e['g'] in G and e['p'] <= 6:
            nonm = e['s'] in 'H C N O F P S Cl Se Br I'.split(); f = '#dbeafe' if nonm else '#dcf2e4' if e['g'] == 18 else '#fdf0cd' if e['s'] in 'B Si Ge As Sb Te'.split() else '#ffffff'
            cell(g, 22+w*G.index(e['g']), 20+h*(e['p']-1), w, h, e, f)
    for i, (c, t) in enumerate((('#ffffff', 'metal'), ('#fdf0cd', 'metalloid'), ('#dbeafe', 'nonmetal'), ('#dcf2e4', 'noble gas'))):
        x = 24+[0, 68, 156, 240][i]; g.rect(x, 295, 13, 13, c, GREY, .8); g.text(x+18, 306, t, 12, an='start')
    g.save()
    g = S('periodic-d', 'Transition metals, periods 4 to 6', 360, 176); w = 34.2; Y0 = 22
    for k in range(3, 13): g.text(16+w*(k-3)+w/2, 14, k, 12, BLUE, wt='bold')
    for p in (4, 5, 6): g.text(7, Y0+h*(p-4)+27, p, 12, BLUE, wt='bold')
    for e in E:
        if 3 <= (e['g'] or 0) <= 12 and e['p'] <= 6: cell(g, 16+w*(e['g']-3), Y0+h*(e['p']-4), w, h, e, '#ffffff')
    g.text(16, 170, 'Ce to Lu (58 to 71) follow La and are left out here.', 11.5, GREY, 'start'); g.save()
def makeall():
    whmis(); meniscus(); targets(); titration(); beer(); calib(); coolcurve(); limiting(); combustion(); overwater(); mb(); zfac(); hess(); cup(); spectrum(); photo(); hlevels(); orbitals(); radial(); orbE(); ie(); bh()
    pecurve(); lewis(); nitrate(); vsepr(); polar(); hybrid(); ethene(); moh2()
    modiag('mo-n2', 'Molecular orbital diagram of N2', 10, 'N', 'N', 'N₂: bond order 3'); modiag('mo-o2', 'Molecular orbital diagram of O2', 12, 'O', 'O', 'O₂: order 2, two unpaired')
    bands(); hbond(); bp(); heating()
    phase('phase-water', 'Phase diagram of water', '', '0.01 °C, 0.611 kPa', '374 °C, 221 bar', 115, ['1 atm', (143, '0 °C'), (257, '100 °C')], True)
    phase('phase-co2', 'Phase diagram of carbon dioxide', '', '−56.6 °C, 5.2 bar', '31 °C, 73.8 bar', 196, ['1 atm', (113, '−78.5 °C')], False)
    cells(); colig(); periodic()
    json.dump(TITLES, open(os.path.join(HERE, 'figures.json'), 'w'), ensure_ascii=False, indent=1)
if __name__ == '__main__': makeall(); print(len(TITLES), 'figures')
