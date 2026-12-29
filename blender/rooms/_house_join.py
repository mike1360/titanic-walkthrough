"""Puts rooms/_house.py (Titanic's officers' house, wheelhouse and bridge) into rooms/boatdeck.py.
python rooms/_house_join.py            checks that every line to change is there exactly once, and writes nothing
python rooms/_house_join.py --write    keeps a copy in bak/ and writes boatdeck.py"""
import re,sys,os,time
HERE=os.path.dirname(os.path.abspath(__file__))
L=[ # what, old text (or a pattern, when it starts with 're:'), new text
('load the new file',"KIND=dict(arch=archwin,sash=sashwin,door=door,lamp=lampb,port=port,louvre=louvre)\n","KIND=dict(arch=archwin,sash=sashwin,door=door,lamp=lampb,port=port,louvre=louvre)\nexec(open('rooms/_house.py').read())   # officers' house, wheelhouse and bridge as Titanic had them; sets OX, HO, HSK, nose, N0, WF, WA, RY0, RY1, MOVE\n"),
('width and height of the house',"OX=22.9; HO=9.4\n",""),
('hole in the deck',"SK=[(-OX,OX,0,85.6),","SK=[*HSK,"),
('curve of the bridge front',"re:BX=46\\.3; nose=lambda x:[^\\n]*\\n","BX=46.3\n"),
('old house, windows','re:so=\\[\\(\'s\',c,\'sash\'\\)[^\\n]*\\nso=\\[w for w in so[^\\n]*\\n',""),
('old house, walls','re:house\\(-OX,OX,0,85\\.6,0,HO,so[^\\n]*\\n',""),
('old casing of the forward funnel',"box('paint',-10.4,10.4,46,82,HO,HO+3.4); ",""),
('cowls on the house roof',",(-15,30,HO+.1,90),(15,30,HO+.1,90)",""),
('kerb along the deck edge, now ends at the wing cab',"box('paint',X-.18,X+.18,-360,111,0,.22)","box('paint',X-.18,X+.18,-360,108.3,0,.22)"),
('old bridge',"re:screen\\(NF,0,4\\.3\\); tube\\(.*?exec\\(open\\('rooms/_bridge\\.py'\\)\\.read\\(\\)\\)\\n",""),
('aerial leads, now to the insulator over the silent room',"wire((x,28,136.+2.-9.*.78),(x*.3,28,HO+1.),.035,3,0.)","wire((x,28,136.+2.-9.*.78),(-8.6+x*.02,22.75,HO+2.75),.035,3,0.)"),
('front of the house on A Deck, now in the new file',"rect('farwhite',WY(110.8,1),-46,46,-9.5,0); fdeck(108,127.5,-9.5,2);","fdeck(113.4,127.5,-9.5,2);"),
('draw the new house, and more places to look from',"re:(?m)^(eyes=\\[\\(s\\*x,y,z\\) for s in\\(1,-1\\) for x in\\(33,\\))","house_all()\n\\1"),
('places to look from',"re:(?m)^(eyes\\+=\\[[^\\n]*N0-6[^\\n]*)\\n","\\1; eyes+=HEYES\n"),
('views',"re:(?m)^def nav\\(\\): return None","VIEWS.update(HVIEWS)\ndef nav(): return None"),
('zones of brightness: bridge and wheelhouse',"eye=[[-13.6,13.6,WF+.3,N0-.4,0,8.6,1.75],[-14,14,WA,WF-.3,0,8.8,3.1]]","eye=[[-13.7,13.7,WO+.1,N0-.3,0,8.5,1.75],[-9.8,9.8,WA,WF-.2,0,8.5,3.1]]"),
]
def join(s):
    bad=[]
    for what,old,new in L:
        if old.startswith('re:'):
            n=len(re.findall(old[3:],s,re.S if '.*?' in old else 0))
            if n==1: s=re.sub(old[3:],new.replace('\n','\n'),s,count=1,flags=re.S if '.*?' in old else 0)
        else:
            n=s.count(old)
            if n==1: s=s.replace(old,new)
        if n!=1: bad.append((what,n))
    return s,bad
if __name__=='__main__':
    p=HERE+'/boatdeck.py'; a=open(p).read(); b,bad=join(a)
    for what,n in bad: print('found',n,'times instead of once:',what)
    if bad: sys.exit(1)
    if '--write' in sys.argv:
        k=HERE+'/../bak/boatdeck_'+time.strftime('%m%d_%H%M')+'.py'; open(k,'w').write(a); open(p,'w').write(b); print('written; the old file is',os.path.normpath(k))
    else: print(len(L),'changes, each found once. Nothing written.')
