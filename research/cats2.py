import json,re,urllib.parse,urllib.request,time,sys
def api(**p):
    p.update(format='json',action='query')
    r=urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p),headers={'User-Agent':'historic-interior-research/0.1'})
    for a in range(4):
        try: return json.load(urllib.request.urlopen(r,timeout=40))
        except Exception as e: time.sleep(5*(a+1))
    return {}
root=sys.argv[1:]; seen=set(); todo=[(c,0) for c in root]
while todo:
    c,d=todo.pop(0)
    if c in seen: continue
    seen.add(c); r=api(list='categorymembers',cmtitle='Category:'+c,cmtype='subcat|file',cmlimit=300); time.sleep(.6)
    m=r.get('query',{}).get('categorymembers',[]); fs=[x['title'][5:] for x in m if x['ns']==6]; sub=[x['title'][9:] for x in m if x['ns']==14]
    print('##',c,len(fs),'sub:',sub); [print('  ',f[:130]) for f in fs]
    if d<1: todo+=[(s,d+1) for s in sub if re.search('Titanic|Olympic|interior|deck|boiler|engine|cabin|lifeboat|construct',s,re.I) and not re.search('memorial|film|museum|people|survivor|stamp|grave|wreck',s,re.I)]
