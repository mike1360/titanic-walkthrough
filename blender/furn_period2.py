"""Furniture of the ten designs that Harland and Wolff fitted themselves in the special staterooms of B and C Deck: ad Adam (B-51, C-64, C-90), ir Italian Renaissance (B-53), l6s Louis XVI sitting room (B-52), l6o Louis XVI in oak (B-81, C-88), ep Empire, white panelling (B-54, C-83),
epm Empire with mahogany beds (C-57, C-84), ge Georgian (B-69, C-77, C-81, C-86), l4 Louis XIV (C-62, C-75, B-70), l5 Louis XV (B-82, C-79), re Regency (C-55). Only B-51 was photographed on Titanic. The forms follow Olympic's rooms in the same styles (The Shipbuilder, 1911, Figs. 94 to 104; photographs of
C-55 and C-76); colours are guesses. What is seen, what is taken over and what is made up: research/rooms/period1.md. Pictures: tex_period2.py. Materials start p2_.
Many pieces are the joiner's work of furn_first.py and furn_period1.py in other woods and cloths: clone() builds the old piece and changes its materials."""
from furn_period1 import *
from furn_period1 import _o
import furn as _f
def recolor(mp):
    """change the materials of the piece just built. mp: {old: new}; cloth keeps its true size: REPS, FEET"""
    L=[(m,ACC.pop((g,m))) for g,m in [k for k in ACC if k[0]==GRP[0] and k[1] in mp]]
    for m,a in L:
        n=mp[m]
        if n is None: continue
        if n in REPS or a.get('fit'): r=REPS[m] if a.get('fit') else FEET.get(m,(1.,1.)); q=REPS.get(n,(1.,1.)); a['uv']=[[(u*r[0]/q[0],v*r[1]/q[1]) for u,v in f] for f in a['uv']]
        b=ACC[(GRP[0],n)]; o=b['n']; b['v']+=a['v']; b['f']+=[tuple(i+o for i in f) for f in a['f']]; b['uv']+=a['uv']; b['n']+=a['n']; b['c']+=a['c']
        if n in REPS: b['fit']=1
FEET=dict(ff_moq=(2.,2.),ff_hair=(.5,.5),ff_broc=(2.,2.),ff_adam=(1.5,1.5),ff_ring=(1.,1.),ff_acan=(1.,1.),ff_cret=(2.,2.),ff_satn_gold=(1.,1.),ff_satn_rose=(1.,1.))
def clone(X,B,mp,src='',only=None,skip=()):
    """every piece of the finished set B once more as set X, in other materials"""
    for n in [n for n in LIB if n.endswith('_'+B) or n in('door_'+B+'_b',)]:
        k=n.replace('_'+B,'_'+X)
        if k in LIB or (only and n[:-len(B)-1] not in only) or n[:-len(B)-1] in skip: continue
        q=dict(LIB[n]); q['src']=src or q['src']; f0,f1=q['fn'],q['far']; q['fn']=lambda f0=f0:(f0(),recolor(mp)); q['far']=(lambda f1=f1:(f1(),recolor(mp))) if f1 else None; LIB[k]=q
# ================ materials
REPS.update(p2_ge_uph=(19.6/12,17.5/12) if DECK=='B' else (17/12,19/12),p2_ir_uph=(5.5/12,6/12),p2_l6s_uph=(9.7/12,14.9/12),p2_ad_uph=(14/12,16/12) if DECK=='B' else (1.5,1.5),p2_ep_uph=(7/12,7/12),p2_epm_uph=(6.6/12,7.6/12),p2_l5_uph=(16.8/12,17.8/12),p2_l4_uph=(21/12,27/12),p2_re_uph=(1.5,22/12),p2_l6o_uph=(3.4/12,4.6/12),p2_ir_val=(.75,11/12),p2_l5_val=(.75,11/12))
def cloth2(n,t,avg,nrm=None,rough=.8,k='cloth',ns=1.,two=False,**w): mat(n,tex=f'p2_{t}.jpg',nrm=nrm or f'p2_{t}_n.png',ns=ns,rough=rough,two=two,bakecol=avg,web=dict(k=k,sharp=75,cut=1.5,**w))
def wool(n,t,avg): cloth2(n,t,avg,'p1_nap_n.png',.9,'cloth',.6)
cloth2('p2_ge_uph','ge_dam',(.404,.224,.140),None,.5,'linen',env=1.1) if DECK=='B' else wool('p2_ge_uph','ge_tap',(.228,.183,.090)); wool('p2_ir_uph','ir_tap',(.443,.338,.197)); wool('p2_l6s_uph','l6s_tap',(.478,.409,.280)); wool('p2_ad_uph','ad_tap',(.349,.288,.171)) if DECK=='B' else cloth2('p2_ad_uph','ad_dam',(.386,.367,.243),None,.5,'linen',env=1.1)
cloth2('p2_ep_uph','ep_dam',(.047,.079,.039),None,.45,'linen',env=1.15); cloth2('p2_epm_uph','epm_dam',(.523,.458,.308),None,.45,'linen',env=1.1); cloth2('p2_l5_uph','l5_dam',(.399,.439,.322),None,.45,'linen',env=1.15); cloth2('p2_l4_uph','l4_velv',(.212,.116,.049),None,.66,'pile'); cloth2('p2_re_uph','re_tap',(.215,.122,.063),None,.66,'pile'); cloth2('p2_l6o_uph','l6o_velv',(.396,.403,.343),'p1_l6_velv_n.png',.62,'pile')
cloth2('p2_ir_val','ir_val',(.515,.334,.091),None,.36,'linen',two=True,env=1.25); cloth2('p2_l5_val','l5_val',(.286,.360,.262),'p2_ir_val_n.png',.36,'linen',two=True,env=1.25)
wood('p2_flame','p2_flame.jpg',.20,(.504,.272,.077)); wood('p2_oakl','p2_oakl.jpg',.36,(.373,.200,.075)); wood('p2_dark','p2_dark.jpg',.17,(.067,.020,.007))
FIN=dict(w=dict(rough=.42,k='enamel'),g=dict(rough=.30,metal=.92,k='metal'),o=dict(rough=.40,k='varnish'),y=dict(rough=.42,k='enamel')); OAV=dict(w=(.818,.787,.701),g=(.56,.328,.067),o=(.376,.198,.069),y=(.613,.600,.543))
for k_,q_ in FIN.items(): mat('p2_orn_'+k_,tex=f'p2_orn_{k_}.png',nrm='p2_orn_n.png',ns=1.,rough=q_['rough'],metal=q_.get('metal',0.),alpha=True,two=True,bakecol=OAV[k_],web=dict(k=q_['k'],cut=2.2))
O3=dict(anth=(6,6,110,146),pat=(118,6,218,136),boss=(226,6,306,86),tip=(314,6,374,92),shell=(382,6,542,156),mask=(550,6,720,176),cart=(728,6,888,196),med=(896,6,1010,206),scr=(6,196,286,326),crest=(294,196,594,316),flow=(6,336,446,476),roc=(454,336,734,486),ped=(6,486,386,596),laur=(394,496,634,606),strip=(6,606,406,676),band=(414,616,834,696),swag=(6,686,246,776),lfr=(6,786,518,876),hk=(742,220,812,640),pend=(820,220,940,640),wr=(530,716,640,866),ribb=(650,706,1010,816),rail=(6,886,518,966),leafc=(530,876,680,1016),spray=(690,826,1010,1016))      # parts of p2_orn_*.png, as in tex_period2.py
def orn_(m,F,u,v,n,w=None,h=None,d=.012,flipu=False):
    """one part of the ornament sheet with its middle at (u,v); w feet wide or h feet high"""
    a,b,c,e=O3[n]; w=w or h*(c-a)/(e-b); h=h or w*(e-b)/(c-a); sheet(m,F,u-w/2,u+w/2,v-h/2,v+h/2,O3[n],d,flipu=flipu)
def velv_(n,c,rough=.72): mat(n,c,rough,nrm='p1_nap_n.png',ns=.8,two=True,web=dict(k='pile',cut=1.5,sharp=70))
def silk_(n,c,rough=.36): mat(n,c,rough,nrm='p1_satn_n.png' if False else None,two=True,web=dict(k='linen',cut=1.6,sharp=60,env=1.2))
velv_('p2_ad_curt',(.150,.225,.205)); velv_('p2_adb_curt',(.052,.085,.088)); silk_('p2_ir_curt',(.60,.47,.25)); velv_('p2_l6s_curt',(.335,.125,.105)); velv_('p2_ep_curt',(.022,.058,.036)); velv_('p2_epm_curt',(.040,.062,.120)); velv_('p2_ge_curt',(.120,.022,.020)); velv_('p2_geb_curt',(.045,.052,.022)); velv_('p2_l4_curt',(.105,.013,.016)); velv_('p2_l5_curt',(.095,.150,.110)); velv_('p2_l6o_curt',(.090,.125,.180)); silk_('p2_re_curt',(.66,.56,.35))
# ================ the plain sets in other woods and cloths
WH=dict(ff_adam='p2_ad_uph'); SB='The Shipbuilder 1911, Olympic, '
if DECK=='B': clone('ad','mah',dict(ff_mahog='p1_mahog',ff_moq='p2_ad_uph',ff_hair='p2_ad_uph',ff_gimp_green='ff_gimp_gold'),'Titanic B-51, photograph; tables made up')
else: clone('ad','wht',WH,SB+'Fig. 102 (C 84)')
clone('ir','sat',dict(ff_satin='p2_flame',ff_ring='p2_ir_uph',ff_satn_gold='p2_ir_val',ff_gimp_blue='ff_gimp_gold'),SB+'Fig. 101 and photograph of C 76'); clone('ge','wal',dict(ff_walnut='p2_dark',ff_acan='p2_ge_uph',ff_gimp_plum='ff_gimp_gold'),SB+'Fig. 98 (B 59)' if DECK=='B' else SB+'Fig. 103 (C 80)'); clone('l5','oak',dict(ff_oak='ff_walnut',ff_broc='p2_l5_uph',ff_gimp_blue='ff_gimp_green',ff_anne='ff_marb'),SB+'Figs. 99 and 104 (C 63, B 64)')
LX=dict(ff_white='p1_mahog',ff_gilt='ff_ormolu',ff_adam='p2_l6s_uph',ff_wband='ff_nband',ff_gband='ff_nband',ff_white_l='ff_white_l'); clone('l6s','wht',LX,SB+'Fig. 95 (B 38)')
mat('p2_down_l4',(.150,.032,.032),.60,nrm='ff_bed_n.png',ns=.9,web=dict(k='cloth',sharp=80,cut=1.7))   # sateen, not satin: it must not shine like leather
clone('l4','wht',dict(ff_white='p2_oakl',ff_gilt='p2_oakl',ff_adam='p2_l4_uph',ff_wband='p2_oakl',ff_gband='p2_oakl',ff_cret='p2_l4_curt',ff_down_rose='p2_down_l4',ff_anne='ff_marb'),SB+'Fig. 96 (C 56); bedroom pieces made up')
EMP=dict(p1_em_uph='p2_ep_uph',p1_em_silk='p2_ep_uph',p1_em_curt='p2_ep_curt',p1_em_cush='p2_ep_uph',ff_satn_wine='ff_satn_green',ff_down_wine='ff_down_green',ff_gimp_wine='ff_gimp_green',p1_em_pelm=None); clone('ep','em',EMP,SB+'Fig. 97 (B 40)',skip=('curt','door','bed4'))
EPM=dict(p1_em_uph='p2_epm_uph',p1_em_silk='p2_epm_uph',p1_em_curt='p2_epm_curt',p1_em_cush='p2_epm_uph',ff_satn_wine='ff_satn_navy',ff_down_wine='ff_down_navy',ff_gimp_wine='ff_gimp_navy',p1_em_pelm=None); clone('epm','em',EPM,'photograph of Olympic, Belfast H1590',skip=('curt','door','bed4'))
mat('p2_down_l6o',(.052,.082,.165),.56,nrm='ff_bed_n.png',ns=.9,web=dict(k='cloth',sharp=80,cut=1.7))
clone('l6o','l6',dict(p1_satm='p1_oak',p1_l6_uph='p2_l6o_uph',p1_l6_bord='p2_l6o_uph',p1_l6_cush='p2_l6o_uph',p1_l6_val='p2_l6o_curt',p1_l6_curt='p2_l6o_curt',p1_down_l6='p2_down_l6o',p1_enam='p1_oak'),'no picture is known: forms of B-58 in oak, a guess',skip=('curt','door'))
clone('re','oak',dict(ff_oak='p1_mahog',ff_broc='p2_re_uph',ff_gimp_blue='ff_gimp_gold',ff_anne='ff_marb'),'Olympic C 55, photograph')
def centre_(X,m,du,dv,names):
    """lay the cloth m of set X so that its figure stands in the middle of the back, as the upholsterer laid it; du, dv in repeats"""
    def moved_(f):
        def g():
            f(); a=ACC.get((GRP[0],m)) if (GRP[0],m) in ACC else None
            if a: a['uv']=[[(u+du,v+dv) for u,v in p_] for p_ in a['uv']]
        return g
    for n in names:
        if n+'_'+X in LIB: q=dict(LIB[n+'_'+X]); q['fn']=moved_(q['fn']); q['far']=moved_(q['far']) if q['far'] else None; LIB[n+'_'+X]=q
centre_('re','p2_re_uph',1/6,-.279,('chair','chairarm','easy'))      # C-55: crown at the top, arch of bells, lily and peony below, as on the chair behind the table
# ================ walls, doors and mouldings: for each set the wall (w, lightmapped), the same for mouldings and door leaves (v), its running ornament (t), its loose ornament (o)
def tone(n,c,rough=.40,k='enamel',tex=None):
    mat(n+'_w',c,rough,lm=True,tex=tex,bakecol=c,web=dict(k=k)) if tex else mat(n+'_w',c,rough,lm=True,web=dict(k=k))
    if tex is None: mat(n+'_v',c,rough,web=dict(k=k,cut=3.3))
    mat(n+'_t',c,rough,nrm='p1_trim_n.png',ns=1.,web=dict(k=k,cut=3.))
mat('p2_gilt_t',(.56,.36,.10),.32,metal=.9,nrm='p1_trim_n.png',ns=1.,web=dict(k='metal',cut=2.6)); metal('p2_gilt',(.62,.42,.14),.30)
tone('p2_white',(.80,.765,.67)); tone('p2_grey',(.560,.555,.505)); tone('p2_fl',(.469,.188,.034),.20,'varnish','p2_flame.jpg'); tone('p2_dk',(.067,.020,.007),.17,'varnish','p2_dark.jpg'); tone('p2_ol',(.365,.192,.068),.36,'varnish','p2_oakl.jpg'); tone('p2_ok',(.537,.337,.147),.30,'varnish','p1_oak.jpg'); tone('p2_mh',(.093,.016,.005),.18,'varnish','p1_mahog.jpg')
GEB=DECK=='B'      # B-69 is white (Fig. 98), the Georgian rooms of C Deck are dark (Fig. 103): which is which is a guess
WM=dict(ad=('p2_white_w','p2_white_v','p2_white_t','p2_orn_w'),l6s=('p2_white_w','p2_white_v','p2_gilt_t','p2_orn_g'),ep=('p2_white_w','p2_white_v','p2_gilt_t','p2_orn_g'),epm=('p2_white_w','p2_white_v','p2_white_t','p2_orn_g'),ge=('p2_white_w','p2_white_v','p2_white_t','p2_orn_w') if GEB else ('p2_dk_w','p2_dark','p2_dk_t','p2_orn_o'),
    ir=('p2_fl_w','p2_flame','p2_fl_t','p2_orn_o'),l4=('p2_ol_w','p2_oakl','p2_ol_t','p2_orn_o'),l5=('p2_grey_w','p2_grey_v','p2_grey_t','p2_orn_y'),l6o=('p2_ok_w','p1_oak','p2_ok_t','p2_orn_o'),re=('p2_mh_w','p1_mahog','p2_gilt_t','p2_orn_g'))
def SG(X,row='bead',a=.030,b=.045,d=.024,row2=None):
    """a panel moulding: quirk, round, a row of ornament, and a hollow down to the field"""
    return [(0,0,.010,d*.8,None),(.010,d*.8,a,d,None),(a,d,a+b,d,row),(a+b,d,a+b+.012,d*.55,None),(a+b+.012,d*.55,a+b+.045,.006,None)]+([(a+b+.045,.006,a+b+.090,.012,row2)] if row2 else [])
def Y_(): import styles_period1 as Y; return Y
def field(X,F,P,d=.003,o=(0.,0.)):
    """the wood of a panel, its grain upright; nothing for painted walls"""
    m=WM[X][1]
    if m not in('p2_flame','p2_dark','p2_oakl','p1_oak','p1_mahog'): return
    if m=='p2_dark' and len(P)==4: return quarter(m,F,P,d)
    poly(m,F,P,d,uvf=lambda u,v:(v/4+o[0]+P[0][0]*.37,u/2+o[1]))
def quarter(m,F,P,d,band_='ff_line'):
    """four pieces of veneer meet in the middle and make a lozenge figure, a pale line round them (Fig. 103)"""
    a,b=P[0][0],P[1][0]; c,e=P[0][1],P[2][1]; u,v=(a+b)/2,(c+e)/2
    for su in(-1,1):
        for sv in(-1,1):
            Q=[(u,v),(b if su>0 else a,v),(b if su>0 else a,e if sv>0 else c),(u,e if sv>0 else c)]; Q=Q if su*sv>0 else Q[::-1]; k=2**-.5; poly(m,F,Q,d,uvf=lambda x,y:(((x-u)*su*.62+(y-v)*sv*.78)/4+.31,((x-u)*su*.78-(y-v)*sv*.62)/2+.17))
    ring(band_,F,R(a+.05,b-.05,c+.05,e-.05),[(0,d+.0015),(.014,d+.0015)])
def pane2(X,F,a,b,c,e,row='bead',seg=None,shape=None,inn=None,row2=None):
    """panel: moulding, and the field for wooden walls. shape: outline function (a,b,c,e); inn: how far a second thin frame stands inside"""
    Y=Y_(); s=seg or SG(X,row,row2=row2); P=shape(a,b,c,e) if shape else R(a,b,c,e); w,v,t,o=WM[X]; Y.mould(F,P,s,t,v); k=s[-1][2]
    if shape: field(X,F,[((a+b)/2+(x-(a+b)/2)*(1-2*k/(b-a)),(c+e)/2+(y-(c+e)/2)*(1-2*k/(e-c))) for x,y in P])
    elif b-a>2*k+.1: field(X,F,R(a+k,b-k,c+k,e-k))
    if inn and b-a>2*inn+.3 and e-c>2*inn+.3: Y.mould(F,shape(a+inn,b-inn,c+inn,e-inn) if shape else R(a+inn,b-inn,c+inn,e-inn),[(0,.004,.008,.016,None),(.008,.016,.026,.016,'bead' if t!=v else None),(.026,.016,.034,.004,None)],t,v)
def stepped(a,b,c,e,s=.24):
    """panel with stepped-in corners (Louis XVI)"""
    s=min(s,(b-a)*.22,(e-c)*.22); return [(a+s,c),(b-s,c),(b-s,c+s),(b,c+s),(b,e-s),(b-s,e-s),(b-s,e),(a+s,e),(a+s,e-s),(a,e-s),(a,c+s),(a+s,c+s)]
def curved(a,b,c,e,h=.34,bot=False,n=5):
    """panel with a head of two scrolls and a low arch (Louis XV)"""
    w=b-a; u=(a+b)/2; h=min(h,w*.30); T=[(a,e-h*1.25),(a+w*.05,e-h*.80),(a+w*.16,e-h*.74),(a+w*.22,e-h*.62),(a+w*.30,e-h*.20),(u,e)]; T=[tuple(p) for p in crom(T,n)]; U=T+[(2*u-x,y) for x,y in T[::-1]][1:]
    B=[(a,c),(b,c)] if not bot else [(a,c+h*.6),(a+w*.10,c+h*.45),(a+w*.22,c+h*.06),(u,c),(b-w*.22,c+h*.06),(b-w*.10,c+h*.45),(b,c+h*.6)]
    return B+U[::-1]
def arched(a,b,c,e,h=.42,n=9):
    """panel with an arched head that rises from two square shoulders (Louis XIV)"""
    w=b-a; s=min(.22,w*.14); r=(w/2-s); u=(a+b)/2; t=np.linspace(0,pi,n); h=min(h,r); return [(a,c),(b,c),(b,e-h),(b-s,e-h)]+[(u+r*cos(q),e-h+h*sin(q)) for q in t[1:-1]]+[(a+s,e-h),(a,e-h)]
def knob2(m,F,sg,z=3.03,plate=True):
    x=lockx(sg,.17); plate and (brd(m,F,oval(.050,.20,14,x,z),0,.014,back=False,edge=True)); knob(m,F,x,z+.05,.012,.055,10); key(m,F,x,z-.11,.018)
def face_ad(sg):
    F=faceF(sg); X='ad'; w,v,t,o=WM[X]; a,b=.32,2.08
    if DECK=='B':      # B-51: dark polished mahogany inside the white room
        m='p1_mahog'; rect(m,F,0,2.4,.05,6.5,turn=True); [(ring(m,F,R(a,b,p,q),[(0,0),(.010,.022),(.035,.024),(.050,.008),(.066,.0)]),inlay('ff_line',F,R(a+.12,b-.12,p+.12,q-.12),.0015,.011)) for p,q in((.50,2.62),(2.80,3.24),(3.42,6.16))]; knob2('ff_brass',F,sg); return
    rect(v,F,0,2.4,.05,6.5); pane2(X,F,a,b,.45,2.45,'leaf',inn=.20); pane2(X,F,a,b,2.62,3.02,'bead'); orn_(o,F,(a+b)/2,2.82,'strip',1.30,d=.006); pane2(X,F,a,b,3.22,6.16,'leaf',inn=.20); knob2('p2_gilt',F,sg,2.82)
def face_ir(sg):
    F=faceF(sg); X='ir'; w,v,t,o=WM[X]; a,b=.30,2.10; rect(v,F,0,2.4,.05,6.5,turn=True)
    for p,q in((3.05,4.55),(4.75,6.22)): pane2(X,F,a,b,p,q,'dent',seg=[(0,0,.012,.020,None),(.012,.020,.060,.030,None),(.060,.030,.120,.012,'dent'),(.120,.012,.150,.016,'bead'),(.150,.016,.170,.004,None)])
    pane2(X,F,a,b,.45,2.82,'bead'); [slab(v,F,a+.12,b-.12,z,z+.10,.004,.030) for z in np.arange(.62,2.60,.155)]; knob2('ff_brass',F,sg)
def face_l6s(sg):
    F=faceF(sg); X='l6s'; w,v,t,o=WM[X]; a,b=.30,2.10; rect(v,F,0,2.4,.05,6.5); pane2(X,F,a,b,.45,2.50,'rope',shape=stepped); pane2(X,F,a,b,2.66,3.00,'bead'); pane2(X,F,a,b,3.18,6.18,'rope',shape=stepped); [orn_(o,F,x,z,'boss',.17,d=.010) for x in(a+.10,b-.10) for z in(.55,2.40,3.28,6.08)]; orn_(o,F,1.2,2.83,'strip',1.2,d=.006); knob2('p2_gilt',F,sg,2.83)
def loz(m,F,u,v,w,h,d=.010,t=.020):
    P=[(u-w/2,v),(u,v-h/2),(u+w/2,v),(u,v+h/2)]; ring(m,F,P,[(0,.002),(.004,d),(t,d),(t+.004,.002)])
def face_ep(sg):
    F=faceF(sg); X='ep'; w,v,t,o=WM[X]; a,b=.30,2.10; g='p2_gilt'; rect(v,F,0,2.4,.05,6.5)
    for p,q in((.42,1.02),(1.20,6.20)): ring(v,F,R(a-.02,b+.02,p-.02,q+.02),[(0,.0),(.008,.018),(.030,.018),(.038,.0)]); ring(g,F,R(a+.07,b-.07,p+.07,q-.07),[(0,.002),(.004,.010),(.018,.010),(.022,.002)])
    c=1.2; loz(g,F,c,3.75,1.02,2.9); orn_(o,F,c,3.75,'wr',.42,d=.010); [orn_(o,F,c,3.75+s*1.62,'tip',.26,d=.010) for s in(1,)]; G=lambda x,y,d:F(2*c-x,2*3.75-y,d); orn_(o,G,c,3.75+1.62,'tip',.26,d=.010); [orn_(o,F,c+s*.62,3.75,'boss',.13,d=.010) for s in(-1,1)]; knob2(g,F,sg,2.95)
def bars(m,F,P,d=.012,w=.085,step=.40,gap=.13):
    """gilt band along the outline P (counter-clockwise), broken at even distances: laurel between two thin lines, white bars between (Belfast H1590)"""
    a,b,c,e=P; Y=Y_(); Y.mould(F,R(a,b,c,e),[(0,.003,.004,d,None),(.004,d,.018,d,None),(.018,d,.022,.003,None)],m,m); k=w+.040; Y.mould(F,R(a+k,b-k,c+k,e-k),[(0,.003,.004,d,None),(.004,d,.016,d,None),(.016,d,.020,.003,None)],m,m)
    r0,r1=Y.vrow('laurel',0.),Y.vrow('laurel',1.); g=.029
    for L,G in((b-a,lambda u,v,d:F(a+u,c+v,d)),(e-c,lambda u,v,d:F(b-v,c+u,d)),(b-a,lambda u,v,d:F(b-u,e-v,d)),(e-c,lambda u,v,d:F(a+v,e-u,d))):
        n=max(1,round((L-2*g)/step)); t=(L-2*g)/n
        for i in range(n): u0,u1=g+i*t+gap*.5*(i>0),g+(i+1)*t-gap*.5*(i<n-1)-(w if i==n-1 else 0); quad('p2_gilt_t',[G(u0,g,d*.8),G(u1,g,d*.8),G(u1,g+w,d*.8),G(u0,g+w,d*.8)],[(u0/1.06,r0),(u1/1.06,r0),(u1/1.06,r1),(u0/1.06,r1)])
def face_epm(sg):
    F=faceF(sg); X='epm'; w,v,t,o=WM[X]; a,b=.32,2.08; rect(v,F,0,2.4,.05,6.5)
    for p,q in((.42,2.62),(3.02,6.16)): bars('p2_gilt',F,(a,b,p,q)); ring(v,F,R(a+.17,b-.17,p+.17,q-.17),[(0,.003),(.012,.018),(.030,.018),(.044,.004)])
    knob2('p2_gilt',F,sg,2.82)
def face_ge(sg):
    F=faceF(sg); X='ge'; w,v,t,o=WM[X]; a,b=.30,2.10; rect(v,F,0,2.4,.05,6.5,turn=not GEB); pane2(X,F,a,b,.42,2.05,'egg' if GEB else 'bead',inn=None); pane2(X,F,a,b,2.25,6.18,'egg' if GEB else 'bead',inn=.20 if GEB else None); knob2('ff_brass',F,sg,2.15)
def face_l4(sg):
    F=faceF(sg); X='l4'; w,v,t,o=WM[X]; a,b=.30,2.10; rect(v,F,0,2.4,.05,6.5,turn=True); pane2(X,F,a,b,.42,2.30,'leaf'); pane2(X,F,a,b,2.48,3.06,'bead'); orn_(o,F,1.2,2.77,'strip',1.25,d=.008); pane2(X,F,a,b,3.24,6.22,'leaf',shape=arched); orn_(o,F,1.2,5.98,'shell',.46,d=.020); knob2('ff_brass',F,sg,2.77)
def face_l5(sg):
    F=faceF(sg); X='l5'; w,v,t,o=WM[X]; a,b=.30,2.10; rect(v,F,0,2.4,.05,6.5); pane2(X,F,a,b,.42,2.55,None,shape=lambda *q:curved(*q,bot=True)); pane2(X,F,a,b,2.85,6.22,None,shape=lambda *q:curved(*q,bot=True)); orn_(o,F,1.2,6.02,'roc',.78,d=.016); orn_(o,F,1.2,2.70,'scr',.55,d=.010); knob2('ff_brass',F,sg,2.72)
def face_l6o(sg):
    F=faceF(sg); X='l6o'; w,v,t,o=WM[X]; a,b=.30,2.10; rect(v,F,0,2.4,.05,6.5,turn=True); pane2(X,F,a,b,.45,2.55,'bead',shape=stepped); pane2(X,F,a,b,3.05,6.18,'bead',shape=stepped); [orn_(o,F,x,z,'boss',.17,d=.010) for x in(a+.10,b-.10) for z in(.55,2.45,3.15,6.08)]; orn_(o,F,1.2,2.80,'swag',.95,d=.008); knob2('ff_brass',F,sg,2.80)
def face_re(sg):
    F=faceF(sg); X='re'; w,v,t,o=WM[X]; a,b=.30,2.10; rect(v,F,0,2.4,.05,6.5,turn=True); pane2(X,F,a,b,.45,2.45,'leaf'); pane2(X,F,a,b,2.62,3.10,'bead'); pane2(X,F,a,b,3.28,6.18,'leaf',shape=lambda *q:curved(*q,h=.26)); orn_(o,F,1.2,5.30,'pend',.46,d=.012); orn_(o,F,1.2,2.86,'strip',1.2,d=.008); knob2('p2_gilt',F,sg,2.86)
for X_,f_ in dict(ad=face_ad,ir=face_ir,l6s=face_l6s,ep=face_ep,epm=face_epm,ge=face_ge,l4=face_l4,l5=face_l5,l6o=face_l6o,re=face_re).items(): FACE[X_]=f_; EDGE[X_]='p1_mahog' if X_=='ad' and DECK=='B' else WM[X_][1]
def doors2():
    """leaves for the ten sets: into the passage, and between the decorated rooms that share a door on the plan"""
    def one(n,a,b): piece(n,2.4,.2,6.5,body=(),src='doors in the figures of The Shipbuilder 1911'+('; Titanic B-51' if 'ad' in(a,b) and DECK=='B' else ''))(lambda:leafpiece(a,b)); far(n)(lambda:far_leaf(a,b))
    for x in('ad','ir','l6s','ep','epm','ge','l4','l5','l6o','re'): one(f'door_{x}',x,'f'); one(f'door_{x}_b','f',x)
    for x,y in(('ep','l6s'),('ir','ad'),('ad','l4'),('epm','re'),('ad','l6o'),('ep','ge'),('ge','epm'),('ge','l4'),('l5','ge')): one(f'door_{x}_{y}',x,y); one(f'door_{y}_{x}',y,x)
doors2()
# ================ lights
for k_,t_ in(('green','p2_pleat_g'),('blue','p2_pleat_b'),('rose','p2_pleat_r')): mat('p2_bulb_'+k_,(1,1,1),.8,emit=1.6,tex=t_+'.jpg',two=True)
def flame(x,y,z,m,ht=.36): lathe(m,[(.012,-.05),(.030,-.035),(.052,-.004),(.056,.012),(.028,.016)],(x,y,z),9); lathe('p1_candle',[(.026,.012),(.026,ht)],(x,y,z),8); lathe('p1_bulb',[(.012,ht),(.034,ht+.05),(.026,ht+.11),(0,ht+.18)],(x,y,z),7)
ARM=dict(S=[(.02,.05,-.12),(.08,.11,-.03),(.16,.16,.01),(.23,.20,-.08),(.29,.225,-.17),(.355,.24,-.15),(.38,.25,-.05)],U=[(.03,.05,-.20),(.12,.13,-.27),(.24,.20,-.25),(.34,.235,-.17),(.38,.25,-.05)],C=[(.03,.05,.02),(.10,.13,.09),(.20,.18,.05),(.24,.21,-.08),(.30,.235,-.17),(.37,.25,-.12),(.38,.25,-.05)])
def torch(m,k):
    """tapering fluted body of the lights in B-51, a button at its foot"""
    c=(0,.045,0); turned(m,0,.045,[(0,-.60*k),(.022,-.585*k),(.026,-.565*k),(.012,-.545*k),(.040,-.525*k),(.014,-.505*k),(.026,-.49*k),(.072*k,-.10*k),(.080*k,-.06*k),(.060*k,-.03*k),(.074*k,.0),(0,.02*k)],12,reeds(6,.82))
def light2(m,o,plate,arm='S',n=2,sh='p1_bulb_red',cand=None,k=1.,extra=None):
    """wall light: ornaments of the sheet one over the other as its plate, two or three arms, candles with shades or bare flames"""
    F=FR(0.); [orn_(o,F,0,v*k,p,w*k,d=d) for p,v,w,d in plate]; extra(m,k) if extra else lathe(m,[(0,-.05),(.055,-.045),(.070,-.01),(.050,.03),(0,.04)],(0,.05,-.10*k),9)
    for s in((-1,1) if n==2 else (-1,0,1)):
        P=[(x*k*s if s else 0.,(y if s else y*1.35)*k,(z if s else z+.16)*k) for x,y,z in ARM[arm]]; Q=crom(P,3); tube(m,Q,[(.019 if i<6 else .016)*k for i in range(len(Q))],6); x,y,z=P[-1]; cand(x,y,z+.05,m) if cand else candle(x,y,z+.05,m,sh,.10*k,.20*k,.23*k,.30*k,18)
def reg_light(X,src,sh='p1_bulb_red',col=(1,.62,.42),n=2,e=30,**k):
    pc('wl_'+X,.95,.5,1.,body=(),light=[(s*.38,.25 if s else .34,.36,e,col,.06) for s in((-1,1) if n==2 else (-1,0,1))],src=src,zc=0.)(lambda:light2(n=n,sh=sh,**k)); pc('bl_'+X,.95,.5,1.,body=(),light=[(s*.32,.21,.31,e*.8,col,.06) for s in((-1,1) if n==2 else (-1,0,1))],src=src,zc=0.)(lambda:light2(n=n,sh=sh,**{**k,'k':.84}))
GO=dict(m='p2_gilt',o='p2_orn_g'); reg_light('ad','Titanic B-51, photograph',**GO,plate=(('crest',.27,.34,.030),('pat',.135,.13,.034)),arm='S',sh='p1_bulb_red',extra=torch); reg_light('ir',SB+'Fig. 101',n=3,e=22,col=(1,.78,.52),**GO,plate=(('pend',-.10,.24,.022),('cart',.12,.30,.030)),arm='U',cand=lambda x,y,z,m:flame(x,y,z,m,.40))
reg_light('l6s',SB+'Fig. 95',**GO,plate=(('hk',-.30,.11,.020),('crest',.26,.46,.026),('pat',.02,.17,.032)),arm='U'); reg_light('ep',SB+'Fig. 97',m='ff_brass',o='p2_orn_g',plate=(('hk',-.22,.10,.020),('anth',.13,.24,.030)),arm='S',sh='p2_bulb_green'); reg_light('epm','photograph of Olympic, Belfast H1590',**GO,plate=(('hk',-.22,.10,.020),('anth',.13,.24,.030)),arm='C',sh='p2_bulb_blue')
reg_light('ge',SB+'Figs. 98 and 103',m='ff_brass',o='p2_orn_g',plate=(('cart',.05,.42,.034),('tip',.38,.17,.030)),arm='U'); reg_light('l4',SB+'Fig. 96',**GO,plate=(('pend',-.24,.17,.020),('cart',.16,.34,.034)),arm='C'); reg_light('l5',SB+'Fig. 104',n=3,e=22,**GO,plate=(('pend',-.18,.18,.020),('roc',.24,.42,.030)),arm='C',sh='p2_bulb_rose'); reg_light('re','Olympic C 55, photograph',n=3,e=22,col=(1,.78,.52),**GO,plate=(('pend',-.12,.24,.022),('cart',.14,.32,.034)),arm='C',cand=lambda x,y,z,m:flame(x,y,z,m,.36))
def lamp2(X,src,f,r=.55): pc('lamp_'+X,2*r+.1,2*r+.1,0,body=(),light=[(0,0,-.36,380,(1,.84,.64),.30)],src=src,ceiling=True,far_=lambda:lathe('p1_bulb',[(.54,-.10),(.40,-.42),(0,-.55)],(0,0,0),8))(f)
def opalbowl(rm='p2_gilt'):
    """opal bowl in a gilt rim hung with bell flowers (B-51)"""
    lathe(rm,[(0,-.05),(.20,-.05),(.24,-.03),(.24,0)],(0,0,0),18); lathe(rm,[(.56,-.22),(.60,-.215),(.615,-.25),(.60,-.30),(.57,-.31),(.545,-.29),(.56,-.22)],(0,0,0),30); [tube(rm,[(cos(a)*.20,sin(a)*.20,-.04),(cos(a)*.56,sin(a)*.56,-.24)],.013,4) for a in np.arange(3)*2.094]; pr=[(.555,-.28),(.53,-.40),(.44,-.52),(.28,-.61),(0,-.645)]; lathe('p1_bulb_opal',pr,(0,0,0),28)
    for i in range(6): a0=i*pi/3; [orn_('p2_orn_g',(lambda u,v,d,a=a0+pi/6:(cos(a+u/.60)*(.60+d),sin(a+u/.60)*(.60+d),v)),0.,-.36,'swag',.60,d=.014)]
lamp2('ad','Titanic B-51, photograph',opalbowl) if DECK=='B' else lamp2('ad',SB+'Fig. 102',lambda:bowl('p2_gilt','p2_gilt',.52,.36))
for X_,s_ in(('ir',SB+'Fig. 101'),('l6s',SB+'Fig. 95'),('ep',SB+'Fig. 97'),('ge',SB+'Figs. 98, 103'),('l5','as in the other rooms of Olympic'),('l4','as in the other rooms of Olympic'),('epm','as in the other rooms of Olympic')): lamp2(X_,s_,lambda m='ff_brass' if X_ in('ep','ge') else 'p2_gilt':bowl(m,m))
def beadbowl():
    """bowl of crystal beads in a gilt ring (Olympic C 55)"""
    bowl('p2_gilt','p2_gilt',.62,.50); [tube('p1_bulb_cut',crom([(cos(a)*.24,sin(a)*.24,-.04),(cos(a)*.46,sin(a)*.46,-.16),(cos(a)*.63,sin(a)*.63,-.12)],3),.018,4) for a in np.arange(24)*pi/12]
lamp2('re','Olympic C 55, photograph',beadbowl,.62)
# ================ windows. The place in the plan is the middle of the sill
def geo_w(X):      # half width of the opening, sill, head
    return (.98,3.30,6.72) if DECK=='B' and X in('ad','ir','l6s','ep') else (.875,3.8,6.72) if DECK=='B' else (.71,4.585,6.415)
def win2(X,cl,box_=None,tz=None,z0=None,trim=None,tb='tie',ov=.20,amp=.050,seed=11,nf=4,full=1.9,Y=.30,rod=False,top_=.36,close=.27):
    """two curtains, drawn back by a band at height tz (none: they hang straight), to z0; box_(hw,Y,z1) draws what covers their heads"""
    hw,zs,zt=geo_w(X); hw=hw+ov; z1=zt+top_; z0=zs-.75 if z0 is None else z0
    with moved(shift(0,0,-zs)):
        box_ and box_(hw,Y,z1); rod and (tube('p2_gilt',[(-hw-.06,.16,z1-.05),(hw+.06,.16,z1-.05)],.022,7),[ball('p2_gilt',(s*(hw+.09),.16,z1-.05),.042,None,6,8) for s in(-1,1)])
        for s in(-1,1): Q=[(s*(hw-.02),.14),(s*(hw-.02-close*hw*2*(1. if tz else .62)),.165)]; Q=Q if s>0 else Q[::-1]; drape(cl,Q,z1-.05,z0,nf,amp,tz,(s*(hw-.12),.16) if tz else None,full,.05,.20,.34,seed=seed+s,sub=5,trim=trim); tz and band((s*(hw-.12),.165),tz+.04,.125,.105,(s*.03,-.03),n=12,h=.13,row=tb)
def curt2(X,src,f): pc('curt_'+X,2.5,.36,3.7,body=(),src=src,zc=1.2)(f)
def boxhead(m,t,o=None,part='band',h=.52,arch=0.,w=1.30):
    """pelmet box of wood with a small cornice; arch: how far its lower edge rises in the middle; an ornament on its face"""
    def f(hw,Y,z1):
        w_=hw+.07; P=[(-w_,z1-h),(w_,z1-h)] if not arch else [(-w_,z1-h),(-w_+.10,z1-h)]+[(x,z1-h+arch*(1-(x/(w_-.10))**2)) for x in np.linspace(-w_+.10,w_-.10,9)]+[(w_-.10,z1-h),(w_,z1-h)]; brd(m,FR(Y),P+[(w_,z1),(-w_,z1)],-.03,.0,back=False); [box(m,s*(w_-.03),s*w_,0,Y,z1-h,z1,skip='-y') for s in(-1,1)]
        C=[(-.03,-.02),(0,-.02),(.006,.02),(.040,.05),(.046,.085),(.070,.09),(.070,.12),(-.03,.12)]; sweep(m,[(x,y,z1-.03) for x,y in((w_,0.),(w_,Y),(-w_,Y),(-w_,0.))],C,caps=False); rect(m,TP(z1+.09),-w_-.06,w_+.06,0,Y+.06); o and orn_(o,FR(Y),0,z1-h/2-.03,part,min(w,2*w_-.2),d=.008); t and Y_().run(t,FR(Y),-w_,w_,[(.002,z1-h+.01),(.014,z1-h+.045)],'bead') if t and not arch else None
    return f
def softhead(cl,row='bull',h=.62,sc=5):
    """gathered pelmet with a scalloped edge, fringe and tassels (Fig. 96)"""
    def f(hw,Y,z1):
        w=hw+.05; n=sc; U=np.linspace(-w,w,n*8+1); zb=lambda u:z1-h-.13*abs(math.sin((u+w)/(2*w)*n*pi)); G=[[(u,Y+.02+.022*math.sin((u+w)/(2*w)*n*8*pi)*(.4+.6*t),z1-t*(z1-zb(u))) for t in(0,.25,.6,1)] for u in U]; grid(cl,G,[[(u*1.4,z1-t*h) for t in(0,.25,.6,1)] for u in U],flip=True); tape(row,[(u,Y+.05,zb(u)+.02) for u in U[::2]],(0,0,-1),h=.13)
        for s in(-1,1): grid(cl,[[(s*w,y,z1),(s*w,y,z1-h-.02)] for y in(0.,Y+.02)],[[(y,0),(y,h)] for y in(0.,Y)],flip=s<0)
        for i in range(1,n): u=-w+2*w*i/n; lathe('ff_gimp_gold',[(0,.04),(.030,.02),(.034,-.02),(.022,-.05),(.034,-.17),(0,-.17)],(u,Y+.07,z1-h),7)
        sweep('p2_gilt',[(x,y,z1) for x,y in((w+.02,0.),(w+.02,Y+.03),(-w-.02,Y+.03),(-w-.02,0.))],[(0,-.03),(.03,-.02),(.036,.02),(0,.03)],caps=False)
    return f
def leafhead(hw,Y,z1):
    """the low white pelmet of B-51: a box with a row of upright leaves under a plain cornice"""
    m,t='p2_white_v','p2_white_t'; w=hw-.02; h=.36; G=[[(x,y,0.) for x,y in((w,0.),(w,Y),(-w,Y),(-w,0.))]][0]; sweep(m,G,[(0,z1-h),(.012,z1-h+.005),(.016,z1-h+.03),(.006,z1-h+.05)],caps=False); sweep(m,G,[(.018,z1-.105),(.045,z1-.085),(.062,z1-.05),(.066,z1-.045),(.066,z1),(0,z1+.004)],caps=False); [Y_().run(t,F_,0,L_,[(.006,z1-h+.05),(.018,z1-.105)],'leaf') for F_,L_ in((lambda u,v,d:(w-u,Y+d,v),2*w),(lambda u,v,d:(w+d,u,v),Y),(lambda u,v,d:(-w-d,Y-u,v),Y))]; rect(m,TP(z1),-w-.066,w+.066,0,Y+.066); rect(m,lambda u,v,d:(u,v,z1-h-d),-w,w,0,Y)
curt2('ad','Titanic B-51, photograph' if DECK=='B' else SB+'Fig. 102',lambda:win2('ad','p2_ad_curt',leafhead,4.72,3.62,'gimp',top_=.06,ov=.17,close=.42) if DECK=='B' else win2('ad','p2_adb_curt',boxhead('p2_white_v','p2_white_t','p2_orn_w','swag',.40,w=.80),4.75,3.95,'gimp'))
curt2('ir',SB+'Fig. 101',lambda:win2('ir','p2_ir_curt',None,4.85,3.35,'tass',rod=True,top_=.16,ov=.10,close=.40,nf=5)); curt2('l6s',SB+'Fig. 95',lambda:win2('l6s','p2_l6s_curt',boxhead('p2_white_v',None,'p2_orn_g','crest',.44,.14,1.15),4.75,2.70,'tass')); curt2('ep',SB+'Fig. 97',lambda:win2('ep','p2_ep_curt',boxhead('p2_white_v','p2_gilt_t','p2_orn_g','band',.52,w=1.6),5.35,2.45,'gimp',ov=.24,close=.36,nf=5))
curt2('epm','photograph of Olympic, Belfast H1592: white arched board, the curtains drawn from its middle to the sides',lambda:win2('epm','p2_epm_curt',boxhead('p2_white_v',None,None,h=.46,arch=.26),4.80,3.95,'gimp',close=.47,ov=.16,nf=5)); curt2('ge',SB+('Fig. 98' if GEB else 'Fig. 103'),lambda:win2('ge','p2_ge_curt' if GEB else 'p2_geb_curt',boxhead(WM['ge'][1],None,WM['ge'][3],'shell',.50,.18,.46),None,2.75 if GEB else 3.6,'gimp',amp=.045))
curt2('l4',SB+'Fig. 96',lambda:win2('l4','p2_l4_curt',softhead('p2_l4_curt'),None,2.55 if DECK=='B' else 3.4,'gimp',ov=.24)); curt2('l5',SB+'Fig. 104',lambda:win2('l5','p2_l5_curt',boxhead('p2_grey_v',None,'p2_orn_y','roc',.42,.16,.80),4.75 if DECK=='B' else 5.05,3.35 if DECK=='B' else 4.1,'tass',close=.36)); curt2('l6o','a guess after B-58',lambda:win2('l6o','p2_l6o_curt',boxhead('p1_oak',None,'p2_orn_o','swag',.42,.10,.8),4.75 if DECK=='B' else 5.05,3.1 if DECK=='B' else 4.0,'gimp'))
curt2('re','Olympic C 55, photograph',lambda:win2('re','p2_re_curt',lambda hw,Y,z1:(headcloth('p2_re_curt','bull',.12,.56)(hw,Y,z1),orn_('p2_orn_g',FR(Y+.02),0,z1-.30,'crest',1.05,d=.010)),4.95,3.55,'tass'))
# ================ what the photographs ask for beyond the joiner's common stock: beds, chairs, settees, mantelpieces, sideboards
import furn_first as _1
for k_,c_,r_ in(('d',(.118,.040,.015),.30),): mat('p2_orn_'+k_,tex=f'p2_orn_{k_}.png',nrm='p2_orn_n.png',ns=1.,rough=r_,alpha=True,two=True,bakecol=c_,web=dict(k='varnish',cut=2.2))
mat('p2_b51',tex='p2_b51.png',nrm='p2_b51_n.png',ns=1.,rough=.32,metal=.9,alpha=True,two=True,bakecol=(.45,.27,.07),web=dict(k='metal',cut=2.2)); mat('p2_b51w',tex='p2_b51.png',nrm='p2_b51_n.png',ns=1.,rough=.42,alpha=True,two=True,bakecol=(.78,.76,.70),web=dict(k='enamel',cut=2.2)); B5=dict(grif=(6,6,506,586),urn=(518,6,1018,366),plaq=(518,376,1018,752))      # griffin of the looking glass, urn between two scrolls over the window: parts of p2_b51.png
mat('p2_tabl',tex='p2_tabl.jpg',nrm='p2_tabl_n.png',ns=1.,rough=.60,two=True,bakecol=(.788,.751,.659),web=dict(k='linen',sharp=80,cut=1.6)); cloth2('p2_ad_cush','ad_cush',(.330,.254,.115),'p1_nap_n.png',.42,'linen',.5,env=1.1); REPS['p2_ad_cush']=(8/12,8/12); mat('p2_aub',tex='p2_aub.jpg',nrm='p1_nap_n.png',ns=.5,rough=.92,bakecol=(.366,.285,.161),web=dict(k='cloth',sharp=80,cut=1.5))
mat('p2_ge_cov',tex='p2_ge_cov.jpg',nrm='p2_ge_cov_n.png',ns=1.,rough=.86,two=True,bakecol=(.749,.663,.488),web=dict(k='linen',sharp=80,cut=1.6)); mat('p2_ge_net',tex='p2_ge_net.jpg',nrm='p2_ge_net_n.png',ns=1.,rough=.86,two=True,bakecol=(.736,.637,.438),web=dict(k='linen',sharp=80,cut=1.6)); REPS['p2_ge_net']=(1.,1.)
_s=lambda w,c,p,line=None,leg='sq':dict(w=w,line=line,met='ff_brass',han='ring',leg=leg,cloth=c,rep=1.,pipe=p,marb='ff_marb',gimp='ff_gimp_gold')
S.update(ad=_s('p1_mahog' if DECK=='B' else 'ff_white','p2_ad_uph','ff_gimp_gold','ff_line'),l6s=_s('p1_mahog','p2_l6s_uph','ff_gimp_cream',None,'flute'),l4=_s('p2_oakl','p2_l4_uph','ff_gimp_wine'),re=_s('p1_mahog','p2_re_uph','ff_gimp_gold'),ep=_s('p1_mahog','p2_ep_uph','ff_gimp_green'),epm=_s('p1_mahog','p2_epm_uph','ff_gimp_gold'),ge=_s('p2_dark','p2_ge_uph','ff_gimp_gold'))
def disc(m,F,u,v,prof,n=10,el=1.): grid(m,[[F(u+cos(a)*r,v+sin(a)*r*el,d) for r,d in prof] for a in np.linspace(0,2*pi,n+1)],[[(.1*r,.02*k) for r,_ in prof] for k in range(n+1)])
# ---- B-51: chairs with shield backs
def shield(F,k=1.,top_=3.05,bot=1.45,m='p1_mahog'):
    """back in the shape of a shield: a rounded frame with a waved crest, five ribs that spread from a waist with two small scrolls, a fluted foot"""
    h=top_-bot; f=lambda P:[(u*k,bot+(v-1.45)*h/1.60) for u,v in P]; side=[(0,1.45),(.17,1.475),(.33,1.55),(.47,1.68),(.572,1.87),(.632,2.12),(.660,2.42),(.668,2.68),(.676,2.86)]; sec=[(-.040,-.030),(.040,-.030),(.046,.002),(.030,.030),(0,.037),(-.030,.030),(-.046,.002),(-.040,-.030)]
    lo=[tuple(p) for p in crom(f([(-u,v) for u,v in side[:0:-1]]+side),2)]; cr=f([(.700,2.872),(.56,2.842),(.42,2.862),(.28,2.935),(.13,3.025),(0,3.05)]); cr=[tuple(p) for p in crom(cr+[(-u,v) for u,v in cr[-2::-1]],2)]; bend(m,F,lo,sec,caps=False); bend(m,F,cr,[(a*1.25,d*1.15) for a,d in sec],caps=True)
    zc=lambda u:float(np.interp(abs(u),[p[0] for p in cr[:len(cr)//2+1][::-1]],[p[1] for p in cr[:len(cr)//2+1][::-1]]))
    for j in range(-2,3): e=j*.158*k; P=f([(j*.036,2.12),(j*.046,2.32),(j*.080,2.58),(j*.128,2.78)])+[(e,zc(e)-.02)]; bend(m,F,crom(P,2),[(-.027,-.014),(.027,-.014),(.027,.010),(.012,.021),(-.012,.021),(-.027,.010),(-.027,-.014)],w=(.78,.85,1.,1.12,1.42),caps=False)
    q=f([(-.10,2.03),(.10,2.03),(.15,2.07),(.205,2.075),(.215,2.13),(.165,2.165),(.10,2.16),(-.10,2.16),(-.165,2.165),(-.215,2.13),(-.205,2.075),(-.15,2.07)]); brd(m,F,q,-.018,.026); [disc(m,F,*f([(s*.175,2.118)])[0],[(.040,.026),(.034,.040),(.016,.034),(0,.044)],8) for s in(-1,1)]; patera(m,F,*f([(0,2.10)])[0],.045,.026,6,.016)
    [bend(m,F,f([(j*.052,1.50),(j*.048,1.66),(j*.034,1.86),(j*.036,2.05)]),[(-.026,-.014),(.026,-.014),(.026,.010),(.010,.020),(-.010,.020),(-.026,.010),(-.026,-.014)],w=(1.05,.98,.72,.75),caps=False) for j in range(-1,2)]
def seat2(E,cy,c,z0=1.08,h=.27,dome=.11,m='p1_mahog'): seat_l6(E,cy,z0,h,dome,c,c,'ff_gimp_gold',.03,m)
def chair_sh(arm=False,c='p2_ad_uph'):
    m='p1_mahog'; k=1.07 if arm else .98; D=1.66 if arm else 1.52; h=.80 if arm else .69; hb=.60 if arm else .555
    E=[(hb,.17),(h,D-.24),(h-.02,D-.10),(h*.52,D-.02),(0,D),(-h*.52,D-.02),(-h+.02,D-.10),(-h,D-.24),(-hb,.17)]; seat2(E,.92,c); F=BP(.185,1.45,.125); shield(F,k); x=.640*k
    for s in(-1,1):
        loft(m,[(s*(x-.03),.025,0,.044,.048),(s*(x-.045),.135,.60,.050,.056),(s*(x-.055),.200,1.08,.054,.060),(s*(x-.045),.195,1.45,.050,.048),(s*(x-.02),.150,1.80,.042,.036),(s*(x-.005),.108,2.12,.034,.028)]); leg6(m,s*(h-.045),D-.125,1.12,.066,.044,False)
        if arm: tube(m,crom([(s*(x+.01),.115,2.12),(s*(x+.055),.32,2.135),(s*(x+.125),.62,2.125),(s*(x+.165),.92,2.105),(s*(x+.165),1.10,2.07),(s*(x+.160),1.165,1.98),(s*(x+.140),1.215,1.82),(s*(x+.110),1.34,1.62),(s*(x+.100),1.49,1.46),(s*(x+.105),1.545,1.30)],2),[.030,.031,.032,.033,.034,.036,.038,.042,.048,.046,.042,.038,.036,.036,.037,.038,.041,.044,.047],7); disc(m,TP(2.125),s*(x+.165),1.06,[(.058,-.02),(.060,.006),(.03,.018),(0,.020)],9)
def tab_cloth(r=1.5,cy=1.5,z=2.42,half_=2.18,m='p2_tabl',n=96):
    """a square damask cloth over a round table: short in the middle of the sides, long at the four corners, where it falls in folds. The picture is one quarter of the cloth"""
    t=np.linspace(0,2*pi,n+1); e=np.array([min(half_/max(1e-6,abs(cos(a))),half_/max(1e-6,abs(sin(a)))) for a in t]); fa=e-r; uv=lambda q,a:(min(1.,abs(q*cos(a))/half_)*.998+.001,min(1.,abs(q*sin(a))/half_)*.998+.001); lv=[(0,0.,0.),(.45,0.,0.),(.82,0.,0.),(.985,0.,0.),(1.012,.020,.03)]; G=[];U=[]
    for a,f in zip(t,fa):
        d=abs(((a+pi/4)%(pi/2))-pi/4)      # distance from the middle of a side: 0 there, 45 degrees at a corner
        g=[(k*r*cos(a),cy+k*r*sin(a),z+.012-(dz if k>1 else 0)) for k,dz,_ in lv]; u=[uv(min(k,1.)*r,a) for k,*_ in lv]
        for q in(.16,.42,.72,1.):
            w=q**1.2*(.030+.105*min(1.,d/.62)); rr=r*1.014+w*(.55+.45*cos(4*a*3+.35*sin(5*a)))*(.35+.65*min(1.,f/.9)); g.append((rr*cos(a),cy+rr*sin(a),z-.010-f*q*.985)); u.append(uv(r+f*q,a))
        G.append(g); U.append(u)
    grid(m,G,U)
if DECK=='B':
    pc('chair_ad',1.5,1.56,3.1,src='Titanic B-51, photograph',zc=1.6,far_=far_chair('ad',1.42,1.52,3.05))(lambda:chair_sh()); pc('chairarm_ad',1.75,1.70,3.1,src='Titanic B-51, photograph',zc=1.6,far_=far_chair('ad',1.66,1.66,3.05,True))(lambda:chair_sh(True))
    q_=dict(LIB['tabround_ad']); f0_,f1_=q_['fn'],q_['far']; q_.update(fn=lambda:(f0_(),tab_cloth()),far=lambda:(f1_(),lathe('p2_tabl',[(0,2.44),(1.5,2.44),(1.54,1.5)],(0,1.5,0),12)),src='Titanic B-51, photograph: the white cloth; the table under it made up'); LIB['tabround_ad']=q_
# ---- settees
def arm_open(q,w,D,X,post=True,panel=True,z=2.13):
    """arm of a framed settee: a flat rail that comes down from the back, a small stuffed pad on it, a turned post in front, a stuffed panel let in below"""
    m=S[X]['w']; c=S[X]['cloth']; x=q*(w+.035); y1=D-.14; rail3(m,crom([(x,.29,z+.36),(x,.55,z+.14),(x,.95,z+.03),(x,1.45,z),(x,y1,z)],3),(.085,.10,.11,.115),(.10,.08,.07,.07)); pil(c,x,1.02,z+.050,.15,.66,.13,n=(5,6),rep=1.)
    turned(m,x,y1,[(.058,1.0),(.060,1.38),(.034,1.42),(.054,1.54),(.032,1.62),(.050,1.88),(.030,1.95),(.056,2.0),(.056,z-.03)],9) if post else loft(m,[(x,y1,z-.03,.048,.048),(x,y1-.05,1.62,.036,.036),(x,y1+.02,1.10,.056,.056)]); lathe(m,[(.068,z-.035),(.076,z+.02),(.058,z+.045),(.066,z+.07),(.058,z+.115),(0,z+.135)],(x,y1,0),9)
    if panel: box(m,x-.032,x+.032,1.42,1.48,1.14,z,skip='-z,+z'); box(m,x-.028,x+.028,.30,1.42,1.90,1.95,skip='-y,+y,-z'); [padded(c,SX(x,k),[(.30,1.36),(1.42,1.36),(1.42,1.90),(.30,1.90)][::k],1.,(0,.3),.010,.045) for k in(-1,1)]
def rail_cloth(X,W,D,row='gimp',z=.94,frm=None,h=None):
    """seat rail covered with the cloth, a braid or a fringe along its lower edge"""
    c=S[X]['cloth']; P=three(-W/2+.09,W/2-.09,D-.05,.08); s=cum(P); N=offs(P); grid(c,[[(x+n[0]*d,y+n[1]*d,q) for q,d in((z,0),(1.05,.012),(1.17,.004))] for (x,y),n in zip(P,N)],[[(l,q) for q in(z,1.05,1.17)] for l in s]); tape(row,[(x+n[0]*.008,y+n[1]*.008,z+(.05 if row=='gimp' else .035)) for (x,y),n in zip(P,N)],(0,0,-1),h=h); rect(S[X]['w'],BK(.08),-W/2+.1,W/2-.1,z,1.16)
def lace_back(hw,tf,k=.12,l=3.3,z1=2.15):
    """a runner of white lace over the back of a settee"""
    F=BP(.40,1.36,k); U=np.linspace(-hw,hw,21); g=lambda u:[F(u,tf(u)-.10,-.055),F(u,tf(u)+.030,-.045),F(u,tf(u)+.052,.010),F(u,tf(u)+.025,.062),F(u,tf(u)-.10,.092),F(u,tf(u)-.30,.150),F(u,tf(u)-.50,.160),F(u,z1+.02*sin(u*7),.158)]; s=cum(g(0.)); grid('p1_lace',[g(u) for u in U],[[((s[-1]-q)/l+.002,(u+hw)/(2*hw)*.996+.002) for q in s] for u in U])
def legs_(X,W,D,z=.96,k='sq6',xs=None):
    m=S[X]['w']
    for x in xs or(-W/2+.17,0.,W/2-.17):
        if k=='sq6': leg6(m,x,D-.14,z+.02,.064,.042,False)
        elif k=='flute': turned(m,x,D-.14,[(0,0),(.028,0),(.040,.06),(.034,.10),(.046,.14),(.066,z-.24)],14,reeds(7,.86)); turned(m,x,D-.14,[(.066,z-.24),(.082,z-.215),(.060,z-.18),(.074,z-.15),(.060,z-.12)],9); box(m,x-.068,x+.068,D-.208,D-.072,z-.12,1.0,skip='-z,+z')
        else: turned(m,x,D-.14,[(0,0),(.050,0),(.066,.05),(.050,.10),(.040,.15),(.052,.24),(.088,.50),(.092,.58),(.054,.66),(.078,.70),(.056,.75)],9); box(m,x-.078,x+.078,D-.218,D-.062,.75,1.0,skip='-z,+z')
    [taper(m,x,.15,.98,.055,.042) for x in(-W/2+.17,W/2-.17)]
def settee_ad():
    X='ad'; W,D=5.20,2.20; tf=lambda a:2.84; sofa2(X,W,D,2.9,tf,[(-.045,-.040),(-.050,.026),(-.02,.044),(.030,.040),(.046,.020),(.040,-.040)],n=8,arm=lambda X,q,w,D:arm_open(q,w,D,X),rail=lambda X,W,D:rail_cloth(X,W,D),feet=lambda X,W,D:legs_(X,W,D)); lace_back(1.95,lambda u:2.84); plump('p2_ad_cush','ff_gimp_gold',1.54,1.40,.50,(-1.52,.72,1.44),19,-11,5,seed=4); plump('p2_ad_uph','ff_gimp_gold',1.28,1.22,.46,(1.76,.74,1.44),21,14,-5,seed=6)
pc('settee_ad',5.35,2.25,2.95,src='Titanic B-51, photograph' if DECK=='B' else 'after the photograph of Titanic B-51',zc=1.4,far_=far_sofa2('ad',5.14,2.20,lambda a:2.84,.96,'open',(-2.40,0.,2.40)))(settee_ad)
def settee_l6s(): X='l6s'; W,D=4.36,2.16; sofa2(X,W,D,3.1,lambda a:3.02,[(-.050,-.040),(-.055,.020),(-.030,.046),(.0,.030),(.030,.046),(.050,.018),(.045,-.040)],n=8,arm=lambda X,q,w,D:arm_open(q,w,D,X,True,False,2.18),rail=lambda X,W,D:(rail_cloth(X,W,D,z=1.0),sweep('p1_mahog',[(x,y,0.) for x,y in three(-W/2+.08,W/2-.08,D-.045,.08)],[(-.02,.90),(.012,.905),(.020,.94),(.006,.97),(.014,1.0),(0,1.03)],caps=False)),feet=lambda X,W,D:legs_(X,W,D,.94,'flute'))
pc('settee_l6s',4.5,2.2,3.1,src=SB+'Fig. 95 (B 38)',zc=1.5,far_=far_sofa2('l6s',4.3,2.16,lambda a:3.02,.96,'open',(-1.98,0.,1.98)))(settee_l6s)
def arm_scroll(q,w,D,X,z=2.12):
    """open wooden arm that runs forward in a wave and rolls over at its end, on a support bent like an S (Fig. 96)"""
    m=S[X]['w']; x=q*(w+.03); F=SX(x,q); y1=D-.50; v=volute(y1,z-.13,.165,.045,1,1.75,11); P=[tuple(p) for p in crom([(.27,z+.36),(.52,z+.15),(.86,z+.035),(1.22,z+.075),(y1-.02,z+.045)],3)]+v[1:]; bend(m,F,P,[(-.045,-.055),(.030,-.062),(.045,-.030),(.045,.030),(.030,.062),(-.045,.055),(-.045,-.055)],w=(.85,1.,1.05,1.,.9,.55),caps=True); disc(m,F,y1,z-.13,[(.062,.050),(.052,.075),(0,.086)],9); disc(m,SX(x,-q),y1,z-.13,[(.062,.050),(.052,.075),(0,.086)],9)
    bend(m,F,crom([(y1+.10,z-.28),(y1-.02,z-.44),(y1-.10,z-.62),(y1+.02,z-.80),(y1+.25,1.12)],3),[(-.045,-.050),(.045,-.050),(.050,0),(.045,.050),(-.045,.050),(-.050,0),(-.045,-.050)],w=(.8,1.,.85,1.,1.25),caps=False)
def settee_l4():
    X='l4'; W,D=4.36,2.16; tf=lambda a:2.90+.15*cos(a*pi/2)**2-.05*(abs(a)>.98); sofa2(X,W,D,3.1,tf,[(-.03,-.05),(-.045,.0),(-.03,.05),(.03,.05),(.045,.0),(.03,-.05)],n=14,arm=lambda X,q,w,D:arm_scroll(q,w,D,X),rail=lambda X,W,D:rail_cloth(X,W,D,'bull',.98,h=.17),feet=lambda X,W,D:legs_(X,W,D,.96,'bal'),frame=False); w=W/2-.14; F=BP(.40,1.36,.12); tube('p2_l4_uph',[F(a*w,tf(a)-.035,-.0) for a in np.linspace(-1,1,17)],.062,7); tape('gimp',[F(a*w,1.34,.03) for a in(1,-1)],(0,0,-1))
pc('settee_l4',4.5,2.2,3.15,src=SB+'Fig. 96 (C 56)',zc=1.5,far_=far_sofa2('l4',4.3,2.16,lambda a:2.92,.90,'open',(-1.98,0.,1.98)))(settee_l4)
def settee_re():
    X='re'; W,D=4.40,2.20; tf=lambda a:2.80+.17*abs(cos(1.5*pi*a))**.75; w=W/2-.14; F=BP(.40,1.36,.12); sofa2(X,W,D,3.0,tf,None,n=26,arm=_1.armo_wht,rail=lambda X,W,D:rail_cloth(X,W,D,'gimp',1.02),feet=_1.feet_oak,frame=False); a_=np.linspace(-1,1,31); tube('p2_re_uph',[F(a*w,tf(a)-.04,-.01) for a in a_],.070,7); [tube('ff_gimp_gold',[F(s*w/3,z,.10*sin((z-1.4)/1.4*pi)+.03) for z in np.linspace(1.42,2.74,6)],.012,3,cap=False) for s in(-1,1)]; apron('p1_mahog',FR(D-.055),[(-W/2+.12,.93),(-1.2,.98),(-.5,.96),(0,.90),(.5,.96),(1.2,.98),(W/2-.12,.93)],1.04); orn_('p2_orn_g',FR(D-.05),0,.985,'crest',.60,d=.006)
pc('settee_re',4.5,2.25,3.05,src='Olympic C 55, photograph Belfast H1591',zc=1.5,far_=far_sofa2('re',4.36,2.18,lambda a:2.80+.17*abs(cos(1.5*pi*a)),.96,'full',(-2.0,0.,2.0)))(settee_re)
# ---- mantelpieces. All keep to the ground of fire_f: 5 ft wide, 1.3 ft deep with the fender
def hearth(d0=.50,hw=1.55,zt=2.92,sl=.62,slip='ff_marb',st='ff_grate',arch=.0,fen='ff_brass',bars=4):
    """inside a mantel: marble slips, a metal frame, a coal basket with an electric fire, a low fender on the hearth stone"""
    hi=hw-sl; zi=zt-sl*.62; F=FR(d0); g=FR(d0+.02); sc=(1.6,1.6); [rect(slip,F,*sorted((s*hw,s*hi)),0,zt,sc=sc) for s in(-1,1)]
    if arch:      # opening with a round head in the slip
        t=np.linspace(pi,0,11); A=[(hi*cos(a),zi-arch+arch*sin(a)) for a in t]; [quad(slip,[F(*p,0),F(*q,0),F(q[0],zt,0),F(p[0],zt,0)],[(p[0]/1.6,p[1]/1.6),(q[0]/1.6,q[1]/1.6),(q[0]/1.6,zt/1.6),(p[0]/1.6,zt/1.6)]) for p,q in zip(A,A[1:])]; bend(st,F,[(-hi,0)]+A+[(hi,0)],[(.02,0),(0,.05),(-.05,.05),(-.09,.02),(-.10,-.05)],caps=False); [quad('ff_dark',[F(*p,-.02),F(*q,-.02),F(q[0]*.98,zi-arch-.2,-.02),F(p[0]*.98,zi-arch-.2,-.02)],[(0,0)]*4) for p,q in zip(A,A[1:])]; zi-=arch*.45
    else: rect(slip,F,-hi,hi,zi,zt,sc=sc); ring(st,F,R(-hi,hi,.0,zi),[(0,0),(.01,.05),(.05,.06),(.085,.03),(.10,.02)]); oring(g,-hi+.05,hi-.05,.0,zi-.05,.045,'pearl',.045,'ff_gband2')
    a=hi-.10; [rect('ff_dark',q,.10,d0,.0,zi) for q in(SX(-a,1),SX(a,-1))]; rect('ff_dark',FR(.10),-a,a,0,zi); rect('ff_dark',TP(.015),-a-.05,a+.05,.10,d0+.1); rect('ff_dark',TP(.60),-a,a,.10,d0+.06)
    B=lambda y,z:[(x,y+.09*(1-(x/a)**2),z) for x in np.linspace(-a,a,7)]; [tube(st,B(d0+.06,z),.020,4) for z in np.linspace(.70,1.10,bars)]; [lathe(st,[(.030,0),(.030,.56),(.048,.64),(.02,.74),(.034,.80),(0,.88)],(k*a,d0+.08,.42),6) for k in(-1,1)]; brd(st,FR(d0+.10),[(-a,.60),(-a,.20),(-a*.72,.12),(-a*.55,.26),(a*.55,.26),(a*.72,.12),(a,.20),(a,.60)],-.02,.012,back=False)
    r=np.random.default_rng(5); C_=[(-a*.84+a*1.68*(i+.5)/7+.03*r.standard_normal(),d0-.08+.05*r.random(),.68+.05*r.random(),.10) for i in range(7)]+[(-a*.76+a*1.52*(i+.5)/6+.03*r.standard_normal(),d0-.14+.06*r.random(),.81+.05*r.random(),.095) for i in range(6)]+[(-a*.55+a*1.1*(i+.5)/4,d0-.17+.05*r.random(),.94+.05*r.random(),.085) for i in range(4)]+[(-a*.70+a*1.4*(i+.5)/8,d0-.04,.74+.10*r.random(),.045) for i in range(8)]
    for i,(x,y,z,k) in enumerate(C_):
        j=1+.45*(r.random((6,3))-.5); w=r.random()*6.3; c_,s_=cos(w),sin(w); V=np.array([(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(.2,.1,.85),(0,-.1,-.8)])*j*k; add('ff_fire' if i>16 else 'ff_coal',[(x+c_*a_-s_*b_,y+s_*a_+c_*b_,z+d_) for a_,b_,d_ in V],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)],[[(0,0)]*3]*8)
    rect('ff_fire',FR(d0-.14),-a*.76,a*.76,.66,.84); rect(slip,TP(.02),-1.98,1.98,d0,1.24,sc=sc); sweep(fen,[(2.02,.74,0),(2.02,1.26,0),(-2.02,1.26,0),(-2.02,.74,0)],[(-.02,0),(.0,0),(.0,.05),(-.012,.07),(-.012,.24),(.015,.27),(.0,.30),(-.03,.30)])
def mantel(X,m,t,o,H=4.05,hw=1.55,zt=2.92,jw=.60,row='egg',arch=None,frz='band',fw=2.2,jo='hk',jh=1.7,sh=None):
    """frame of a mantelpiece: jambs with a drop, a frieze with an ornament, a carved moulding round the opening, a shelf"""
    Y=Y_(); w=hw+jw; F=FR(.62); z1=H-.22; rect(m,F,-w,w,zt if not arch else zt+.0,z1); [(rect(m,F,*sorted((k*w,k*hw)),0,zt,turn=True),rect(m,SX(k*w,k),0,.62,0,z1,turn=True),rect(m,SX(k*hw,-k),.40,.62,0,zt,turn=True)) for k in(-1,1)]; rect(m,lambda u,v,d:(u,v,zt-d),-hw,hw,.40,.62)
    if arch:
        tt=np.linspace(0,pi,13); ax,az=arch; A=[(hw,zt-az)]+[(hw-ax+ax*cos(a),zt-az+az*sin(a)) for a in np.linspace(0,pi/2,7)[1:]]; A=[(hw,0)]+A; L=A+[(-u,v) for u,v in A[::-1]]; [quad(m,[F(*q,0),F(*p,0),F(p[0],zt+.001,0),F(q[0],zt+.001,0)],[(q[0]/4,q[1]/2),(p[0]/4,p[1]/2),(p[0]/4,zt/2),(q[0]/4,zt/2)]) for p,q in zip(L[1:-2],L[2:-1]) if abs(p[0]-q[0])>1e-6]
    else: L=[(hw,0),(hw,zt),(-hw,zt),(-hw,0)]
    Y.mould(F,L,[(0,-.05,.0,.030,None),(0,.030,-.035,.045,None),(-.035,.045,-.125,.030,row),(-.125,.030,-.150,.034,None),(-.150,.034,-.165,.0,None)],t,m,False)
    [box(m,*sorted((k*(w+.03),k*(hw+.17))),.0,.66,0,.34,skip='-y,-z') for k in(-1,1)]; [orn_(o,F,k*(hw+jw/2+.07),z1-.30-jh/2,jo,h=jh,d=.012) for k in(-1,1)] if jo else 0; frz and orn_(o,F,0,(zt+.17+z1)/2+.02,frz,fw,d=.012)
    P=[(w,0),(w,.62),(-w,.62),(-w,0)]; prof=sh or [(0,z1-.02),(.03,z1),(.05,z1+.05),(.15,z1+.09),(.20,z1+.13),(.20,z1+.19),(.17,z1+.22)]; sweep(m,[(x,y,0.) for x,y in P],prof,caps=False); a=prof[-1][0]; rect(m,TP(prof[-1][1]),-w-a,w+a,0,.62+a); s=Y; s.run(t,FR(.62),-w-.05,w+.05,[(.052,z1+.050),(.145,z1+.088)],'leaf' if X!='l4' else 'egg'); return prof[-1][1]
def clock_wr(z,y=.40,m='p2_gilt',o='p2_orn_g'):      # small clock in a wreath with a ribbon on top (Fig. 95)
    F=FR(y); disc('p2_white_v',F,0,z+.34,[(.20,0),(.20,.05),(.17,.06)],16); poly('ff_dial',F,[(.170*cos(t),z+.34+.170*sin(t)) for t in np.arange(16)*pi/8],.062,uvf=lambda u,v:(u/.38+.5,(v-z-.34)/.38+.5)); ring(m,F,[(.215*cos(t),z+.34+.215*sin(t)) for t in np.arange(16)*pi/8],[(0,.0),(.0,.055),(.02,.075),(.045,.06)]); orn_(o,F,0,z+.62,'crest',.66,d=.03); [orn_(o,F,s*.33,z+.24,'lfr',.42,d=.01,flipu=s<0) for s in(-1,1)]; box(m,-.24,.24,y-.10,y+.09,z,z+.10,skip='-z')
def clock_br(z,y=.44,m='p2_dark',o='p2_orn_g'):      # bracket clock with a waisted dark case and gilt mounts (Fig. 96)
    F=FR(y+.10); w=[(.24,0),(.24,.08),(.19,.16),(.17,.36),(.20,.52),(.235,.66),(.21,.80),(.12,.90),(0,.93)]; brd(m,F,[(-a,z+b) for a,b in w[:1]]+[(a,z+b) for a,b in w[:-1]]+[(-a,z+b) for a,b in w[::-1]][:-1],-.24,0.); disc('p2_gilt',F,0,z+.60,[(.17,0),(.17,.03),(.14,.035)],16); poly('ff_dial',F,[(.140*cos(t),z+.60+.140*sin(t)) for t in np.arange(16)*pi/8],.036,uvf=lambda u,v:(u/.31+.5,(v-z-.60)/.31+.5)); orn_(o,F,0,z+.27,'pend',.17,d=.012); orn_(o,F,0,z+1.0,'shell',.24,d=-.04)
def glass(m,F,P,t=None,w=.10,row='leaf',v=None):      # looking glass in a carved frame, outline P
    Y=Y_(); Y.mould(F,P,[(0,0,0,.045,None),(0,.045,.020,.060,None),(.020,.060,.020+w,.045,row),(.020+w,.045,.035+w,.052,None),(.035+w,.052,.050+w,.020,None)],t or m,v or m); I=_1.inset(P,.048+w); poly('ff_mirror',F,I,.022)
mat('p2_brec',tex='p2_brec.jpg',rough=.14,bakecol=(.612,.479,.393),web=dict(k='stone',sharp=50)); metal('p2_steel',(.52,.51,.48),.24); metal('p2_bronze',(.16,.115,.065),.36)
def clock51(z,y=.40):
    """mahogany bracket clock of B-51: an arched head between two shoulders, a white dial in a brass ring, bracket feet"""
    m='p1_mahog'; F=FR(y+.16); A=[(-.33,.06),(.33,.06),(.33,.60),(.355,.62),(.355,.655),(.30,.665),(.25,.74),(.16,.83),(.07,.875),(0,.885),(-.07,.875),(-.16,.83),(-.25,.74),(-.30,.665),(-.355,.655),(-.355,.62),(-.33,.60)]; brd(m,F,[(u,z+v) for u,v in A],-.34,0.); [box(m,*sorted((k*.38,k*.20)),y-.19,y+.18,z,z+.062,skip='-z') for k in(-1,1)]; box(m,-.38,.38,y-.19,y+.18,z+.04,z+.08); sweep(m,[(x,q,0.) for x,q in((.33,y-.17),(.33,y+.16),(-.33,y+.16),(-.33,y-.17))],[(0,z+.08),(.030,z+.085),(.022,z+.11),(0,z+.125)],caps=False)
    disc('p2_brass2' if 'p2_brass2' in M else 'ff_brass',F,0,z+.47,[(.235,0),(.235,.022),(.215,.034),(.196,.020)],20); poly('ff_dial',F,[(.200*cos(t),z+.47+.200*sin(t)) for t in np.arange(20)*pi/10],.021,uvf=lambda u,v:(u/.445+.5,(v-z-.47)/.445+.5))
def coals(d0,zb):
    """the coal basket with its electric fire, coals up to zb"""
    r=np.random.default_rng(5); a=.60; C_=[(-a*.84+a*1.68*(i+.5)/7+.03*r.standard_normal(),d0-.08+.05*r.random(),zb-.26+.05*r.random(),.10) for i in range(7)]+[(-a*.76+a*1.52*(i+.5)/6+.03*r.standard_normal(),d0-.14+.06*r.random(),zb-.13+.05*r.random(),.095) for i in range(6)]+[(-a*.55+a*1.1*(i+.5)/4,d0-.17+.05*r.random(),zb+.05*r.random(),.085) for i in range(4)]+[(-a*.70+a*1.4*(i+.5)/8,d0-.04,zb-.20+.10*r.random(),.045) for i in range(8)]
    for i,(x,y,z,k) in enumerate(C_): j=1+.45*(r.random((6,3))-.5); w=r.random()*6.3; c_,s_=cos(w),sin(w); V=np.array([(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(.2,.1,.85),(0,-.1,-.8)])*j*k; add('ff_fire' if i>16 else 'ff_coal',[(x+c_*a_-s_*b_,y+s_*a_+c_*b_,z+d_) for a_,b_,d_ in V],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)],[[(0,0)]*3]*8)
    rect('ff_fire',FR(d0-.15),-a*.76,a*.76,zb-.28,zb-.10)
def fire_ad():
    """B-51, measured in the photograph: a white carved mantelpiece with a fluted frieze and a tablet of scrolls, breccia slips, a steel register grate; over it the oval looking glass with its griffins"""
    Y=Y_(); m='p2_white_v'; t='p2_white_t'; o='p2_orn_w'; F=FR(.56); hw,zt,w,fz,fh=1.46,3.04,2.06,3.36,3.93; B=((-w,-1.50),(1.50,w)); G=FR(.62)
    rect(m,F,-w,w,zt,fh+.10); [(rect(m,F,*sorted((k*w,k*hw)),0,zt,turn=True),rect(m,SX(k*w,k),0,.56,0,fh+.10,turn=True),rect(m,SX(k*hw,-k),.36,.56,0,zt,turn=True)) for k in(-1,1)]; rect(m,lambda u,v,d:(u,v,zt-d),-hw,hw,.36,.56)
    Y.mould(F,[(hw,0),(hw,zt),(-hw,zt),(-hw,0)],[(0,-.05,.0,.024,None),(0,.024,-.030,.034,None),(-.030,.034,-.055,.034,'bead'),(-.055,.034,-.13,.026,None),(-.13,.026,-.16,.052,None),(-.16,.052,-.18,.0,None)],t,m,False)
    Y.run(m,F,-1.50,1.50,[(0,fz-.10),(.022,fz-.09),(.034,fz-.05),(.050,fz-.035),(.050,fz-.012),(0,fz)]); [Y.run(t,F,a_,b_,[(.006,fz+.05),(.006,fh-.06)],'flute') for a_,b_ in((-1.44,-.62),(.62,1.44))]
    box(m,-.58,.58,0,.63,fz-.03,fh+.04,skip='-y'); T=FR(.63); Y.mould(T,R(-.54,.54,fz+.01,fh),[(0,0,.008,.014,None),(.008,.014,.026,.014,None),(.026,.014,.034,0,None)],t,m); [orn_(o,T,k*.27,(fz+fh)/2+.005,'scr',.46,h=.42,d=.010,flipu=k<0) for k in(-1,1)]; orn_(o,T,0,(fz+fh)/2+.01,'hk',.09,h=.44,d=.012)
    for k,(a_,b_) in zip((-1,1),B):      # end blocks with an oval flower, below them the pilasters: a drop of leaves over three reeds
        box(m,a_,b_,0,.62,fz-.10,fh+.04,skip='-y'); orn_(o,G,(a_+b_)/2,(fz+fh)/2,'pat',.25,h=.38,d=.010); c=(a_+b_)/2; P=[(b_,0,0),(b_,.62,0),(a_,.62,0),(a_,0,0)]; sweep(m,P,[(0,fz-.13),(.030,fz-.115),(.040,fz-.07),(.060,fz-.05),(.060,fz-.02),(0,fz)],caps=False)
        rect(m,FR(.60),a_+.04,b_-.04,.34,fz-.12); [rect(m,SX(q,k2),.56,.60,.34,fz-.12,turn=True) for q,k2 in((a_+.04,-1),(b_-.04,1))]; orn_(o,FR(.60),c,2.62,'pend',.30,h=1.18,d=.014); Y.run(t,FR(.60),a_+.04,b_-.04,[(.0,fz-.22),(.022,fz-.13)],'leaf'); [bend(m,FR(.60),[(c+e,1.92),(c+e,.40)],[(.034,0),(.022,.020),(0,.027),(-.022,.020),(-.034,0)],caps=False) for e in(-.10,0,.10)]; box(m,a_-.02,b_+.02,0,.66,0,.34,skip='-y,-z')
    r5=[(w,0),(w,.62),(1.50,.62),(1.50,.56),(.58,.56),(.58,.63),(-.58,.63),(-.58,.56),(-1.50,.56),(-1.50,.62),(-w,.62),(-w,0)]; P=[(x,y,0.) for x,y in r5]; Y.run(t,FR(.62),-w,w,[(.012,fh+.005),(.060,fh+.075)],'leaf'); z1=fh+.07; prof=[(0,fh+.02),(.05,z1),(.075,z1+.01),(.095,z1+.05),(.165,z1+.10),(.195,z1+.11),(.205,z1+.15),(.205,z1+.19),(.185,z1+.21)]; sweep(m,P,prof,caps=False); z=z1+.21; a_=.185; [rect(m,TP(z),*q) for q in((-w-a_,w+a_,0,.56+a_),(-w-a_,-1.50+a_,.56+a_,.62+a_),(1.50-a_,w+a_,.56+a_,.62+a_),(-.58-a_,.58+a_,.56+a_,.63+a_))]
    # slips and grate
    d0=.36; S_=FR(d0); hi=.70; st='p2_steel'; sc=(1.2,2.4); [rect('p2_brec',S_,*sorted((k*hw,k*hi)),0,zt,sc=sc) for k in(-1,1)]; rect('p2_brec',S_,-hi,hi,2.92,zt,sc=sc); ring('p2_bronze',S_,R(-hi,hi,.0,2.94),[(0,0),(.010,.055),(.050,.065),(.090,.035),(.10,.02)]); oring(FR(d0+.03),-hi+.055,hi-.055,.0,2.885,.040,'pearl',.04,'ff_gband2')
    a=hi-.10; rect('p2_bronze',FR(d0+.012),-a,a,2.02,2.86); [rect('ff_dark',q,.08,d0,.0,2.2) for q in(SX(-a,1),SX(a,-1))]; rect('ff_dark',FR(.08),-a,a,0,2.2); [rect('ff_iron',FR(.085),x-.030,x+.030,.9,2.1) for x in np.linspace(-a+.06,a-.06,8)]; rect('ff_dark',TP(.015),-a-.05,a+.05,.08,d0+.1); orn_('p2_orn_g',FR(d0+.012),0,2.70,'ribb',.95,h=.26,d=.012); [orn_('p2_orn_g',FR(d0+.012),k*.50,2.42,'hk',.075,h=.50,d=.012) for k in(-1,1)]
    H_=[(.44,2.03),(.45,2.12),(.42,2.26),(.32,2.40),(.16,2.485),(0,2.50)]; grid(st,[[(q*cos(t),d0+.01+(.16 if v<2.1 else .15*(1-(v-2.03)/.60))*sin(t),v) for q,v in H_] for t in np.linspace(0,pi,13)],[[(0,0)]*6]*13,flip=True); tube(st,[(.45*cos(t),d0+.02+.17*sin(t),2.035) for t in np.linspace(0,pi,13)],.018,5)
    B_=lambda y,z:[(x,y+.10*(1-(x/a)**2),z) for x in np.linspace(-a,a,9)]; [tube(st,B_(d0+.06,q),.021,5) for q in(.86,1.02,1.18,1.36)]; [lathe('p2_bronze',[(.034,.30),(.034,1.36),(.052,1.40),(.030,1.44),(.040,1.50),(0,1.56)],(k*a,d0+.08,0),8) for k in(-1,1)]; coals(d0+.02,1.42); rect('ff_dark',TP(.72),-a,a,.08,d0+.12); brd('p2_bronze',FR(d0+.13),[(-a,.80),(-a,.55),(-a*.7,.47),(a*.7,.47),(a,.55),(a,.80)],-.02,.012,back=False); [rect('ff_gband2',FR(d0+.145),-a*.9,a*.9,.60,.70)]
    for k in(-1,1): q=[(k*u,v) for u,v in((.62,1.32),(.70,1.12),(.86,.95),(1.10,.87),(1.24,.86),(1.24,.72),(1.10,.70),(.86,.62),(.70,.42),(.62,.38))]; brd('p2_bronze',FR(d0+.10),q if k<0 else q[::-1],-.03,.012,back=False); lathe(st,[(.050,.86),(.056,.89),(.026,.93),(.040,.99),(.030,1.05),(0,1.08)],(k*1.17,d0+.09,0),8)
    rect('p2_brec',TP(.02),-2.0,2.0,d0,1.22,sc=(2.4,1.2)); sweep('p2_bronze',[(2.04,.66,0),(2.04,1.24,0),(-2.04,1.24,0),(-2.04,.66,0)],[(-.03,0),(.0,0),(.018,.03),(.0,.06),(-.006,.20),(.014,.24),(.028,.27),(.014,.30),(-.02,.30),(-.03,.28)]); clock51(z)
    # looking glass
    g='p2_gilt'; F=FR(0.); z=5.72; poly('ff_mirror',F,oval(1.275,.755,40,0,z),.045); ring(g,F,oval(1.310,.790,40,0,z),[(0,.03),(.010,.085),(.032,.085),(.050,.046)]); ring(g,F,oval(1.565,1.030,44,0,z),[(0,0),(0,.055),(.016,.080),(.034,.072),(.046,.040)]); ring(g,F,oval(1.52,.985,44,0,z),[(0,.030),(.215,.030)])
    for i in range(24):      # pierced frame: 24 cups through which the white wall is seen, three beads at the foot of each
        a=2*pi*(i+.5)/24; c_,s_=cos(a),sin(a); n=np.array((c_/1.42,s_/.888)); n/=np.linalg.norm(n); e=np.array((-n[1],n[0])); O=np.array((1.420*c_,z+.888*s_)); f=lambda p,q:tuple(O+e*p+n*q); L=[f(.148*cos(b),-.052+.150*sin(b)) for b in np.linspace(0,pi,9)]; poly(m,F,L,.0325); ring(g,F,L,[(-.012,.030),(-.006,.052),(.010,.052),(.016,.032)]); [ball(g,(q[0],.045,q[1]),.024,None,4,6) for q in(f(-.075,-.045),f(0,-.028),f(.075,-.045))]
    orn_('p2_orn_g',F,0,z+1.075,'anth',.17,d=.05)
    for s in(-1,1):
        box(g,*sorted((s*1.54,s*2.08)),0,.20,z-.02,z+.030); box(g,*sorted((s*1.56,s*2.05)),0,.15,z-.055,z-.02,skip='+z'); a,b,c,e=B5['grif']; q=(a/1024,1-e/1024,c/1024,1-b/1024); u0,u1=s*2.075,s*1.545; quad('p2_b51',[F(u0,z+.026,.10),F(u1,z+.026,.10),F(u1,z+.655,.10),F(u0,z+.655,.10)],[(q[0],q[1]),(q[2],q[1]),(q[2],q[3]),(q[0],q[3])])
        x0,x1,z0_,z1_=s*2.03,s*1.16,z-.05,z-.76; P=[(x0+(x1-x0)*t,.09-.05*t,z0_+(z1_-z0_)*t-.40*4*t*(1-t)*(1-.18*t)) for t in np.linspace(0,1,17)]; tube(g,P,[.011 if i%2 else .021 for i in range(17)],4,cap=False); Q=[(s*(1.14-.76*t),.05,z-.78-.60*t-.24*4*t*(1-t)*(1-.6*t)) for t in np.linspace(0,1,13)]; tube(g,Q,[.011 if i%2 else .019 for i in range(13)],4,cap=False); tube(g,[(x0,.09,z0_-i*.078) for i in range(12)],[.011 if i%2 else .020 for i in range(12)],4); ball(g,(x0,.09,z0_-.90),(.030,.030,.045),None,4,6)
BF=[(-2.5,2.5,0,.95,0,4.1),(-2.05,2.05,0,1.3,0,.4)]; LF=[(0,.95,1.15,16,(1,.42,.14),.30)]
def far_fire(m,o): return lambda:(LIB['fire_f']['far'](),recolor(dict(ff_white=m,ff_mahog=m)),rect(o,FR(.03),-1.3,1.3,4.7,6.9))
pc('fire_ad',5.0,1.3,7.1,light=LF,body=BF,src='sitting room B-51 on Titanic, photograph',zc=3.5,far_=lambda:(LIB['fire_f']['far'](),poly('ff_mirror',FR(.05),oval(1.6,1.2,14,0,5.8),0)))(fire_ad)
def fire_l6s():
    X='l6s'; m='p2_white_v'; t='p2_white_t'; o='p2_orn_w'; z=mantel(X,m,t,o,H=3.95,hw=1.50,zt=2.86,frz=None,jo=None,row='egg'); F=FR(.62); [Y_().mould(F,R(*sorted((s*1.72,s*2.02)),.46,3.55),[(0,0,.012,.018,None),(.012,.018,.036,.018,'bead'),(.036,.018,.045,.0,None)],t,m) for s in(-1,1)]; Y_().mould(F,R(-1.45,1.45,3.12,3.62),[(0,0,.012,.018,None),(.012,.018,.036,.018,'bead'),(.036,.018,.045,.0,None)],t,m); orn_(o,F,0,3.37,'band',2.0,d=.010)
    box(m,-1.62,1.62,0,.26,z,z+.42,skip='-y,-z'); [orn_(o,FR(.26),s*.98,z+.21,'lfr',.92,d=.010,flipu=s<0) for s in(-1,1)]; clock_wr(z+.0,.46); hearth(.44,1.50,2.86,.58); glass(m,FR(0.),R(-1.45,1.45,z+.44,7.02),t,.07,'leaf'); [orn_(o,FR(.0),s*1.26,6.83,'boss',.16,d=.062) for s in(-1,1)]
pc('fire_l6s',5.0,1.3,7.1,light=LF,body=BF,src=SB+'Fig. 95 (B 38)',zc=3.5,far_=far_fire('p2_white_v','ff_mirror'))(fire_l6s)
def fire_l4():
    X='l4'; m='p2_oakl'; t='p2_ol_t'; o='p2_orn_o'; z=mantel(X,m,t,o,H=4.12,hw=1.58,zt=3.02,row='leaf',arch=(1.05,.78),frz=None,jo='pend',jh=1.55); F=FR(.62); orn_(o,F,0,3.33,'cart',.62,d=.030); [orn_(o,F,s*.98,3.44,'lfr',1.05,d=.010,flipu=s<0) for s in(-1,1)]; hearth(.44,1.58,3.02,.60,'ff_marbw','ff_grate',.62); clock_br(z)
    P=oct_(-1.42,1.42,z+.16,6.98,.26); glass(m,FR(0.),P,t,.13,'leaf'); G=FR(.05); orn_(o,G,0,6.97,'shell',.46,d=.03); [orn_(o,G,s*.62,6.93,'lfr',.86,d=.016,flipu=s<0) for s in(-1,1)]; [orn_(o,G,s*1.30,v,'pat',.24,d=.02) for s in(-1,1) for v in(z+.30,6.84)]
if 'ff_marbw' not in M: mat('ff_marbw',(.78,.765,.72),.22,web=dict(k='stone',sharp=50))
pc('fire_l4',5.0,1.3,7.2,light=LF,body=BF,src=SB+'Fig. 96 (C 56) and photographs H1605, H1606',zc=3.5,far_=far_fire('p2_oakl','ff_mirror'))(fire_l4)
def fire_re():
    X='re'; m='p1_mahog'; t='p2_gilt_t'; o='p2_orn_g'; z=mantel(X,m,t,o,H=4.02,hw=1.58,zt=2.94,row='leaf',arch=(.62,.42),frz=None,jo='hk',jh=1.9); F=FR(.62); orn_(o,F,0,3.20,'shell',.44,d=.045); orn_(o,F,0,3.12,'roc',1.45,d=.024); [orn_(o,F,s*1.12,3.40,'lfr',.80,d=.010,flipu=s<0) for s in(-1,1)]; hearth(.44,1.58,2.94,.50,'ff_marb','ff_grate',.42); clock_br(z)
    P=[(u,v) for u,v in curved(-1.28,1.28,z+.12,7.0,.34)]; Y=Y_(); G=FR(0.); Y.mould(G,P,[(0,0,0,.05,None),(0,.05,.014,.062,None),(.014,.062,.085,.050,'leaf'),(.085,.050,.10,.030,None),(.10,.030,.115,.034,'bead'),(.115,.034,.125,.018,None)],t,m); I=_1.inset(P,.12); poly('p2_aub',G,I,.020,uvf=lambda u,v:((u+1.16)/2.32,(v-z-.24)/(6.88-z-.24))); orn_(o,G,0,6.99,'roc',.70,d=.055)
pc('fire_re',5.0,1.3,7.2,light=LF,body=BF,src='Olympic C 55, photograph',zc=3.5,far_=far_fire('p1_mahog','p2_aub'))(fire_re)
# ---- sideboards
def buffet(X,m,t,o,W=4.,D=1.5,H=3.05,br=.15,z0=.44,leg_='bal',dr=.46,shape=None,topm=None,om='lfr'):
    """low sideboard whose middle breaks forward: a drawer over a door in each bay"""
    Y=Y_(); b=W/2-.08; c=W*.215; d=D-.08; P=[(b,0),(b,d-br),(c,d-br),(c,d),(-c,d),(-c,d-br),(-b,d-br),(-b,0)]; sweep(m,[(x,y,0.) for x,y in P],[(-.05,z0),(.030,z0+.005),(.036,z0+.06),(.012,z0+.09),(.0,z0+.12),(.0,H-.17),(.018,H-.15),(.018,H-.13)],caps=False); top(topm or m,[(x+(.05 if x>0 else -.05),y+(.06 if y else 0)) for x,y in P],H,[(-.05,-.13),(0,-.115),(.012,-.06),(.0,-.02),(-.012,0)]); zd=H-.17-dr
    for (u0,u1,y) in((-b,-c,d-br),(-c,c,d),(c,b,d-br)):
        F=FR(y); a,e=u0+.06,u1-.06; k=(a+e)/2; Y.run(t,F,u0+.01,u1-.01,[(.030,H-.128),(.034,H-.075)],'egg' if t!='p2_gilt_t' else 'bead'); Y.mould(F,R(a,e,zd+.06,H-.20),[(0,0,.008,.018,None),(.008,.018,.036,.018,'bead'),(.036,.018,.044,.004,None)],t,m); orn_(o,F,k,(zd+H-.14)/2,'scr' if e-a<1. else 'strip',min(.62 if e-a<1. else 1.1,e-a-.2),d=.010); bail('ff_brass',F,k,(zd+H-.14)/2-.02,.02,.10)
        Q=R(a,e,z0+.20,zd-.02); s_=SG(X,'leaf',.020,.050,.026); Y.mould(F,shape(*(a,e,z0+.20,zd-.02)) if shape else Q,s_,t,m); orn_(o,F,k,zd-.24,'shell' if e-a>1. else 'pat',.34 if e-a>1. else .20,d=.022); e-a>1. and orn_(o,F,k,(z0+zd)/2,'wr' if X=='l6s' else 'cart',.46,d=.012); knob('ff_brass',F,e-.07 if u0<0 else a+.07,(z0+zd)/2+.2,.03,.028); key('ff_brass',F,e-.07 if u0<0 else a+.07,(z0+zd)/2+.05,.028)
    for s in(-1,1): Y.mould(SX(s*b,s),R(.10,d-br-.08,z0+.20,H-.24),SG(X,'leaf',.020,.050,.026),t,m); [orn_(o,SX(s*c,s),d-br/2,(z0+H)/2,'hk',h=1.3,d=.004) for _ in(0,)]
    for x,y in((b-.09,d-br-.10),(c-.10,d-.10),(-c+.10,d-.10),(-b+.09,d-br-.10),(b-.09,.12),(-b+.09,.12)): turned(m,x,y,[(0,0),(.040,0),(.056,.05),(.036,.11),(.050,.17),(.082,.34),(.070,.40),(.082,z0+.01)],9) if leg_=='bal' else (loft(m,[(x,y,z0+.01,.075,.075),(x,y,.0,.050,.050)]),disc('p2_gilt',FR(y+.07),x,z0-.12,[(.045,0),(.036,.014),(0,.02)],7))
pc('cabinet_l4',4.1,1.5,3.1,src=SB+'Fig. 96 (C 56): the sideboard',zc=1.6,far_=lambda:fbox(('p2_oakl',-2.,2.,0,1.48,2.95,3.05,'-y,-z'),('p2_oakl',-1.92,1.92,0,1.40,.44,2.95,'-y,-z,+z')))(lambda:buffet('l4','p2_oakl','p2_ol_t','p2_orn_o',shape=lambda a,b,c,e:oct_(a,b,c,e,.12)))
pc('cabinet_re',4.1,1.5,3.1,src='Olympic C 55, photograph Belfast H1591',zc=1.6,far_=lambda:fbox(('p1_mahog',-2.,2.,0,1.48,2.95,3.05,'-y,-z'),('p1_mahog',-1.92,1.92,0,1.40,.30,2.95,'-y,-z,+z')))(lambda:buffet('re','p1_mahog','p2_gilt_t','p2_orn_g',z0=.30,leg_='sq',br=.10))
pc('cabinet_l6s',4.1,1.5,3.1,src=SB+'Fig. 95 for wood and mounts; the form made up',zc=1.6,far_=lambda:fbox(('ff_marb',-2.,2.,0,1.48,2.95,3.05,'-y,-z'),('p1_mahog',-1.92,1.92,0,1.40,.44,2.95,'-y,-z,+z')))(lambda:buffet('l6s','p1_mahog','p2_gilt_t','p2_orn_g',shape=lambda *q:stepped(*q,.10),topm='ff_marb'))
if DECK=='B': pc('cabinet_ad',4.,1.5,4.6,src='made up: the photograph of B-51 shows none',zc=2.2,far_=lambda:(LIB['cabinet_f']['far'](),recolor(dict(ff_mahog='p1_mahog',ff_satn_green='ff_satn_gold'))))(lambda:(_1.cabinet(),recolor(dict(ff_mahog='p1_mahog',ff_satn_green='ff_satn_gold'))))
# ---- beds
def pillows(x0,W,A=0.,n=2,o=0.):
    """two pillows one on the other, each with a lace frill"""
    for k in range(n): G=pil('ff_linen',x0+.80+.05*k,W/2-.02+o,2.22+k*.34,1.30,W-.62,.42,8+5*k,2*(-1)**k,(8,9),o=(0,.3*k)); k==n-1 and _1.frill(G)
def bed_ad(W=3.1,L=6.5,hh=3.40,fh=3.05):
    """brass bedstead of Fig. 102: thin round posts with urns, upright rods, a row of rings under the top rail; dark mahogany side boards with a garland let in, a white cover with a lace flounce"""
    g='ff_brass'; x0,x1=-L/2+.10,L/2-.10; A,B=.10,W-.10; n=round((B-A)/.26)
    for x,z1 in((x0,hh),(x1,fh)):
        for y in(A,B): turned(g,x,y,[(.0,0),(.040,0),(.048,.04),(.030,.08),(.044,.13),(.044,1.0),(.060,1.02),(.060,1.10),(.044,1.12),(.042,z1-.30),(.058,z1-.28),(.058,z1-.23),(.042,z1-.21),(.042,z1-.03),(.060,z1-.01),(.060,z1+.04),(.026,z1+.07),(.024,z1+.10),(.056,z1+.155),(.070,z1+.205),(.058,z1+.25),(.026,z1+.29),(.036,z1+.32),(.0,z1+.42)],8)
        [tube(g,[(x,A,z),(x,B,z)],r,7,cap=False) for z,r in((z1,.030),(z1-.24,.022),(1.06,.026))]
        for i in range(n):
            y=A+(B-A)*(i+.5)/n; tube(g,[(x,y,1.06),(x,y,z1-.24)],.0145,4,cap=False); [ring(g,SX(x,k),[(y+.092*cos(t),z1-.12+.092*sin(t)) for t in np.arange(10)*pi/5],[(0,.0),(.010,.014),(.020,.0)]) for k in(-1,1)]
    m='p1_mahog'; E=FR(B-.02); xa,xb=x0+.06+1.30,x1-.06-1.02
    for x,s,l,z1 in((x0+.06,1,1.30,2.72),(x1-.06,-1,1.02,2.46)): _1.leeb(m,E,x,s,l,1.02,z1); orn_('p2_orn_y',E,x+s*l*.50,z1-.42,'swag',l*.62,d=.034); orn_('p2_orn_y',E,x+s*l*.50,z1-.80,'pat',.20,d=.034)
    for y in(A,): box(m,x0+.05,x1-.05,y-.035,y+.035,1.0,1.42,skip='-x,+x')
    _1.whitework(x0+.06,x1-.06,.10,W-.16,2.06,(xa+.03,xb-.03,W-.03,.40),'ff_satn_teal',False,(x0+1.75,),4); pillows(x0,W)
if DECK!='B':
    for n_,w_ in(('bed_ad',3.1),('bed4_ad',4.1)): pc(n_,6.6,w_,3.85,body=[(-3.3,3.3,0,w_-.05,0,3.0)],src=SB+'Fig. 102 (C 84)',zc=1.8,far_=far_bed('mah',w_,6.5,w='ff_brass',sp='ff_white_l',ends=_1.open_br(3.40,3.05),side=lambda a,b:_1._board(a,1,1.34,2.72)+_1._board(b,-1,1.06,2.46),drop=(-1.75,2.0,.42)))(lambda w_=w_:bed_ad(w_))
def scrolled(x,s,l,z0,zt,zl):
    """side board of the Empire bed of Fig. 97: beside the post it rises in a big rolled leaf, falls in a wave and ends in a small roll"""
    P=[(0,z0),(l,z0),(l,zl-.10),(l+.02,zl-.03),(l-.01,zl+.05),(l-.09,zl+.075),(l-.17,zl+.03),(l-.24,zl-.01),(l*.62,zl+.01),(l*.50,zl+.10),(l*.42,zt-.12),(l*.32,zt-.02),(l*.20,zt),(l*.08,zt-.05),(0,zt-.16)]; return [(x+s*u,v) for u,v in P]
def bed_ep(W=3.1,L=6.6,hh=3.55,fh=3.10):
    """Fig. 97: ends of openwork between clustered posts, a frieze of scrolls and wreaths on top, crossing ovals below; dark mahogany side boards with a rolled leaf; a white cover with a large panel of lace"""
    m='p1_mahog'; g='p2_gilt'; o='p2_orn_g'; x0,x1=-L/2+.12,L/2-.12; A,B=.12,W-.12
    for x,z1 in((x0,hh),(x1,fh)):
        for y in(A,B): turned(m,x,y,[(.072,.16),(.066,z1-.12)],18,reeds(9,.84)); turned(g,x,y,[(0,0),(.066,0),(.088,.05),(.076,.11),(.074,.17)],9); turned(g,x,y,[(.068,z1-.13),(.082,z1-.10),(.070,z1-.05),(.094,z1),(.094,z1+.02)],9); box(m,x-.10,x+.10,y-.10,y+.10,z1+.02,z1+.10); [orn_(o,SX(x+k*.074,k),y,z1-.26,'tip',.11,d=.004) for k in(-1,1)]
        a,b=A+.07,B-.07; sweep(m,[(x,a,z1),(x,b,z1)],[(-.055,-.02),(.055,-.02),(.066,.03),(.066,.07),(.050,.09),(-.050,.09),(-.066,.07),(-.066,.03),(-.055,-.02)],caps=False); [box(m,x-.034,x+.034,a,b,p,q,skip='-y,+y') for p,q in((z1-.50,z1-.44),(1.0,1.10))]; F=SX(x,1); k=max(1,round((b-a)/1.45)); w=(b-a)/k
        for i in range(k): c=a+w*(i+.5); orn_(o,F,c,z1-.23,'wr',h=.40,d=0.); [orn_(o,F,c+s*(w*.25+.06),z1-.23,'scr',w*.48-.14,h=.36,d=0.,flipu=s>0) for s in(-1,1)]; i and box(m,x-.03,x+.03,a+w*i-.035,a+w*i+.035,1.05,z1-.02,skip='-z,+z')
        zc=(z1-.50+1.10)/2; hz=(z1-.50-1.10)/2; q=round((b-a)/.36); [ring(g,SX(x,1),[(a+(b-a)*(i+.5)/q+.27*cos(t),zc+hz*sin(t)) for t in np.arange(18)*pi/9],[(0,-.012),(0,.012),(.022,.012),(.022,-.012)]) for i in range(q) if a-.01<=a+(b-a)*(i+.5)/q-.27 and a+(b-a)*(i+.5)/q+.27<=b+.01]
        [ring(g,SX(x,1),[(y_+.115*cos(t),zc+.20*sin(t)) for t in np.arange(12)*pi/6],[(0,-.012),(0,.012),(.018,.012),(.018,-.012)]) for y_ in(a+.13,b-.13)]
    E=FR(B); box(m,x0+.05,x1-.05,A-.03,A+.04,1.0,1.46,skip='-x,+x'); xa,xb=x0+.06+1.32,x1-.06-1.05
    for x,s,l,zt,zl in((x0+.06,1,1.32,2.80,2.22),(x1-.06,-1,1.05,2.52,2.06)):
        P=scrolled(x,s,l,1.02,zt,zl); brd(m,E,P[::s],-.038,.034); T=[tuple(p) for p in P[2:]]; bend(m,E,T[::-s],[(-.03,-.052),(.028,-.056),(.045,0),(.028,.054),(-.03,.050)],caps=False); inlay('p1_line',E,[(x+s*u,v) for u,v in [(.12,1.14),(l-.12,1.14),(l-.12,zl-.20),(.12,zl-.20)]][::s],.0355,.012); orn_('p2_orn_g',E,x+s*l*.28,zt-.20,'leafc',.36,d=.036,flipu=s<0); disc('p1_line',E,x+s*(l-.085),zl+.0,[(.045,.036),(.032,.046),(0,.05)],8)
    _1.whitework(x0+.08,x1-.08,.12,W-.16,2.06,(xa+.03,xb-.03,W-.03,.42),'ff_satn_green',False,(),6); c=W/2; w_=.147*2.; u0,u1=x0+2.15,x0+4.55      # the panel of lace lies in the middle of the bed
    zt=lambda y:2.06+.066*(1-((y-c)/(W/2-.13))**2)*1.0+.012; ys=np.linspace(-1,1,7)*(W/2-.62)+c; rows=5
    for i in range(rows): p,q=ys[0]+(ys[-1]-ys[0])*i/rows,ys[0]+(ys[-1]-ys[0])*(i+1)/rows; X_=np.linspace(u0,u1,8); _1.let_in([(x,p,zt(p)) for x in X_],[(x,q,zt(q)) for x in X_],.838,.985,'ff_satn_green',.2*i)
    pillows(x0,W)
for n_,w_ in(('bed_ep',3.1),('bed4_ep',4.1)): pc(n_,6.6,w_,3.75,body=[(-3.3,3.3,0,w_-.05,0,3.2)],src=SB+'Fig. 97 (B 40)',zc=1.8,far_=far_bed('mah',w_,6.6,w='p1_mahog',sp='ff_white_l',ends=((1.0,1.10,3.05,3.60,3.6,4,.03),(1.0,1.10,2.60,3.15,3.15,4,.03)),side=lambda a,b:_1._board(a,1,1.34,2.6)+_1._board(b,-1,1.08,2.35),drop=(-1.75,2.0,.42)))(lambda w_=w_:bed_ep(w_))
def lobe(x,s,l,z0,zc,r,zp):
    """side board of the Empire bed in photograph H1590: it leaves the post level, swells into a round lobe with a rosette and comes back in to the rail"""
    A=[(l-r+r*cos(t),zc+r*sin(t)) for t in np.linspace(-.42*pi,.62*pi,9)]; P=[(0,z0),(l*.86,z0),(l*.80,z0+.16)]+A+[(l-r-.30,zc+r*.55),(l-r-.46,zp),(0,zp)]; P=[p for p in P if p[0]>=0]; return [(x+s*u,v) for u,v in P]
def bed_epm(W=3.1,L=6.6,hh=3.45,fh=3.05):
    """H1590: solid mahogany ends with a heavy top rail and brass lines, a wreath of brass and small round mounts; side boards with a round lobe and rosette; the valance of figured silk"""
    m='p1_mahog'; o='p2_orn_g'; l_='p1_line'; x0,x1=-L/2+.12,L/2-.12; A,B=.11,W-.11
    for x,z1,sg in((x0,hh,-1),(x1,fh,1)):
        board(m,x,A,B,.80,z1-.16,.070); sweep(m,[(x,A-.02,z1),(x,B+.02,z1)],[(-.06,-.20),(.06,-.20),(.066,-.12),(.066,-.05),(.095,-.03),(.095,.02),(.080,.045),(-.080,.045),(-.095,.02),(-.095,-.03),(-.066,-.05),(-.066,-.12),(-.06,-.20)],caps=True)
        for y in(A,B): loft(m,[(x,y,z1-.03,.092,.092),(x,y,.12,.080,.080)]); loft('ff_brass',[(x,y,.12,.084,.084),(x,y,0,.066,.066)]); inlay(l_,SX(x+sg*.0905,sg),R(y-.048,y+.048,.95,z1-.16),-.002,.008)
        for q in(-1,1):
            F=SX(x+q*.0352,q); inlay(l_,F,R(A+.17,B-.17,.98,z1-.32),.0015,.012); inlay(l_,F,R(A+.23,B-.23,1.04,z1-.38),.0015,.006); c=W/2; zc=(z1+.70)/2; q==sg and (orn_(o,F,c,zc,'wr',h=.62,d=.010),[orn_(o,F,p,zc+k*.27,'pat',h=.20,d=.010) for p in(A+.36,B-.36) for k in(-1,0,1)]); rect(m,SX(x+q*.0355,q),A,B,.80,.90)
    for y in(A,B): box(m,x0,x1,y-.036,y+.036,1.02,1.50,skip='-x,+x'); inlay(l_,(FR if y==B else BK)(y+(.0365 if y==B else -.0365)),R(x0+.2,x1-.2,1.10,1.42))
    E=FR(B)
    for x,s,l,zc,r,zp in((x0+.07,1,1.12,2.42,.30,2.62),(x1-.07,-1,.92,2.12,.27,2.30)):
        P=lobe(x,s,l,1.46,zc,r,zp); brd(m,E,P[::s],-.040,.036); bend(m,E,P[1:-1][::-s],[(-.026,-.054),(.022,-.058),(.036,0),(.022,.054),(-.026,.050)],caps=False); Q=lobe(x+s*.075,s,l-.165,1.55,zc,r-.085,zp-.085); ring(l_,E,Q[::s],[(0,.0375),(.012,.0375)]); patera('p2_gilt',E,x+s*(l-r),zc,.130,.037,9,.020); disc('p2_gilt',E,x+s*(l-r),zc,[(.036,.055),(.028,.068),(0,.072)],8)
    bedclothes(x0+.02,x1-.02,W,'p2_epm_uph','ff_down_navy',W>3.6,2.14,1.03,.13,B,5,val=lambda p,q,z:gath('p2_epm_uph',[p,q],z,.07,1.,.36,.105,rows=3,full=1.7,sam=5))
for n_,w_ in(('bed_epm',3.1),('bed4_epm',4.1)): pc(n_,6.6,w_,3.5,body=[(-3.3,3.3,0,w_-.05,0,3.2)],src='photograph of Olympic, Belfast H1590',zc=1.8,far_=far_bed('mah',w_,6.6,3.4,3.0,w='p1_mahog',sp='ff_linen',quil='ff_down_navy',val='p2_epm_uph',side=lambda a,b:_1._board(a,1,1.16,2.6)+_1._board(b,-1,.96,2.3)))(lambda w_=w_:bed_epm(w_))
def spread2(mt,mf,x0,x1,y0,y1,zt,fall,seed=1,nx=12,plump_=.07,fw=2.4):
    """a cover whose top is one cloth and whose hanging side is one picture from the bed's edge to the hem. fall=(xa,xb,y,z0) as in whitework()"""
    r=np.random.default_rng(seed); p=r.random(4)*6.3; c=(y0+y1)/2; h=(y1-y0)/2; xa,xb,ye,z0=fall
    def T(x,y): t=(x-x0)/(x1-x0); e=min(1.,9*min(t,1-t)+.35); return (x,y,zt+(plump_*(1-((y-c)/h)**2)+.009*sin(x*2.3+y*1.7+p[0])+.007*sin(x*4.1-y*2.9+p[1]))*e-(1-e)*.04)
    X=np.linspace(x0,x1,nx+1); Y=[y0+.02,y0+.14,c-.5*h,c,c+.5*h,y1-.20,y1-.06]; grid(mt,[[T(x,y) for y in Y] for x in X],[[(x,y) for y in Y] for x in X])
    for a,b in((x0,xa),(xb,x1)):
        if b-a>.05: Q=np.linspace(a,b,3); grid(mt,[[T(x,y1-.075),(x,y1-.005,T(x,y1)[2]-.05),(x,y1+.02,1.05)] for x in Q],[[(x,y1-.07),(x,y1),(x,y1+1.)] for x in Q])
    n=int((xb-xa)/.095); Q=np.linspace(xa,xb,n+1); f=2*pi*Q/.62+1.5*np.sin(Q*1.15+p[2]); w=(.5+.5*np.sin(f))**1.1; j=.026*np.sin(Q*2.1+p[3]); hz=[zt-.12,zt-.42,zt-.78,z0+.62,z0+.30,z0]; am=lambda z:.010+.120*max(0.,(zt-.12-z)/(zt-.12-z0))**.6; top_=zt-.02; vv=lambda z:max(0.,min(1.,(z-z0)/(top_-z0)))*.996+.002
    H=[[T(x,y1-.075)]+[(x,(y1-.06+ye-.10)/2+.012,zt-.030)]+[(x,ye-.10+am(z)*w[i],z+j[i]*((zt-z)/(zt-z0))) for z in hz] for i,x in enumerate(Q)]; grid(mf,H,[[((x-xa)/fw,v) for v in [.998,.99]+[vv(z) for z in hz]] for x in Q])
def bed_ge(W=3.1,L=6.5,hh=3.62,fh=3.10):
    """Fig. 98: both ends of cane in a moulded frame with stepped shoulders, a carved splat with a shell on top in the middle; caned boards on the open side; a net cover worked with ribbons and roses"""
    m='p2_dark'; o='p2_orn_d'; x0,x1=-L/2+.11,L/2-.11; A,B=.13,W-.14; c=W/2; Q=[(-.070,-.044),(.012,-.086),(.062,-.050),(.062,.050),(.012,.086),(-.070,.044),(-.070,-.044)]
    for x,z1,sg in((x0,hh,-1),(x1,fh,1)):
        F=SX(x,1); bend(m,F,_1.shoulder(A,B,.86,z1),Q,caps=False); [cabr(m,x,y,.92,sg,q,.115,1.1) for y,q in((A,-.6),(B,1.))]; _1.knee(m,x,B,.92,sg,1.,.115); w=.23 if W<3.6 else .27; za=1.10
        box(m,x-.045,x+.045,A+.04,B-.04,.96,1.08,skip='-y,+y'); apron(m,SX(x+.046*sg,sg),[(A+.08,.80),(A+.40,.92),(c-.40,.92),(c-.16,.82),(c,.80),(c+.16,.82),(c+.40,.92),(B-.40,.92),(B-.08,.80)],.98,.05); orn_(o,SX(x+.05*sg,sg),c,.93,'shell',.34,d=.012)
        for a,b in((A+.06,c-w),(c+w,B-.06)):
            for i in range(1): caned(m,F,None,(a,b,za,z1-.09),0.,(.20,.33))
        for s in(-1,1): bend(m,F,crom([(c+s*(w+.02),z1-.03),(c+s*(w+.0),z1-.22),(c+s*w*.50,z1-.46),(c+s*w*.92,(z1+za)/2+.02),(c+s*w*.50,za+.52),(c+s*w*.95,za+.20),(c+s*(w+.02),za-.04)],3),[(-.040,-.044),(.040,-.044),(.046,0),(.040,.044),(-.040,.044),(-.046,0),(-.040,-.044)],caps=False)
        for k in(-1,1): G=SX(x+k*.012,k); brd(m,G,[(c-w*.45,za),(c+w*.45,za),(c+w*.30,za+.5),(c+w*.62,(z1+za)/2),(c+w*.30,z1-.46),(c+w*.7,z1-.05),(c-w*.7,z1-.05),(c-w*.30,z1-.46),(c-w*.62,(z1+za)/2),(c-w*.30,za+.5)],-.0,.022,back=False); orn_(o,G,c,z1+.02,'shell',.46,d=.045); orn_(o,G,c,z1-.52,'pend',h=.72,d=.034); orn_(o,G,c,za+.42,'cart',h=.60,d=.036)
    for y in(A,B-.16): box(m,x0+.05,x1-.05,y-.030,y+.030,1.0,1.42,skip='-x,+x')
    E=FR(B); xa,xb=x0+.10+1.22,x1-.10-1.08
    for u0,u1,z1 in((x0+.10,xa,hh-.62),(xb,x1-.10,fh-.30)): P=_1.cartouche(u0,u1,1.0,z1,.95); bend(m,E,P[::-1]+[P[-1]],_1.FR3,caps=False); caned(m,E,P,(u0+.03,u1-.03,1.02,z1-.03),.0,(.13,.115))
    spread2('p2_ge_net','p2_ge_cov',x0+.08,x1-.08,.13,W-.21,2.08,(xa+.03,xb-.03,W-.03,.36),8); pillows(x0,W)
if DECK=='B':
    for n_,w_ in(('bed_ge',3.1),('bed4_ge',4.1)): pc(n_,6.6,w_,3.85,body=[(-3.3,3.3,0,w_-.05,0,3.2)],src=SB+'Fig. 98 (B 59)',zc=1.8,far_=far_bed('wal',w_,6.5,3.6,3.1,w='p2_dark',sp='p2_ge_net',ends=((.92,1.10,3.44,3.62,3.55,3,.06),(.92,1.10,2.92,3.10,3.04,3,.06)),side=lambda a,b:_1._cane(a+.06,a+1.26,2.98)+_1._cane(b-1.12,b-.06,2.78),drop=(-1.90,2.0,.40)))(lambda w_=w_:bed_ge(w_))
