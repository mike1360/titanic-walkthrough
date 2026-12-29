"""Walkable height grids + photo cameras for the web page. Run from titanic/blender with plain python."""
import json,math,numpy as np
D=9.5; r=D/18; LAND=12*r; N=4; W,H=56*N+1,33*N+1; YA=-33
G_=.986; src=open('build.py').read()
g={'np':np,'math':math,'G_':G_}; exec("bz="+src.split("\nbz=")[1].split("def front(")[0],g); W_=g['W_']; tindex=g['tindex']
A=np.full((H,W),np.nan); B=np.full((H,W),np.nan); m=1.15
def yedge(x): return -20.9-(4.7*math.sqrt(max(0,1-(x/8.5)**2)) if abs(x)<8.5 else 0)
furn=[(s*(28-1.4),y,1.9,3.5) for s in(-1,1) for y in(-9.6,-19.)]; chA=[(-17,-24),(-13.2,-24.6),(17,-24),(13.4,-24.8),(-18,-9),(18,-9)]; chB=[(-17,-27),(17,-27)]
blk=lambda x,y,ch:any(abs(x-a)<w+.5 and abs(y-b)<h+.3 for a,b,w,h in furn) or any(math.hypot(x-a,y-b)<1.9 for a,b in ch)
for j in range(H):
    for i in range(W):
        x=i/N-28; y=YA+j/N; ax=abs(x)
        room=ax<28-m and y>YA+m and y<-m
        if room and not blk(x,y,chA) and math.hypot(ax-10,y+20.9)>1.35:
            if y<-14.9 or ax>11.2:
                A[j,i]=0
        # stair: ramp through the nosings
        if y<=-5.6 and y>=-18.4 and ax>.75 and math.hypot(x,y+16.1)>1.15:
            t=tindex(x,min(y,-6.0001)); hw=W_(min(t,11.))-.75
            if t<11.4 and ax<hw or (t>=10.4 and ax<9.4 and y<-14.9): A[j,i]=max(0,LAND-max(0,t-.45)*r) if t<11.45 else 0
        if -5.7<=y<-.75 and ax<4.7 and not(ax<.7 and y<-5.2): A[j,i]=LAND; B[j,i]=LAND
        if -5.25<y<-.75 and 4.3<ax<11.3: B[j,i]=LAND+min(6,max(0,(ax-4.5)/1.1+.55))*r
        if room and not blk(x,y,chB):
            if ax>11.1 and not(-5.3<y and ax<11.3) or y<yedge(x)-1.15: B[j,i]=D
enc=lambda G:[None if np.isnan(v) else round(float(v),3) for v in G.ravel()]
import os; os.makedirs('../web_next/public/ship',exist_ok=True)
c=json.load(open('../research/cams.json')); lamps=json.load(open('raw/lamps.json'))
json.dump(dict(W=W,H=H,N=N,A=enc(A),B=enc(B),cams=dict(A=c['A'],B=c['B']),lamps=[[round(v,3) for v in(p[0],p[1],p[2]+1.15)] for p in lamps]),open('../web_next/public/ship/nav.json','w'))
import sys; print(np.isfinite(A).sum(),np.isfinite(B).sum())
for nm,G in(('A',A),('B',B)):
    print(nm); [print(''.join(' ' if np.isnan(v) else '.' if v==0 else '#' if v==D else '+' for v in G[j,::3])) for j in range(H-1,-1,-6)]
