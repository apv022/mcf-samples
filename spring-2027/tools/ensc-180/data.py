#!/usr/bin/env python3
"""Creates the synthetic data sets of the ENSC 180 projects (fixed seeds, so the files are reproducible)."""
import os,numpy as np
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../ensc-180/assets/data'); os.makedirs(D,exist_ok=True)
r=np.random.default_rng(180)
# load cell: known mass (kg) against bridge output (mV); slight curvature, 0.012 mV noise, one mis-recorded reading (-1 code)
m=np.repeat(np.arange(0,21,2.5),3); v=0.142+0.4985*m+0.00115*m**2+r.normal(0,.012,m.size); v=np.round(v,3); v[13]=-1
with open(D+'/load_cell.csv','w') as f:
    f.write('mass_kg,output_mV\n'); [f.write(f'{a:g},{b:.3f}\n') for a,b in zip(m,v)]
mv=np.array([1.2,3.7,6.4,9.1,11.8,13.3,16.6,18.9]); vv=np.round(0.142+0.4985*mv+0.00115*mv**2+r.normal(0,.012,mv.size),3)
with open(D+'/load_cell_check.csv','w') as f:
    f.write('mass_kg,output_mV\n'); [f.write(f'{a:g},{b:.3f}\n') for a,b in zip(mv,vv)]
# fan vibration: 1000 Hz, 2 s; shaft 24 Hz, blades 5x = 120 Hz, mains pickup 60 Hz, offset, noise, 4 spikes
Fs=1000;N=2000;t=np.arange(N)/Fs
x=0.35+0.42*np.sin(2*np.pi*24*t+.4)+0.18*np.sin(2*np.pi*120*t+1.1)+0.25*np.sin(2*np.pi*60*t)+r.normal(0,.30,N)
for k in (311,842,1207,1766): x[k]+=6
with open(D+'/fan_vibration.csv','w') as f:
    f.write('time_s,accel_mps2\n'); [f.write(f'{a:.3f},{b:.3f}\n') for a,b in zip(t,x)]
# rover: two driven wheels, radius 50 mm, 360 counts per wheel turn, true track 0.262 m (data sheet says 0.250); rounded rectangle at 0.25 m/s,
# counters logged every 0.5 s; the left wheel slips (turns without moving the rover) by 60 mm between 27.0 and 27.5 s
v=0.25;b=0.262;kt=360/(2*np.pi*0.05);dt=1e-3;segs=[(3,0),(np.pi/4,2),(1.5,0),(np.pi/4,2),(3,0),(np.pi/4,2),(1.5,0),(np.pi/4,2)]
T=sum(s for s,_ in segs)/v; n=int(round(T/dt)); X=Y=th=sL=sR=0.0; rows=[];lm=[]
def kap(s):
    for L,c in segs:
        if s<L: return c
        s-=L
    return 0
for i in range(n+1):
    t_=i*dt
    if i%500==0: rows.append((t_,int(round(sL*kt)),int(round(sR*kt))))
    if i in (10000,20000,26000,32000,40000,48000): lm.append((t_,X+r.normal(0,.004),Y+r.normal(0,.004)))
    w=v*kap(v*t_); X+=v*dt*np.cos(th+w*dt/2); Y+=v*dt*np.sin(th+w*dt/2); th+=w*dt; sL+=(v-w*b/2)*dt; sR+=(v+w*b/2)*dt
    if 27000<=i<27500: sL+=0.06/500
with open(D+'/rover_drive.csv','w') as f:
    f.write('time_s,left_counts,right_counts\n'); [f.write(f'{a:.1f},{b_},{c}\n') for a,b_,c in rows]
with open(D+'/rover_landmarks.csv','w') as f:
    f.write('time_s,x_m,y_m\n'); [f.write(f'{a:.1f},{b_:.3f},{c:.3f}\n') for a,b_,c in lm]
