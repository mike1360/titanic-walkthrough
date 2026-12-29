import json,sys,re,urllib.parse,urllib.request,time
def api(**p):
    p.update(format='json',action='query')
    r=urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p),headers={'User-Agent':'historic-interior-research/0.1'})
    return json.load(urllib.request.urlopen(r,timeout=40))
c=lambda s:re.sub('<[^>]+>','',s).replace('\n',' ').strip()[:60]
seen=set()
def show(d):
    for p in d.get('query',{}).get('pages',{}).values():
        if p['title'] in seen or 'imageinfo' not in p: continue
        seen.add(p['title']); i=p['imageinfo'][0]; m=i['extmetadata']
        g=lambda k:c(m.get(k,{}).get('value',''))
        print(p['title'],'|',i['width'],'x',i['height'],'|',round(i['size']/1e6,1),'MB |',g('LicenseShortName'),'|',g('DateTimeOriginal'),'|',g('Artist'))
for q in ['Olympic staircase','Titanic staircase','Titanic deck plan','Olympic Titanic plan 1911','Titanic clock Honour Glory','Olympic liner interior 1911']:
    print('## search',q); show(api(generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=25,prop='imageinfo',iiprop='url|size|extmetadata')); time.sleep(1)
for k in ['Grand Staircase of the Titanic','Grand staircases of the Olympic class ocean liners','Interior of RMS Olympic','Interiors of RMS Olympic','Interior of RMS Titanic','Deck plans of RMS Titanic','Plans of RMS Titanic','RMS Olympic','RMS Titanic']:
    s=api(list='categorymembers',cmtitle='Category:'+k,cmtype='subcat',cmlimit=60)['query']['categorymembers']
    print('## cat',k,'subcats:',[x['title'][9:] for x in s])
    if k not in('RMS Olympic','RMS Titanic'): show(api(generator='categorymembers',gcmtitle='Category:'+k,gcmtype='file',gcmlimit=60,prop='imageinfo',iiprop='url|size|extmetadata'))
    time.sleep(1)
