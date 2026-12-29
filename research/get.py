import json,re,urllib.parse,urllib.request,time,os
UA={'User-Agent':'historic-interior-research/0.1'}
os.makedirs('refs',exist_ok=True)
T={'rau_adeck':'Grand Staircase aboard the RMS Olympic (William H. Rau 1911).jpg','rau_boatdeck':"Olympic's 1st Class Grand Staircase Boat Deck Level.jpg",'rau_clock':'Honour & Glory crowning Time clock.jpg','wsl_1911':'Olympic & Titanic Grand Staircase.jpg','pre1914':'Olympic First Class Staircase.jpg','brochure1912':'Drawing of the Grand Staircase onboard the RMS Titanic from the 1912 promotional booklet.jpg','aft_welch':'Olympic 1st Class Aft Staircase ADeck Level.jpg','sideplan':'Olympic and Titanic Side Plan 1911.png','boatplan':'Titanic Boat Deck plan with lifeboats.png'}
q=urllib.parse.urlencode(dict(action='query',format='json',prop='imageinfo',iiprop='url|size|extmetadata',titles='|'.join('File:'+v for v in T.values())))
d=json.load(urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+q,headers=UA)))
inv={'File:'+v:k for k,v in T.items()}; log=[]
for p in d['query']['pages'].values():
    k=inv[p['title']]; i=p['imageinfo'][0]; m=i['extmetadata']; c=lambda n:re.sub('<[^>]+>','',m.get(n,{}).get('value','')).strip()
    dst='refs/'+k+os.path.splitext(i['url'].split('?')[0])[1].lower()
    for a in range(4):
        try: open(dst,'wb').write(urllib.request.urlopen(urllib.request.Request(i['url'],headers=UA),timeout=60).read()); break
        except Exception as e: print(k,e); time.sleep(8*(a+1))
    log.append(dict(key=k,title=p['title'],page=i['descriptionurl'],license=c('LicenseShortName'),artist=c('Artist'),date=c('DateTimeOriginal')[:40],desc=c('ImageDescription')[:300]))
    time.sleep(2)
json.dump(log,open('refs/sources.json','w'),indent=1)
for l in log: print(l['key'],'|',l['license'],'|',l['artist'],'|',l['desc'][:200])
