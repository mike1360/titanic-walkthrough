"""Electric engine room textures, drawn from scratch: commutator bars, polished slate, instrument faces, makers' plates. Run in blender/."""
src=open('tex_deck.py').read(); exec(src[:src.index('# planking')]); import math
hx=lambda h:np.array([(int(h[i:i+2],16)/255)**2.2 for i in(1,3,5)]); FD='/System/Library/Fonts/Supplemental/'; ft=lambda n,s:ImageFont.truetype(FD+n,s)
# commutator: copper bars with mica between, one repeat = 3 in = 8 bars
N=512; x=np.arange(N)/N*8; f=np.minimum(x%1,1-x%1); a=fbm(N,N,3,60,4,81); k=np.clip((f-.03)/.05,0,1)[None,:]; c=(hx('#5a3a2a')*(1-a[...,None])+hx('#b06a45')*a[...,None])*1.15; c=c*k[...,None]+hx('#3a332c')*(1-k[...,None]); save('dy_comm.jpg',c)
# polished black slate, one repeat = 1.6 ft
a=fbm(N,N,3,5,6,82); b=fbm(N,N,40,8,3,83); c=hx('#23262a')*(.80+.30*a+.12*b)[...,None]; save('dy_slate.jpg',c)
# instrument faces, eight cells of 512
S=512; im=Image.new('RGB',(4*S,2*S),(14,14,15)); d=ImageDraw.Draw(im); P=lambda i,u,v:((i%4)*S+(u+1.1)/2.2*S,(i//4)*S+(1.1-v)/2.2*S); W_=(236,232,218); K_=(18,18,20)
def sector(i,top,step,sub,word):
    cy=-.42; R0,R1=1.02,1.36; a0,a1=math.radians(147),math.radians(33); n=60; o=[P(i,R1*math.cos(a0+(a1-a0)*t/n),cy+R1*math.sin(a0+(a1-a0)*t/n)) for t in range(n+1)]+[P(i,R0*math.cos(a1+(a0-a1)*t/n),cy+R0*math.sin(a1+(a0-a1)*t/n)) for t in range(n+1)]; d.polygon(o,fill=W_)
    b0,b1=math.radians(141),math.radians(39); m=int(round(top/step))
    for j in range(m*sub+1):
        t=b0+(b1-b0)*j/(m*sub); q=j%sub==0; r=1.10 if q else 1.055; d.line([P(i,1.03*math.cos(t),cy+1.03*math.sin(t)),P(i,r*math.cos(t),cy+r*math.sin(t))],fill=K_,width=4 if q else 2)
        if q: s=str(int(step*(j//sub))); fo=ft('Times New Roman Bold.ttf',26); w=d.textlength(s,font=fo); X,Y=P(i,1.21*math.cos(t),cy+1.21*math.sin(t)); d.text((X-w/2,Y-15),s,font=fo,fill=K_)
    t=b0+(b1-b0)*(.42 if top>1000 else .77); d.line([P(i,.98*math.cos(t),cy+.98*math.sin(t)),P(i,1.13*math.cos(t),cy+1.13*math.sin(t))],fill=(150,20,14),width=7); fo=ft('Times New Roman.ttf',34); w=d.textlength(word,font=fo); X,Y=P(i,0,.12); d.text((X-w/2,Y),word,font=fo,fill=(196,190,172))
sector(0,5000,1000,5,'AMPERES'); sector(1,130,10,2,'VOLTS')
def disc_(i,r,c): a,b=P(i,-r,r),P(i,r,-r); d.ellipse([*a,*b],fill=c)
disc_(2,1.02,K_); q=[P(2,.93*math.cos(t),.93*math.sin(t)) for t in np.linspace(math.pi*1.06,-math.pi*.06,40)]+[P(2,u,-.16+.10*math.cos(u*math.pi*2.2)) for u in np.linspace(.90,-.90,24)]; d.polygon(q,fill=W_)
for j in range(21): t=math.radians(168-156*j/20); r=.72 if j%5==0 else .79; d.line([P(2,.87*math.cos(t),.87*math.sin(t)),P(2,r*math.cos(t),r*math.sin(t))],fill=K_,width=6 if j%5==0 else 3)
t=math.radians(118); d.line([P(2,0,-.05),P(2,.8*math.cos(t),.8*math.sin(t))],fill=(20,20,20),width=6)
disc_(3,1.02,W_)
for j in range(41):
    t=math.radians(225-270*j/40); q=j%5==0; r=.80 if q else .87; d.line([P(3,.94*math.cos(t),.94*math.sin(t)),P(3,r*math.cos(t),r*math.sin(t))],fill=K_,width=5 if q else 3)
    if q: s=str(j*10); fo=ft('Times New Roman Bold.ttf',40); w=d.textlength(s,font=fo); X,Y=P(3,.64*math.cos(t),.64*math.sin(t)); d.text((X-w/2,Y-22),s,font=fo,fill=K_)
t=math.radians(225-270*325/400); d.line([P(3,-.18*math.cos(t),-.18*math.sin(t)),P(3,.82*math.cos(t),.82*math.sin(t))],fill=(20,20,20),width=9); disc_(3,.07,(20,20,20)); fo=ft('Times New Roman.ttf',34); s='REVS. PER MIN.'; w=d.textlength(s,font=fo); X,Y=P(3,0,-.42); d.text((X-w/2,Y),s,font=fo,fill=K_)
d.rectangle([*P(4,-1.,1.),*P(4,1.,-1.)],fill=W_)
for j in range(5):
    cx,cy=-.72+.36*j,.32; a,b=P(4,cx-.16,cy+.16),P(4,cx+.16,cy-.16); d.ellipse([*a,*b],outline=K_,width=4)
    for z in range(10): t=2*math.pi*z/10; d.line([P(4,cx+.15*math.cos(t),cy+.15*math.sin(t)),P(4,cx+.115*math.cos(t),cy+.115*math.sin(t))],fill=K_,width=3)
    t=1.1+j*1.7; d.line([P(4,cx,cy),P(4,cx+.12*math.cos(t),cy+.12*math.sin(t))],fill=K_,width=5)
fo=ft('Times New Roman.ttf',40); s='UNITS'; w=d.textlength(s,font=fo); X,Y=P(4,0,-.25); d.text((X-w/2,Y),s,font=fo,fill=K_)
im.save('tex/dy_dials.jpg',quality=93)
# makers' plates: the names are in The Shipbuilder, how the plates looked is a guess
im=Image.new('RGB',(1024,256),(120,92,44)); d=ImageDraw.Draw(im)
for k,L in enumerate((('W. H. ALLEN, SON & Co. Ltd.','ENGINEERS','BEDFORD'),('DORMAN & SMITH Ltd.','SALFORD','MANCHESTER'))):
    x0=k*512; d.rectangle([x0+6,6,x0+505,249],outline=(214,178,104),width=5); d.rectangle([x0+16,16,x0+495,239],fill=(34,26,14))
    for j,(s,z) in enumerate(zip(L,(33,26,33))): fo=ft('Times New Roman Bold.ttf',z); w=d.textlength(s,font=fo); d.text((x0+256-w/2,38+j*62),s,font=fo,fill=(222,186,112))
im.save('tex/dy_plates.jpg',quality=93); print('dynamo textures done')
