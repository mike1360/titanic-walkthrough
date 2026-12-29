"""people.py: turns the tables of PASSENGERS.md into web_next/src/people.json, which the deck plan and the walk use to say who had a room.
Each entry: r rooms ('C-62', or 'DECK:name on the plan'), or 1 = one of these rooms, w who, n the same without ages, f what became of them, h how we know, g grade (P document or testimony of the time, S later researchers, G uncertain), s sources, a further words to find them by."""
import json,re,sys
L=open('PASSENGERS.md').read().split('\n'); part=''; rows=[]
for l in L:
    if l.startswith('## '): part=l[3:4]
    if l.startswith('|') and not l.startswith('|---') and part in '2345':
        c=[x.strip() for x in l.strip('|').split('|')]
        if c[0] in('Room','Section') or len(c)<6: continue
        rows.append((part,*c[:6]))
CODE=[(r'^L$','The printed list of 10 April 1912'),(r'^T$','Own words or testimony'),(r'^R$','Later researchers'),(r'^T: ','Testimony: '),(r'^T, his book: ','His own book: '),(r'^T, interview of 1955','An interview of 1955'),(r'^T \(diary\)','A diary,'),(r'^T \(','Testimony ('),(r'^T in ','Told in '),(r'^R: ','Later researchers: '),(r'^R; ','Later researchers; '),(r'^L twice','Twice on the printed list of 10 April 1912')]
def how(t):
    for a,b in CODE: t=re.sub(a,b,t)
    t=re.sub(r'\bL\b','the printed list of 10 April 1912',t); t=re.sub(r'(?<![.\w])T\b(?!\.)','own words or testimony',t); t=re.sub(r'(?<![.\w])R\b(?!\.)','later researchers',t); return t[0].upper()+t[1:]
SPECIAL={'both saved: 5, Calderhead then 7':'both saved in boat 5; Mr Calderhead then moved to boat 7','all saved: D, 2 and 2':'all saved, in boats D, 2 and 2','both saved: 7 or 5; 5, then 7':'both saved: Mr McGough in boat 7 or 5, Mr Flynn in boat 5, then 7','all saved: Mrs Nye and Miss Brown 11, the other two 14, then D':'all saved: Mrs Nye and Miss Brown in boat 11, the other two in boat 14, then D','all saved: D; 10; 10 or 12':'all saved: Miss Troutt in boat D, Miss Keane in 10, Miss Webber in 10 or 12','all saved: 11, Ruth in 13':'all saved in boat 11, Ruth in boat 13','Lightoller saved, B; Pitman 5; Lowe 14; the others lost':'','both saved: 13; not certain':'both saved: Miss Slayter in boat 13, for Miss Kelly the boat is not certain','all saved: 10 by the Lifeboat Project, 16 in older lists':'all saved, in boat 10 by the Lifeboat Project, 16 in older lists','saved: 9; 15':'both saved, in boats 9 and 15'}
def fate(t):
    t=SPECIAL.get(t,t); t=re.sub(r'\bsaved, (\d{1,2}|[A-D])\b',r'saved in boat \1',t); t=re.sub(r'\b(he|she|they) in (\d{1,2}|[A-D])\b',r'\1 in boat \2',t); return (t[:1].upper()+t[1:]).rstrip('.')+'.' if t else ''
src=lambda t:[[a,b] for a,b in re.findall(r'\[([^\]]+)\]\(([^)\s]+)\)',t)][:3]
grade=lambda t:'G' if re.match(r'^(P for|P / G|G\b|S / G)',t) or 'G for the cabin' in t else 'S' if t.startswith(('S','P / S')) else 'P'
def bare2(w):
    w=re.sub(r'\s*\([^)]*\)','',w); w=re.split(r'; (?!George Rheims)| The list adds',w)[0]; w=re.sub(r', berths? \d\b','',w).replace('; ',' and ')
    return re.sub(r'\s+',' ',w).replace(' ,',',').strip(' ,.')
def who(w): return re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',w)
OUT=[]
def put(r,w,f,h,g,s,a='',alt=0,n=None):
    e=dict(r=r,w=w,n=n or bare2(w),f=f,h=h.rstrip('.')+'.',g=g,s=s)
    if alt: e['or']=1
    if a: e['a']=a
    OUT.append(e)
find=lambda key,col=2:[q for q in rows if key in q[col]][0]
ALIAS={'Margaret Brown (44)':'molly unsinkable','Edith Rosenbaum':'russell pig fashion','John Jacob Astor':'jj colonel madeleine force','Countess of Rothes':'leslie noelle','Michel Navratil':'orphans momon','Bruce Ismay':'j chairman white star','Isidor Straus':'macy macys congressman','Thomas Andrews':'designer builder shipbuilder','Jacques Futrelle':'writer author','W. T. Stead':'editor writer','Francis Browne':'father photographer jesuit','Archibald Butt':'president taft','Archibald Gracie':'historian author','Benjamin Guggenheim':'ben','Duff Gordon (49)':'lucile','John Thayer':'jack','Dorothy':'gibson','Karl Behr':'tennis','Lawrence Beesley':'teacher','Hudson Allison':'lorraine loraine','Charles Hays':'railway grand trunk','George Widener':'','Harry Widener':'library book collector','Frank Millet':'artist','Elizabeth Shutes':''}
for part,room,w,f,h,g,s in rows:
    if part not in '234': continue
    C=re.findall(r'\b[A-G]-\d{1,3}\b',room)
    if not C or 'compiled data write' in room or room.startswith('G-73'):
        # no number: the deck, if it is known, and the words of the list about the room
        dk=re.match(r'^([A-G]) Deck',room) or re.search(r', ([A-G]) Deck$',room); at=dk[1] if dk else ''
        if 'compiled data write' in room: continue
        whom,fates=who(w),f; P_=[x.strip() for x in whom.split(';')]; F_=[x.strip() for x in f.split(';')]
        if room=='D Deck, no number' and len(P_)==len(F_): 
            for a,b in zip(P_,F_): put([],a,fate(b),how(who(h)),grade(g),src(s)); OUT[-1].update(d=at,c=int(part)-1,p=room)
            continue
        put([],whom,fate(f),how(who(h)),grade(g),src(s)); OUT[-1].update(d=at,c=int(part)-1,p=room); continue
    w=who(w); put(C,w,fate(f),how(who(h)),grade(g),src(s),next((v for k,v in ALIAS.items() if k in w),''),int(' or ' in room))
# servants and others who had a number of their own, told in the line of their family
def own(key,room,w,f,h=None,g=None,a=''):
    q=find(key); put([room],w,fate(f),h or how(who(q[4])),g or grade(q[5]),src(q[6]),a)
LIST='The printed list of 10 April 1912'; RES='Later researchers'
own('Ella White','C-99','Nellie Bessette (39), maid of Ella White','saved, 8',LIST,'P'); own('Ella White','C-120','Sante Righini (22), servant of Ella White','lost',LIST,'P')
own('Isidor Straus','C-97','Ellen Bird (31), maid of Ida Straus','saved, 8',LIST,'P'); own('Isidor Straus','C-95','John Farthing (57), valet of Isidor Straus','lost',RES,'S')
own('Víctor Peñasco','C-109','Fermina Oliva (39), maid of Josefa Peñasco','saved, 8',LIST+'; compiled data say C-105','P'); own('George Widener','C-130','Amalie Gieger (35), maid of Eleanor Widener','saved, 4',RES,'S'); own('George Widener','C-132','Edwin Keeping (33), valet of George Widener','lost',RES,'S')
own('Arthur Ryerson','B-61','Victorine Chaudanson (36), maid of Emily Ryerson','saved, 4',RES,'S'); own('Charlotte Cardeza','B-101','Gustave Lesueur (35), valet of Thomas Cardeza','saved, 3',LIST+' adds a 101 to the family’s line. We read it as B-101, for him','G')
# the crew: rooms by their names on the plan
def crew(key,at,w=None,f=None,h=None,g=None,a='',n=None):
    q=[q for q in rows if q[0]=='5' and key in q[1]+q[2]][0]; put(at,w or who(q[2]),fate(f if f is not None else q[3]),h or how(who(q[4])),g or grade(q[5]),src(q[6]),a,n=n)
PL='Rooms by the plan'
crew('Edward John Smith',['BOAT:Captain’s sitting room','BOAT:Captain’s bedroom','BOAT:Captain’s bath room'],'Edward John Smith (62), captain','lost',PL,a='ej commander')
for nm,at,f in(('Henry Wilde (39), chief officer','Chief officer’s cabin','lost'),('William Murdoch (39), first officer','First officer’s cabin','lost'),('Charles Lightoller (38), second officer','Second officer’s cabin','saved, B'),('Herbert Pitman (34), third officer','Third officer’s cabin','saved, 5'),('Harold Lowe (29), fifth officer','Fifth officer’s cabin','saved, 14'),('James Moody (24), sixth officer','Sixth officer’s cabin','lost')): crew('Henry Wilde',['BOAT:'+at],nm,f,PL,'S')
crew('Joseph Boxhall',['BOAT:Fourth officer’s cabin'],'Joseph Boxhall (28), fourth officer','saved, 2',PL,'S')
crew('Jack Phillips',['BOAT:Marconi room','BOAT:Marconi operators’ bedroom','BOAT:Marconi silent room'],'Jack Phillips (25) and Harold Bride (22), Marconi operators',a='wireless radio telegraph'); crew('Stephen Weart Blackwell',['BOAT:Stateroom T']); crew('Thomas McCawley',['BOAT:Gymnasium'],'Thomas McCawley (36), instructor of the gymnasium')
crew('Hugh McElroy',['C:Enquiry office','C:Purser’s office','C:Purser’s bedroom'],a='enquiry'); crew('August Weikman',['C:Barber’s shop, first class'],'August Weikman (51) and Arthur White (37), barbers'); crew('O’Loughlin',['C:Surgeon','C:Second room of the surgeon','C:Surgery','C:Assistant surgeon'],a='doctor'); crew('Samuel Hemming',['C:Lamp trimmer and storekeeper'],'Samuel Hemming (43), lamp trimmer, and John Foley (46), storekeeper'); crew('John Hutchinson',['E:Carpenter and joiner’s cabin','C:Carpenter’s shop'])
crew('Luigi Gatti',['B:Restaurant manager’s office','C:Restaurant manager','B:Chef’s office','E:Restaurant chef’s cabin']); crew('Ernest Corben',['D:Printer’s room'],'Ernest Corben (27) and Abraham Mishellany (52), printers'); crew('George Kemish',['D:Firemen’s quarters, 54 men','F:Firemen’s quarters, 53 men'],'George Kemish (22) and William Taylor (28), firemen',f='saved: 9; 15'); crew('John Poingdestre',['E:Seamen’s quarters, 44 men'],'John Poingdestre (27), able seaman')
crew('George Cavell',['E:Trimmers’ quarters, 24 men'],'George Cavell (22), trimmer'); crew('Hichens',['E:Quartermasters’ cabin, six men'],'The quartermasters Bright (42), Hichens (29), Humphreys (52), Olliver (27), Perkis (37), Rowe (32) and Wynn (41)','all seven saved',n='The quartermasters'); crew('Henry Bailey',['E:Masters-at-arms’ cabin'],'Henry Bailey (46) and Thomas King (42), masters-at-arms','Bailey saved, 16; King lost'); crew('Charles Joughin',['E:Baker and second chef’s cabin'],'Charles Joughin (32), chief baker'); crew('Samuel Rule',['E:Assistant stewards’ cabin, eight men'],n='Samuel Rule and seven more')
crew('Frederick Ray',['E:Stewards’ quarters, 42 men','E:Second class stewards’ quarters, 16 men','E:First class stewards’ quarters, 24 men'],'Table stewards, among them Frederick Ray (32), William Burke (31), Henry Etches (41) and Herbert Cave (34)','Ray saved, 13; Burke saved, 10; Etches saved, 5; Cave lost',n='Table stewards'); crew('Annie Robinson',['E:Two stewardesses','C:Stewardess’s cabin','E:Stewardess’s cabin'],'Stewardesses: Annie Robinson (40), Elizabeth Leather (41), Violet Jessop (24), Evelyn Marsden (28), Mary Sloan (45)','all saved: Mrs Robinson in boat 11; Leather, Jessop and Marsden in 16; Miss Sloan in D or 4',n='Stewardesses'); crew('Wallace Hartley',['E:Musicians’ cabin','E:Musicians, five berths'],n='The musicians',a='band orchestra violin music'); crew('Herbert Klein',['E:Barber’s shop, second class'],'Herbert Klein (33), barber')
crew('George Dodd',['F:Third class stewards, 42 berths'],h='Testimony: Wheat pointed his room out on the plan, by the Turkish baths. Which one it is on our plan is not certain',g='G'); crew('Maude Slocombe',['F:Turkish bath attendants','F:Turkish bath stewardesses','F:Cooling room of the Turkish baths'],n='The bath attendants'); crew('Joseph Bell',['F:Chief engineer'],'Joseph Bell (50; other lists 51), chief engineer','lost',PL); crew('William Gwinn',['F:Two mail clerks','G:Post office','O:Mail room'],n='The five mail clerks',a='postal post'); crew('James Kieran',['F:Third class stewards, 34 berths'],n='Third class stewards'); crew('Charles Hendrickson',['G:Leading firemen’s quarters, 15 men']); crew('Frederick Scott',['G:Greasers’ quarters, 30 men'],'Frederick Scott (28) and Thomas Ranger (29), greasers')
crew('Frederick Wright',['G:Squash racket court','F:Baggage master and squash racquets professional'],'Frederick Wright (24), squash racket professional'); crew('Peter Sloan',['E:Electrical store','O:Switchboard platform'],n='The electricians')
J=json.load(open('../web_next/public/plan.json')); K=J['kinds']; have=set()
for d in J['decks']:
    for o in d['rooms']:
        if re.match(r'^[A-G]-\d+$',o.get('s') or ''): have.add(o['s'])
        have.add(d['id']+':'+(o.get('n') or K[o['k']][3]))
miss=sorted({r for e in OUT for r in e['r'] if r not in have}); print(len(OUT),'entries,',len({r for e in OUT for r in e['r']}),'rooms; not on the plan:',miss)
for e in OUT:
    if e['r'] and not any(':' in r for r in e['r']): e['c']=1 if e['r'][0] not in('D-56','E-101','F-33','F-2','F-8','E-77','E-121','G-6','F-38') else 2 if e['r'][0] in('D-56','E-101','F-33','F-2','F-8','E-77') else 3
json.dump(OUT,open('../web_next/src/people.json','w'),ensure_ascii=False,separators=(',',':'))
if 'show' in sys.argv:
    for e in OUT: print('/'.join(e['r']),'|',e['n'],'|',e['f'],'|',e['g'],'|',e['h'][:110])
