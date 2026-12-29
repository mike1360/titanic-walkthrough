"""everyone.py: all the other passengers, for the search in the deck plan: those whose cabin nobody knows. Writes web_next/src/everyone.json as rows [name, class, age, 1 saved or 0 lost, boat, home].
From the list in Wikipedia, "Passengers of the Titanic" (CC BY-SA 4.0), read on 25 December 2026 (refs4/everyone_raw.json, made with the scratch parser), compared name by name with the titanic3 list of Vanderbilt University.
People who already stand in people.json are left out: they must never appear twice, once with and once without a cabin."""
import json,re,unicodedata
W=json.load(open('refs4/everyone_raw.json')); P=json.load(open('../web_next/src/people.json'))
pl=lambda t:re.sub(r'\s+',' ',re.sub(r'[^a-z ]',' ',unicodedata.normalize('NFD',t.lower().replace('ø','o').replace('ö','o').replace('’','').replace("'",'')).encode('ascii','ignore').decode())).strip()
# both lists agree that these were lost; the table's colour in the first list says otherwise
FIX={'Sjöstedt, Mr. Ernst Adolf':dict(saved=False),'Lam, Mr. Len':dict(saved=False),'Pears, Mr. Bill Clinton':dict(n='Pears, Mr. Thomas Clinton'),'':dict(n='Landergren, Miss Aurora Adelia'),'Reuchlin, The Honourable Mr. Johan George':dict(n='Reuchlin, Jonkheer Johan George')}   # the second list has these names right
TITLE={'Mr':'Mr','Mrs':'Mrs','Miss':'Miss','Master':'Master','Dr':'Dr','Colonel':'Colonel','Rev':'Rev','Major':'Major','Captain':'Captain','Father':'Father','Doña':'','Don':'','Ms':'Ms'}
def name(n):
    """'Astor, Colonel John Jacob IV' -> 'Colonel John Jacob Astor IV'"""
    n=n.strip('| '); job=''; m=re.match(r'^and ([a-z ]+), (.*)$',n)
    if m: job=m[1]; n=m[2]
    also=re.search(r'\((?:alias|aka) ([^)]*)\)',n); born=re.search(r'\(née ([^)]*)\)',n); n=re.sub(r'\([^)]*\)','',n).strip()
    if ',' in n: a,b=[x.strip() for x in n.split(',',1)]
    elif ' ' in n: b,a=n.rsplit(' ',1)
    else: a,b=n,''
    suf=re.search(r'\b(I{1,3}|IV|Jr\.?|Sr\.?)$',b); s=' '+suf[1].rstrip('.') if suf else ''; b=b[:suf.start()].strip() if suf else b
    b=re.sub(r'^(\w+)\.',lambda m:TITLE.get(m[1],m[1]),b); t=re.sub(r'\s+',' ',f'{b} {a}{s}').strip().replace('"','”'); t=re.sub(r'”([^”]*)”',r'“\1”',t)
    return t+(f', {job}' if job else ''),(born[1] if born else ''),(also[1].strip('" ') if also else '')
T=[(e,' '+pl(re.sub(r'\([^)]*\)','',e['w'])+' '+pl(e['n']))+' ') for e in P if not e['r'] or not any(':' in r for r in e['r']) or 'passenger' in e['w']]
NICK={'bess waldo allison':'bess','mildred brown':'mildred brown','renee harris':'renee','sadie compton':'sara compton'}
def known(n,cls):
    q=re.sub(r'\(.*?\)','',n); nick=re.findall(r'"([^"]*)"',n)
    if q.startswith('and '): q=re.sub(r'^and [^,]*, ','',q); toks=pl(q).split(); sur=toks[-1]; giv=toks[:-1]
    else: a,_,b=q.partition(','); sur=pl(a).split()[-1] if pl(a) else ''; giv=pl(b).split(); giv+=pl(a).split()[:-1]
    giv=[g for g in giv+[x for k in nick for x in pl(k).split()] if g not in('mr','mrs','miss','master','dr','colonel','major','captain','rev','sir','lady','dona') and len(g)>2]
    for e,t in T:
        if e.get('c')==cls and f' {sur} ' in t and any(f' {g} ' in t for g in giv) and not n.startswith('Brown, Mrs. Elizabeth Cath'): return e
MAN={ # written another way in our own list
 'Allison, Mrs. Bess':1,'and cook, Miss Amelia Mary':1,'and chauffeur, Swane':1,'and maid, Miss Annie Moore Ward':1,'Dodge, Mrs. Ruth':1,'Gracie IV':1,'Leslie, Lucy':1,'Millet,':1,'Ovies y':1,'Pears, Mr.':1,'Peñasco y':1,'and maid, Doña Fermina':1,'Spedden, Mrs.':1,'Stead, Mr':1,'and maid, Miss Amelia Mayo':1,'Hoyt, Mrs. Jane':1,'Goldenberg, Mrs':1,'Navratil':1,'Björnström':1,'Mayné, Miss':1,'Lambert-Williams':1,'and maid, Miss Albina':1,'Andersson-Kink':1,'Pickard':1,'Snyder, Mrs. Nellie':1,'Sandström':1,'Ström, ':1,'and nurse, Miss Caroline Louise Endres':1}
OUT=[];SAME=[]
for w in W:
    n=w['n'].strip('| '); f=FIX.get(n,{}); n=f.get('n',n); sv=f.get('saved',w['saved']); e=known(n,w['c']) or (any(n.startswith(k) for k in MAN) and 'by hand')
    if e: SAME.append((w['c'],n,w['age'],sv,e if e=='by hand' else '/'.join(e['r']) or '-')); continue
    a,born,also=name(n); r=w['row']; boat=(r[5] if w['c']<3 else r[6]) if len(r)>(5 if w['c']<3 else 6) else ''; boat=boat if sv and re.match(r'^(\d{1,2}|[A-D])$',boat or '') else ''
    age=w['age'] if re.match(r'^\d+$',w['age'] or '') else ''; home=', '.join(q for q in (r[2:4] if w['c']==3 else r[2:3]) if q); x=[a,w['c'],age,1 if sv else 0,boat,home]
    if born or also: x.append(' '.join(q for q in(born,also) if q))
    OUT.append(x)
json.dump(OUT,open('../web_next/src/everyone.json','w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    import collections,sys
    print(len(W),'in the list;',len(SAME),'already have an entry;',len(OUT),'written', collections.Counter(o[1] for o in OUT))
    if 'same' in sys.argv: print('\n'.join(' | '.join(map(str,q)) for q in SAME if q[0]>1 or q[4]=='by hand'))
    if 'first' in sys.argv: print('\n'.join(' | '.join(map(str,q)) for q in OUT if q[1]==1))
