"""Sculpts the bronze cherub as a smooth distance field. Joints come from research/cherub_pts.json, triangulated from two photographs.
Local frame: feet, origin = base centre on the post top, axes as the ship (X starboard, Y forward, Z up). make(voxel) -> verts, faces, torch cup position"""
import json,os,math,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
J={k:np.array(v)-np.array([-.02,-.04,-.33]) for k,v in json.load(open(HERE+'/../research/cherub_pts.json')).items()}
un=lambda v:np.asarray(v,float)/(np.linalg.norm(v)+1e-12)
class Field:
    def __init__(s,lo,hi,h): s.lo=np.array(lo,float); s.h=h; s.n=np.ceil((np.array(hi)-s.lo)/h).astype(int)+1; s.d=np.full(s.n,1.,'f4')
    def box(s,lo,hi):
        a=np.clip(np.floor((np.asarray(lo)-s.lo)/s.h).astype(int),0,s.n-1); b=np.clip(np.ceil((np.asarray(hi)-s.lo)/s.h).astype(int)+1,1,s.n); sl=tuple(slice(i,j) for i,j in zip(a,b))
        G=np.meshgrid(*[s.lo[k]+s.h*np.arange(a[k],b[k]) for k in range(3)],indexing='ij'); return sl,np.stack(G,-1).astype('f4')
    def put(s,sl,d,k):
        o=s.d[sl]
        if k<0: k=-k; h=np.clip(.5-.5*(o+d)/k,0,1); s.d[sl]=o*(1-h)-d*h+k*h*(1-h); return     # carve
        h=np.clip(.5+.5*(o-d)/k,0,1); s.d[sl]=o*(1-h)+d*h-k*h*(1-h)
    def ell(s,c,r,k=.05,ax=None):
        c=np.asarray(c,float); r=np.broadcast_to(np.asarray(r,float),(3,)); m=r.max()+abs(k)+.03; sl,P=s.box(c-m,c+m); q=P-c
        if ax is not None: q=q@np.asarray(ax,'f4').T
        a=np.linalg.norm(q/r,axis=-1); b=np.linalg.norm(q/(r*r),axis=-1)+1e-9; s.put(sl,a*(a-1)/b,k)
    def cone(s,a,b,ra,rb,k=.05,flat=None):
        a,b=np.asarray(a,float),np.asarray(b,float); m=max(ra,rb)+abs(k)+.03; sl,P=s.box(np.minimum(a,b)-m,np.maximum(a,b)+m); v=b-a; t=np.clip(((P-a)@v)/(v@v+1e-12),0,1); q=P-a-t[...,None]*v
        if flat is not None: n,f=flat; q=q+(q@n)[...,None]*n*(1/f-1)
        s.put(sl,np.linalg.norm(q,axis=-1)-(ra+(rb-ra)*t),k)
    def path(s,pts,r,k=.02):
        r=np.broadcast_to(r,(len(pts),)); [s.cone(pts[i],pts[i+1],r[i],r[i+1],k) for i in range(len(pts)-1)]
def spline(p,n=6):
    p=np.asarray(p,float); q=np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]; o=[]
    for i in range(len(p)-1):
        a,b,c,d=q[i:i+4]; o+=[.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for t in np.arange(n)/n]
    return np.array(o+[p[-1]])
def make(h=.0125):
    F=Field((-1.0,-1.6,-.03),(1.0,1.55,4.0),h); rs=np.random.default_rng(3); UPV=np.array([0,0,1.])
    # --- directions
    K=1.27; head=J['head']+np.array([.02,.05,-.09]); look=un(np.array([-.55,-.82,-.27])); side=un(np.cross(look,UPV)); hu=np.cross(side,look); H=lambda a,b,c:head+(side*a+look*b+hu*c)*K; HA=np.array([side,look,hu])
    fwd=un(np.array([-.30,-.95,0])); left=np.array([-fwd[1],fwd[0],0])*1.; left=left if left[0]>0 else -left; B=lambda a,b,z:np.array([0,0,z])+left*a+fwd*b; BA=np.array([left,fwd,UPV])
    hip=J['hip']; belly=J['belly']; chest=J['chest']; Ls,Rs=J['Lsh'],J['Rsh']; neck=J['neck']
    # --- rocky base with leaves
    F.ell((0,0,.02),(.47,.47,.07),.02)
    for i in range(70):
        a=rs.uniform(0,6.28); q=rs.uniform(.03,.40); r=rs.uniform(.05,.10); F.ell((q*math.cos(a),q*math.sin(a),.06+.13*(1-q/.44)),(r,r*rs.uniform(.6,1),r*rs.uniform(.5,.9)),.012)
    for i in range(16):
        a=i/16*6.28+rs.uniform(-.15,.15); c=np.array((math.cos(a),math.sin(a),0)); t=np.array((-c[1],c[0],0)); 
        for w in(-1,0,1): F.cone(c*.28+(0,0,.17),c*.43+t*.055*w+(0,0,.08+.02*rs.random()),.03,.014,.012)
    # --- legs: plump, with the folds of a small child
    def leg(h0,kn,an,to,w):
        d=un(kn-h0); F.cone(h0,h0*.45+kn*.55,.205*w,.185*w,.08); F.cone(h0*.5+kn*.5,kn,.18*w,.125*w,.06); F.ell(kn+un(to-an)*.03,(.115,.115,.12),.05)
        c=kn*.62+an*.38-un(to-an)*.035; F.ell(c,(.125,.125,.19),.07,np.array([un(np.cross(un(kn-an),[1,.2,0])),un(np.cross(un(kn-an),un(np.cross(un(kn-an),[1,.2,0])))),un(kn-an)])); F.cone(kn,an,.105,.068,.05); F.ell(an,(.074,.074,.07),.03)
        f=un((to-an)*[1,1,0]); s_=np.array([-f[1],f[0],0]); z=an[2]-.075; F.cone(an-f*.055-(0,0,.045),an+f*.16-(0,0,.075),.062,.058,.04); F.ell(an+f*.20-(0,0,.085),(.075,.075,.04),.03)
        for i in range(5): F.ell(an+f*(.285-.018*abs(i-.6)*1.4)+s_*(.056-.028*i)-(0,0,.095),(.021 if i else .029,)*3,.012)
    Lkn,Lan,Lto,Rkn,Ran,Rto=[J[k].copy() for k in('Lkn','Lan','Lto','Rkn','Ran','Rto')]; Lan[2]=max(Lan[2],.30); Ran[2]=max(Ran[2],.30); Rto=Ran+np.array([-.20,-.16,-.08])
    leg(hip+left*.13-(0,0,.05),Lkn,Lan,Lto,1.); leg(hip-left*.13-(0,0,.05),Rkn,Ran,Rto,1.)
    for a_,t_ in((Lan,Lto),(Ran,Rto)):   # rocks under each foot
        f_=un((t_-a_)*[1,1,0])
        for i in range(12): p=a_*[1,1,0]+f_*rs.uniform(-.10,.30)+np.array([-f_[1],f_[0],0])*rs.uniform(-.10,.10); zt=a_[2]-.155; F.ell(p+(0,0,zt*.55),(.075,.070,zt*.52),.015)
    # --- trunk
    F.ell(hip+(0,0,.02),(.30,.255,.24),.12,BA); F.ell(belly+fwd*.015,(.275,.245,.27),.16,BA); F.ell((belly+chest)/2-fwd*.01,(.265,.215,.26),.16,BA); F.ell(chest+(0,0,.04),(.285,.215,.26),.14,BA); F.ell((Ls+Rs)/2-(0,0,.16),(.27,.18,.16),.12,BA)
    F.cone(chest+left*.08+(0,0,.10),Ls,.20,.13,.12); F.cone(chest-left*.08+(0,0,.10),Rs,.19,.13,.10)
    for s_ in(-1,1): F.ell(chest+fwd*.15+left*.115*s_+(0,0,.07),(.12,.075,.095),.06,BA); F.ell(hip-fwd*.16+left*.12*s_+(0,0,-.02),(.16,.14,.16),.06,BA)
    F.ell(belly+fwd*.305-(0,0,.05),(.02,.03,.022),-.03,BA)
    F.cone(chest+(0,0,.22),neck+(0,0,.06),.145,.125,.09)
    sl,P=F.box(hip-(.62,.62,.62),hip+(.62,.62,.52)); q=P-hip; u=q@left; v=q@fwd; z=q[...,2]; an=np.arctan2(v,u); body=F.d[sl].copy()
    hull=np.linalg.norm(np.stack([u/.33,v/.30,(z+.10)/.46],-1),axis=-1); hull=(hull-1)*.30; hh=np.clip(.5+.5*(body-hull)/.12,0,1); cl=body*(1-hh)+hull*hh-.12*hh*(1-hh)
    flow=z+.20*np.cos(an-2.5)+.05*np.sin(2*an+.6); fold=lambda f:np.abs(np.sin(f))**.8
    dep=.030*fold(flow*17+.8*np.sin(an*2))*(.55+.45*np.sin(an*1.5+1))+.016*fold(flow*31+an*1.7+1.3)+.022*np.clip(-z-.12,0,.3)/.3*np.sin(an*9+3*np.sin(an*2))
    cl=cl-.022-dep; top=z-(.17-.17*np.cos(an-2.3)*1.0+.012*np.sin(an*5)); hem=-(z+.335+.075*np.cos(an-1.2)+.018*np.sin(an*9+1)); k=.03
    for e in(top,hem): h_=np.clip(.5-.5*(cl-e)/k,0,1); cl=cl*(1-h_)+e*h_+k*h_*(1-h_)
    F.put(sl,cl.astype('f4'),.010)
    for w in(0,1): F.path([hip+(left*math.cos(t)*.345+fwd*math.sin(t)*.318)*(1+.03*math.sin(3*t+w))+np.array([0,0,.155-.17*math.cos(t-2.3)-.035*w]) for t in np.linspace(0,2*np.pi,49)],.024,.018)   # rolled top edge
    # --- arms and hands
    def arm(s0,el,ha,r=1.):
        F.ell(s0,(.13,.13,.13),.08); F.cone(s0,el,.115*r,.088*r,.05); F.ell(s0*.55+el*.45,(.112,)*3,.05); F.ell(el,(.088,)*3,.04); F.cone(el,ha,.092*r,.056*r,.04); F.ell(el*.68+ha*.32,(.094,)*3,.04)
    def grip(c,ax,out,r=.058):   # hand closed round a shaft through c along ax, back of the hand towards out
        ax=un(ax); out=un(out-ax*(out@ax)); t=np.cross(ax,out); F.ell(c+out*(r+.012),(.062,.034,.072),.03,np.array([t,out,ax]))
        for i in range(4):
            o=c+ax*(.054-.036*i); F.path([o+(out*math.cos(a)+t*math.sin(a))*(r+.010) for a in np.linspace(.35,3.3,7)],[.0215,.0215,.021,.02,.019,.018,.015],.008)
        F.path([c-ax*.02+(out*math.cos(a)+t*math.sin(a))*(r+.012)+ax*.05*(i/3) for i,a in enumerate(np.linspace(-.35,-2.0,4))],[.027,.025,.023,.019],.012)
    Lel,Lha,Rel,Rha=J['Lel'].copy(),J['Lha'].copy(),J['Rel'].copy(),J['Rha'].copy()
    T=spline([J['t0']+(0,.03,.06),J['t0']+(.05,.10,-.05),(J['t0']+J['t1'])/2+(.0,-.05,-.06),J['t1'],(J['t1']+J['t2'])/2,J['t2'],J['cup']-(0,0,.13)],7)   # the horn-shaped torch
    near=lambda p:T[np.argmin(np.linalg.norm(T-p,axis=1))]; tan=lambda p:(lambda i:un(T[min(i+1,len(T)-1)]-T[max(i-1,0)]))(int(np.argmin(np.linalg.norm(T-p,axis=1))))
    gl,gr=near(Lha),near(Rha); arm(Ls-(0,0,.03),Lel,gl+un(Lel-gl)*.13); arm(Rs-(0,0,.02),Rel,gr+un(Rel-gr)*.13)
    # --- torch: tapering twisted horn, two bands, leafy cup
    n=len(T); rad=np.interp(np.linspace(0,1,n),[0,.12,.4,.75,1],[.020,.034,.052,.062,.080]); F.path(T,rad,.01)
    s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(T,axis=0),axis=1))]
    for ph in range(5):
        pts=[]
        for u in np.linspace(.30,.97,60):
            i=np.interp(u*s_[-1],s_,np.arange(n)); c=np.array([np.interp(i,np.arange(n),T[:,k]) for k in range(3)]); t=tan(c); a=un(np.cross(t,[1,0,0])); b=np.cross(t,a); w=u*11+ph*2*np.pi/5; pts.append(c+(a*math.cos(w)+b*math.sin(w))*np.interp(i,np.arange(n),rad))
        F.path(pts,.0125,.006)
    for u in(.33,.55): i=int(u*n); t=tan(T[i]); F.cone(T[i]-t*.02,T[i]+t*.02,rad[i]+.022,rad[i]+.022,.008)
    cup=J['cup']; F.cone(cup-(0,0,.16),cup-(0,0,.10),.080,.120,.02); F.cone(cup-(0,0,.055),cup-(0,0,.050),.20,.20,.02,flat=(UPV,.16))
    for i in range(14): a=i/14*2*np.pi; c=np.array((math.cos(a),math.sin(a),0)); F.path([cup+c*.08-(0,0,.13),cup+c*.19-(0,0,.05),cup+c*.250-(0,0,.055),cup+c*.265-(0,0,.10)],[.026,.032,.026,.012],.012)
    grip(gl,tan(gl),Lel-gl+un(np.array([.6,.3,0]))*.1,.070); grip(gr,-tan(gr),Rel-gr,.050)
    # --- head: looking down past the torch
    E=lambda p,rr,k:F.ell(H(*p),np.array(rr)*K,k,HA); Pt=lambda ps,rr,k:F.path([H(*p) for p in ps],np.array(rr)*K,k)
    E((0,0,0),(.215,.235,.245),.05); E((0,.07,-.10),(.165,.165,.145),.08)
    for q in(-1,1):
        E((.092*q,.140,-.105),(.080,.080,.078),.05); E((.082*q,.226,-.012),(.046,.034,.026),-.030); E((.082*q,.200,-.014),(.040,.032,.027),.006)
        Pt([(.048*q,.229,-.022),(.082*q,.236,-.030),(.116*q,.218,-.022)],[.006,.009,.006],.006); Pt([(.045*q,.226,.050),(.085*q,.226,.052),(.135*q,.198,.030)],[.006,.009,.006],.030)
        E((.212*q,-.01,-.045),(.022,.040,.052),.012); E((.021*q,.262,-.074),(.017,.018,.015),.012)
    Pt([(0,.226,-.004),(0,.256,-.042),(0,.274,-.066)],[.014,.017,.022],.024)
    Pt([(-.040,.232,-.134),(-.016,.254,-.124),(0,.252,-.128),(.016,.254,-.124),(.040,.232,-.134)],[.007,.013,.011,.013,.007],.010); Pt([(-.032,.232,-.148),(0,.250,-.156),(.032,.232,-.148)],[.007,.016,.007],.010); Pt([(-.050,.236,-.136),(0,.268,-.141),(.050,.236,-.136)],[.004,.004,.004],-.006)
    E((0,.205,-.205),(.050,.046,.038),.04)
    # curls: each a rising spiral lock, thick over the crown and forehead
    m=0
    for i in range(96):
        z=1-2*(i+.5)/96; a=i*2.399963; q=math.sqrt(1-z*z); v=np.array((q*math.cos(a),q*math.sin(a),z))
        if v[2]<-.45 or(v[1]>.25 and v[2]<.46) or(abs(v[0])>.80 and v[2]<-.05 and v[1]>-.1): continue
        c=head+(v*np.array((.222,.240,.250))*K)@HA; nrm=un((v/np.array((.222,.240,.255)))@HA); t1=un(np.cross(nrm,[.3,.2,1.])); t2=np.cross(nrm,t1); sg=1 if rs.random()<.5 else -1; a0=rs.uniform(0,6.28); R=rs.uniform(.078,.098)
        pts=[c+nrm*(.022+.075*u)+(t1*math.cos(a0+sg*u*8.2)+t2*math.sin(a0+sg*u*8.2))*R*(1-.80*u) for u in np.linspace(0,1,19)]; F.path(pts,np.interp(np.linspace(0,1,19),[0,.3,1],[.022,.036,.026]),.006); m+=1
    # --- drapery: a cloth slung round the hips, knotted behind, with a strap from the shoulder
    kn=hip-fwd*.34+left*.10+(0,0,.06); F.ell(kn,(.085,.07,.075),.03)
    for q in range(5): F.path(spline([kn,kn-fwd*(.10+.02*q)+left*(.05*(q-2))-(0,0,.10),kn-fwd*(.08+.03*(q%2))+left*(.06*(q-2))-(0,0,.24),kn-fwd*(.13-.02*(q%3))+left*(.055*(q-2))-(0,0,.36+.03*(q%3))],4),np.linspace(.040,.022,13),.02)
    for w in(-1,0,1): F.path(spline([Rs+(0,0,.09)+left*(.06+.03*w),chest+fwd*.225+left*(-.02+.035*w)+(0,0,.05),belly+fwd*.27+left*(.16+.03*w)+(0,0,.05),hip+left*.33+fwd*(.05+.03*w)+(0,0,.17)],6),.019,.012) if False else None
    # --- wings: three rows of layered feathers
    rt=(Ls+Rs)/2-fwd*.17-(0,0,.13)
    for q in(-1,1):
        o=un(-fwd*.80+left*q*.62+(0,0,.10)); up=un(UPV-o*(UPV@o)); nw=np.cross(o,up); b0=rt+left*q*.085; arm_=spline([b0,b0+o*.18+up*.13,b0+o*.42+up*.17,b0+o*.60+up*.07],6); F.path(arm_,np.linspace(.060,.026,len(arm_)),.02)
        for row,(nf,L0,w,off) in enumerate(((11,.40,.042,-.012),(9,.27,.038,.010),(7,.16,.034,.028))):
            for i in range(nf):
                u=(i+.3)/nf; s0=arm_[int(u*(len(arm_)-1))]; d=un(o*(.25+.95*u)-up*(1.0-.55*u)); L=L0*(.62+.55*math.sin(math.pi*(.18+.62*u))); e=s0+d*L; c=(s0+e)/2+nw*off
                ax=np.array([un(np.cross(d,nw)),nw,d]); F.ell(c,(w*1.15,.021,L/2+.03),.010,ax); F.cone(s0+nw*(off+.010),e+nw*(off+.008),.010,.007,.005)
    # to mesh
    import openvdb; g=openvdb.FloatGrid(1.); g.copyFromArray(F.d); v,t,qd=g.convertToPolygons(isovalue=0.,adaptivity=0.); v=v*h+F.lo; T=[tuple(x) for x in t]+[tuple(x[::-1]) for x in qd]
    vol=sum(float(np.dot(v[f[0]],np.cross(v[f[1]],v[f[2]]))) for f in T); print('cherub volume',vol)
    return v,(T if vol>0 else [f[::-1] for f in T]),cup
if __name__=='__main__':   # preview from the two photo directions
    import bpy,sys; from mathutils import Vector
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; v,f,cup=make(.0125); me=bpy.data.meshes.new('c'); me.from_pydata(v.tolist(),[],f); me.validate(); me.shade_smooth(); o=bpy.data.objects.new('c',me); sc.collection.objects.link(o); m=bpy.data.materials.new('b'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.16,.085,.045,1); b.inputs['Metallic'].default_value=.6; b.inputs['Roughness'].default_value=.38; me.materials.append(m); print('FACES',len(f),'CUP',cup)
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices(); [setattr(d,'use',d.type=='METAL') for d in p.devices]; sc.render.engine='CYCLES'; sc.cycles.device='GPU'; sc.cycles.samples=48; sc.cycles.use_denoising=True
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.8,.8,1); w.node_tree.nodes['Background'].inputs[1].default_value=.5
    for loc,e in(((3,-5,7),420),((-5,-3,5),160)): l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=2; q=bpy.data.objects.new('l',l); q.location=loc; q.rotation_euler=(Vector((0,0,2))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q)
    for nm,d in(('A',(8.78,-14.7,1.2)),('B',(-7.7,-11.4,1.4)),('F',(-2.6,-5.5,2.6))):
        c=bpy.data.cameras.new(nm); q=bpy.data.objects.new(nm,c); q.location=d; q.rotation_euler=(Vector((0,-.2,2.0) if nm!='F' else (0,-.3,2.5))-Vector(d)).to_track_quat('-Z','Y').to_euler(); c.sensor_fit='VERTICAL'; c.angle_y=2*math.atan((2.35 if nm!='F' else 1.0)/np.linalg.norm(d)); sc.collection.objects.link(q); sc.camera=q; sc.render.resolution_x,sc.render.resolution_y=620,900; sc.render.filepath=f'{HERE}/out/ch_{nm}.png'; bpy.ops.render.render(write_still=True)
