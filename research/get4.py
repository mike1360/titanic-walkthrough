import json,re,urllib.parse,urllib.request,time,os,sys
UA={'User-Agent':'historic-interior-research/0.1'}; T=json.loads(sys.argv[1])
q=urllib.parse.urlencode(dict(action='query',format='json',prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=1280,titles='|'.join('File:'+v for v in T.values())))
P=json.load(urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+q,headers=UA),timeout=30))['query']['pages'].values(); inv={'File:'+v:k for k,v in T.items()}; log=json.load(open('refs2/sources.json'))
for p in P:
    k=inv.get(p['title'])
    if not k or 'imageinfo' not in p: print('MISSING',p['title']); continue
    i=p['imageinfo'][0]; m=i['extmetadata']; c=lambda n:re.sub('<[^>]+>','',m.get(n,{}).get('value','')).strip(); e=dict(key=k,title=p['title'],page=i['descriptionurl'],size=[i['width'],i['height']],license=c('LicenseShortName'),artist=c('Artist'),date=c('DateTimeOriginal')[:40],desc=c('ImageDescription')[:300]); log=[x for x in log if x['key']!=k]+[e]
    u=i.get('thumburl') or i['url']
    try: b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=15).read(); open('refs2/'+k+os.path.splitext(u.split('?')[0])[1].lower(),'wb').write(b); print('ok',k,e['size'],e['license'],e['date'],'|',e['desc'][:200])
    except Exception as x: print('fail',k,x)
    time.sleep(2)
json.dump(log,open('refs2/sources.json','w'),indent=1)
