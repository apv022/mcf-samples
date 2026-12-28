"""Draws every figure of the course. Run directly to rewrite assets/images/*.svg. META holds title and description for the manifest."""
import math, os
from math import pi, sin, cos, sqrt, exp, log
from svgkit import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../math-152/assets/images')
META, DRAW = {}, {}
def figure(i, title, desc):
    def deco(f): META[i] = (title, desc); DRAW[i] = f; return f
    return deco

@figure('riemann-sums', 'Left and right rectangles', 'The curve y = sqrt(x) on [0, 4] with four left-endpoint rectangles below it and four right-endpoint rectangles above it.')
def _():
    f = Fig((-.3, 4.6), (-.35, 2.5), 480, 300); g = sqrt
    for i in range(4): f.rect(i, 0, i+1, g(i+1), LORANGE)
    for i in range(1, 4): f.rect(i, 0, i+1, g(i), LBLUE)
    return f.fn(g, 0, 4.4).axes((1, 2, 3, 4), (1, 2)).text(3.7, 2.2, 'y = √x', BLUE, italic=True)

@figure('signed-area', 'Signed area', 'A curve above the x-axis from 0 to 2 with area marked plus, and below the axis from 2 to 3 with area marked minus.')
def _():
    f = Fig((-.3, 3.5), (-3.6, 2.9), 480, 300); g = lambda v: 2*v-v*v+0*v if v <= 2 else 2*v-v*v
    f.between(g, lambda v: 0, 0, 2, LBLUE).between(g, lambda v: 0, 2, 3, LORANGE)
    return f.fn(g, 0, 3.1).axes(((1, '1'), (3, '3')), (1,)).text(1, .35, '+', size=26, bold=True).text(2.72, -1, '−', size=26, bold=True).text(1.95, 1.3, 'y = 2x − x²', BLUE, italic=True)

@figure('ftc-strip', 'Why the derivative of the area is the height', 'Area under y = f(t) from a to x, with one extra thin strip of width h and height about f(x).')
def _():
    f = Fig((-.3, 5), (-.4, 3.1), 480, 300); g = lambda v: 1.2+.5*sin(v)+.25*v
    f.between(g, lambda v: 0, .6, 3, LBLUE).between(g, lambda v: 0, 3, 3.5, LORANGE).fn(g, .1, 4.7)
    f.seg(.6, 0, .6, g(.6)).seg(3, 0, 3, g(3)).seg(3.5, 0, 3.5, g(3.5))
    f.axes(((.6, 'a'), (3, 'x'), (3.65, 'x+h')), (), 't', 'y').text(1.8, .8, 'A(x)', size=20).text(4.35, 1.1, 'area ≈', ORANGE, 16).text(4.35, .75, 'f(x)·h', ORANGE, 16)
    return f.text(4.4, 2.5, 'y = f(t)', BLUE, italic=True)

@figure('region-between', 'Area between two curves', 'The line y = x + 2 above the parabola y = x^2 between x = -1 and 2, with one vertical slice.')
def _():
    f = Fig((-1.8, 3.2), (-.5, 5), 480, 330); top, bot = (lambda v: v+2), (lambda v: v*v)
    f.between(top, bot, -1, 2).rect(.75, .85**2, .95, 2.85, LORANGE).fn(bot, -1.8, 2.25).fn(top, -1.8, 2.7, ORANGE)
    f.axes((-1, 1, 2), (2, 4)).dot(-1, 1, INK).dot(2, 4, INK).text(2.65, 3.3, 'y = x + 2', ORANGE, 16, italic=True).text(-1.35, 3.1, 'y = x²', BLUE, 16, italic=True)
    return f.arrow(2.0, 1.25, 1.0, 1.75).text(2.55, .85, 'top − bottom', INK, 16).text(.85, .05, 'dx', INK, 15, dy=-4)

@figure('washer', 'A washer', 'Left: region between an outer and inner curve above an axis with one vertical slice. Right: the ring the slice sweeps out, with radii R and r.')
def _():
    f = Fig((0, 9.6), (-2.6, 3.2), 480, 300, pad=(10, 10, 10, 10), equal=True)
    out, inn = (lambda v: 1.5+.55*sqrt(max(v-.3, 0))), (lambda v: .6+.06*(v-.3)**2)
    f.between(out, inn, .5, 4.2).rect(2.3, inn(2.4), 2.5, out(2.4), LORANGE).fn(out, .3, 4.4).fn(inn, .3, 4.4, GREEN)
    f.seg(0, 0, 4.7, 0, INK, 1.8, '9 5').text(2.2, -.5, 'axis of rotation', size=15).text(3.4, 2.9, 'outer', BLUE, 16).text(3.9, .95, 'inner', GREEN, 16, dy=18)
    f.ellipse(7.4, 0, 2.3, 2.3, INK, LORANGE).ellipse(7.4, 0, .95, .95, INK, '#ffffff').dot(7.4, 0, INK, 3)
    return f.arrow(7.4, 0, 9.03, 1.63).text(8.55, .75, 'R', size=20, dy=10, dx=8, italic=True).arrow(7.4, 0, 6.73, .67).text(6.95, .1, 'r', size=20, dy=0, dx=-3, italic=True)

@figure('shell', 'A cylindrical shell, unrolled', 'Left: a tube of radius r and height h around a vertical axis. Right: the tube cut open into a slab of length 2 pi r, height h and thickness dx.')
def _():
    f = Fig((0, 10.4), (-.8, 4.8), 480, 280, pad=(8, 8, 8, 8), equal=True)
    f.seg(2, -.6, 2, 4.6, INK, 1.6, '8 5').ellipse(2, .7, 1.5, .4, INK, LORANGE).rect(.5, .7, 3.5, 3.5, LORANGE, 'none', 0)
    f.ellipse(2, 3.5, 1.5, .4, INK, '#ffffff').ellipse(2, 3.5, 1.32, .33, INK, '#ffffff', 1.2).seg(.5, .7, .5, 3.5).seg(3.5, .7, 3.5, 3.5).seg(2, 3.17, 2, 4.6, INK, 1.6, '8 5')
    f.arrow(2, 3.5, 3.45, 3.5, BLUE).text(2.6, 3.85, 'r', BLUE, 20, italic=True, dy=-14).arrow(3.8, .75, 3.8, 3.45, GREEN).text(4.15, 2, 'h', GREEN, 20, italic=True)
    f.arrow(4.6, 2, 5.5, 2, GREY).path([(5.9, 1.1), (9.7, 1.1), (9.7, 3.3), (5.9, 3.3)], INK, 1.8, LORANGE, close=True)
    f.path([(5.9, 3.3), (6.2, 3.55), (10, 3.55), (9.7, 3.3)], INK, 1.5, LBLUE, close=True).path([(9.7, 1.1), (10, 1.35), (10, 3.55), (9.7, 3.3)], INK, 1.5, LBLUE, close=True)
    return f.text(7.8, .5, 'length 2πr', BLUE, 18).text(7.8, 2.05, 'height h', GREEN, 18).text(8.6, 3.95, 'thickness dx', INK, 16)

@figure('cone-tank', 'Pumping water from a cone', 'Conical tank, point down, 6 m tall, top radius 2 m, water to 4.5 m, a layer at height y with radius y/3 and outlet at 7 m.')
def _():
    f = Fig((-4, 6), (-.6, 7.7), 480, 400, pad=(6, 6, 10, 10), equal=True)
    f.path([(0, 0), (1.5, 4.5), (-1.5, 4.5)], 'none', 0, LBLUE, close=True).rect(-1, 2.92, 1, 3.12, LORANGE).path([(-2, 6), (0, 0), (2, 6)], INK, 2.6).ellipse(0, 6, 2, .22).seg(-1.5, 4.5, 1.5, 4.5, BLUE)
    f.seg(-2.4, 7, 2.9, 7, GREY, 1.6, '7 5').text(-2.5, 7, 'outlet', size=17, anchor='end', dy=5).seg(0, 6, 2, 6, INK, 1.4).text(.45, 6.2, '2 m', size=16, dy=-6)
    f.arrow(1.2, 3.02, 1.2, 6.95, ORANGE).text(1.4, 5.1, '', ORANGE).text(2.5, 5, '7 − y', ORANGE, 19).arrow(3.4, 0, 3.4, 5.95).text(3.6, 2.6, '6 m', size=17, anchor='start')
    f.arrow(-3, 0, -3, 3.0, GREEN).text(-3.2, 1.4, 'y', GREEN, 20, anchor='end', italic=True).seg(-3.1, 3.02, -1, 3.02, GREY, 1.2, '4 4').seg(-3.2, 0, 3.5, 0, GREY, 1.2, '4 4')
    return f.text(0, 2.45, 'radius y/3', size=16).text(-1.75, 4.45, 'water 4.5 m', BLUE, 16, anchor='end')

@figure('average-height', 'Average value as a height', 'A curve on [a, b] with the horizontal line at its average value.')
def _():
    f = Fig((-.3, 6), (-.4, 3.8), 480, 290); g = lambda v: 1.8+1.1*sin(1.25*v-.3)
    from math import cos as c
    a, b = .5, 5; m = 1.8+1.1*(-(c(1.25*b-.3)-c(1.25*a-.3))/1.25)/(b-a)
    f.between(lambda v: max(g(v), m), lambda v: m, a, b, LORANGE).between(lambda v: min(g(v), m), lambda v: 0, a, b, LBLUE).between(lambda v: m, lambda v: min(g(v), m), a, b, LGREEN)
    f.fn(g, .1, 5.5).seg(a, m, b, m, ORANGE, 2.4, '9 5').seg(a, 0, a, max(g(a), m)).seg(b, 0, b, max(m, g(b)))
    return f.axes(((a, 'a'), (b, 'b')), ()).text(4.1, m, 'average', ORANGE, 16, dy=-9).text(1.2, 3.2, 'y = f(x)', BLUE, italic=True)

@figure('trig-triangles', 'Triangles for trigonometric substitution', 'Three right triangles showing which sides are x, a and the square root for the sine, tangent and secant substitutions.')
def _():
    f = Fig((0, 10), (0, 12.6), 480, 560, pad=(6, 6, 6, 6), equal=True)
    for y0, opp, adj, hyp, sub in ((8.9, 'x', '√(a² − x²)', 'a', 'x = a sin θ'), (4.7, 'x', 'a', '√(a² + x²)', 'x = a tan θ'), (.5, '√(x² − a²)', 'a', 'x', 'x = a sec θ')):
        f.path([(1, y0), (5.2, y0), (5.2, y0+2.9)], INK, 2.4, LBLUE, close=True).rect(4.9, y0, 5.2, y0+.3, 'none', INK, 1.4)
        f.param(lambda t: 1+.95*cos(t), lambda t: y0+.95*sin(t), 0, math.atan(2.9/4.2), ORANGE, 2).text(2.3, y0+.32, 'θ', ORANGE, 20, italic=True)
        f.text(3.1, y0-.42, adj, size=19).text(5.4, y0+1.3, opp, size=19, anchor='start').text(2.75, y0+1.75, hyp, size=19, anchor='end').text(8.6, y0+2.3, sub, BLUE, 20)
    return f

@figure('trap-mid', 'Trapezoid and midpoint on one strip', 'A concave-down curve over one strip with the trapezoid chord below it and the tangent line at the midpoint above it.')
def _():
    f = Fig((-.4, 4.2), (-.3, 3.3), 480, 320); g = lambda v: 2.6-.42*(v-2.4)**2; m = 2; sl = -.84*(m-2.4)
    tan = lambda v: g(m)+sl*(v-m)
    f.between(tan, lambda v: 0, 1, 3, LORANGE).between(g, lambda v: 0, 1, 3, LGREEN).between(lambda v: g(1)+(g(3)-g(1))*(v-1)/2, lambda v: 0, 1, 3, LBLUE)
    f.fn(g, .3, 3.9, INK, 2.6).seg(1, g(1), 3, g(3), BLUE, 2.4).seg(.8, tan(.8), 3.2, tan(3.2), ORANGE, 2.4, '8 5').seg(1, 0, 1, tan(1)).seg(3, 0, 3, tan(3)).dot(m, g(m))
    return f.axes(((1, 'x₀'), (2, 'mid'), (3, 'x₁')), ()).text(2, 1.2, 'trapezoid', BLUE).text(1.3, 2.95, 'tangent at midpoint', ORANGE).text(3.75, 1.35, 'curve', INK, 16, dy=-2)

@figure('improper-compare', 'Finite and infinite tails', 'The curves 1/x and 1/x^2 for x at least 1, with the lower area equal to 1 and the upper area infinite.')
def _():
    f = Fig((-.3, 7), (-.15, 1.25), 480, 290); p, q = (lambda v: 1/v), (lambda v: 1/v**2)
    f.between(p, q, 1, 6.7, LORANGE).between(q, lambda v: 0, 1, 6.7, LBLUE).fn(p, .8, 6.8, ORANGE).fn(q, .9, 6.8, BLUE).seg(1, 0, 1, 1)
    f.axes((1, 3, 5), (1,)).text(4.6, .42, 'y = 1/x : area to ∞ is infinite', ORANGE, 17)
    return f.text(3.4, .72, 'y = 1/x² : area to ∞ is 1', BLUE, 17, dx=26).arrow(2.0, .69, 1.45, .3, BLUE, 1.6)

@figure('arc-element', 'The arc length element', 'A curve with one small piece enlarged as the hypotenuse of a triangle with legs dx and dy.')
def _():
    f = Fig((-.3, 8.2), (-.4, 4.2), 480, 290); g = lambda v: .5+1.1*sqrt(max(v, 0))+.35*sin(1.4*v)
    f.fn(g, .3, 4.6).axes((), ()).ellipse(1.5, g(1.5), .28, .22, ORANGE, 'none', 2).seg(1.75, g(1.5)+.1, 5, 3.6, GREY, 1.2, '4 4').seg(1.75, g(1.5)-.1, 5, 1.0, GREY, 1.2, '4 4')
    f.path([(5, 1.1), (7.3, 1.1), (7.3, 3.2)], INK, 2, 'none').seg(5, 1.1, 7.3, 3.2, BLUE, 3).rect(7.1, 1.1, 7.3, 1.3, 'none', INK, 1.2)
    return f.text(6.2, .65, 'dx', size=20, italic=True, dy=4).text(7.65, 2.1, 'dy', size=20, italic=True).text(5.75, 2.4, 'ds', BLUE, 21, italic=True).text(3.8, 3.25, 'y = f(x)', BLUE, 17, italic=True, dy=-6)

@figure('centroid', 'Strip and centroid', 'A region under a curve with a vertical strip whose midpoint is marked, and the centroid of the region.')
def _():
    f = Fig((-.3, 5), (-.35, 3.2), 480, 300); g = lambda v: .7+1.7*sin(.62*v)
    f.between(g, lambda v: 0, .5, 4.2, LBLUE).rect(1.4, 0, 1.6, g(1.5), LORANGE).fn(g, .2, 4.6).seg(.5, 0, .5, g(.5)).seg(4.2, 0, 4.2, g(4.2))
    f.axes(((1.5, 'x'),), ()).dot(1.5, g(1.5)/2, ORANGE).text(.62, g(1.5)/2, '(x, f/2)', ORANGE, 16, dy=-10, anchor='start', dx=-4)
    n = 400; xs = [.5+3.7*(i+.5)/n for i in range(n)]; A = sum(g(v) for v in xs); X = sum(v*g(v) for v in xs)/A; Y = sum(g(v)**2/2 for v in xs)/A
    return f.dot(X, Y, INK, 6).text(X, Y, 'centroid', INK, 17, dx=10, dy=24, anchor='start').text(4.3, 2.55, 'y = f(x)', BLUE, 17, italic=True)

@figure('hydro-plate', 'Water pressure on a triangular plate', 'A triangular plate, point down, below the water surface, with a strip at depth h of width w(h) and arrows showing pressure growing with depth.')
def _():
    f = Fig((-4.6, 4.6), (-5.6, .9), 480, 340, pad=(6, 6, 6, 6)); f.rect(-4.6, -5.6, 4.6, 0, '#e4eefa', 'none', 0).seg(-4.6, 0, 4.6, 0, BLUE, 2.4).text(-3.2, .25, 'water surface', BLUE, 16)
    f.path([(-2, -2), (2, -2), (0, -5)], INK, 2.4, LGREY, close=True).rect(-1.2, -3.3, 1.2, -3.1, LORANGE)
    f.arrow(-2.9, 0, -2.9, -3.2, GREEN).text(-3.2, -1.7, 'h', GREEN, 21, italic=True).seg(-3, -3.2, -1.2, -3.2, GREY, 1.2, '4 4').text(0, -2.7, 'width w(h)', ORANGE, 17)
    for d in (1, 2, 3, 4, 5): f.arrow(4.4, -d, 4.4-.38*d, -d, INK, 1.8)
    return f.text(3.3, -.45, 'pressure ρgh', size=16)

@figure('param-loop', 'A parametric curve with a loop', 'The curve x = t^2 - 2, y = t^3 - 4t with its crossing point, horizontal and vertical tangents and direction of travel.')
def _():
    f = Fig((-3, 5), (-5.5, 5.5), 480, 400); X, Y = (lambda t: t*t-2), (lambda t: t**3-4*t)
    f.axes((-2, 2, 4), (-3, 3)).param(X, Y, -2.55, 2.55, BLUE, 2.8)
    for t in (-2.35, -.6, 1.6, 2.4): f.arrow(X(t-.03), Y(t-.03), X(t+.03), Y(t+.03), BLUE, 2.6)
    f.dot(2, 0).text(2, 0, '(2, 0), t = ±2', ORANGE, 16, anchor='start', dx=12, dy=-9).dot(-2, 0).text(-2, 0, 't = 0', ORANGE, 16, dx=30, dy=-10)
    m = 2/sqrt(3); f.dot(X(m), Y(m), GREEN).dot(X(-m), Y(-m), GREEN)
    return f.text(X(-m), Y(-m), 'horizontal tangent', GREEN, 16, dy=-12, dx=10).text(X(m), Y(m), 'horizontal tangent', GREEN, 16, dy=24, dx=10)

@figure('polar-sector', 'A thin polar sector', 'A cardioid with one thin sector shaded from the origin.')
def _():
    f = Fig((-1.1, 3.2), (-1.7, 1.75), 480, 390, equal=True); R = lambda t: 1.35*(1+cos(t))
    f.axes((), ()).param(lambda t: R(t)*cos(t), lambda t: R(t)*sin(t), 0, 2*pi, BLUE, 2.8, fill='none')
    a, d = .62, .16; f.path([(0, 0)]+[(R(a+d*i/12)*cos(a+d*i/12), R(a+d*i/12)*sin(a+d*i/12)) for i in range(13)], INK, 1.8, LORANGE, close=True)
    f.param(lambda t: .75*cos(t), lambda t: .75*sin(t), 0, a, GREEN, 2).text(.95, .2, 'θ', GREEN, 20, italic=True)
    return f.text(1.5, .72, 'r', INK, 21, italic=True, dx=4, dy=4).text(2.25, 1.62, 'dθ', ORANGE, 20, italic=True).text(-.35, 1.5, 'r = f(θ)', BLUE, 17, italic=True)

@figure('direction-field', 'Direction field of y prime = x minus y', 'Short slope segments for y prime = x - y with the solution through (0, 1) and the line y = x - 1.')
def _():
    f = Fig((-1.6, 3.4), (-1.9, 2.7), 480, 420); f.axes((-1, 1, 2, 3), (-1, 1, 2))
    for i in range(11):
        for j in range(10):
            x, y = -1.4+.46*i, -1.7+.46*j; m = x-y; L = .17/sqrt(1+(m*f.sy/f.sx)**2); f.seg(x-L, y-m*L, x+L, y+m*L, GREY, 1.7)
    f.fn(lambda v: v-1, -.85, 3.4, GREEN, 1.8, '7 5').fn(lambda v: v-1+2*exp(-v), -.72, 3.4, BLUE, 3).dot(0, 1)
    return f.text(.12, 1.18, '(0, 1)', ORANGE, 17, anchor='start').text(2.75, 1.15, 'y = x − 1', GREEN, 16)

@figure('mixing-tank', 'A mixing tank', 'A stirred tank with labelled inflow and outflow of salt.')
def _():
    f = Fig((0, 10), (0, 6.4), 480, 310, pad=(6, 6, 6, 6)); f.rect(3.1, .8, 6.9, 3.9, LBLUE, 'none', 0).path([(3.1, 5), (3.1, .8), (6.9, .8), (6.9, 5)], INK, 2.8).seg(3.1, 3.9, 6.9, 3.9, BLUE)
    f.arrow(.3, 5.4, 3.0, 5.4, ORANGE, 3).path([(3, 5.4), (3.9, 5.4), (3.9, 4.1)], ORANGE, 3).text(.3, 5.85, 'in: (concentration in) × flow', ORANGE, 17, anchor='start')
    f.seg(5, 5.6, 5, 1.6).seg(4.5, 1.6, 5.5, 1.6, INK, 4).text(5, 3.05, 'S(t) kg', INK, 19, dx=0).text(5, 2.25, 'volume V', INK, 17, dx=0)
    return f.arrow(6.9, 1.2, 9.6, 1.2, GREEN, 3).text(9.75, .3, 'out: (S / V) × flow', GREEN, 17, anchor='end').text(5.3, 5.5, 'stirred', GREY, 15, anchor='start')

@figure('logistic-curves', 'Logistic growth', 'Two solutions of the logistic equation: one from a small start with its inflection at M/2 and one from above M.')
def _():
    f = Fig((-.6, 9.6), (-.12, 1.6), 480, 310); P = lambda A: (lambda t: 1/(1+A*exp(-t)))
    f.axes((), ((1, 'M'), (.5, 'M/2')), 't', 'P').seg(0, 1, 9.3, 1, GREY, 1.6, '8 5').fn(P(30), 0, 9.2, BLUE, 3).fn(P(-.33), 0, 9.2, ORANGE, 3)
    t = log(30); return f.seg(0, .5, t, .5, GREY, 1.3, '4 4').dot(t, .5, GREEN).text(t, .5, 'fastest growth', GREEN, 17, anchor='start', dx=12, dy=8).text(2.2, 1.3, 'starts above M', ORANGE, 16, anchor='start').text(5.4, .22, 'starts small', BLUE, 16, dx=-120, dy=8)
@figure('seq-monotone', 'An increasing bounded sequence', 'Dots of an increasing sequence approach a dashed line at height L from below.')
def _():
    f = Fig((-.6, 13), (-.12, 1.28), 480, 300); g = lambda n: 1-.85*.72**(n-1)
    f.rect(6.5, .86, 12.6, 1, LGREEN, 'none', 0).axes(((1, '1'), (4, '4'), (6.5, 'N'), (12, '12')), ((1, 'L'),), 'n', 'aₙ').seg(0, 1, 12.6, 1, ORANGE, 2, '8 5')
    for i in range(1, 13): f.dot(i, g(i), BLUE)
    return f.text(6.4, 1.1, 'ceiling: no term gets above it', ORANGE, 17).text(9.5, .7, 'all terms after N', GREEN, 17).text(9.5, .59, 'are in this band', GREEN, 17)

@figure('geometric-square', 'One half plus one quarter plus one eighth', 'A unit square divided into rectangles of area 1/2, 1/4, 1/8, 1/16, 1/32 and so on.')
def _():
    f = Fig((0, 1), (0, 1), 340, 340, pad=(10, 10, 10, 10), equal=True); x0, y0, w, h = 0., 0., 1., 1.; cols = [LBLUE, LORANGE, LGREEN, LGREY]
    for k in range(9):
        if k % 2 == 0: a = (x0, y0, x0+w/2, y0+h); x0 += w/2; w /= 2
        else: a = (x0, y0+h/2, x0+w, y0+h); h /= 2
        f.rect(*a, cols[k % 4], INK, 1.8)
        if k < 6: f.text((a[0]+a[2])/2, (a[1]+a[3])/2, f'1/{2**(k+1)}', size=(30, 26, 22, 19, 15, 13)[k], dy=7)
    return f

@figure('integral-test', 'Rectangles under and over a decreasing curve', 'Two panels of a decreasing curve with unit-width rectangles: under the curve with heights a2, a3, a4 and over the curve with heights a1, a2, a3.')
def _():
    f = Fig((0, 10.6), (-.35, 2.6), 520, 300, pad=(8, 8, 26, 8)); g = lambda v: 2/v**.8
    for off, right in ((.2, True), (5.7, False)):
        for i in range(1, 4):
            h = g(i+1) if right else g(i)
            f.rect(off+i, 0, off+i+1, h, LBLUE if right else LORANGE).text(off+i+.5, .25, 'a'+'₁₂₃₄'[i if right else i-1], size=19)
        f.fn(lambda v: g(v-off), off+.82, off+4.7, INK, 2.8).arrow(off+.2, 0, off+4.8, 0, INK, 1.5).arrow(off+.4, -.05, off+.4, 2.5, INK, 1.5)
        for i in range(1, 5): f.text(off+i, 0, str(i), size=15, dy=19)
        f.text(off+2.9, 2.3, 'sum below area' if right else 'sum above area', BLUE if right else ORANGE, 18)
    return f.text(3.75, 1.2, 'y = f(x)', INK, 16, italic=True).text(9.3, 1.2, 'y = f(x)', INK, 16, italic=True)

@figure('alternating-band', 'Partial sums of an alternating series', 'Partial sums of 1 - 1/2 + 1/3 - ... jump above and below the limit with shrinking jumps.')
def _():
    f = Fig((-.4, 8.6), (.36, 1.12), 480, 310); S = log(2); s = 0; pts = []
    for i in range(1, 9): s += (-1)**(i+1)/i; pts.append((i, s))
    f.axes(tuple(range(1, 9)), ((S, 'S'),), 'n', 'sₙ', y0=.42).seg(0, S, 8.4, S, GREEN, 2, '8 5').path(pts, GREY, 1.6)
    for i, v in pts: f.dot(i, v, ORANGE if i % 2 else BLUE, 5)
    f.text(1, 1, 's₁', ORANGE, 18, dx=18, dy=4).text(2, .5, 's₂', BLUE, 18, dx=20, dy=4).text(3, .8333, 's₃', ORANGE, 18, dx=6, dy=-12).text(4, .5833, 's₄', BLUE, 18, dx=2, dy=24)
    return f.text(5.8, .95, 'odd sums come down', ORANGE, 17).text(6.5, .5, 'even sums go up', BLUE, 17)

@figure('convergence-interval', 'Interval of convergence', 'A number line centred at c. Between c minus R and c plus R the series converges absolutely, outside it diverges, and the two endpoints carry question marks.')
def _():
    f = Fig((0, 10), (0, 3), 500, 170, pad=(8, 8, 6, 6)); f.seg(.2, 1.4, 9.8, 1.4, ORANGE, 5).seg(2.6, 1.4, 7.4, 1.4, GREEN, 7).dot(5, 1.4, INK, 5)
    for v, t in ((2.6, 'c − R'), (7.4, 'c + R')): f.dot(v, 1.4, INK, 7, hollow=True).text(v, .55, t, size=19, dy=5).text(v, 2.0, 'test it', INK, 17, dy=4)
    return f.text(5, .55, 'c', size=20, dy=5, italic=True).text(5, 2.0, 'converges', GREEN, 19, dy=4).text(1.1, 2.0, 'diverges', ORANGE, 18, dy=4).text(8.95, 2.0, 'diverges', ORANGE, 18, dy=4)

@figure('taylor-sine', 'Taylor polynomials of the sine', 'The sine curve with its Taylor polynomials of degree 1, 3, 5 and 7 at 0. Each follows the sine further out before it leaves.')
def _():
    f = Fig((-.4, 7.4), (-2.3, 2.6), 500, 340); P = lambda m: (lambda v: sum((-1)**k*v**(2*k+1)/math.factorial(2*k+1) for k in range(m)))
    f.axes(((pi, 'π'), (2*pi, '2π')), (-1, 1)).fn(sin, 0, 7.1, INK, 3.4)
    for m, c in ((1, GREY), (2, ORANGE), (3, GREEN), (4, BLUE)): f.fn(P(m), 0, 7.1, c, 2.2, n=400)
    return f.text(2.05, 2.3, 'T₁', GREY, 18).text(3.35, -1.95, 'T₃', ORANGE, 18, dx=8).text(4.35, 2.0, 'T₅', GREEN, 18).text(4.6, -2.0, 'T₇', BLUE, 18).text(6.6, .75, 'sin x', INK, 18, italic=True)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for i, d in DRAW.items(): d().save(f'{OUT}/{i}.svg', META[i][0])
    for o in os.listdir(OUT):
        if o[:-4] not in DRAW: os.remove(f'{OUT}/{o}')
