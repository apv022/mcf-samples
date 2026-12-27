"""Small SVG drawing helpers for the PHYS 121 figures (plain shapes, white background)."""
import math, re, html
INK, BLUE, RED, GREEN, ORANGE, GREY = "#1a1a2e", "#1f5fbf", "#c0392b", "#1e7d4f", "#a85500", "#6b7280"
SKY, PINK, SAND, MINT = "#dbe9fb", "#fbe3df", "#f7ecd5", "#dff3e6"

class Fig:
    def __init__(self, id, w, h, title, desc):
        self.id, self.w, self.h, self.title, self.desc, self.out = id, w, h, title, desc, []
    def add(self, s): self.out.append(s); return self
    def line(self, x1, y1, x2, y2, c=INK, w=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d} stroke-linecap="round"/>')
    def poly(self, pts, c=INK, w=2, fill="none", dash=None, close=False):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        return self.add(f'<{"polygon" if close else "polyline"} points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}"{d} stroke-linejoin="round" stroke-linecap="round"/>')
    def head(self, x, y, ang, c=INK, s=10):
        a, b = ang + 2.67, ang - 2.67
        return self.add(f'<polygon points="{x:.1f},{y:.1f} {x+s*math.cos(a):.1f},{y+s*math.sin(a):.1f} {x+s*math.cos(b):.1f},{y+s*math.sin(b):.1f}" fill="{c}"/>')
    def arrow(self, x1, y1, x2, y2, c=INK, w=2.4, dash=None, s=11):
        a = math.atan2(y2-y1, x2-x1)
        self.line(x1, y1, x2-0.6*s*math.cos(a), y2-0.6*s*math.sin(a), c, w, dash)
        return self.head(x2, y2, a, c, s)
    def ray(self, pts, c=RED, w=2.2, dash=None, heads=True):
        """polyline with an arrowhead in the middle of each segment"""
        self.poly(pts, c, w, dash=dash)
        if heads:
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                if math.hypot(x2-x1, y2-y1) > 34:
                    a = math.atan2(y2-y1, x2-x1)
                    self.head(x1+.55*(x2-x1), y1+.55*(y2-y1), a, c, 10)
        return self
    def circle(self, x, y, r, c=INK, w=2, fill="none", dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{c}" stroke-width="{w}"{d}/>')
    def ellipse(self, x, y, rx, ry, c=INK, w=2, fill="none", dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{c}" stroke-width="{w}"{d}/>')
    def rect(self, x, y, w, h, c=INK, sw=2, fill="none", dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{d}/>')
    def path(self, d, c=INK, w=2, fill="none", dash=None):
        k = f' stroke-dasharray="{dash}"' if dash else ''
        return self.add(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{k} stroke-linecap="round" stroke-linejoin="round"/>')
    def arc(self, x, y, r, a1, a2, c=INK, w=2):
        """angles in degrees, counter-clockwise from +x as seen on the page"""
        n = 40
        return self.poly([(x+r*math.cos(math.radians(a1+(a2-a1)*i/n)), y-r*math.sin(math.radians(a1+(a2-a1)*i/n))) for i in range(n+1)], c, w)
    def t(self, x, y, s, size=17, c=INK, a="middle", it=False, b=False):
        """text; _x or _{..} subscript, ^x or ^{..} superscript"""
        parts = re.split(r'([_^](?:\{[^}]*\}|.))', s); o = ""; back = 0
        for p in parts:
            if not p: continue
            if p[0] in "_^" and len(p) > 1:
                q = p[1:].strip("{}"); dy = 0.28*size if p[0] == "_" else -0.38*size
                o += f'<tspan dy="{dy+back:.1f}" font-size="{size*.76:.1f}">{html.escape(q)}</tspan>'; back = -dy
            else:
                o += (f'<tspan dy="{back:.1f}">{html.escape(p)}</tspan>' if back else html.escape(p)); back = 0
        st = (' font-style="italic"' if it else '') + (' font-weight="700"' if b else '')
        return self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="{a}"{st}>{o}</text>')
    # ---- physics pieces
    def charge(self, x, y, sign, r=14, label=None, lx=0, ly=-22):
        self.circle(x, y, r, RED if sign == "+" else BLUE, 2.2, PINK if sign == "+" else SKY)
        self.line(x-r*.45, y, x+r*.45, y, INK, 2.4)
        if sign == "+": self.line(x, y-r*.45, x, y+r*.45, INK, 2.4)
        if label: self.t(x+lx, y+ly, label)
        return self
    def lens(self, x, y, h, conv=True):
        if conv:
            self.path(f"M{x},{y-h} Q{x+h*.24},{y} {x},{y+h} Q{x-h*.24},{y} {x},{y-h}Z", BLUE, 2, SKY)
        else:
            k = h*.16
            self.path(f"M{x-k},{y-h} L{x+k},{y-h} Q{x+k*.15},{y} {x+k},{y+h} L{x-k},{y+h} Q{x-k*.15},{y} {x-k},{y-h}Z", BLUE, 2, SKY)
        return self
    def dots(self, x0, y0, x1, y1, step=40, c=GREEN):
        y = y0
        while y <= y1+.1:
            x = x0
            while x <= x1+.1: self.circle(x, y, 2.6, c, 1.5, c); self.circle(x, y, 7, c, 1.4); x += step
            y += step
        return self
    def crosses(self, x0, y0, x1, y1, step=40, c=GREEN):
        y = y0
        while y <= y1+.1:
            x = x0
            while x <= x1+.1: self.line(x-5, y-5, x+5, y+5, c, 2); self.line(x-5, y+5, x+5, y-5, c, 2); x += step
            y += step
        return self
    # ---- circuit pieces; each runs from (x1,y1) to (x2,y2), horizontal or vertical
    def _uv(self, x1, y1, x2, y2):
        L = math.hypot(x2-x1, y2-y1); return L, (x2-x1)/L, (y2-y1)/L
    def _lab(self, x1, y1, x2, y2, label, off, size=17):
        if not label: return
        mx, my = (x1+x2)/2, (y1+y2)/2
        if abs(x2-x1) > abs(y2-y1): self.t(mx, my-off if off > 0 else my-off+12, label, size)
        else: self.t(mx+off, my+6, label, size, a="start" if off > 0 else "end")
    def R(self, x1, y1, x2, y2, label="", off=16):
        L, u, v = self._uv(x1, y1, x2, y2); b = 44; s = (L-b)/2; pts = [(x1, y1), (x1+u*s, y1+v*s)]
        for i in range(6):
            d = s + b*(i+.5)/6; k = 8*(-1)**i; pts.append((x1+u*d-v*k, y1+v*d+u*k))
        pts += [(x1+u*(s+b), y1+v*(s+b)), (x2, y2)]
        self.poly(pts); self._lab(x1, y1, x2, y2, label, off); return self
    def _plates(self, x1, y1, x2, y2, h1, h2, g, w2=2.4):
        L, u, v = self._uv(x1, y1, x2, y2); s = (L-g)/2
        a = (x1+u*s, y1+v*s); b = (x1+u*(s+g), y1+v*(s+g))
        self.line(x1, y1, *a); self.line(*b, x2, y2)
        self.line(a[0]-v*h1, a[1]+u*h1, a[0]+v*h1, a[1]-u*h1, INK, 2.6); self.line(b[0]-v*h2, b[1]+u*h2, b[0]+v*h2, b[1]-u*h2, INK, w2)
    def C(self, x1, y1, x2, y2, label="", off=20):
        self._plates(x1, y1, x2, y2, 14, 14, 9, 2.6); self._lab(x1, y1, x2, y2, label, off); return self
    def B(self, x1, y1, x2, y2, label="", off=22):
        """battery; the long (+) plate is on the (x1,y1) side"""
        self._plates(x1, y1, x2, y2, 17, 8, 9, 5)
        L, u, v = self._uv(x1, y1, x2, y2); mx, my = (x1+x2)/2-u*15, (y1+y2)/2-v*15
        self.t(mx+(-14 if abs(v) > .5 else 0), my+(5 if abs(v) > .5 else 22), "+", 17, RED)
        self._lab(x1, y1, x2, y2, label, off); return self
    def L(self, x1, y1, x2, y2, label="", off=20):
        L, u, v = self._uv(x1, y1, x2, y2); b = 48; s = (L-b)/2; r = b/8
        d = f"M{x1:.1f},{y1:.1f} L{x1+u*s:.1f},{y1+v*s:.1f} "
        for i in range(4):
            e = s+b*(i+1)/4; d += f"A{r},{r*1.35 if abs(u)>.5 else r} 0 0 1 {x1+u*e:.1f},{y1+v*e:.1f} " if abs(u) > .5 else f"A{r*1.35},{r} 0 0 1 {x1+u*e:.1f},{y1+v*e:.1f} "
        self.path(d+f"L{x2:.1f},{y2:.1f}"); self._lab(x1, y1, x2, y2, label, off); return self
    def S(self, x1, y1, x2, y2, label="", off=24):
        L, u, v = self._uv(x1, y1, x2, y2); s = (L-34)/2; ax, ay = x1+u*s, y1+v*s; bx, by = x2-u*s, y2-v*s
        self.line(x1, y1, ax, ay); self.line(bx, by, x2, y2); self.circle(ax, ay, 3, INK, 2, INK); self.circle(bx, by, 3, INK, 2, INK)
        self.line(ax, ay, ax+u*28+v*16, ay+v*28-u*16, INK, 2.4); self._lab(x1, y1, x2, y2, label, off); return self
    def M(self, x1, y1, x2, y2, letter, label="", off=24):
        L, u, v = self._uv(x1, y1, x2, y2); s = L/2-15
        self.line(x1, y1, x1+u*s, y1+v*s); self.line(x2-u*s, y2-v*s, x2, y2); mx, my = (x1+x2)/2, (y1+y2)/2
        self.circle(mx, my, 15, INK, 2, "#fff")
        if letter == "~": self.path(f"M{mx-9},{my} q4.5,-10 9,0 t9,0")
        else: self.t(mx, my+6, letter, 17, b=True)
        self._lab(x1, y1, x2, y2, label, off); return self
    def node(self, x, y, label=None, dx=0, dy=-10):
        self.circle(x, y, 3.6, INK, 1, INK)
        if label: self.t(x+dx, y+dy, label, 17, b=True)
        return self
    def wire(self, *pts): return self.poly(pts)
    def axes(self, x0, y0, x1, y1, xl, yl):
        self.arrow(x0, y0, x1, y0, INK, 2); self.arrow(x0, y0, x0, y1, INK, 2)
        self.t(x1, y0+21, xl, 16, a="end"); self.t(x0+8, y1+8, yl, 16, a="start"); return self
    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-labelledby="t d" '
                f'font-family="Inter, Helvetica, Arial, sans-serif">\n<title id="t">{html.escape(self.title)}</title>\n<desc id="d">{html.escape(self.desc)}</desc>\n'
                f'<rect width="{self.w}" height="{self.h}" fill="#ffffff"/>\n' + "\n".join(self.out) + "\n</svg>\n")
