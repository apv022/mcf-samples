#!/usr/bin/env python3
"""Draws every SVG of the ENSC 180 course. Usage: figures.py [name ...]   (needs matplotlib, numpy, scipy)"""
import os,sys,re,numpy as np
import matplotlib; matplotlib.use('svg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Circle,FancyArrowPatch,Arc,Polygon
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../ensc-180/assets/images'); os.makedirs(OUT,exist_ok=True)
INK='#1b1f24';B='#0b57a4';R='#b3261e';G='#2e6b34';O='#a35200';GR='#7a828c';LB='#d6e6f7';LO='#fbe3cc'
plt.rcParams.update({'font.size':13,'font.family':'DejaVu Sans','axes.edgecolor':INK,'axes.labelcolor':INK,'text.color':INK,'xtick.color':INK,'ytick.color':INK,'axes.spines.top':False,'axes.spines.right':False,
 'lines.linewidth':2,'svg.hashsalt':'ensc180','figure.facecolor':'white','axes.grid':False,'legend.frameon':False,'legend.fontsize':12,'mathtext.fontset':'dejavusans'})
F={}
def fig(f): F[f.__name__.replace('_','-')]=f; return f
def new(w=5.4,h=3.6,n=1,**k): f,a=plt.subplots(1,n,figsize=(w,h),**k); return f,a
def cell(ax,x,y,t,fc='white',c=INK,s=14,w=1,h=1):
    ax.add_patch(Rectangle((x,y),w,h,fc=fc,ec=INK,lw=1.2)); ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=s,color=c)
@fig
def fig_plot_samples():
    f,a=new(5.4,4.4); plt.close(f); f,a=plt.subplots(2,1,figsize=(5.4,4.8),sharex=True)
    for ax,n in zip(a,(12,200)):
        t=np.linspace(0,2,n); ax.plot(t,5*np.exp(-2*t)*np.cos(12*t),color=B,marker='o' if n<20 else None,ms=5); ax.set_ylabel('v (V)'); ax.set_title(f'{n} points',fontsize=13,loc='left'); ax.axhline(0,color=GR,lw=.8)
    a[1].set_xlabel('Time (s)'); return f
@fig
def fig_log_axes():
    f,a=plt.subplots(3,1,figsize=(5.2,8)); x=np.linspace(1,10,100)
    for ax,t in zip(a,('plot','semilogy','loglog')):
        getattr(ax,t)(x,x**2,color=B); getattr(ax,t)(x,np.exp(.6*x),color=O,ls='--'); ax.set_title(t,loc='left',fontsize=13)
    a[0].text(6.0,72,r'$y=e^{0.6x}$ (dashed)',color=O,ha='right'); a[0].text(7.4,20,r'$y=x^2$',color=B)
    a[1].text(1.6,130,'exponential is straight',color=O,ha='left'); a[2].text(1.2,60,'power law is straight,\nslope 2',color=B)
    a[2].set_xlabel('x'); return f
@fig
def fig_indexing():
    f,ax=new(5.2,3.9)
    for i in range(3):
        for j in range(4):
            r=i in(0,2);c=j in(1,3); cell(ax,j,2-i,f'{(i+1)*10+j+1}',fc='#8fbbe8' if r and c else LB if r or c else 'white')
            ax.text(j+.08,2-i+.06,str(j*3+i+1),fontsize=10,color=R)
    for j in range(4): ax.text(j+.5,3.12,str(j+1),ha='center',color=GR)
    for i in range(3): ax.text(-.2,2-i+.5,str(i+1),va='center',ha='right',color=GR)
    ax.text(2,3.45,'column',ha='center',color=GR); ax.text(-.65,1.5,'row',va='center',ha='center',rotation=90,color=GR)
    ax.text(2,-.35,'dark cells: A([1 3],[2 4])',ha='center'); ax.text(2,-.75,'small red numbers: linear index',ha='center',color=R,fontsize=12)
    ax.set_xlim(-.9,4.1);ax.set_ylim(-1,3.8);ax.set_aspect('equal');ax.axis('off'); return f
@fig
def fig_expansion():
    f,ax=new(5.6,2.9)
    for i,v in enumerate((1,2,3)):
        cell(ax,0,2-i,v,LB); cell(ax,1,2-i,v,'white',GR)
        cell(ax,3,2-i,10,LO if i==0 else 'white',INK if i==0 else GR); cell(ax,4,2-i,20,LO if i==0 else 'white',INK if i==0 else GR)
        cell(ax,6,2-i,10+v); cell(ax,7,2-i,20+v)
    ax.text(2.5,1.5,'+',ha='center',va='center',fontsize=20);ax.text(5.5,1.5,'=',ha='center',va='center',fontsize=20)
    ax.text(1,-.4,'copied across',ha='center',color=GR,fontsize=12);ax.text(4,-.4,'copied down',ha='center',color=GR,fontsize=12)
    ax.set_xlim(-.1,8.1);ax.set_ylim(-.7,3.1);ax.set_aspect('equal');ax.axis('off');return f
@fig
def fig_settling():
    f,ax=new(5.4,3.6);t=np.arange(0,4.1,.5);y=np.array([0,.55,1.2,1.13,.97,.96,1.01,1,1])
    ax.axhspan(.95,1.05,color=LB);ax.axhline(1,color=GR,lw=1,ls='--');o=abs(y-1)>.05
    ax.plot(t,y,color=GR,lw=1);ax.plot(t[o],y[o],'o',color=R,ms=8,label='outside the band');ax.plot(t[~o],y[~o],'s',color=B,ms=7,label='inside')
    ax.annotate('settled from here',(2,.97),(1.9,.55),arrowprops=dict(arrowstyle='->',color=INK));ax.set_xlabel('Time (s)');ax.set_ylabel('y');ax.legend(loc='lower right');return f
@fig
def fig_float_spacing():
    f,ax=new(5.4,1.9); xs=[m*2.0**e for e in(-1,0,1,2) for m in 1+np.arange(8)/8]+[8]
    ax.axhline(0,color=INK,lw=1.2)
    for x in xs: big=x in(.5,1,2,4,8); ax.plot([x,x],[-.35 if big else -.18,.35 if big else .18],color=B if big else INK,lw=2.4 if big else 1.2)
    for x in(.5,1,2,4,8): ax.text(x,-.62,f'{x:g}',ha='center',va='top',color=B)
    ax.text(3,.5,'gap 1/4',ha='center',fontsize=12);ax.text(6,.5,'gap 1/2',ha='center',fontsize=12);ax.text(1.45,.5,'gap 1/8',ha='center',fontsize=12)
    ax.set_ylim(-1.2,1);ax.set_xlim(.3,8.3);ax.axis('off');return f
@fig
def fig_conditioning():
    f,a=plt.subplots(1,2,figsize=(5.8,3.3));x=np.linspace(-3,5,50)
    for ax,m,t in((a[0],-1.0,'well-conditioned'),(a[1],.62,'ill-conditioned')):
        y1=.75*x;c=1-m*1+(-.25);ax.plot(x,y1,color=INK);ax.plot(x,m*x+c,color=B);ax.plot(x,m*x+c+.3,color=O,ls='--')
        p=c/(.75-m);q=(c+.3)/(.75-m);ax.plot(p,.75*p,'o',color=B,ms=8);ax.plot(q,.75*q,'s',color=O,ms=8)
        ax.set_title(t,fontsize=13);ax.set_xlim(-1,5);ax.set_ylim(-1,4);ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([])
    return f
@fig
def fig_mesh_circuit():
    f,ax=new(5.4,3.5);w=dict(color=INK,lw=1.8)
    def res(x0,y0,x1,y1,t,dx,dy):
        n=np.linspace(0,1,9);z=np.array([0,0,1,-1,1,-1,1,0,0])*.16;
        if y0==y1: ax.plot(x0+(x1-x0)*n,y0+z,**w)
        else: ax.plot(x0+z,y0+(y1-y0)*n,**w)
        ax.text((x0+x1)/2+dx,(y0+y1)/2+dy,t,ha='center',va='center')
    def src(x,y,t,dx):
        ax.add_patch(Circle((x,y),.36,fc='white',ec=INK,lw=1.8,zorder=3));ax.text(x,y+.15,'+',ha='center',va='center',zorder=4,fontsize=12);ax.text(x,y-.17,'−',ha='center',va='center',zorder=4,fontsize=12);ax.text(x+dx,y,t,ha='center',va='center')
    res(.6,3,2.4,3,'4 Ω',0,.42);res(3.6,3,5.4,3,'2 Ω',0,.42);res(3,.6,3,2.4,'6 Ω',.55,0)
    ax.plot([0,.6],[3,3],**w);ax.plot([2.4,3.6],[3,3],**w);ax.plot([5.4,6],[3,3],**w);ax.plot([3,3],[2.4,3],**w);ax.plot([3,3],[0,.6],**w);ax.plot([0,0,6,6],[3,0,0,3],**w)
    src(0,1.5,'12 V',-.75);src(6,1.5,'5 V',.75)
    for x,t in((1.45,'$I_1$'),(4.75,'$I_2$')):
        ax.add_patch(Arc((x,1.5),1.1,1.1,theta1=-60,theta2=200,color=B,lw=2));th=np.radians(-60);ax.annotate('',(x+.55*np.cos(th)-.12,1.5+.55*np.sin(th)-.08),(x+.55*np.cos(th)+.06,1.5+.55*np.sin(th)+.08),arrowprops=dict(arrowstyle='-|>',color=B,lw=2));ax.text(x,1.5,t,ha='center',va='center',color=B,fontsize=15)
    ax.set_xlim(-1.3,7.2);ax.set_ylim(-.3,3.8);ax.set_aspect('equal');ax.axis('off');return f
@fig
def fig_runge():
    from scipy.interpolate import CubicSpline
    f,ax=new(5.4,4);g=lambda x:1/(1+25*x*x);x=np.linspace(-1,1,11);q=np.linspace(-1,1,600)
    ax.plot(q,np.polyval(np.polyfit(x,g(x),10),q),color=R,ls='--',label='degree-10 polynomial');ax.plot(q,CubicSpline(x,g(x))(q),color=B,label='cubic spline');ax.plot(x,g(x),'o',color=INK,ms=6,label='data');ax.set_xlabel('x');ax.set_ylabel('y');ax.legend(loc='upper center',fontsize=11);ax.set_ylim(-.5,2.6);return f
@fig
def fig_residuals():
    f,ax=new(5.4,3.6);x=np.array([1,2,3,4,5]);y=np.array([1.9,2.4,4.6,4.4,6.6]);p=np.polyfit(x,y,1);t=np.array([.5,5.5])
    ax.plot(t,np.polyval(p,t),color=B)
    for a,b in zip(x,y): ax.plot([a,a],[b,np.polyval(p,a)],color=R,lw=2.5)
    ax.plot(x,y,'o',color=INK,ms=8,zorder=5);ax.annotate('residual $r_3$',(3.03,4.25),(1.2,5.6),arrowprops=dict(arrowstyle='->',color=INK));ax.text(4.3,4.0 ,'fitted line',color=B,ha='left',va='top');ax.set_xlabel('x');ax.set_ylabel('y');return f
@fig
def fig_montecarlo():
    f,ax=new(5.4,3.8);r=np.random.default_rng(4);N=np.logspace(1,6,41).astype(int);e=[4*np.mean(r.random(n)**2+r.random(n)**2<=1) for n in N]
    s=4*np.sqrt(np.pi/4*(1-np.pi/4)/N);ax.fill_between(N,np.pi-2*s,np.pi+2*s,color=LB,label='±2 standard errors');ax.plot(N,e,'o',color=B,ms=5,label='estimates');ax.axhline(np.pi,color=INK,lw=1);ax.set_xscale('log');ax.set_xlabel('Number of points N');ax.set_ylabel('Estimate of π');ax.legend(loc='upper right');return f
@fig
def fig_diff_error():
    f,ax=new(5.4,4);h=np.logspace(-14,-.5,120);x=1.;e=np.cos(x)
    ax.loglog(h,abs((np.sin(x+h)-np.sin(x))/h-e)+1e-17,color=O,ls='--',lw=1.6,label='forward');ax.loglog(h,abs((np.sin(x+h)-np.sin(x-h))/(2*h)-e)+1e-17,color=B,lw=1.6,label='central')
    ax.text(1.5e-14,3e-10,'rounding',color=INK);ax.text(8e-4,3e-11,'truncation',color=INK);ax.set_xlabel('Step h');ax.set_ylabel('Error of the slope');ax.set_ylim(1e-13,1);ax.legend(loc='upper center');return f
@fig
def fig_trapezoid():
    f,ax=new(5.4,3.6);g=lambda x:np.sqrt(x)*2;x=np.linspace(.3,5.3,5);t=np.linspace(.3,5.3,200);ax.plot(t,g(t),color=INK)
    for a,b in zip(x[:-1],x[1:]): ax.add_patch(Polygon([[a,0],[a,g(a)],[b,g(b)],[b,0]],fc=LB,ec=B,lw=1.5))
    ax.plot(x,g(x),'o',color=B,ms=7);ax.set_xticks(x);ax.set_xticklabels([f'$x_{i}$' for i in range(5)]);ax.set_ylim(0,5);ax.set_ylabel('f(x)');ax.annotate('',(x[1],.35),(x[2],.35),arrowprops=dict(arrowstyle='<->',color=INK));ax.text((x[1]+x[2])/2,.5,'h',ha='center');return f
@fig
def fig_newton():
    f,ax=new(5.4,3.8);g=lambda x:.35*x**2-1.4;d=lambda x:.7*x;t=np.linspace(.6,5.2,100);ax.plot(t,g(t),color=INK);ax.axhline(0,color=GR,lw=1);x=4.8
    for k in range(2):
        n=x-g(x)/d(x);ax.plot([x,x],[0,g(x)],color=GR,ls=':');ax.plot([x,n],[g(x),0],color=B if k==0 else O);ax.plot(x,g(x),'o',color=B if k==0 else O,ms=7);ax.text(x,-.35,f'$x_{k}$',ha='center',va='top');x=n
    ax.plot(x,0,'s',color=O,ms=6);ax.text(x+.12,-.35,'$x_2$',ha='center',va='top');ax.plot(2,0,'*',color=R,ms=13,zorder=6);ax.annotate('root',(1.95,.08),(1.1,1.4),color=R,arrowprops=dict(arrowstyle='->',color=R))
    ax.set_ylim(-1.8,7);ax.set_xlim(.5,5.4);ax.set_xlabel('x');ax.set_ylabel('f(x)');ax.set_xticks([]);return f
@fig
def fig_euler():
    f,ax=new(5.4,3.8);t=np.linspace(0,5,200);ax.plot(t,10*np.exp(-.6*t),color=INK,label='exact')
    for h,c,m,l in((1,R,'o','--'),(.25,B,'.','-')):
        n=int(5/h);y=10*(1-.6*h)**np.arange(n+1);ax.plot(np.arange(n+1)*h,y,color=c,marker=m,ls=l,lw=1.5,label=f'Euler, h = {h}')
    ax.set_xlabel('Time (s)');ax.set_ylabel('y');ax.legend();return f
@fig
def fig_drag():
    from scipy.integrate import solve_ivp
    f,ax=new(5.6,3);g=9.81
    for k,c,l,n in((0,O,'--','no drag'),(1.2*.35*np.pi*.074**2/4/2/.145,B,'-','with drag')):
        ev=lambda t,s:s[1];ev.terminal=True;ev.direction=-1
        r=solve_ivp(lambda t,s:[s[2],s[3],-k*np.hypot(s[2],s[3])*s[2],-g-k*np.hypot(s[2],s[3])*s[3]],[0,20],[0,1,40*np.cos(np.radians(35)),40*np.sin(np.radians(35))],events=ev,max_step=.05,rtol=1e-8);ax.plot(r.y[0],r.y[1],color=c,ls=l,label=n)
    ax.set_xlabel('x (m)');ax.set_ylabel('y (m)');ax.set_aspect('equal');ax.set_ylim(0,45);ax.legend(loc='upper left',ncol=2);return f
@fig
def fig_aliasing():
    f,ax=new(5.4,3.2);t=np.linspace(0,1,1000);n=np.arange(11)/10;ax.plot(t,np.sin(2*np.pi*9*t),color=GR,lw=1.4,label='9 Hz');ax.plot(t,-np.sin(2*np.pi*t),color=O,ls='--',label='1 Hz, inverted');ax.plot(n,np.sin(2*np.pi*9*n),'o',color=B,ms=8,zorder=5,label='samples');ax.set_xlabel('Time (s)');ax.set_ylim(-1.15,1.75);ax.legend(ncol=2,loc='upper center',fontsize=11);return f
@fig
def fig_moving_average():
    f,ax=new(5.4,3.6);r=np.random.default_rng(2);n=np.arange(160);x=(n>=60)*1.+r.normal(0,.22,160)
    ma=lambda M:np.convolve(x,np.ones(M)/M)[:160]
    ax.plot(n,x,color=GR,lw=.8,label='noisy signal');ax.plot(n,ma(5),color=O,lw=1.8,ls='--',label='M = 5');ax.plot(n[24:],ma(25)[24:],color=B,lw=2.5,label='M = 25');ax.set_xlabel('Sample n');ax.set_ylim(-.7,2.1);ax.legend(loc='upper left',ncol=1);return f
@fig
def fig_spectrum():
    f,a=plt.subplots(2,1,figsize=(5.4,5));r=np.random.default_rng(1);Fs=1000;N=1000;t=np.arange(N)/Fs;x=np.sin(2*np.pi*50*t)+.6*np.sin(2*np.pi*120*t)+r.normal(0,1.5,N)
    a[0].plot(t[:300],x[:300],color=GR,lw=1);a[0].set_xlabel('Time (s)');a[0].set_ylabel('x');X=2*abs(np.fft.rfft(x))/N;a[1].plot(np.fft.rfftfreq(N,1/Fs),X,color=B,lw=1.3);a[1].set_xlim(0,300);a[1].set_xlabel('Frequency (Hz)');a[1].set_ylabel('Amplitude');a[1].text(56,.95,'50 Hz');a[1].text(126,.6,'120 Hz');return f
@fig
def fig_pixels():
    f,a=plt.subplots(2,1,figsize=(4.4,8));I=np.array([[12,15,14,18,20,16],[14,180,190,17,15,13],[11,200,210,205,16,12],[15,195,215,220,185,14],[13,16,188,198,17,15],[12,14,13,16,18,11]])
    for ax,J,t in((a[0],I,'pixel values'),(a[1],(I>128)*255,'mask: I > 128')):
        ax.pcolormesh(np.arange(7)-.5,np.arange(7)-.5,J,cmap='gray',vmin=0,vmax=255,edgecolors=GR,linewidth=.5);ax.invert_yaxis();ax.set_aspect('equal');ax.set_title(t,fontsize=14)
        for r in range(6):
            for c in range(6): v=I[r,c] if ax is a[0] else int(I[r,c]>128);ax.text(c,r,str(v),ha='center',va='center',color='black' if J[r,c]>128 else 'white',fontsize=13)
        ax.set_xticks(range(6));ax.set_xticklabels(range(1,7));ax.set_yticks(range(6));ax.set_yticklabels(range(1,7));ax.set_xlabel('column');ax.set_ylabel('row')
    return f
@fig
def fig_edges():
    from scipy.signal import convolve2d as C
    n=30;r=np.random.default_rng(7);y,x=np.mgrid[1:n+1,1:n+1];I=50+150*((x-14)**2+(y-16)**2<=56)+r.normal(0,25,(n,n));K=np.array([[1,2,1],[2,4,2],[1,2,1]])/16;S=C(C(I,K,'same','symm'),K,'same','symm');kx=np.array([[1,0,-1],[2,0,-2],[1,0,-1]]);G=np.hypot(C(S,kx,'same','symm'),C(S,kx.T,'same','symm'))
    o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 124" font-family="DejaVu Sans, Arial, sans-serif" font-size="13" shape-rendering="crispEdges"><rect width="330" height="124" fill="#fff"/>']
    for k,(J,t) in enumerate(((I,'noisy'),(S,'blurred'),(G,'edge strength'))):
        Q=np.clip((J-J.min())/(J.max()-J.min())*15,0,15).round().astype(int);X=8+k*108;o.append(f'<text x="{X+50}" y="15" text-anchor="middle" fill="{INK}">{t}</text>')
        for i in range(n):
            j=0
            while j<n:
                e=j
                while e<n and Q[i,e]==Q[i,j]: e+=1
                h='%x'%Q[i,j];o.append(f'<rect x="{X+j*100/n:.2f}" y="{20+i*100/n:.2f}" width="{(e-j)*100/n+.05:.2f}" height="3.4" fill="#{h*3}"/>');j=e
    return ''.join(o)+'</svg>'
def arrow(ax,a,b,c,lw=2.2,ls='-'): ax.annotate('',b,a,arrowprops=dict(arrowstyle='-|>',color=c,lw=lw,ls=ls,shrinkA=0,shrinkB=0,mutation_scale=16))
@fig
def fig_frames():
    f,ax=new(5.4,4.4);d=np.array([2,1.]);a=np.radians(30);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);pr=np.array([2.,1.]);P=R@pr+d
    arrow(ax,(0,0),(5,0),INK);arrow(ax,(0,0),(0,4),INK);ax.text(5.05,-.05,'X',va='center');ax.text(0,4.15,'Y',ha='center')
    for v,t in((R[:,0],'x'),(R[:,1],'y')): e=d+2.6*v;arrow(ax,d,e,B);ax.text(*(e+.18*v),t,color=B,ha='center',va='center')
    ax.plot([0,2],[0,1],color=GR,ls='--',lw=1.4);ax.text(.95,.72,'d',color=GR);ax.plot([2,3],[1,1],color=GR,lw=1);ax.add_patch(Arc(d,1.5,1.5,theta1=0,theta2=30,color=R_));ax.text(2.88,1.12,'30°',color=R_)
    q=d+pr[0]*R[:,0];ax.plot([q[0],P[0]],[q[1],P[1]],color=B,ls=':',lw=1.6);ax.plot(*P,'o',color=INK,ms=8);ax.text(P[0]+.1,P[1]+.2,'P',fontsize=14);ax.text(2.55,3.75,'room: (3.23, 2.87)\nrobot: (2, 1)',fontsize=12,ha='left',va='center')
    ax.set_xlim(-.3,5.3);ax.set_ylim(-.4,4.4);ax.set_aspect('equal');ax.axis('off');return f
R_='#b3261e'
@fig
def fig_arm():
    f,ax=new(5.4,4);L1,L2=2.6,2.;q1,q2=np.radians(28),np.radians(50);E=L1*np.array([np.cos(q1),np.sin(q1)]);T=E+L2*np.array([np.cos(q1+q2),np.sin(q1+q2)])
    ph=np.arctan2(T[1],T[0]);E2=L1*np.array([np.cos(2*ph-q1),np.sin(2*ph-q1)])
    ax.plot([0,E2[0],T[0]],[0,E2[1],T[1]],color=GR,ls='--',lw=2);ax.plot([0,E[0],T[0]],[0,E[1],T[1]],color=B,lw=5,solid_capstyle='round');x=E*1.45;ax.plot([E[0],x[0]],[E[1],x[1]],color=INK,ls=':',lw=1.3);ax.plot([0,3.6],[0,0],color=INK,lw=1)
    for p in((0,0),E): ax.plot(*p,'o',color='white',mec=INK,mew=2,ms=12,zorder=5)
    ax.plot(*T,'s',color=O,ms=10,zorder=5);ax.text(T[0]+.18,T[1]+.05,'(x, y)');ax.add_patch(Arc((0,0),1.7,1.7,theta1=0,theta2=28,color=INK));ax.text(1.0,.16,r'$\theta_1$');ax.add_patch(Arc(E,1.4,1.4,theta1=28,theta2=78,color=INK));ax.text(E[0]+.55,E[1]+.62,r'$\theta_2$');ax.text(1.0,.85,'$L_1$',color=B,ha='center');ax.text(2.2,2.3,'$L_2$',color=B);ax.text(-.05,1.9,'other\nelbow',color=GR,ha='left',fontsize=12)
    ax.set_xlim(-.4,4);ax.set_ylim(-.5,3.6);ax.set_aspect('equal');ax.axis('off');return f
@fig
def fig_robot_path():
    f,ax=new(5.4,3.4)
    for k,c,ls in((.5,O,'--'),(2.5,B,'-')):
        p=np.array([0,0,np.pi/2]);X=[p.copy()];g=np.array([4,1.])
        while np.hypot(*(g-p[:2]))>.05 and len(X)<6000:
            d=g-p[:2];e=(np.arctan2(d[1],d[0])-p[2]+np.pi)%(2*np.pi)-np.pi;v=min(.8*np.hypot(*d),.5);p=p+.02*np.array([v*np.cos(p[2]),v*np.sin(p[2]),k*e]);X.append(p.copy())
        X=np.array(X);ax.plot(X[:,0],X[:,1],color=c,ls=ls,label=f'gain {k} per second')
    arrow(ax,(0,0),(0,.45),INK);ax.plot(0,0,'o',color=INK,ms=8);ax.text(.1,-.05,'start',va='top');ax.plot(4,1,'*',color=R,ms=16);ax.text(4.1,.8,'goal',va='top',ha='center');ax.set_xlabel('x (m)');ax.set_ylabel('y (m)');ax.set_aspect('equal');ax.set_ylim(-.4,2.6);ax.legend(loc='upper right');return f
@fig
def fig_bpsk():
    f,a=plt.subplots(2,1,figsize=(5.4,3.8),sharex=True);b=[1,0,1,1,0];t=np.linspace(0,5,2000,endpoint=False);s=np.array([2*b[int(x)]-1 for x in t]);a[0].step(list(range(6)),[2*x-1 for x in b]+[-1],where='post',color=INK);a[1].plot(t,s*np.cos(2*np.pi*2*t),color=B)
    for k,x in enumerate(b): a[0].text(k+.5,1.45,str(x),ha='center',fontsize=15)
    for ax in a:
        for k in range(1,5): ax.axvline(k,color=GR,lw=.8,ls=':')
        ax.set_yticks([-1,0,1])
    a[0].set_ylim(-1.4,2.1);a[0].set_ylabel('symbols');a[1].set_ylabel('BPSK wave');a[1].set_xlabel('Time (bit periods)');return f
@fig
def fig_ber_tails():
    f,ax=new(5.4,3.4);x=np.linspace(-3.2,3.2,600);s=.65;g=lambda m:np.exp(-(x-m)**2/2/s**2)/s/np.sqrt(2*np.pi);ax.plot(x,g(-1),color=O,ls='--');ax.plot(x,g(1),color=B);m=x<=0;ax.fill_between(x[m],g(1)[m],color=B,alpha=.45);ax.axvline(0,color=INK,lw=1)
    ax.text(-1,.66,'0 was sent',color=O,ha='center');ax.text(1.05,.66,'1 was sent',color=B,ha='center');ax.annotate('1 read as 0',(-.25,.05),(-2.9,.3),arrowprops=dict(arrowstyle='->',color=INK));ax.set_xticks([-1,0,1]);ax.set_xticklabels(['−1','threshold','+1']);ax.set_yticks([]);ax.set_ylim(0,.75);ax.set_xlabel('received value');return f
@fig
def fig_ber_curve():
    from scipy.special import erfc
    f,ax=new(5.4,4);d=np.linspace(0,11,100);ax.semilogy(d,.5*erfc(np.sqrt(10**(d/10))),color=INK,label='theory');r=np.random.default_rng(11);q=np.arange(0,10);n=200000;y=[np.mean(1+r.normal(0,1/np.sqrt(2*10**(k/10)),n)<0) for k in q];ax.semilogy(q,y,'o',color=B,ms=8,label='200 000 simulated bits');ax.set_ylim(1e-6,.2);ax.set_xlabel('$E_b/N_0$ (dB)');ax.set_ylabel('Bit error rate');ax.legend(loc='lower left');return f
@fig
def fig_hamming():
    f,ax=new(5.4,3)
    for k in range(1,8): cell(ax,k,3,'P' if k in(1,2,4) else 'D',LO if k in(1,2,4) else LB);ax.text(k+.5,4.2,str(k),ha='center',color=GR)
    for i,(c,m) in enumerate((('check 1',1),('check 2',2),('check 4',4))):
        y=2.3-i*.8;ax.text(.8,y,c,ha='right',va='center');ax.plot([1.5,7.5],[y,y],color='#d5d9de',lw=1)
        for k in range(1,8):
            if k&m: ax.plot(k+.5,y,'o',color=B,ms=11)
    ax.set_xlim(-1.2,8.1);ax.set_ylim(.2,4.7);ax.axis('off');return f
if __name__=='__main__':
    for n in sys.argv[1:] or F:
        f=F[n](); p=f'{OUT}/{n[4:]}.svg'
        if isinstance(f,str): open(p,'w').write(f+'\n'); continue
        f.tight_layout(); f.savefig(p,metadata={'Date':None}); plt.close('all')
        s=open(p).read(); s=re.sub(r'<metadata>.*?</metadata>\s*','',s,flags=re.S); s=re.sub(r'<!DOCTYPE.*?>\s*','',s,flags=re.S); s=re.sub(r'<\?xml.*?\?>\s*','',s); open(p,'w').write(s)
    print(len(sys.argv[1:] or F),'figures')
