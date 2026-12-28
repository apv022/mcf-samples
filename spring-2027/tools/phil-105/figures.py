#!/usr/bin/env python3
"""Draws every SVG in spring-2027/phil-105/assets/images and writes figures.json (id -> [title, description]).
Needs shapely (Venn regions are computed as polygons and hatched with plain line segments)."""
import json, math, pathlib, random
from html import escape
from shapely.geometry import Point, LineString, box
HERE=pathlib.Path(__file__).resolve().parent
OUT=HERE.parent.parent/'phil-105/assets/images'; OUT.mkdir(parents=True,exist_ok=True)
INK='#1a1a1a'; BLUE='#1f4e9c'; RED='#a62b1f'; GREY='#666'; PALE='#eef2f8'
META={}
def save(id,w,h,body,title,desc):
    META[id]=[title,desc]
    (OUT/f'{id}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" font-family="Helvetica, Arial, sans-serif" fill="{INK}">\n<title>{escape(title)}</title>\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n{body}\n</svg>\n')
def text(x,y,s,size=17,anchor='middle',weight='normal',fill=INK,extra=''):
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}" {extra}>{escape(s)}</text>'
def lines(x,y,ss,size=17,lh=21,**k): return '\n'.join(text(x,y+i*lh,s,size,**k) for i,s in enumerate(ss))
def rect(x,y,w,h,fill='#fff',stroke=INK,sw=2,r=8,dash=''): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {"stroke-dasharray=\"6 5\"" if dash else ""}/>'
def line(x1,y1,x2,y2,sw=2.2,col=INK,dash=''): return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{col}" stroke-width="{sw}" {"stroke-dasharray=\"6 5\"" if dash else ""}/>'
def arrow(x1,y1,x2,y2,sw=2.4,col=INK,dash=''):
    a=math.atan2(y2-y1,x2-x1); L=12; bx,by=x2-L*math.cos(a),y2-L*math.sin(a)
    p=lambda s:(bx+s*6*math.sin(a),by-s*6*math.cos(a)); (ax,ay),(cx,cy)=p(1),p(-1)
    return line(x1,y1,bx,by,sw,col,dash)+f'<polygon points="{x2:.1f},{y2:.1f} {ax:.1f},{ay:.1f} {cx:.1f},{cy:.1f}" fill="{col}"/>'
def node(cx,y,w,label,ss,**k):
    """box with its text; returns (svg, top, bottom)"""
    h=16+21*len(ss)+4
    ss=[f'{label} {ss[0]}']+ss[1:] if label else ss
    return rect(cx-w/2,y,w,h,**k)+lines(cx,y+24,ss),y,y+h
# ---------- argument maps ----------
def maps():
    b=[]
    a,t1,b1=node(125,12,220,'(1)',['The lab floor is','wet.']); c,_,b2=node(355,12,220,'(2)',['Wet lab floors are','slippery.'])
    d,t3,_=node(240,150,300,'(3)',['The lab floor is slippery.'],fill=PALE)
    b=[a,c,d,line(30,86,450,86),arrow(240,86,240,148)]
    save('map-linked',480,206,'\n'.join(b),'Linked premises','Two premise boxes joined by one bar with a single arrow down to the conclusion.')
    a,_,_=node(125,12,220,'(1)',['The bus is cheaper','than parking.']); c,_,_=node(355,12,220,'(2)',['You can read on','the bus.'])
    d,_,_=node(240,150,320,'(3)',['You should take the bus.'],fill=PALE)
    save('map-convergent',480,206,'\n'.join([a,c,d,arrow(125,74,195,148),arrow(355,74,285,148)]),'Independent premises','Two premise boxes, each with its own separate arrow to the conclusion.')
    a,_,_=node(240,10,380,'(1)',['The sensor was left in the rain.'])
    c,_,_=node(240,100,380,'(2)',['The sensor is probably damaged.'])
    d,_,_=node(240,190,420,'(3)',['We should not trust today’s readings.'],fill=PALE)
    save('map-serial',480,240,'\n'.join([a,c,d,arrow(240,52,240,98),arrow(240,142,240,188)]),'Chain of reasoning','A premise supports a sub-conclusion, which in turn supports the main conclusion.')
    a,_,_=node(125,12,220,'(1)',['Night buses are','often full.']); c,_,_=node(355,12,220,'(2)',['Full buses leave','riders behind.'])
    d,_,_=node(150,140,270,'(3)',['Riders are being left','behind at night.'])
    e,_,_=node(390,140,160,'(4)',['Taxis cost','too much.'])
    f,_,_=node(240,268,360,'(5)',['The city should add night buses.'],fill=PALE)
    g=rect(330,342,146,62,stroke=RED,dash='1')+lines(403,366,['Objection: there','are no drivers.'],size=16,fill=RED)
    save('map-full',480,414,'\n'.join([a,c,d,e,f,g,line(30,84,450,84),arrow(150,84,150,138),arrow(150,202,200,266),arrow(385,202,300,266),arrow(360,342,330,314,col=RED,dash='1')]),'A map with every feature','Linked premises 1 and 2 support 3; 3 and 4 independently support conclusion 5; an objection points at 5 with a dashed arrow.')
    # model map used in the writing chapter / assignment 1
    a,_,_=node(120,10,228,'(1)',['The library is over','capacity in exams.']); c,_,_=node(360,10,228,'(2)',['Over capacity means','students turned away.'])
    d,_,_=node(160,126,290,'(3)',['Exam-time students are','turned away.'])
    u,_,_=node(400,126,150,'(U)',['Being turned','away harms','learning.'],dash='1',stroke=BLUE)
    e,_,_=node(240,276,400,'(4)',['Longer hours would help students.'])
    k,_,_=node(240,366,430,'(5)',['The library should open all night in exams.'],fill=PALE)
    save('map-library',480,420,'\n'.join([a,c,d,u,e,k,line(14,80,466,80),arrow(160,80,160,124),line(24,222,466,222),arrow(240,222,240,274),arrow(240,318,240,364)]),'Map of the library argument','Premises 1 and 2 linked to 3; 3 linked with an unstated premise U to 4; 4 supports conclusion 5.')
# ---------- validity grid, conditional circles ----------
def standards():
    b=[text(240,24,'Is the argument valid?',weight='bold'),text(164,58,'Valid'),text(380,58,'Invalid')]
    cells=[(64,72,'All premises','true',['SOUND','The conclusion','must be true.'],PALE),(280,72,'','',['UNSOUND','The conclusion','may be true or false.'],'#fff'),(64,192,'','',['UNSOUND','The conclusion','may be true or false.'],'#fff'),(280,192,'','',['UNSOUND','The conclusion','may be true or false.'],'#fff')]
    for x,y,_,_,ss,f in cells:
        b.append(rect(x,y,200,110,fill=f,r=0)); b.append(text(x+100,y+34,ss[0],18,weight='bold')); b.append(lines(x+100,y+62,ss[1:],16))
    b.append(text(0,0,'Premises all true',15,extra='transform="translate(46 127) rotate(-90)"'));
    b.append(text(0,0,'A premise is false',15,extra='transform="translate(46 247) rotate(-90)"'))
    save('grid-soundness',490,312,'\n'.join(b),'Validity and truth together give soundness','A two by two grid. Only the valid argument with all true premises is sound.')
    b=['<circle cx="240" cy="150" r="138" fill="#fff" stroke="#1a1a1a" stroke-width="2.4"/>',f'<circle cx="240" cy="182" r="80" fill="{PALE}" stroke="{BLUE}" stroke-width="2.4"/>',text(240,52,'Has four sides',18,weight='bold'),text(240,78,'(necessary for being a square)',15),text(240,178,'Is a square',18,weight='bold'),text(240,202,'(sufficient for',15),text(240,221,'four sides)',15)]
    save('circles-conditional',480,300,'\n'.join(b),'Sufficient inside necessary','A small circle, squares, lies wholly inside a larger circle, four-sided figures.')
# ---------- Venn ----------
def poly(g):
    if g.is_empty: return []
    return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon']
def hatch(g,gap=9):
    x0,y0,x1,y1=g.bounds; out=[]
    c=x0-(y1-y0)
    while c<x1:
        s=LineString([(c,y1),(c+(y1-y0),y0)]).intersection(g)
        for q in (s.geoms if hasattr(s,'geoms') else [s]):
            if q.geom_type=='LineString' and not q.is_empty:
                (a,b),(d,e)=q.coords[0],q.coords[-1]; out.append(f'M{a:.1f} {b:.1f}L{d:.1f} {e:.1f}')
        c+=gap
    return f'<path d="{"".join(out)}" stroke="{GREY}" stroke-width="1.8" fill="none"/>'
def cross(x,y,s=9): return f'<path d="M{x-s} {y-s}L{x+s} {y+s}M{x-s} {y+s}L{x+s} {y-s}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
def region(circs,mem):
    g=box(-50,-50,1000,1000)
    for c,m in zip(circs,mem): g=g.intersection(c) if m else g.difference(c)
    return g
def circ(c,r): return f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
def venn2(ox,oy,shade,x,cap):
    r=62; cs=[(ox+75,oy+70),(ox+150,oy+70)]; C=[Point(c).buffer(r,64) for c in cs]
    b=[hatch(region(C,m)) for m in shade]+[circ(c,r) for c in cs]+[cross(*{(1,0):(ox+50,oy+70),(1,1):(ox+112,oy+70)}[m]) for m in x]
    b+=[text(ox+30,oy+16,'S',18,weight='bold'),text(ox+196,oy+16,'P',18,weight='bold'),text(ox+112,oy+158,cap,17)]
    return '\n'.join(b)
R3=88; C3=[(175,140),(285,140),(230,232)]
def venn3(id,labels,shade,xs,title,desc,numbers=False,bars=()):
    C=[Point(c).buffer(R3,96) for c in C3]
    b=[hatch(region(C,m)) for m in shade]+[circ(c,R3) for c in C3]
    pos={(1,0,0):(135,110),(0,1,0):(325,110),(0,0,1):(230,285),(1,1,0):(230,105),(1,0,1):(170,200),(0,1,1):(290,200),(1,1,1):(230,170),(0,0,0):(400,300)}
    for m in xs: b.append(cross(*pos[m]))
    for m,n in bars:  # x on the line between two regions
        (ax,ay)=m; b.append(cross(ax,ay))
    if numbers:
        for i,m in enumerate([(1,0,0),(1,1,0),(0,1,0),(1,0,1),(1,1,1),(0,1,1),(0,0,1),(0,0,0)],1): b.append(text(pos[m][0],pos[m][1]+7,str(i),20,weight='bold',fill=BLUE))
    b+=[text(70,58,labels[0],18,weight='bold',anchor='middle'),text(392,58,labels[1],18,weight='bold'),text(230,344,labels[2],18,weight='bold')]
    save(id,460,356,'\n'.join(b),title,desc)
def venns():
    b=[venn2(0,8,[(1,0)],[],'A: All S are P'),venn2(236,8,[(1,1)],[],'E: No S are P'),venn2(0,190,[],[(1,1)],'I: Some S are P'),venn2(236,190,[],[(1,0)],'O: Some S are not P')]
    save('venn-aeio',472,362,'\n'.join(b),'The four categorical forms','A shades S outside P; E shades the overlap; I puts an X in the overlap; O puts an X in S outside P.')
    venn3('venn-regions',['S','P','M'],[],[],'Eight regions of three circles','Three overlapping circles S, P and M with regions numbered 1 to 8, region 8 outside all circles.',numbers=True)
    venn3('venn-barbara',['Capacitors','Tested','Lab parts'],[(1,0,0),(1,1,0),(0,0,1),(1,0,1)],[],'A valid form on the diagram','Capacitors outside lab parts and lab parts outside tested are shaded, so all unshaded capacitors lie inside tested.')
    venn3('venn-undistributed',['Cyclists','Tired','Commuters'],[(1,0,0),(1,1,0),(0,1,0)],[],'An invalid form on the diagram','Only parts outside commuters are shaded; the region of cyclists who are commuters but not tired stays open.')
    # some M are S, all M are P
    venn3('venn-some',['Robots','Noisy','Drones'],[(0,0,1),(1,0,1)],[(1,1,1)],'A valid particular syllogism','Drones outside noisy are shaded and an X sits where robots, noisy and drones all overlap.')
    venn3('venn-straddle',['Robots','Noisy','Drones'],[],[],'An X on a line','An X sits on the edge between two regions because the premises do not say which side it belongs to.',bars=[((230,232-R3),0)])
# ---------- statistics, causes, probability ----------
def stats():
    inc=[(20,3),(30,9),(40,14),(50,11),(60,6),(70,3),(80,2),(90,1),(100,0),(110,0),(120,0),(130,1)]
    b=[];x0,y0=46,220
    for i,(v,n) in enumerate(inc):
        b.append(f'<rect x="{x0+i*34}" y="{y0-n*13}" width="30" height="{n*13}" fill="#c9d6ec" stroke="{INK}"/>')
        if i%2==0: b.append(text(x0+15+i*34,y0+20,str(v),15))
    b+=[line(x0-6,y0,462,y0),line(x0+34*2.5,28,x0+34*2.5,y0,2.6,BLUE),line(x0+34*3.2,28,x0+34*3.2,y0,2.6,RED,'1')]
    b+=[text(x0+34*2.5-6,22,'median',16,'end',fill=BLUE),text(x0+34*3.2+6,22,'mean',16,'start',fill=RED),text(250,262,'Pay, in thousands of dollars',16)]
    save('skew-mean-median',480,276,'\n'.join(b),'A long tail pulls the mean','A histogram with a long right tail; the dashed mean line lies to the right of the solid median line.')
    b=[]
    for ox,lo,hi,cap in((14,0,60,'Axis from 0'),(250,48,54,'Axis from 48')):
        b+=[line(ox+34,30,ox+34,200),line(ox+34,200,ox+214,200),text(ox+124,250,cap,17,weight='bold')]
        for k,(v,n) in enumerate(((50,'Before'),(53,'After'))):
            h=(v-lo)/(hi-lo)*160; b.append(f'<rect x="{ox+54+k*80}" y="{200-h:.1f}" width="56" height="{h:.1f}" fill="#c9d6ec" stroke="{INK}"/>'); b.append(text(ox+82+k*80,192-h,str(v),17)); b.append(text(ox+82+k*80,222,n,16))
        b+=[text(ox+28,205,str(lo),15,'end'),text(ox+28,46,str(hi),15,'end')]
    save('truncated-axis',480,262,'\n'.join(b),'Same data, two axes','Scores of 50 and 53 look nearly equal on an axis from 0 and very different on an axis from 48.')
    rnd=random.Random(5); b=[line(50,20,50,250),line(50,250,460,250),text(255,284,'First quiz',17),text(0,0,'Second quiz',17,extra='transform="translate(28 140) rotate(-90)"')]
    pts=[]
    for _ in range(70):
        s=rnd.gauss(0,1); pts.append((.7*s+.7*rnd.gauss(0,1),.7*s+.7*rnd.gauss(0,1)))
    P=lambda x,y:(255+x*56,135-y*36)
    for x,y in pts:
        X,Y=P(x,y); hi=x>1.1; b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="5" fill="{RED if hi else "#fff"}" stroke="{RED if hi else INK}" stroke-width="1.6"/>')
    X,Y=P(-2.4,-2.4); X2,Y2=P(2.4,2.4); b.append(line(X,Y,X2,Y2,1.6,GREY,'1')); b.append(text(X2+12,Y2+34,'equal',15,'start',fill=GREY)+text(X2+12,Y2+52,'scores',15,'start',fill=GREY))
    save('regression-mean',480,296,'\n'.join(b),'Regression to the mean','Scatter of two quiz scores. Points picked for a very high first score mostly lie below the line of equal scores.')
def causes():
    def n(x,y,s,f='#fff',st=INK): return f'<ellipse cx="{x}" cy="{y}" rx="{44 if len(s)<3 else 52}" ry="24" fill="{f}" stroke="{st}" stroke-width="2.2"/>'+text(x,y+6,s,17)
    b=[]
    b+=[n(54,40,'A'),n(188,40,'B'),arrow(98,40,143,40),text(121,86,'A causes B',16)]
    b+=[n(292,40,'A'),n(426,40,'B'),arrow(382,40,337,40),text(360,86,'B causes A',16)]
    b+=[n(130,138,'C',PALE,BLUE),n(70,214,'A'),n(190,214,'B'),arrow(112,161,85,190),arrow(148,161,175,190),text(130,262,'C causes both',16)]
    b+=[n(300,138,'A'),n(420,138,'B'),n(360,214,'Selected',PALE,BLUE),arrow(315,161,342,190),arrow(405,161,378,190),text(360,262,'both affect who is counted',16)]
    save('cause-patterns',480,276,'\n'.join(b),'Four ways to get a real correlation','Four small diagrams: A causes B; B causes A; a third factor C causes both; A and B both affect whether a case is selected.')
    b=[rect(110,10,260,44)+text(240,38,'Volunteers (all of them)',17),arrow(240,54,240,84),rect(140,86,200,44,fill=PALE,stroke=BLUE)+text(240,114,'Random assignment',17),arrow(200,130,120,166),arrow(280,130,360,166)]
    for x,s in((120,['Treatment','gets the new thing']),(360,['Control','gets the comparison'])): b.append(rect(x-108,168,216,58)+lines(x,192,s,17)); b.append(arrow(x,226,x,254)); b.append(rect(x-108,256,216,58)+lines(x,280,['Outcome measured','by a blinded rater'],17))
    b+=[line(120,314,120,336),line(360,314,360,336),line(120,336,360,336),arrow(240,336,240,358),rect(130,360,220,44,fill=PALE)+text(240,388,'Compare the groups',17)]
    save('experiment-flow',480,414,'\n'.join(b),'A randomized, blinded experiment','Volunteers are randomly assigned to treatment or control, outcomes are measured by a blinded rater, then the groups are compared.')
def prob():
    b=[rect(150,8,180,40)+text(240,34,'1000 parts',18)]
    b+=[arrow(200,48,115,88),arrow(280,48,365,88),rect(20,90,190,40)+text(115,116,'20 cracked',18),rect(270,90,190,40)+text(365,116,'980 fine',18)]
    for x,s,f in((60,['18','alarm'],'#f6dcd8'),(170,['2','no alarm'],'#fff'),(310,['49','alarm'],'#f6dcd8'),(420,['931','no alarm'],'#fff')): b.append(rect(x-49,178,98,60,fill=f)+lines(x,202,s,18,23))
    b+=[arrow(95,130,65,176),arrow(135,130,165,176),arrow(345,130,315,176),arrow(385,130,415,176)]
    b+=[text(240,274,'Alarms: 18 + 49 = 67. Cracked among them: 18.',17,weight='bold')]
    save('tree-frequency',480,290,'\n'.join(b),'Natural frequency tree','1000 parts split into 20 cracked and 980 fine; 18 cracked and 49 fine parts set off the alarm.')
    b=[]; x0,y0,W,H=40,20,300,240
    b.append(f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    w=.2*W; b.append(f'<rect x="{x0}" y="{y0+H*.2:g}" width="{w:g}" height="{H*.8:g}" fill="#c9d6ec" stroke="{INK}" stroke-width="2"/>'); b.append(f'<rect x="{x0+w:g}" y="{y0+H*.9:g}" width="{W-w:g}" height="{H*.1:g}" fill="#f6dcd8" stroke="{INK}" stroke-width="2"/>'); b.append(line(x0+w,y0,x0+w,y0+H))
    b+=[text(x0+w/2,y0+H+22,'20%',16),text(x0+w/2,y0+H+42,'spam',16),text(x0+w+120,y0+H+22,'80%',16),text(x0+w+120,y0+H+42,'not spam',16),lines(x0+w/2,150,['0.16'],17),text(x0+w+120,y0+H*.95+6,'0.08',16),lines(352,140,['80% of spam'],16,anchor='start'),lines(352,246,['10% of not'],16,anchor='start'),lines(352,265,['spam'],16,anchor='start'),lines(200,100,['no “prize”'],17),lines(352,80,['Shaded: mail with'],15,anchor='start'),lines(352,98,['the word “prize”'],15,anchor='start')]
    save('bayes-square',490,310,'\n'.join(b),'Bayes as areas','A unit square split 20 percent spam and 80 percent not spam, with flagged areas 0.16 and 0.08.')
    b=[rect(8,118,92,50,fill=PALE)+lines(54,139,['Choose'],17)+text(54,159,'route',17),arrow(100,130,152,66),arrow(100,156,152,222)]
    for y,s,rows in((40,'Highway',(('0.7 clear','20 min'),('0.3 jam','60 min'))),(200,'Side roads',(('0.9 clear','30 min'),('0.1 jam','40 min')))):
        b.append(f'<ellipse cx="206" cy="{y+24}" rx="54" ry="26" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'+text(206,y+30,s,16))
        for k,(p,t) in enumerate(rows): yy=y-6+k*58; b.append(arrow(259,y+18+k*12,384,yy)); b.append(text(330,yy-8 if k==0 else yy+20,p,15)); b.append(text(392,yy+6,t,18,'start',weight='bold'))
    save('decision-tree',480,282,'\n'.join(b),'A decision tree','A choice between highway and side roads, each followed by a chance of clear road or jam and a travel time.')
if __name__=='__main__':
    maps(); standards(); venns(); stats(); causes(); prob()
    (HERE/'figures.json').write_text(json.dumps(META,indent=1,ensure_ascii=False)); print(len(META),'figures')
