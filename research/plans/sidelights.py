"""every light in the ship's side on the builders' side view (Olympic, starboard, 1911): black rings -> lights_raw.json; the deck lines -> sheer"""
import os
import cv2,json,numpy as np
i=cv2.imread(os.path.dirname(os.path.abspath(__file__))+'/../refs/sideplan.png',0); S=3.928
wl=lambda x:845.6-.0066*x
out=[]
for th in(110,150,185):
    b=(i<th).astype(np.uint8); n,l,st,ce=cv2.connectedComponentsWithStats(b,connectivity=8)
    for k in range(1,n):
        x,y,w,h,a=st[k]; cx,cy=x+w/2-.5,y+h/2-.5
        if not(590<cy<wl(cx)-5 and 120<cx<3640): continue
        t=None
        if 6<=w<=11 and 6<=h<=12: t='oval' if h>=w+2 or a/(w*h)>.66 else 'round'
        elif 12<=w<=24 and 12<=h<=30 and a<230: t='port'
        if t and h>=6 and not any(abs(q[5]-cx)<4 and abs(q[6]-cy)<4 for q in out): out.append([round(float((cx-125.5)/S-578.7),1),round(float((wl(cx)-cy)/S),2),int(w),int(h),t,float(cx),float(cy),round(a/(w*h),2)])
json.dump(out,open('lights_raw.json','w')); print(len(out))
v=cv2.cvtColor(i,cv2.COLOR_GRAY2BGR); C=dict(round=(0,0,255),oval=(255,60,0),port=(0,150,0))
for q in out: cv2.circle(v,(int(q[5]),int(q[6])),7,C[q[4]],1)
f=lambda a,b:cv2.resize(v[590:850,a:b],None,fx=1.45,fy=1.45,interpolation=cv2.INTER_CUBIC)
cv2.imwrite('lv.jpg',np.vstack([f(100,1400),f(1200,2500),f(2340,3640)]),[1,88])
