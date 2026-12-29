"""Pictures for the third class general room, smoke room and entrance: the tiled floor, pictures and papers, leaves, enamel on pine.
The figure of the tiles is not drawn by eye: its outline is measured on two surviving tiles of Olympic (tex_fs.cross) and checked against the mean of 80 tiles in two photographs of her third class rooms (NMM G10783 and G10784), research/refs4/t3/tile_figure.png. Their colours do not show in a photograph; red, green and black with cream are disputed."""
import os; SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex_dining3.py')).read(); exec(SRC[:SRC.index('# floor, 8 ft')].replace('from PIL','from PIL')); exec(SRC[SRC.index('# ---------------- a steamer in perspective'):SRC.index('# White Star Line: the great new steamer')])
import sys; W=set(sys.argv[1:]); go=lambda k:not W or k in W
# ---- tiles of 9 in, a sheet of 8 x 8 (6 ft): border and figure in one colour, ground in the other, and the other way round on the next tile
if go('tile'):
    f=cv2.imread(os.path.join(T,'../../research/refs4/t3/tile_figure.png'),0).astype(float)/255*1.2; N=256; m=cv2.GaussianBlur(cv2.resize(f,(N,N),interpolation=cv2.INTER_CUBIC),(0,0),2.2); m=np.mean([np.rot90(q,k) for q in(m,m[:,::-1]) for k in range(4)],0); m=np.clip((m-.5)*9+.5,0,1); x=(np.arange(N)+.5)/N; e=np.minimum(x,1-x); g=np.minimum.outer(e,e); inn=np.clip((g-1/6)*N+.5,0,1); import importlib as _il; _av=sys.argv; sys.argv=['tex_fs','none']; _tf=_il.import_module('tex_fs'); sys.argv=_av; _q=np.zeros((N*8,N*8),'u1'); _tf.fill(_q,(_tf.cross()*[1,-1]*(2/3)+.5)*N*8); cv2.circle(_q,(N*64,N*64),int(.0855*(2/3)*N*8*16),0,-1,cv2.LINE_AA,4); _q=cv2.resize(_q,(N,N),interpolation=cv2.INTER_AREA)/255.; print('figure of two surviving tiles against the mean of 80 in the photographs: correlation %.3f'%np.corrcoef(cv2.GaussianBlur(_q,(0,0),9)[inn>.5],cv2.GaussianBlur(m,(0,0),9)[inn>.5])[0,1]); m=_q; m=m*inn+(1-inn); r=np.random.default_rng(4); n=8*N
    fig=np.block([[m if (i+j)%2==0 else 1-m for i in range(8)] for j in range(8)]); tone=1+np.kron(r.normal(0,.022,(8,8)),np.ones((N,N))); jt=np.tile(np.clip(1-(g-.0035)*N/1.1,0,1),(8,8)); wear=noise(n,n,150,150,5); speck=noise(n,n,1.2,1.2,6)
    for k,a,b in(('red','8C2F28','C9C6A8'),('green','35503B','C9C6A8'),('black','2A2A28','CFCBB8')):
        A0,B0=hx(a),hx(b); A1,B1=A0*.92+B0*.08,B0*.93+A0*.07; c=A1*fig[...,None]+B1*(1-fig[...,None]); c=c*(tone*(1+.022*wear+.014*speck+.012*noise(n,n,9,40,7)))[...,None]; c=c*(1-.42*jt[...,None]); save(c,f'g3_tile_{k}.jpg',90); AV['tile_'+k]=c.mean((0,1)).tolist()
    nrm(-2.2*jt+.9*np.clip(1-np.abs(np.abs(fig-.5)*2)*1.,0,1)*-.35+.16*speck+2.2*noise(n,n,70,70,8),.16,'g3_tile_n.png')
# ---- enamel on pine: brush strokes, the grain just felt under them
if go('paint'): n=1024; nrm(.55*noise(n,n,46,1.7,11)+.45*noise(n,n,16,5,12)+.30*noise(n,n,150,3.4,13)+1.2*noise(n,n,60,60,14),.050,'g3_paint_n.png')
# ---- leaf of the pot plants
if go('leaf'):
    h,w=1024,256; x=np.linspace(-1,1,w)[None]; y=np.linspace(0,1,h)[:,None]; t=.5+.5*np.cos(x*34+.8*noise(h,w,90,6,21)); c=hx('2C4A22')*(1-t[...,None]*.35)+hx('4E7434')*t[...,None]*.35; c=c*(1+.10*noise(h,w,120,10,22))[...,None]; q=np.exp(-(x/.035)**2)[...,None]; c=c*(1-q*.6)+hx('86A05A')*q*.6; e=np.clip((np.abs(x)-.90)/.1,0,1)*np.ones((h,1)); c=c*(1-.35*e[...,None])+hx('8C8A48')*.35*e[...,None]; c*= (1.08-.3*(1-y))[...,None]; save(c,'g3_leaf.jpg'); AV['leaf']=c.mean((0,1)).tolist()
# ---- the woods of these two rooms: the grain of the oak and teak drawn for other rooms, darker, as they look in the photographs. How dark is a guess: the plates see yellow and brown darker than the eye does
if go('dark'):
    for src,out,k,key in(('s2_oak.jpg','g3_oak.jpg',(.50,.45,.42),'oak'),('s2_oak.jpg','g3_gird.jpg',(.24,.20,.19),'gird'),('tb_teak.jpg','g3_teak.jpg',(.66,.61,.64),'teak')):
        a=cv2.imread(T+src)[...,::-1].astype(float); a=((a/255)**2.2*np.array(k))**(1/2.2)*255; save(a,out); AV[key]=a.mean((0,1)).tolist()
# ---- the narrow leaf of the plants in the general room: dark, with a pale stripe inside each edge
if go('leaf2'):
    h,w=1024,128; x=np.linspace(-1,1,w)[None,:,None]; n_=noise(h,w,150,6,23)[...,None]; p=np.exp(-((np.abs(x)-.68)/.17)**2)*(.80+.10*n_); c=hx('1F3818')*(1+.12*n_)*(1-p)+hx('9CA67A')*p; q=np.exp(-(x/.05)**2); c=c*(1-q*.45)+hx('6F8A4C')*q*.45; save(c,'g3_leaf2.jpg'); AV['leaf2']=c.mean((0,1)).tolist()
# ---- pictures and papers
if go('print'):
    P={}; CR='EFE6CC'; INK='2A2723'
    def mount(im,w,h,box,bg,fg,top,bot,sz=26):   # a picture in a mount with its name above and below
        o=Image.new('RGB',(w,h),rgb(bg)); o.paste(im.resize((box[2]-box[0],box[3]-box[1]),Image.LANCZOS),box[:2]); d=ImageDraw.Draw(o); d.rectangle([box[0]-3,box[1]-3,box[2]+2,box[3]+2],outline=rgb(fg),width=2); text(d,top,(w/2,box[1]*.52),w*.52,sz,'copp',rgb(fg),track=.14); text(d,bot,(w/2,(h+box[3])/2-2),w*.62,sz*.8,'copp',rgb(fg),track=.10); return o
    S=Sea(760,600); sky(S,372,'5E86A0','EFE0B8',('F6EBCF','EBD5A6','C9A87E'),83,.25); sea(S,372,'7FA3A6','1C4756','143745','93B9B6',84); ship(S,OLY,(560,480,32),(30,0,0),60,700,372,smoke='5B5148',wind=-1); P['oly']=mount(done(S),1190,948,(176,150,1014,812),'221C17','D9C48E','WHITE STAR LINE','TRIPLE-SCREW R.M.S. “OLYMPIC”',30)
    S=Sea(880,560); sky(S,340,'86A9BC','F2E4C4',('F8F0DC','EBDDBA','C9BFA2'),93,.3); sea(S,340,'8DB0AC','2A5C68','1F4A56','AECBC4',94); ship(S,OLY,(-240,640,30),(0,0,0),70,812,340,smoke='565049',wind=1.); P['oly2']=mount(done(S),1130,900,(96,92,1034,752),CR,'5A4630','R.M.S. “OLYMPIC” 45,000 TONS','WHITE STAR LINE',22)
    S=Sea(760,640); sky(S,390,'5C6F7E','D9B98A',('E8CDA0','C99E74','8E7466'),103,-.1); sea(S,390,'7C8E90','22404A','17303A','9DB0A8',104,1900); ship(S,MED,(480,300,26),(20,0,0),60,690,390,smoke='3F3A38',wind=-1); P['med']=mount(done(S),1040,900,(110,110,930,744),'2A221B','C9B27E','A WHITE STAR LINER IN MID-OCEAN','BOSTON - QUEENSTOWN - LIVERPOOL',22)
    def notice(w,h,ttl,n,seed,sub=None):   # a printed notice; the small print is only grey lines
        o=Image.new('RGB',(w,h),rgb('EDE5D0')); d=ImageDraw.Draw(o); d.rectangle([12,12,w-13,h-13],outline=rgb(INK),width=3); y=h*.13; text(d,ttl,(w/2,y),w*.74,h*.075,'clar',rgb(INK),track=.05); y+=h*.11
        if sub: text(d,sub,(w/2,y),w*.6,h*.042,'copp',rgb('8E2A20'),track=.08); y+=h*.08
        r=np.random.default_rng(seed); st=(h*.92-y)/n
        for i in range(n):
            x=w*.09+(w*.04 if r.random()<.25 else 0); e=w*.91-(w*r.uniform(.05,.5) if r.random()<.25 else 0)
            while x<e: l=r.uniform(.012,.06)*w; d.rectangle([x,y+i*st,min(x+l,e),y+i*st+st*.34],fill=rgb('55504A')); x+=l+w*.010
        return o
    P['note']=notice(840,440,'NOTICE TO PASSENGERS',7,1); P['note2']=notice(860,640,'WHITE STAR LINE',12,2,'THIRD CLASS'); P['note3']=notice(860,440,'DIVINE SERVICE',5,3,'SUNDAY')
    o=Image.new('RGB',(720,720),rgb('F2EEE2')); d=ImageDraw.Draw(o); c=360; f=font('bod',78); RN=('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')   # clock dial
    for i in range(60): a=i*math.pi/30; r0,r1=(322,336) if i%5 else (312,338); d.line([(c+r0*math.sin(a),c-r0*math.cos(a)),(c+r1*math.sin(a),c-r1*math.cos(a))],fill=rgb(INK),width=3 if i%5 else 8)
    d.ellipse([c-340,c-340,c+340,c+340],outline=rgb(INK),width=3)
    for i,s in enumerate(RN):
        a=i*math.pi/6; q=Image.new('L',(260,120),0); g=ImageDraw.Draw(q); g.text((130-g.textlength(s,font=f)/2,14),s,font=f,fill=255); q=q.rotate(-i*30,expand=True,resample=Image.BICUBIC); o.paste(rgb(INK),(int(c+262*math.sin(a)-q.width/2),int(c-262*math.cos(a)-q.height/2)),q)
    text(d,'JOHN BULL',(c,c-120),10,1,'copp',rgb('F2EEE2')) if False else None; P['dial']=o
    o=Image.new('RGB',(1000,640),rgb('F0E8D2')); d=ImageDraw.Draw(o); r=np.random.default_rng(9); text(d,'WALTZ',(250,46),130,30,'bod',rgb(INK),track=.1)   # sheet music, two pages
    for pg in(0,1):
        for s in range(5):
            y0=(100 if pg==0 else 60)+s*(104 if pg==0 else 114); x0,x1=40+pg*500,460+pg*500
            for h_ in(0,44): [d.line([(x0,y0+h_+k*7),(x1,y0+h_+k*7)],fill=rgb('4A453E'),width=1) for k in range(5)]
            d.line([(x0,y0),(x0,y0+72)],fill=rgb(INK),width=3)
            for b in range(1,5): x=x0+(x1-x0)*b/4; d.line([(x,y0),(x,y0+72)],fill=rgb(INK),width=2)
            for b in range(12): x=x0+22+(x1-x0-30)*b/12; k=r.integers(-1,8); y=y0+28-k*3.5; d.ellipse([x-5,y-3.6,x+5,y+3.6],fill=rgb(INK)); d.line([(x+5,y),(x+5,y-24)],fill=rgb(INK),width=2); q=y0+44+28-(0 if b%3==0 else 4)*3.5; [d.ellipse([x-5,q-3.6-e,x+5,q+3.6-e],fill=rgb(INK)) for e in((0,) if b%3==0 else (0,7,14))]; d.line([(x-5,q),(x-5,q+22)],fill=rgb(INK),width=2)
    d.line([(500,0),(500,640)],fill=rgb('B8AC90'),width=5); P['music']=o
    o=Image.new('RGB',(900,640),rgb('E4DCC4')); d=ImageDraw.Draw(o); r=np.random.default_rng(12); text(d,'THE WEEKLY JOURNAL',(225,46),380,34,'bod',rgb(INK)); d.line([(450,0),(450,640)],fill=rgb('B8AC90'),width=4)   # an open paper; its name is made up
    for c_ in range(6):
        x0=22+c_*146+(10 if c_>2 else 0); y=(84 if c_<3 else 24)
        while y<612:
            if r.random()<.04 and y<470: d.rectangle([x0,y,x0+126,y+84],fill=rgb('9A9280')); d.rectangle([x0+8,y+40,x0+118,y+80],fill=rgb('6E675A')); y+=94; continue
            if r.random()<.05: d.rectangle([x0+16,y,x0+110,y+6],fill=rgb('3A352F')); y+=13; continue
            d.rectangle([x0,y,x0+(126 if r.random()<.9 else r.uniform(30,110)),y+2],fill=rgb('8A8374')); y+=6
    P['paper']=o
    for k,(w,h,tx) in dict(lgen=(620,96,'GENERAL ROOM'),lsmo=(620,96,'SMOKE ROOM'),lsur=(440,96,'SURGERY'),lwai=(440,96,'WAITING ROOM'),lmen=(440,96,'MEN'),lwom=(440,96,'WOMEN')).items():   # plates over the doors; the words cannot be read in the photograph
        o=Image.new('RGB',(w,h),rgb('EFEADC')); d=ImageDraw.Draw(o); d.rectangle([0,0,w-1,h-1],fill=rgb('F1ECDF')); text(d,tx,(w/2,h/2),w*.66,h*.40,'copp',rgb('1F1C19'),track=.12); d.polygon([(30,h/2),(52,14),(w-52,14),(w-30,h/2),(w-52,h-14),(52,h-14)],outline=rgb('1F1C19'),width=4); P[k]=o
    o=Image.new('RGB',(560,560),rgb('3B2413')); d=ImageDraw.Draw(o); [d.rectangle([24+64*i,24+64*j,24+64*i+63,24+64*j+63],fill=rgb('D8BE8C' if (i+j)%2==0 else '4A2A18')) for i in range(8) for j in range(8)]; P['draughts']=o
    A=Image.new('RGB',(3072,3072),rgb('6E675A')); J={}; x=y=6; hh=0
    for k,im in sorted(P.items(),key=lambda t:-t[1].height):
        g=noise(im.height,im.width,60,60,7)*.012+noise(im.height,im.width,1,1,8)*.010; im=Image.fromarray(np.clip(np.asarray(im)*(1+g[...,None]),0,255).astype('u1'))
        if x+im.width>3066: x=6; y+=hh+8; hh=0
        A.paste(im,(x,y)); J[k]=[x/3072,(x+im.width)/3072,1-(y+im.height)/3072,1-y/3072,im.width,im.height]; AV[k]=np.asarray(im).mean((0,1)).tolist(); x+=im.width+8; hh=max(hh,im.height)
    print('atlas height used',y+hh); A.save(T+'g3_print.jpg',quality=91); OLD=json.load(open(T+'g3_atlas.json'))['avg'] if os.path.exists(T+'g3_atlas.json') else {}; json.dump(dict(uv=J,avg={**OLD,**AV}),open(T+'g3_atlas.json','w'))
if os.path.exists(T+'g3_atlas.json'): D=json.load(open(T+'g3_atlas.json')); D['avg'].update(AV); json.dump(D,open(T+'g3_atlas.json','w'))
print({k:np.round(v).astype(int).tolist() for k,v in AV.items()})
# ---- obscured glass with the round sidelight behind it
if go('obsc'):
    n=512; x=(np.arange(n)+.5)/n*2-1; r=np.hypot(x[None],(x[:,None]+.02)*1.06); k=1/(1+np.exp((r-.66)*13)); a=hx('C9D3D6')*(1-k[...,None])+hx('FBFDFB')*k[...,None]; a*=(1+.012*noise(n,n,2.2,2.2,31)+.010*noise(n,n,40,40,32))[...,None]; save(a,'g3_obsc.jpg'); nrm(1.1*noise(n,n,2.4,2.4,33),.25,'g3_obsc_n.png')
# ---- floor of the open space: plain red-brown composition, walked on (the sources disagree, see research/rooms/open3.md)
if go('comp'):
    n=1024; w1,w2,sp=noise(n,n,190,190,51),noise(n,n,34,34,52),noise(n,n,1.3,1.3,53); c=hx('614233')*(1+.045*w1+.030*w2+.035*sp)[...,None]; sc=np.clip(noise(n,n,120,1.6,54)-1.9,0,1)+np.clip(noise(n,n,1.6,120,55)-2.0,0,1); c=c*(1-.16*sc)[...,None]+hx('B09A86')*(.10*np.clip(w1,0,2)/2)[...,None]; save(c,'g3_comp.jpg'); nrm(.5*sp+1.6*w2+3*w1,.10,'g3_comp_n.png'); AV['comp']=c.mean((0,1)).tolist(); D=json.load(open(T+'g3_atlas.json')); D['avg'].update(AV); json.dump(D,open(T+'g3_atlas.json','w'))
# ---- hatch boards of the open space: plain weathered pine. The grain runs the way it runs in tb_teak.jpg, because box() lays wood by that
if go('pine'):
    n=1024; a,b,k=noise(n,n,1.3,240,61),noise(n,n,7,420,62),noise(n,n,150,150,63); g=.10*a+.07*b+.05*k; G=lambda q:(np.abs(np.diff(q,axis=1)).mean(),np.abs(np.diff(q,axis=0)).mean()); t=np.asarray(Image.open(T+'tb_teak.jpg').convert('L'),float); x,y=G(t); u,v=G(g)
    if (x<y)!=(u<v): g=g.T
    save(hx('AC9068')*(1+g)[...,None],'o3_pine.jpg'); print('pine: grain',(x,y),G(g))
