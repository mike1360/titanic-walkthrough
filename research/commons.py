import json,sys,urllib.parse,urllib.request
def api(**p):
    p.update(format='json',action='query')
    r=urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p),headers={'User-Agent':'historic-interior-research/0.1'})
    return json.load(urllib.request.urlopen(r,timeout=40))
seen=set()
for q in sys.argv[1:]:
    print('##',q)
    d=api(generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=20,prop='imageinfo',iiprop='url|size|mime|extmetadata')
    for p in sorted(d.get('query',{}).get('pages',{}).values(),key=lambda x:x['index']):
        if p['title'] in seen: continue
        seen.add(p['title']); i=p['imageinfo'][0]; m=i['extmetadata']
        g=lambda k:m.get(k,{}).get('value','')
        import re
        c=lambda s:re.sub('<[^>]+>','',s).replace('\n',' ')[:70]
        print(p['title'],'|',i['width'],'x',i['height'],'|',round(i['size']/1e6,1),'MB |',c(g('LicenseShortName')),'|',c(g('DateTimeOriginal')),'|',c(g('Artist')))
