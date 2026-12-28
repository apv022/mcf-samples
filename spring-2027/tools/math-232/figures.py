#!/usr/bin/env python3
"""Draw every SVG used by MATH 232 into the course's assets/images. Plain SVG, white background, dark ink."""
import math
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent.parent / 'math-232' / 'assets' / 'images'
OUT.mkdir(parents=True, exist_ok=True)
INK, BLUE, RED, GREEN, GREY, PALE, SAND = '#1b1f24', '#1f5fbf', '#c0392b', '#1e7b4f', '#8a929c', '#dbe7f8', '#f6e6c8'

class Fig:
    def __init__(s, name, w=480, h=360, x=None, y=None, box=None):
        """x, y: math ranges mapped into box=(left, top, width, height)."""
        s.name, s.w, s.h, s.e = name, w, h, []
        if x: s.frame(x, y, box or (20, 20, w - 40, h - 40))
    def frame(s, x, y, box):
        k = min(box[2] / (x[1] - x[0]), box[3] / (y[1] - y[0]))
        ox = box[0] + (box[2] - k * (x[1] - x[0])) / 2; oy = box[1] + (box[3] - k * (y[1] - y[0])) / 2
        s.k = k; s.rng = (x, y)
        s.P = lambda p: (ox + k * (p[0] - x[0]), oy + k * (y[1] - p[1]))
    def raw(s, t): s.e.append(t)
    def line(s, a, b, c=INK, w=2, dash=None, px=False):
        (x1, y1), (x2, y2) = (a, b) if px else (s.P(a), s.P(b))
        s.raw(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def arrow(s, a, b, c=INK, w=3, px=False, head=11, dash=None):
        (x1, y1), (x2, y2) = (a, b) if px else (s.P(a), s.P(b))
        t = math.atan2(y2 - y1, x2 - x1); L = math.hypot(x2 - x1, y2 - y1); head = min(head, L * .6)
        s.line((x1, y1), (x2 - head * .8 * math.cos(t), y2 - head * .8 * math.sin(t)), c, w, dash, True)
        p = [(x2, y2)] + [(x2 - head * math.cos(t + d), y2 - head * math.sin(t + d)) for d in (.42, -.42)]
        s.raw(f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in p)}" fill="{c}"/>')
    def poly(s, pts, fill='none', c=INK, w=2, close=True, px=False, op=1, dash=None):
        q = pts if px else [s.P(p) for p in pts]
        s.raw(f'<{"polygon" if close else "polyline"} points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in q)}" fill="{fill}" fill-opacity="{op}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def dot(s, p, c=INK, r=5, px=False, fill=None):
        x, y = p if px else s.P(p)
        s.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or c}" stroke="{c}" stroke-width="2"/>')
    def text(s, p, t, c=INK, size=18, a='middle', px=False, dx=0, dy=0, b=False, i=False):
        x, y = p if px else s.P(p)
        s.raw(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" fill="{c}" font-size="{size}" text-anchor="{a}"' + (' font-weight="bold"' if b else '') + (' font-style="italic"' if i else '') + f'>{t}</text>')
    def axes(s, grid=True, step=1, labels=('x', 'y')):
        (x0, x1), (y0, y1) = s.rng
        if grid:
            n = math.ceil(x0 / step)
            while n * step <= x1 + 1e-9: s.line((n * step, y0), (n * step, y1), '#e4e7eb', 1); n += 1
            n = math.ceil(y0 / step)
            while n * step <= y1 + 1e-9: s.line((x0, n * step), (x1, n * step), '#e4e7eb', 1); n += 1
        s.arrow((x0, 0), (x1, 0), GREY, 1.5, head=8); s.arrow((0, y0), (0, y1), GREY, 1.5, head=8)
        s.text((x1, 0), labels[0], GREY, 16, 'end', dy=18, i=True); s.text((0, y1), labels[1], GREY, 16, 'start', dx=7, dy=12, i=True)
    def save(s):
        (OUT / f'{s.name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" font-family="Helvetica, Arial, sans-serif"><rect width="{s.w}" height="{s.h}" fill="#ffffff"/>' + ''.join(s.e) + '</svg>\n')

def curve(f, a, b, n=120): return [f(a + (b - a) * i / n) for i in range(n + 1)]

# 1 linear combination on a skew grid
f = Fig('combination-grid', x=(-1.5, 6.5), y=(-1.2, 4.8)); u, v = (2, .5), (.5, 1.5)
for i in range(-3, 6):
    f.line((i*u[0]-4*v[0], i*u[1]-4*v[1]), (i*u[0]+5*v[0], i*u[1]+5*v[1]), '#cfd6de', 1)
    f.line((i*v[0]-4*u[0], i*v[1]-4*u[1]), (i*v[0]+5*u[0], i*v[1]+5*u[1]), '#cfd6de', 1)
f.raw('<rect width="480" height="20" fill="#fff"/><rect y="340" width="480" height="20" fill="#fff"/>')
f.arrow((0,0),(4,1),'#8fb1e2',3); f.arrow((4,1),(5,4),'#e3a59d',3)
f.arrow((0,0),u,BLUE,4); f.arrow((0,0),v,RED,4); f.arrow((0,0),(5,4),GREEN,4); f.dot((0,0),r=4)
f.text((1.2,0),'u',BLUE,20,b=True,dy=16); f.text((.05,1.1),'v',RED,20,b=True,dx=-6); f.text((3.1,.4),'2u',BLUE,18,dy=16); f.text((5.2,2.4),'2v',RED,18,dx=8); f.text((2.2,2.4),'2u + 2v',GREEN,20,b=True,dx=-10)
f.save()

# 2 projection
f = Fig('projection', x=(-.6, 6.4), y=(-1, 4)); a, u = (5.5, 1.1), (2.6, 3.3)
t = (a[0]*u[0]+a[1]*u[1])/(a[0]**2+a[1]**2); p = (t*a[0], t*a[1])
f.arrow((0,0),a,GREY,3); f.arrow((0,0),u,BLUE,4); f.arrow((0,0),p,GREEN,5); f.arrow(p,u,RED,3,dash='7 5')
n = math.hypot(*a); e = (a[0]/n*.28, a[1]/n*.28); g = (-e[1], e[0])
f.poly([(p[0]-e[0],p[1]-e[1]),(p[0]-e[0]+g[0],p[1]-e[1]+g[1]),(p[0]+g[0],p[1]+g[1])],close=False,w=1.5)
f.text(a,'a',GREY,20,b=True,dx=10,dy=22); f.text((1.1,1.9),'u',BLUE,20,b=True,dx=-10); f.text((1.6,.32),'proj of u on a',GREEN,18,dy=26,dx=14); f.text((3,2.3),'u − proj',RED,18,'start',dx=6); f.save()

# 3 plane with normal and point distance (oblique sketch)
f = Fig('plane-distance', h=340)
f.poly([(40,270),(300,310),(440,220),(180,180)],PALE,BLUE,2,px=True)
f.arrow((230,245),(230,110),RED,3,px=True); f.text((214,120),'n',RED,20,'end',px=True,b=True)
f.dot((360,70),INK,px=True); f.text((372,66),'Q',INK,20,'start',px=True,i=True)
f.line((360,70),(360,240),INK,2,'6 5',True); f.dot((230,245),INK,px=True); f.text((214,262),'P',INK,20,'end',px=True,i=True)
f.arrow((230,245),(355,74),GREEN,3,px=True); f.text((280,150),'PQ',GREEN,18,'end',px=True,b=True); f.text((372,160),'distance',INK,18,'start',px=True)
f.poly([(345,238),(345,223),(360,225)],close=False,w=1.5,px=True); f.dot((360,240),INK,4,px=True); f.text((80,262),'plane',BLUE,18,px=True,dx=20); f.save()

# 4 three pictures of 2-variable systems
f = Fig('system-cases', w=480, h=210)
for i,(cap,l1,l2) in enumerate([('one solution',((-2,-1),(2,1.6)),((-2,1.8),(2,-1.2))),('no solution',((-2,-.4),(2,1.8)),((-2,-1.6),(2,.6))),('infinitely many',((-2,-1.1),(2,1.1)),((-2,-1.1),(2,1.1)))]):
    f.frame((-2.2,2.2),(-2.2,2.2),(10+157*i,10,146,146)); f.axes(False,labels=('',''))
    f.line(*l1,BLUE,6 if i==2 else 3); f.line(*l2,RED,2.5 if i==2 else 3)
    if i==0: f.dot((.143,.0),INK,5) if False else None
    f.text((83+157*i,185),cap,INK,17,px=True)
x=(.35-0)/(1); 
f.save()

# 5 traffic network
f = Fig('traffic-network', h=340)
N = {'A':(130,90),'B':(350,90),'C':(350,250),'D':(130,250)}
def edge(p,q,l,at,c=BLUE):
    (x1,y1),(x2,y2)=p,q; t=math.atan2(y2-y1,x2-x1); f.arrow((x1+22*math.cos(t),y1+22*math.sin(t)),(x2-22*math.cos(t),y2-22*math.sin(t)),c,3,px=True); f.text(at,l,c,18,px=True)
edge(N['A'],N['B'],'x₁',(240,80)); edge(N['B'],N['C'],'x₂',(374,176)); edge(N['C'],N['D'],'x₃',(240,274)); edge(N['D'],N['A'],'x₄',(106,176))
edge((18,90),(152,90),'500',(62,80),INK); edge((350,2),(350,112),'200',(382,34),INK); edge((328,250),(462,250),'400',(420,240),INK); edge((130,228),(130,338),'300',(160,318),INK)
for k,(x,y) in N.items():
    f.raw(f'<circle cx="{x}" cy="{y}" r="20" fill="{SAND}" stroke="{INK}" stroke-width="2"/>'); f.text((x,y+7),k,INK,20,px=True,b=True)
f.save()

# 6 two-loop circuit
f = Fig('two-loop-circuit', h=320)
def wire(*p): f.poly(list(p),close=False,px=True,w=2.5)
def res(x,y,l,vert=False,lab=(0,0)):
    w,h=(22,56) if vert else (56,22); f.raw(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'); f.text((x+lab[0],y+lab[1]),l,INK,17,px=True)
wire((60,60),(420,60),(420,270),(60,270),(60,60)); wire((240,60),(240,270))
res(150,60,'2 Ω',lab=(0,-20)); res(330,60,'3 Ω',lab=(0,-20)); res(240,165,'4 Ω',True,(34,6))
for x,l,dx in ((60,'14 V',34),(420,'18 V',-34)):
    f.raw(f'<rect x="{x-6}" y="152" width="12" height="16" fill="#fff"/>'); f.line((x-20,152),(x+20,152),INK,3,px=True); f.line((x-10,168),(x+10,168),INK,5,px=True); f.text((x+dx+(8 if dx>0 else -8),166),l,INK,17,px=True); f.text((x+(-24 if dx<0 else 24) ,146),'+',INK,18,px=True)
f.arrow((90,60),(116,60),RED,3,px=True); f.text((98,48),'I₁',RED,18,px=True); f.arrow((392,60),(366,60),RED,3,px=True); f.text((386,48),'I₂',RED,18,px=True); f.arrow((240,86),(240,116),RED,3,px=True); f.text((220,106),'I₃',RED,18,px=True); f.dot((240,60),INK,4,px=True); f.dot((240,270),INK,4,px=True)
f.save()

# 7 determinant as area
f = Fig('determinant-area', x=(-.6,5.6), y=(-.6,4.6)); f.axes(); a,b=(3,1),(1,3)
f.poly([(0,0),a,(4,4),b],PALE,BLUE,1.5); f.arrow((0,0),a,BLUE,4); f.arrow((0,0),b,RED,4); f.text(a,'(3, 1)',BLUE,18,'start',dx=4,dy=18); f.text(b,'(1, 3)',RED,18,dy=-10); f.text((2,2),'area 8',INK,20,dy=6,b=True); f.save()

# 8 four subspaces
f = Fig('four-subspaces', w=480, h=360)
for x,top,t1,d1,t2,d2,sp in ((120,PALE,'Row space','dim r','Null space','dim n − r','Rⁿ'),(360,SAND,'Column space','dim r','Null space of Aᵀ','dim m − r','Rᵐ')):
    f.raw(f'<rect x="{x-88}" y="50" width="176" height="110" rx="10" fill="{top}" stroke="{INK}" stroke-width="2"/><rect x="{x-88}" y="200" width="176" height="110" rx="10" fill="#f1f3f5" stroke="{INK}" stroke-width="2"/>')
    f.text((x,34),sp,INK,22,px=True,b=True); f.text((x,100),t1,INK,19,px=True,b=True); f.text((x,126),d1,INK,18,px=True); f.text((x,250),t2,INK,19 if x<200 else 18,px=True,b=True); f.text((x,276),d2,INK,18,px=True); f.text((x,186),'⊥',RED,24,px=True)
f.arrow((210,100),(270,100),BLUE,3,px=True); f.text((240,88),'A',BLUE,20,px=True,b=True); f.arrow((210,236),(268,158),GREY,3,px=True); f.text((254,226),'to 0',GREY,17,px=True,a='middle')
f.text((240,342),'Ax = b is solvable exactly when b is in the column space',INK,16,px=True); f.save()

# 9 two coordinate grids
f = Fig('coordinate-grid', x=(-1.2,6.2), y=(-1.6,4.2)); f.axes(); b1,b2=(2,1),(-1,1)
for i in range(-2,5):
    for d,e in ((b1,b2),(b2,b1)):
        pts=[(i*d[0]+s*e[0],i*d[1]+s*e[1]) for s in (-6+k*.05 for k in range(240))]; pts=[q for q in pts if -1.2<=q[0]<=6.2 and -1.6<=q[1]<=4.2]
        if len(pts)>2: f.line(pts[0],pts[-1],'#9dbbe6' if e==b1 else '#e9b1aa',1.5)
f.arrow((0,0),b1,BLUE,4); f.arrow((0,0),b2,RED,4); f.dot((3,3),GREEN,6); f.text(b1,'b₁',BLUE,20,b=True,dy=22); f.text(b2,'b₂',RED,20,b=True,dy=24,dx=-2); f.text((3,3),'x = 2b₁ + 1b₂',GREEN,18,'start',b=True,dx=10,dy=-10); f.save()

# 10 transformations of an F
F=[(0,0),(.25,0),(.25,.4),(.7,.4),(.7,.62),(.25,.62),(.25,.85),(.85,.85),(.85,1.1),(0,1.1)]
f = Fig('transformation-gallery', w=480, h=330); c30,s30=math.cos(math.pi/6),math.sin(math.pi/6)
G=[('original',[[1,0],[0,1]]),('rotate 30°',[[c30,-s30],[s30,c30]]),('reflect in y = x',[[0,1],[1,0]]),('shear',[[1,.6],[0,1]]),('scale x by 1.6',[[1.6,0],[0,1]]),('project to y = x',[[.5,.5],[.5,.5]])]
for i,(cap,M) in enumerate(G):
    f.frame((-.75,1.75),(-.35,1.45),(8+157*(i%3),8+162*(i//3),150,126)); f.axes(True,.5,('',''))
    ap=lambda p:(M[0][0]*p[0]+M[0][1]*p[1],M[1][0]*p[0]+M[1][1]*p[1]); pts=[ap(p) for p in F]
    f.poly(pts,PALE,BLUE,5 if i==5 else 2,op=.9); f.arrow((0,0),ap((1,0)),RED,2.5,head=9); f.arrow((0,0),ap((0,1)),GREEN,2.5,head=9); f.text((83+157*(i%3),150+162*(i//3)),cap,INK,16,px=True)
f.save()

# 11 eigenvectors: A=[[2,1],[1,2]] on directions
f = Fig('eigen-directions', x=(-3.3,3.3), y=(-3.1,3.1), h=440); f.axes()
f.poly(curve(lambda t:(math.cos(t),math.sin(t)),0,2*math.pi),'none',GREY,1.5); f.poly(curve(lambda t:(2*math.cos(t)+math.sin(t),math.cos(t)+2*math.sin(t)),0,2*math.pi),'none',BLUE,1.5,dash='6 4')
r=1/math.sqrt(2)
for x,y,c in ((r,r,GREEN),(-r,r,GREEN),(1,0,RED),(0,1,RED)):
    f.arrow((0,0),(2*x+y,x+2*y),c,2.5,dash=None); f.arrow((0,0),(x,y),INK,3.5,head=9)
f.text((2.12,2.12),'3v₁',GREEN,19,b=True,dx=16,dy=-4); f.text((-r,r),'v₂ (λ = 1)',GREEN,18,'end',b=True,dx=-8,dy=-4); f.text((2,1),'Ae₁',RED,18,'start',dx=6,dy=8); f.text((1,2),'Ae₂',RED,18,dy=-8); f.save()

# 12 complex plane
f = Fig('complex-plane', x=(-2.4,3.4), y=(-2.7,2.7), h=420); f.axes(labels=('Re','Im')); z=(2,1.8); m=math.hypot(*z); th=math.atan2(z[1],z[0])
f.arrow((0,0),z,BLUE,4); f.arrow((0,0),(2,-1.8),GREY,3); f.line(z,(2,-1.8),GREY,1.5,'5 5'); f.poly(curve(lambda t:(.7*math.cos(t),.7*math.sin(t)),0,th),close=False,w=2,c=RED); f.text((.95,.33),'θ',RED,20)
f.text(z,'z = a + bi',BLUE,19,b=True,dy=-10); f.text((2,-1.8),'conjugate a − bi',GREY,18,dy=24); f.text((.85,1.1),'r = |z|',BLUE,18,'end',dx=-4); f.text((2,0),'a',INK,18,'start',dx=6,dy=-6); f.line((0,1.8),z,GREY,1.5,'5 5'); f.text((0,1.8),'b',INK,18,'end',dx=-6,dy=5); f.save()

# 13 phase portraits: saddle, stable node, spiral
f = Fig('phase-portraits', w=480, h=215)
import cmath
def traj(A,x0,T,n=160):
    x,y=x0; h=T/n; out=[(x,y)]; g=lambda x,y:(A[0][0]*x+A[0][1]*y,A[1][0]*x+A[1][1]*y)
    for _ in range(n):
        k1=g(x,y);k2=g(x+h/2*k1[0],y+h/2*k1[1]); x+=h*k2[0]; y+=h*k2[1]
        if max(abs(x),abs(y))>2: break
        out.append((x,y))
    return out
C=[('saddle: 3 and −1',[[1,2],[2,1]],[(-1.9,1.5),(-1.5,1.9),(-1.95,1.8),(-1.8,1.95),(1.9,-1.5),(1.5,-1.9),(1.95,-1.8),(1.8,-1.95)]),('sink: −1 and −3',[[-2,1],[1,-2]],[(1.95,.3),(.3,1.95),(1.9,-1.2),(-1.2,1.9),(-1.95,-.3),(-.3,-1.95),(1.2,-1.9),(-1.9,1.2)]),('spiral: −0.3 ± 2i',[[-.3,-2],[2,-.3]],[(1.9,0),(-1.9,0)])]
for i,(cap,A,st) in enumerate(C):
    f.frame((-2,2),(-2,2),(6+158*i,8,152,152)); f.raw(f'<rect x="{6+158*i}" y="8" width="152" height="152" fill="none" stroke="#cfd6de"/>'); f.axes(False,labels=('',''))
    if i<2: f.line((-1.95,-1.95),(1.95,1.95),GREEN,2); f.line((-1.95,1.95),(1.95,-1.95),RED,2)
    for s0 in st:
        q=traj(A,s0,8 if i==2 else 3); f.poly(q,close=False,c=BLUE,w=1.8); j=max(3,int(len(q)*(.13 if i else .4))); f.arrow(q[j-2],q[j],BLUE,1.8,head=8) if math.hypot(q[j][0]-q[j-2][0],q[j][1]-q[j-2][1])>0 else None
        if True:
            (x1,y1),(x2,y2)=f.P(q[j-1]),f.P(q[j]); t=math.atan2(y2-y1,x2-x1); p=[(x2,y2)]+[(x2-9*math.cos(t+d),y2-9*math.sin(t+d)) for d in (.45,-.45)]; f.raw(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in p)}" fill="{BLUE}"/>')
    f.text((82+158*i,190),cap,INK,16,px=True)
f.save()

# 14 least squares line
f = Fig('least-squares-line', x=(-.4,5.4), y=(-.5,5.2), h=400); f.axes(labels=('t','y')); D=[(0,1),(1,1),(2,3),(3,3),(4,5)] 
m_,b_=1.0,.6
f.line((-.3,b_-.3*m_),(4.6,b_+4.6*m_),BLUE,3)
for t_,y_ in D: f.line((t_,y_),(t_,b_+m_*t_),RED,3); f.dot((t_,y_),INK,5)
f.text((3.4,2.0),'errors y − (b + mt)',RED,18,dy=20); f.text((2.2,4.4),'y = 0.6 + t',BLUE,19,b=True); f.save()

# 15 projection onto a subspace
f = Fig('projection-onto-subspace', h=330)
f.poly([(30,250),(310,300),(455,205),(175,160)],PALE,BLUE,2,px=True); O=(150,235); B=(330,60); Pp=(330,232)
f.arrow(O,B,INK,4,px=True); f.arrow(O,Pp,GREEN,5,px=True); f.arrow(Pp,B,RED,3,px=True,dash='7 5'); f.dot(O,INK,4,px=True); f.poly([(316,232),(316,217),(330,218)],close=False,w=1.5,px=True)
f.text((225,130),'b',INK,22,'end',px=True,b=True); f.text((242,260),'p = Ax̂',GREEN,20,px=True,b=True); f.text((342,140),'b − p',RED,20,'start',px=True,b=True); f.text((92,250),'W',BLUE,20,px=True,i=True,b=True); f.save()

# 16 quadratic form ellipse 5x²+4xy+2y² ... use 5x^2+4xy+5y^2=21: eig 7,3
f = Fig('principal-axes', x=(-3.4,3.4), y=(-3,3), h=430); f.axes(labels=('x₁','x₂')); a_,b_=math.sqrt(21/3),math.sqrt(21/7)
f.poly(curve(lambda t:(r*(a_*math.cos(t)+b_*math.sin(t)),r*(-a_*math.cos(t)+b_*math.sin(t))),0,2*math.pi),PALE,BLUE,3,op=.6)
f.line((-2.7,2.7),(2.7,-2.7),GREEN,1.5,'6 5'); f.line((-2.7,-2.7),(2.7,2.7),RED,1.5,'6 5'); f.arrow((0,0),(r*a_,-r*a_),GREEN,4); f.arrow((0,0),(r*b_,r*b_),RED,4)
f.text((2.3,2.55),'y₁ (λ = 7)',RED,18,'end',dx=-12,b=True); f.text((2.5,-2.55),'y₂ (λ = 3)',GREEN,18,'end',dx=-16,dy=8,b=True); f.save()

# 17 SVD: circle to ellipse
f = Fig('svd-circle', w=480, h=250); A=[[3,0],[4,5]]; s1,s2=math.sqrt(45),math.sqrt(5); v1,v2=(r,r),(-r,r)
f.frame((-1.4,1.4),(-1.4,1.4),(6,20,180,180)); f.axes(False,labels=('','')); f.poly(curve(lambda t:(math.cos(t),math.sin(t)),0,2*math.pi),PALE,INK,2); f.arrow((0,0),v1,RED,4); f.arrow((0,0),v2,GREEN,4); f.text(v1,'v₁',RED,18,b=True,dx=12,dy=-4); f.text(v2,'v₂',GREEN,18,b=True,dx=-12,dy=-4)
f.arrow((198,110),(240,110),BLUE,4,px=True); f.text((219,98),'A',BLUE,20,px=True,b=True)
f.frame((-7.2,7.2),(-7.2,7.2),(256,6,216,216)); f.axes(False,labels=('','')); m2=lambda x,y:(3*x,4*x+5*y)
f.poly(curve(lambda t:m2(math.cos(t),math.sin(t)),0,2*math.pi),PALE,INK,2); p1,p2=m2(*v1),m2(*v2); f.arrow((0,0),p1,RED,4); f.arrow((0,0),p2,GREEN,4); f.text(p1,'σ₁u₁',RED,18,'start',b=True,dx=8,dy=6); f.text(p2,'σ₂u₂',GREEN,18,'end',b=True,dx=-6,dy=2)
f.text((96,232),'unit circle',INK,17,px=True); f.text((364,240),'ellipse',INK,17,px=True); f.save()

# 18 Markov chain, two states
f = Fig('markov-chain', w=480, h=220)
for x,l in ((140,'Bike'),(340,'Bus')): f.raw(f'<circle cx="{x}" cy="110" r="42" fill="{SAND}" stroke="{INK}" stroke-width="2"/>'); f.text((x,117),l,INK,20,px=True,b=True)
def arc(d,tip,t,lab,at,c=BLUE):
    f.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3"/>'); p=[tip]+[(tip[0]-11*math.cos(t+q),tip[1]-11*math.sin(t+q)) for q in (.42,-.42)]; f.raw(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in p)}" fill="{c}"/>'); f.text(at,lab,c,19,px=True,b=True)
arc('M172 82 Q240 40 304 78',(309,81),math.radians(32),'0.2',(240,46)); arc('M308 138 Q240 180 176 142',(171,139),math.radians(212),'0.3',(240,190)); arc('M106 85 C40 40 40 180 101 139',(106,135),math.radians(-38),'0.8',(36,116),GREEN); arc('M374 85 C440 40 440 180 379 139',(374,135),math.radians(218),'0.7',(446,116),GREEN); f.save()

# 19 project: rolling-resistance data with two fits
from project_data import V, FORCE, scene
import numpy as np
f = Fig('drag-data', 480, 360); X = lambda v: 60 + v * 37; Y = lambda F: 310 - F * 6.6
for k in range(0, 45, 10): f.line((60, Y(k)), (450, Y(k)), '#e4e7eb', 1, px=True); f.text((50, Y(k) + 6), k, INK, 16, 'end', px=True)
for k in range(0, 11, 2): f.text((X(k), 330), k, INK, 16, px=True)
f.line((60, 310), (450, 310), GREY, 1.5, px=True); f.line((60, 310), (60, 30), GREY, 1.5, px=True)
v1 = np.array(V); one = np.ones(9); F1 = np.array(FORCE)
l = np.linalg.lstsq(np.stack([one, v1], 1), F1, rcond=None)[0]; q = np.linalg.lstsq(np.stack([one, v1 ** 2], 1), F1, rcond=None)[0]
f.line((X(.7), Y(l[0] + l[1] * .7)), (X(10.3), Y(l[0] + l[1] * 10.3)), RED, 2.5, '7 5', px=True)
f.poly([(X(t), Y(q[0] + q[1] * t * t)) for t in np.linspace(0, 10.3, 60)], c=BLUE, w=2.5, close=False, px=True)
for a, b in zip(V, FORCE): f.dot((X(a), Y(b)), INK, 5, px=True)
f.text((62, 22), 'force (N)', INK, 17, 'start', px=True); f.text((450, 352), 'speed (m/s)', INK, 17, 'end', px=True)
f.text((X(6.2), Y(29)), 'c₀ + c₂v²', BLUE, 19, px=True, b=True, dx=60, dy=-28); f.text((X(4.6), Y(8)), 'c₀ + c₁v', RED, 19, px=True, b=True, dx=95, dy=0); f.save()

# 20 project: a six-page web
f = Fig('six-page-web', 480, 360); pos = {1: (90, 80), 2: (90, 270), 3: (230, 175), 4: (360, 80), 5: (420, 200), 6: (360, 310)}
links = {1: [2, 3], 2: [3], 3: [1], 4: [1, 3, 5], 5: [4, 6]}
for a, ts in links.items():
    for b in ts:
        (x1, y1), (x2, y2) = pos[a], pos[b]; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        o = 7 if a in links.get(b, []) else 0; px, py = -uy * o, ux * o
        f.arrow((x1 + 28 * ux + px, y1 + 28 * uy + py), (x2 - 28 * ux + px, y2 - 28 * uy + py), BLUE, 2.2, px=True)
for k, p in pos.items():
    f.dot(p, INK, 25, px=True, fill=PALE if k != 6 else SAND); f.text(p, k, INK, 22, px=True, dy=8, b=True)
f.text((200, 335), 'Page 6 has no links out', INK, 17, px=True); f.save()

# 21 project: a 4 by 4 picture built from three layers
def grey(v): c = round(255 * v); return f'#{c:02x}{c:02x}{c:02x}'
f = Fig('picture-layers', 480, 200); a = np.array([1, 1, 1, 1]); b = np.array([1, 1, -1, -1]); c = np.array([1, -1, 1, -1])
stages = [('k = 1', 5 * np.outer(a, a)), ('k = 2', 5 * np.outer(a, a) + 2 * np.outer(b, b)), ('k = 3 (exact)', 5 * np.outer(a, a) + 2 * np.outer(b, b) + np.outer(c, c))]
for n, (t, M) in enumerate(stages):
    x0 = 14 + n * 158
    for i in range(4):
        for j in range(4):
            v = int(M[i, j]); f.raw(f'<rect x="{x0 + 34 * j}" y="{36 + 34 * i}" width="34" height="34" fill="{grey(v / 10)}"/>')
            f.text((x0 + 34 * j + 17, 36 + 34 * i + 23), v, '#ffffff' if v < 5 else '#000000', 17, px=True)
    f.raw(f'<rect x="{x0}" y="36" width="136" height="136" fill="none" stroke="{INK}" stroke-width="1.5"/>'); f.text((x0 + 68, 25), t, INK, 17, px=True, b=True)
f.save()

# 22 project: the scene at three ranks (2 by 2 pixel averages, 26 grey levels, equal neighbours merged)
f = Fig('scene-ranks', 500, 410); f.raw('<g shape-rendering="crispEdges">'); S = scene(); U, s, Vt = np.linalg.svd(S, full_matrices=False)
for n, (t, k) in enumerate([('original', 60), ('k = 1 (2.9% of the numbers)', 1), ('k = 3 (8.8%)', 3), ('k = 5 (14.7%)', 5)]):
    M = np.clip((U[:, :k] * s[:k]) @ Vt[:k], 0, 1); M = np.round(M.reshape(30, 2, 40, 2).mean((1, 3)) * 25) / 25
    x0, y0, z = 6 + 248 * (n % 2), 28 + 205 * (n // 2), 6; f.text((x0 + 120, y0 - 8), t, INK, 17, px=True, b=True)
    for i in range(30):
        j = 0
        while j < 40:
            e = j
            while e < 40 and M[i, e] == M[i, j]: e += 1
            f.raw(f'<rect x="{x0 + z * j}" y="{y0 + 5.8 * i:.1f}" width="{z * (e - j)}" height="6" fill="{grey(M[i, j])}"/>'); j = e
f.raw('</g>'); f.save()
print(len(list(OUT.glob('*.svg'))), 'figures')
