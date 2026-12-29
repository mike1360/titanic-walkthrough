import json,re,urllib.parse,urllib.request,time,os,hashlib
UA={'User-Agent':'historic-interior-research/0.1'}
src=open('get2.py').read(); T=eval(re.search(r'^T=(\{.*\})$',src,re.M).group(1))
def meta(ts):
    q=urllib.parse.urlencode(dict(action='query',format='json',prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=1280,titles='|'.join('File:'+v for v in ts)))
    return json.load(urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+q,headers=UA),timeout=30))['query']['pages'].values()
inv={'File:'+v:k for k,v in T.items()}; log=[]
for p in meta(T.values()):
    k=inv.get(p['title'])
    if not k or 'imageinfo' not in p: print('MISSING',p['title']); continue
    i=p['imageinfo'][0]; m=i['extmetadata']; c=lambda n:re.sub('<[^>]+>','',m.get(n,{}).get('value','')).strip()
    log.append(dict(key=k,title=p['title'],page=i['descriptionurl'],size=[i['width'],i['height']],license=c('LicenseShortName'),artist=c('Artist'),date=c('DateTimeOriginal')[:40],desc=c('ImageDescription')[:300]))
    have=[f for f in os.listdir('refs2') if f.startswith(k+'.')]
    if have or k=='c_brochure': continue
    u=i.get('thumburl') or i['url']; dst='refs2/'+k+os.path.splitext(u.split('?')[0])[1].lower()
    try: b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=12).read(); open(dst,'wb').write(b); print('ok',k,len(b))
    except Exception as e: print('fail',k,e)
    time.sleep(2)
json.dump(log,open('refs2/sources.json','w'),indent=1)
for l in log: print(l['key'],l['size'],'|',l['license'],'|',l['date'],'|',l['artist'][:30],'|',l['desc'][:130].replace('\n',' '))
