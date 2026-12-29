"""Textures of the six boiler rooms: windows of the stokehold telegraph (The Shipbuilder 1911, Fig. 69; colours after Frederick Barrett, British inquiry q. 1860), faces of Kilroy's stoking indicators (Fig. 70),
the bulkhead the bunker fire had burnt (Charles Hendrickson, q. 5246 to 5250), sooted casing paint, grimy pipe lagging, sooted bunker plating. Run with the python that has cv2."""
src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
from PIL import Image,ImageDraw,ImageFont
def font(n):
    for f in('/System/Library/Fonts/Supplemental/Arial Narrow Bold.ttf','/System/Library/Fonts/Supplemental/Arial Bold.ttf','/System/Library/Fonts/Helvetica.ttc'):
        try: return ImageFont.truetype(f,n)
        except OSError: pass
    return ImageFont.load_default()
def text(d,xy,t,n,fill,anchor='mm'): d.text(xy,t,font=font(n),fill=fill,anchor=anchor)
def lin(im): return (np.asarray(im,'f4')/255.)**2.2
# telegraph: four windows, upper row dark, lower row with the lamp on behind
im=Image.new('RGB',(1024,512)); d=ImageDraw.Draw(im); C=dict(STOP=(226,30,18),SLOW=(40,96,226),HALF=(34,150,62),FULL=(250,240,214))
for k,(w,c) in enumerate(C.items()):
    d.rectangle((k*256,0,k*256+255,255),fill=tuple(int(v*.17+7) for v in c)); d.rectangle((k*256,256,k*256+255,511),fill=c); text(d,(k*256+128,128),w,90,tuple(int(v*.30+36) for v in c)); text(d,(k*256+128,384),w,90,(18,14,12)); [d.rectangle((k*256+a,b*256+a,k*256+255-a,b*256+255-a),outline=(16,15,14),width=5) for b in(0,1) for a in(0,4)]
y,x=np.mgrid[:512,:1024]; g=1.12-.55*(((x%256-128)/128.)**2+((y%256-128)/128.)**2)/2; a=lin(im); a[256:]*=g[256:,:,None]; save('bo_tele.jpg',a*(.9+.2*fbm(512,1024,8,16,4,71))[...,None])
# indicators: 1 to 6 and two spares
im=Image.new('RGB',(1024,512),(196,190,172)); d=ImageDraw.Draw(im)
for k in range(8):
    X,Y=k%4*256,k//4*256; text(d,(X+128,Y+38),'FIRE',38,(24,22,20)); text(d,(X+128,Y+74),'FURNACE No.',34,(24,22,20)); d.ellipse((X+70,Y+100,X+186,Y+216),fill=(20,18,16),outline=(120,92,40),width=6); text(d,(X+128,Y+158),str(k%6+1),92,(240,234,214))
a=lin(im); a*=np.clip(.55+.75*fbm(512,1024,5,10,5,72),.4,1.1)[...,None]; save('bo_kil.jpg',a)
# burnt bulkhead, 28 ft long and 17.5 ft high: paint above, bare plate below where the coal lay against it, black oil rubbed over
H,W2=1024,1638; yy,xx=np.mgrid[:H,:W2]; big=fbm(H,W2,3,5,5,73); mid=fbm(H,W2,14,22,5,74); fine=fbm(H,W2,90,140,3,75); z=1-yy/H; u=xx/W2
edge=np.clip(((.50+.26*np.sin(u*3.1+.5)+.34*(big-.5)+.10*(mid-.5))-z)/.05,0,1); paint=np.array((.105,.094,.080))*(.55+.7*mid+.25*fine)[...,None]; ash=np.array((.30,.25,.20))*(.5+.7*mid)[...,None]
blis=np.clip(1-np.abs(edge-.35)/.35,0,1)*np.clip(mid*1.6-.3,0,1); steel=np.array((.115,.112,.112))*(.45+.8*mid+.3*fine)[...,None]; temper=np.clip((big-.35)*2.4,0,1)[...,None]; steel=steel*(1-temper*.55)+np.array((.115,.060,.040))*temper*.55
s1=cv2.GaussianBlur(fbm(H,W2,46,30,4,76),(19,5),0); s2=cv2.GaussianBlur(fbm(H,W2,34,60,4,77),(5,19),0); sw=np.where(mid>.5,s1,s2); sw=cv2.GaussianBlur(sw,(0,0),2.5); oil=np.clip((sw+.9*big-.74)*3.0,0,1)[...,None]; steel=steel*(1-.80*oil)+np.array((.012,.011,.011))*.80*oil; rust=np.clip((fine*mid-.42)*4,0,1)[...,None]*(1-oil); steel=steel*(1-.5*rust)+np.array((.17,.062,.022))*.5*rust
c=paint*(1-edge[...,None])+steel*edge[...,None]; c=c*(1-.6*blis[...,None])+ash*.6*blis[...,None]
for zz in(.215,.60): k=np.abs(z-zz)*H; c*=np.where(k<2.2,.35,1.)[...,None]
save('bo_scorch.jpg',c); nrm('bo_scorch_n.png',cv2.GaussianBlur(big*6+mid*1.6+blis*1.6+fine*.35,(0,0),1.6),1.2)
# bunker plating and ship's side: black-brown paint, worn, coal dust up to breast height; v runs from the floor to 24.6 ft
W=1024; yy,xx=np.mgrid[:W,:W]; z=1-yy/W; a=fbm(W,W,4,4,6,81); b=fbm(W,W,26,26,4,82); st=cv2.GaussianBlur(fbm(W,W,2,90,4,83),(1,121),0); c=np.array((.124,.126,.124))*(.56+.45*a+.30*b+.08*st)[...,None]   # hardly any upright streaks: with firelight on them they looked like boards
low=np.clip(1-z*24.6/6.5,0,1)[...,None]; c=c*(1-.72*low)+np.array((.030,.029,.029))*.72*low; wear=np.clip((b*a-.38)*3.,0,1)[...,None]*np.clip(1-z*24.6/9.,0,1)[...,None]; c=c*(1-.4*wear)+np.array((.24,.225,.21))*.4*wear; up=np.clip(z*24.6/24.6-.45,0,1)[...,None]; c*=1-.35*up
for zf in(3.45,10.4,17.2): k=np.abs(z*24.6-zf)*W/24.6; c*=np.where(k<1.4,.45,1.)[...,None]
for zf in(3.45,10.4,17.2):   # lap of two plates: a double row of rivets, the light from above
    for dz in(-.16,.16):
        y0=(1-(zf+dz)/24.6)*W
        for x0 in np.arange(0,W,W/30.): u,v=(xx-x0-W/60.*(dz>0))*1000./W,(yy-y0)*2460./W; c*=(1-.55*np.clip(1-np.abs(np.hypot(u,v)-4.8)/1.9,0,1)*(v>-1.))[...,None]; c*=(1+.5*np.clip(1-np.hypot(u,v+1.4)/3.6,0,1))[...,None]
save('bo_side.jpg',c*np.array((.50,.50,.51)))
# hot ash under the grate: dull red bits among grey ones, brighter towards the back
q=512; e1=fbm(q,q,12,12,4,91); e2=fbm(q,q,60,60,3,92); g=np.linspace(1.,.25,q)[:,None]; m=np.clip((.55*e1+.45*e2-.44)*4.2,0,1)*g; save('bo_ember.jpg',np.array((1.,.21,.03))*(m**1.4)[...,None]*.50+np.array((.9,.45,.12))*(np.clip(m-.62,0,1)*1.1)[...,None]+np.array((.012,.010,.009))*(.6+.8*e2)[...,None])
# casing above F Deck: pale paint gone grey, soot running down
en=cv2.imread('tex/en_wall.jpg'); en=cv2.cvtColor(cv2.resize(en,(W,W)),cv2.COLOR_BGR2RGB); e=(en/255.)**2.2; run=cv2.GaussianBlur(fbm(W,W,2,120,4,84),(1,151),0); e=e*np.array((.80,.78,.72))*np.clip(.42+.55*a+.35*run,.25,1.05)[...,None]; save('bo_case.jpg',e*.86)
cv=cv2.imread('tex/en_canvas.jpg'); cv=cv2.cvtColor(cv2.resize(cv,(W,W)),cv2.COLOR_BGR2RGB); e=(cv/255.)**2.2; save('bo_canvas.jpg',e*np.array((.60,.56,.50))*np.clip(.45+.7*a+.2*b,.3,1.1)[...,None]*.8)
# black iron of the fronts and uptakes, greasy where hands reach, and the plates over the lagging: darker than in the first boiler room
for f,o,k in(('k_iron.jpg','bo_iron.jpg',.42),('k_shell.jpg','bo_shell.jpg',.40)):
    i=cv2.cvtColor(cv2.resize(cv2.imread('tex/'+f),(W,W)),cv2.COLOR_BGR2RGB); e=(i/255.)**2.2; g=e.mean(2,keepdims=True); e=g+(e-g)*.8; save(o,e*np.array((k,k,k*1.01))*np.clip(.62+.55*a+.25*b,.5,1.35)[...,None])
