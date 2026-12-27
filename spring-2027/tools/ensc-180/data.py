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
