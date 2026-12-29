"""Writes the page "How she was built" from the notes in this folder: web_next/public/making/index.html with its pictures.
page.py [web folder] [folder of photograph pairs from pairs.mjs: p_<space><n>_a.jpg model, _b.jpg photograph]. PUBLIC=1 leaves out every picture whose rights are not settled.
Text: *.md here, story.json (method, mistakes), sources.json. Pictures: keep/making/<room>/NN_<source|measured|first|mistake|final>_<what it shows>.jpg"""
import os,re,sys,json,glob,html,hashlib
from PIL import Image,ImageOps
H=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(os.path.dirname(H)); WEB=os.path.join(S,sys.argv[1] if len(sys.argv)>1 else 'web_next'); PAIRS=sys.argv[2] if len(sys.argv)>2 else S+'/../t/mk'
K=S+'/keep/making/'; OUT=WEB+'/public/making/'; PUB=os.environ.get('PUBLIC')=='1'; os.makedirs(OUT+'i',exist_ok=True); os.makedirs(OUT+'f',exist_ok=True); esc=html.escape; used=set()
HOLD=re.compile(r'rights_unclear|shipbuilder|the_engineer|dec1911|december_1911|fig_?89|figs_123|works_photograph|stuart',re.I)   # rights not settled, or not ours to show
def pic(p,w=1800,small=720):
    """copies a picture in two sizes, named after its content, and gives (large, small, width, height)"""
    n=hashlib.sha1((p+str(os.path.getmtime(p))+str(w)).encode()).hexdigest()[:10]; a,b=f'i/{n}.jpg',f'i/{n}s.jpg'; used.update((a,b))
    if not(os.path.exists(OUT+a) and os.path.exists(OUT+b)):
        im=ImageOps.exif_transpose(Image.open(p)).convert('RGB')
        for q,m in((a,w),(b,small)): j=im.copy(); j.thumbnail((m,m*3),Image.LANCZOS); j.save(OUT+q,quality=84,optimize=True,progressive=True)
    with Image.open(OUT+a) as i: return a,b,*i.size
# ---- small markdown
def inline(t):
    t=re.sub(r"\s*\((?:[Pp]ictures?:? ?|see )?`[^`]*(?:/|\.jpg|…|\*|_)[^`]*`(?:[,;] ?`[^`]*`)*\)",'',t); t=re.sub(r"\s*Pictures?: `[^`]*`(?:[,;] ?`[^`]*`)*\.?",'',t); t=esc(t,quote=False)
    t=re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+(?:\([^)\s]*\)[^)\s]*)*)\)',r'<a href="\2">\1</a>',t)
    t=re.sub(r'(?<!["=>/\w])(https?://[^\s<>|]+[^\s<>|.,;:)])',lambda m:f'<a href="{m[1]}">{re.sub(r"^www[.]","",m[1].split("/")[2])}</a>',t)
    t=re.sub(r'`([^`]+)`',r'<code>\1</code>',t); t=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',t); return re.sub(r'(?<![*\w])\*([^*\n]+)\*(?![*\w])',r'<em>\1</em>',t)
def blocks(s):
    o=[]; L=s.strip().split('\n'); i=0
    while i<len(L):
        l=L[i]
        if not l.strip(): i+=1; continue
        m=re.match(r'(#{2,4}) (.*)',l)
        if m: o.append(f'<h4>{inline(m[2])}</h4>'); i+=1; continue
        if l.lstrip().startswith('|'):
            R=[]
            while i<len(L) and L[i].lstrip().startswith('|'): R.append([c.strip() for c in L[i].strip().strip('|').split('|')]); i+=1
            R=[r for r in R if not all(re.fullmatch(r':?-+:?',c or '-') for c in r)]
            o.append('<div class="scroll"><table><tr>'+''.join(f'<th>{inline(c)}</th>' for c in R[0])+'</tr>'+''.join('<tr>'+''.join(f'<td>{inline(c)}</td>' for c in r)+'</tr>' for r in R[1:])+'</table></div>'); continue
        m=re.match(r'\s*(-|\d+\.) ',l)
        if m:
            tag='ul' if m[1]=='-' else 'ol'; it=[]
            while i<len(L) and L[i].strip():
                q=re.match(r'\s*(-|\d+\.) (.*)',L[i])
                if q: it.append(q[2])
                elif it: it[-1]+=' '+L[i].strip()
                i+=1
            o.append(f'<{tag}>'+''.join(f'<li>{inline(x)}</li>' for x in it)+f'</{tag}>'); continue
        p=[]
        while i<len(L) and L[i].strip() and not re.match(r'\s*(-|\d+\.|#{2,4}|\|) ?',L[i]): p.append(L[i].strip()); i+=1
        if not p: p=[L[i].strip()]; i+=1
        t=' '.join(p); q=re.split(r'(?<=[.;:]) (?=\((?:[2-9]|1\d)\) )',t); q0=re.search(r'\(1\) ',q[0])
        if q0 and len(q)>1: o.append((f'<p>{inline(q[0][:q0.start()])}</p>' if q[0][:q0.start()].strip() else '')+'<ol>'+''.join(f"<li>{inline(re.sub(r'^[(][0-9]+[)] ','',x))}</li>" for x in [q[0][q0.start():],*q[1:]])+'</ol>')
        else: o.append(f'<p>{inline(t)}</p>')
    return '\n'.join(o)
TECH=re.compile(r'camera|where (the|browne|barker)|^pictures|photographs to fade|eye was',re.I)
def note(f):
    """title, open sections, sections for the technically curious"""
    s=re.sub(r'^# .*\n','',open(f'{H}/{f}.md').read(),count=1); P=re.split(r'\n(?=#{2,3} |\*\*[^*\n]{3,60}\*\*)','\n'+s); main,tech=[],[]
    for p in P:
        p=p.strip()
        if not p: continue
        m=re.match(r'(?:#{2,3} ([^\n]+)|\*\*([^*\n]{3,60})\*\*)\s*',p); h=(m[1] or m[2]).strip(' .:') if m else ''; b=p[m.end():] if m else p
        if re.match(r'pictures',h,re.I): continue
        (tech if TECH.search(h) else main).append((f'<h3>{inline(h)}</h3>' if h else '')+blocks(b))
    return '\n'.join(main),'\n'.join(tech)
KIND=dict(source='Source',measured='Measured',first='First version',mistake='Mistake',final='Final',before='Before and after',plan='Plan')
FIX=[(r'\b(rau|welch|browne|barker|lemere|bedford|robert|william|olympic|titanic|aquitania|stuart|june|march|april|december)(s?)\b',lambda m:m[1].capitalize()+('’s' if m[2] else '')),(r'\b([a-g]) deck\b',lambda m:m[1].upper()+' Deck'),(r'\b([bc])(\d\d)\b',lambda m:m[1].upper()+'-'+m[2]),(r'\bloc ds11022\b','Library of Congress ds.11022'),(r'\bthe shipbuilder\b','The Shipbuilder'),(r'\bthe engineer\b','The Engineer'),(r'\bfigs? (\d+)( \d+)?\b',lambda m:'Fig. '+m[1]+('–'+m[2].strip() if m[2] else '')),(r'\bwhite star\b','White Star'),(r'\bempress of asia\b','Empress of Asia'),(r'\b(photographer|artist|purser)s place\b',r'\1’s place'),(r'\bTitanics\b','Titanic’s'),(r'\bOlympics\b','Olympic’s'),(r'\bfiremens\b','firemen’s')]
def caption(f):
    b=re.sub(r'\.\w+$','',f); b=re.sub(r'^\d+_','',b); w=b.split('_'); k=KIND.get(w[0]); t=' '.join(w[1:] if k else w)
    for a,r in FIX: t=re.sub(a,r,t,flags=re.I)
    if k=='First version': t=re.sub(r'^version ','',t)
    return (k or 'Picture'),t[:1].upper()+t[1:]
J=json.load(open(H+'/story.json')); C=J['captions']
def shots(rooms):
    o=[]
    for r in rooms:
        for f in sorted(os.listdir(K+r)) if os.path.isdir(K+r) else []:
            if not re.search(r'\.(jpg|png)$',f) or os.path.getsize(K+r+'/'+f)<9000: continue
            q=C.get(r+'/'+f)
            if r in J['named_only'] and not q or q==0 or PUB and HOLD.search(f): continue
            k,t=(q if q else caption(f)); o.append((r+'/'+f,k,t))
    return o
def fig(path,k,t,cls=''):
    a,b,w,h=pic(K+path); return f'<figure class="{cls}"><a class="big" href="{a}"><img loading="lazy" src="{b}" width="{w}" height="{h}" alt="{esc(t)}"></a><figcaption><b>{esc(k)}</b> {esc(t)}</figcaption></figure>'
# ---- photograph pairs
L=json.load(open(PAIRS+'/list.json')); names={r[0]:r[1] for g in J['rooms'] for r in g[1]}; names.update(J['spaces'])
def cmp(q,cls=''):
    m,p=(f"{PAIRS}/p_{q['space']}{q['n']}_{x}.jpg" for x in 'ab')
    if not(os.path.exists(m) and os.path.exists(p)): return ''
    a,_,w,h=pic(m,1400); b=pic(p,1400)[0]; t=esc(q['cap'])
    return f'''<figure class="cmp {cls}" data-ship="{q['ship']}"><div class="pair" style="--x:50%"><img loading="lazy" src="{a}" width="{w}" height="{h}" alt="The model from the same place"><img class="old" loading="lazy" src="{b}" alt="{t}"><i></i><input type="range" min="0" max="100" value="50" aria-label="Slide between the photograph and the model"></div><figcaption><b>{q['ship']}</b> {t} <a href="/#{q['space']}">Stand there</a></figcaption></figure>'''
# ---- numbers
cards=[*re.findall(r"grade: '([A-Z])'",''.join(open(f).read() for f in [WEB+'/src/spaces.js',*glob.glob(WEB+'/src/rooms/*.js')])),*re.findall(r'"(?:grade|g)": ?"([A-Z])"',open(WEB+'/src/deckcards.json').read())]
SRC=json.load(open(H+'/sources.json')); nr=sum(len(json.load(open(f)).get('rooms',[])) for f in glob.glob(S+'/blender/plans/build/deck*.json')); g={k:cards.count(k) for k in 'POLG'}; tot=sum(g.values())
GR=dict(P=('Documented','A photograph, plan, measurement or witness for Titanic, or for both ships.'),O=('From Olympic','Her sister ship had it, and nothing says Titanic differed.'),L=('Likely','Good reasons, no proof.'),G=('Best guess','No source. We chose, and the card says so.'))
bar='<div class="bar">'+''.join(f'<div class="g{k}" style="flex:{g[k]}"><b>{g[k]}</b></div>' for k in 'POLG')+'</div><dl class="grades">'+''.join(f'<div class="g{k}"><dt>{GR[k][0]}</dt><dd>{GR[k][1]}</dd></div>' for k in 'POLG')+'</dl>'
num=[(f'{nr:,}','rooms and passages'),(str(tot),'history cards'),(str(len(L)),'old photographs to stand in'),(str(len(SRC)),'sources')]
# ---- rooms
def cover(r,dirs):
    p=f'{K}covers/{r}.jpg'
    if os.path.exists(p): return pic(p,1600)[1]
    q=[x for x in shots(dirs) if x[1]=='Final'] or shots(dirs); return pic(K+q[0][0])[1] if q else ''
grid,arts='',[]
order=[r for gname,R in J['rooms'] for r in R]
for gname,R in J['rooms']:
    grid+=f'<h3>{esc(gname)}</h3><div class="grid">'
    for r in R:
        i,t,where=r[:3]; md=r[3] if len(r)>3 else [i]; dirs=r[4] if len(r)>4 else [i]; md=[m for m in md if os.path.exists(f'{H}/{m}.md')]
        if not md: continue
        c=cover(i,dirs); grid+=f'<a class="card" href="#room/{i}">'+(f'<img loading="lazy" src="{c}" alt="">' if c else '<span class="none"></span>')+f'<b>{esc(t)}</b><small>{esc(where)}</small></a>'
        N=[note(m) for m in md]; F=shots(dirs); cm=''.join(cmp(q) for q in L if q['space'] in(r[5] if len(r)>5 else [i]) or f"{q['space']}:{q['n']}" in(r[5] if len(r)>5 else []))
        arts.append(f'<article id="room-{i}" hidden><p class="where">{esc(where)}</p><h2 tabindex="-1">{esc(t)}</h2>'+(f'<div class="cmps">{cm}</div>' if cm else '')+'<div class="read">'+''.join(a for a,_ in N)+'</div>'+('<div class="strip">'+''.join(fig(*x) for x in F)+'</div>' if F else '')+(f'<details class="read tech"><summary>Where the photographers stood, in numbers</summary>{"".join(b for _,b in N)}</details>' if any(b for _,b in N) else '')+'<nav class="turn"></nav></article>')
    grid+='</div>'
def story(k):
    o=''
    for n,m in enumerate(J[k],1): o+=f'<li><div class="say"><h3>{esc(m["title"])}</h3><p>{inline(m["text"])}</p>'+(f'<p class="more"><a href="#room/{m["room"]}">{esc(names[m["room"]])}</a></p>' if m.get('room') else '')+'</div><div class="show">'+''.join(fig(p,*(C.get(p) or caption(p.split('/')[-1]))) for p in m['pics'] if os.path.exists(K+p) and not(PUB and HOLD.search(p)))+'</div></li>'
    return o
src=''
for k in dict.fromkeys(['photograph','colour picture','drawing','plan','inquiry','book','article','surviving object','wreck','video still','web page',*[s['kind'] for s in SRC]]):
    Q=[s for s in SRC if s['kind']==k]
    if Q: src+=f'<details><summary>{esc(J["kinds"].get(k,k))} <span>{len(Q)}</span></summary><ul>'+''.join(f'<li>'+(f'<a href="{esc(s["url"])}">{esc(s["title"])}</a>' if s.get('url') else esc(s['title']))+(f', {esc(str(s["by"]))}' if s.get('by') else '')+(f', {esc(str(s["year"]))}' if s.get('year') else '')+f'. <span class="use">{esc(s.get("used_for") or "")}</span> <small>{esc(str(s.get("rights") or ""))}</small></li>' for s in Q)+'</ul></details>'
# ---- the swatch book: materials.json, places in the photographs in swatch_boxes.json (x0,y0,x1,y1 in shares of the picture, 1 = turned a quarter to the right)
BX=json.load(open(H+'/swatch_boxes.json')); KD=[('cloth','Fabrics'),('carpet','Carpets and rugs'),('floor tile','Floors and tiles'),('wood','Woods'),('leather','Leather'),('wall glass china','Walls, glass and china')]
def piece(p,box,turn=0,relief=None,tint=None):
    n=hashlib.sha1(f'{p}{os.path.getmtime(p)}{box}{turn}{relief}{tint}'.encode()).hexdigest()[:10]; a=f'i/s{n}.jpg'; used.add(a)
    if not os.path.exists(OUT+a):
        im=Image.open(relief or p).convert('RGB'); w,h=im.size; im=im.crop((int(box[0]*w),int(box[1]*h),max(int(box[2]*w),int(box[0]*w)+8),max(int(box[3]*h),int(box[1]*h)+8))); im=im.transpose(Image.ROTATE_270) if turn else im; im=ImageOps.fit(im,(420,420),Image.LANCZOS)
        if relief:   # a white surface whose pattern is only raised: lit from the upper left
            R,G,_=im.split(); im=Image.merge('RGB',[Image.eval(ImageOps.autocontrast(Image.blend(ImageOps.invert(R),G,.5),cutoff=1),lambda v,k=k:int((150+v*.41)*k)) for k in(1.,.975,.915)])
        if tint: im=Image.merge('RGB',[c.point(lambda v,k=k:min(255,int(v*(k**(1/2.2))*1.15))) for c,k in zip(im.split(),tint)])
        im.save(OUT+a,quality=82,optimize=True)
    return a
MT=json.load(open(H+'/materials.json')); sw=''; T_=WEB+'/public/tex/'; word=lambda k:GR[k][0][0].lower()+GR[k][0][1:]
for ks,t in KD:
    Q=[m for m in MT if m['kind'] in ks.split()]; sw+=f'<h3>{t}</h3><div class="sws">'
    for m in Q:
        ours=piece(T_+m['tex'],m['crop'],0,T_+m['relief'] if m.get('relief') else None,m.get('tint')) if os.path.exists(T_+m['tex']) else ''; f=S+'/'+m['photo'] if m['photo'] else ''; old=piece(f,BX[m['id']][:4],len(BX[m['id']])>4) if f and m['id'] in BX and os.path.exists(f) and not(PUB and '/pages/' in f) else ''
        if not ours: continue
        r_=m['room'].split('#')[0]; ev=''.join(f'<li>'+(f'<a href="{esc(e["link"])}">{esc(e["source"])}</a>' if e.get('link') else esc(e['source']))+'</li>' for e in m['evidence'])
        sw+=f'<div class="sw{"" if old else " one"}"><div class="duo">'+(f'<img loading="lazy" src="{old}" width="420" height="420" alt="The old picture">' if old else '')+f'<img loading="lazy" src="{ours}" width="420" height="420" alt="Our copy"></div><h4>{esc(m["name"])}</h4><p>{esc(m["where"])}</p><p class="gr"><span class="g{m["pattern"]}">Pattern: {word(m["pattern"])}</span> <span class="g{m["colour"]}">Colour: {word(m["colour"])}</span></p><details><summary>What we know</summary><p>{inline(m["what"])}</p>'+(f'<p><b>Our guess:</b> {inline(m["guess"])}.</p>' if m.get('guess') else '')+f'<ul>{ev}</ul></details></div>'
    sw+='</div>'
hero=next(cmp(q,'hero') for q in L if [q['space'],q['n']]==J['hero'])
T=open(H+'/page.html').read()
for a,b in dict(HERO=hero,NUM=''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in num),METHOD=story('method'),CMP=''.join(cmp(q) for q in sorted(L,key=lambda q:q['ship']!='Titanic')),GRID=grid,CLOTH=sw,NS=str(len(MT)),ARTS=''.join(arts),WRONG=story('mistakes'),BAR=bar,SRC=src,NT=str(sum(q['ship']=='Titanic' for q in L)),NL=str(len(L)),GS=str(g['G'])).items(): T=T.replace('{{'+a+'}}',b)
open(OUT+'index.html.tmp','w').write(T); os.replace(OUT+'index.html.tmp',OUT+'index.html')
for a,b in(('@fontsource-variable/libre-franklin/files/libre-franklin-latin-wght-normal.woff2','franklin.woff2'),('@fontsource/goudy-bookletter-1911/files/goudy-bookletter-1911-latin-400-normal.woff2','goudy.woff2')):
    if not os.path.exists(OUT+'f/'+b): open(OUT+'f/'+b,'wb').write(open(f'{S}/web_next/node_modules/{a}','rb').read())
old=[f for f in os.listdir(OUT+'i') if 'i/'+f not in used]; [os.remove(OUT+'i/'+f) for f in old]
print(len(MT),'swatches,',len(arts),'rooms,',len(L),'photographs,',len(used)//2,'pictures,',round(sum(os.path.getsize(OUT+u) for u in used)/1e6),'MB; taken away',len(old),'; cards',g,'; left',re.findall(r'\{\{\w+\}\}',T))
# ---- the same table of sources as a plain file for the repository
o=['# Sources','',f'{len(SRC)} entries, grouped by kind; some join several pages of one site, all links are in `sources.json`. Written by `page.py`, change `sources.json`. Rights of pictures on Wikimedia Commons and at the Library of Congress were asked there on 25 December 2026.','']
def row(s):
    who=', '.join(str(x) for x in(s.get('by'),s.get('year')) if x) or 'no name or year'; more=s.get('more_urls') or []; more=f' (+{len(more)} more)' if more else ''
    return f"- **{s['title']}** ({who}). {s.get('url') or 'No link.'}{more} Rights: {s.get('rights')}. Rooms: {', '.join(s.get('rooms') or []) or 'all'}."
for k in dict.fromkeys(s['kind'] for s in SRC): Q=[s for s in SRC if s['kind']==k]; o+=['## '+J['kinds'].get(k,k)+f' ({len(Q)})','',*map(row,Q),'']
Q=[s for s in SRC if re.search(r'not noted|not settled|BY-NC|ask before|name the museum|belongs to|Browne',str(s.get('rights'))+str(s.get('by')))]
o+=['## To settle before anything is published','','Francis Browne died on 7 July 1960. Commons lists his pictures as public domain, and in the United States everything published before 1931 is. Where rights last seventy years after death they end with 2030, and the Father Browne Collection claims them.','',*map(row,Q),'']
open(H+'/SOURCES-TABLE.md','w').write('\n'.join(o)); print(len(Q),'sources with rights to settle')
