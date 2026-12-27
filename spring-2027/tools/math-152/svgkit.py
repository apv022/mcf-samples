"""Tiny SVG plotting helper for the MATH 152 figures (white background, dark ink, large type)."""
import math
from html import escape
INK, BLUE, ORANGE, GREEN, GREY = '#1b1b26', '#1d5fa6', '#b9480e', '#24744a', '#777783'
LBLUE, LORANGE, LGREEN, LGREY = '#cfe1f5', '#fbdcc6', '#cfeadb', '#e9e9ee'

class Fig:
    def __init__(s, xr, yr, w=480, h=320, pad=(34, 18, 34, 34), equal=False):
        s.w, s.h, s.xr, s.yr, s.b = w, h, xr, yr, []
        l, r, t, b = pad
        s.sx, s.sy = (w-l-r)/(xr[1]-xr[0]), (h-t-b)/(yr[1]-yr[0])
        s.ox, s.oy = l, h-b
        if equal:
            k = min(s.sx, s.sy)
            s.ox += (s.sx-k)*(xr[1]-xr[0])/2; s.oy -= (s.sy-k)*(yr[1]-yr[0])/2
            s.sx = s.sy = k
    def X(s, x): return round(s.ox+(x-s.xr[0])*s.sx, 1)
    def Y(s, y): return round(s.oy-(y-s.yr[0])*s.sy, 1)
    def path(s, pts, stroke=INK, width=2, fill='none', dash=None, close=False, opacity=1):
        d = 'M' + ' L'.join(f'{s.X(x)} {s.Y(y)}' for x, y in pts) + (' Z' if close else '')
        s.b.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"'
                   + (f' stroke-dasharray="{dash}"' if dash else '') + (f' opacity="{opacity}"' if opacity != 1 else '') + '/>')
        return s
    def fn(s, f, a, b, color=BLUE, width=2.6, dash=None, n=160):
        pts, run = [], []
        for i in range(n+1):
            x = a+(b-a)*i/n
            try: y = f(x)
            except Exception: y = None
            if y is None or not math.isfinite(y) or y > s.yr[1]+1e-9 or y < s.yr[0]-1e-9:
                if len(run) > 1: s.path(run, color, width, dash=dash)
                run = []
            else: run.append((x, y))
        if len(run) > 1: s.path(run, color, width, dash=dash)
        return s
    def param(s, fx, fy, a, b, color=BLUE, width=2.6, dash=None, n=240, fill='none', close=False, stroke=None):
        return s.path([(fx(a+(b-a)*i/n), fy(a+(b-a)*i/n)) for i in range(n+1)], color, width, fill, dash, close)
    def between(s, f, g, a, b, fill=LBLUE, n=100):
        up = [(a+(b-a)*i/n, f(a+(b-a)*i/n)) for i in range(n+1)]
        dn = [(a+(b-a)*i/n, g(a+(b-a)*i/n)) for i in range(n, -1, -1)]
        return s.path(up+dn, 'none', 0, fill, close=True)
    def rect(s, x0, y0, x1, y1, fill=LBLUE, stroke=INK, width=1.3):
        return s.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], stroke, width, fill, close=True)
    def seg(s, x0, y0, x1, y1, color=INK, width=2, dash=None): return s.path([(x0, y0), (x1, y1)], color, width, dash=dash)
    def arrow(s, x0, y0, x1, y1, color=INK, width=2):
        s.seg(x0, y0, x1, y1, color, width)
        X0, Y0, X1, Y1 = s.X(x0), s.Y(y0), s.X(x1), s.Y(y1)
        a = math.atan2(Y1-Y0, X1-X0); L = 10
        p = [(X1, Y1)] + [(X1-L*math.cos(a+d), Y1-L*math.sin(a+d)) for d in (.42, -.42)]
        s.b.append('<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + f' Z" fill="{color}"/>')
        return s
    def dot(s, x, y, color=ORANGE, r=4.5, hollow=False):
        s.b.append(f'<circle cx="{s.X(x)}" cy="{s.Y(y)}" r="{r}" fill="{"#fff" if hollow else color}" stroke="{color}" stroke-width="2"/>'); return s
    def ellipse(s, x, y, rx, ry, stroke=INK, fill='none', width=1.8, dash=None):
        s.b.append(f'<ellipse cx="{s.X(x)}" cy="{s.Y(y)}" rx="{abs(rx*s.sx):.1f}" ry="{abs(ry*s.sy):.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"'
                   + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'); return s
    def text(s, x, y, t, color=INK, size=17, anchor='middle', dx=0, dy=0, italic=False, bold=False):
        s.b.append(f'<text x="{s.X(x)+dx:.1f}" y="{s.Y(y)+dy:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}"'
                   + (' font-style="italic"' if italic else '') + (' font-weight="bold"' if bold else '') + f'>{escape(t)}</text>'); return s
    def axes(s, xt=(), yt=(), xl='x', yl='y', x0=None, y0=None):
        y0 = (min(max(0, s.yr[0]), s.yr[1])) if y0 is None else y0
        x0 = (min(max(0, s.xr[0]), s.xr[1])) if x0 is None else x0
        s.arrow(s.xr[0], y0, s.xr[1], y0, INK, 1.5); s.arrow(x0, s.yr[0], x0, s.yr[1], INK, 1.5)
        s.text(s.xr[1], y0, xl, dx=8, dy=-8, italic=True); s.text(x0, s.yr[1], yl, dy=-9, italic=True)
        for t in xt:
            v, l = t if isinstance(t, tuple) else (t, f'{t:g}')
            s.b.append(f'<path d="M{s.X(v)} {s.Y(y0)-4} v8" stroke="{INK}" stroke-width="1.5"/>'); s.text(v, y0, l, size=15, dy=21)
        for t in yt:
            v, l = t if isinstance(t, tuple) else (t, f'{t:g}')
            s.b.append(f'<path d="M{s.X(x0)-4} {s.Y(v)} h8" stroke="{INK}" stroke-width="1.5"/>'); s.text(x0, v, l, size=15, dx=-8, dy=5, anchor='end')
        return s
    def save(s, path, title):
        open(path, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" role="img" '
            f'font-family="system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif"><title>{escape(title)}</title>'
            f'<rect width="{s.w}" height="{s.h}" fill="#ffffff"/>' + ''.join(s.b) + '</svg>\n')
