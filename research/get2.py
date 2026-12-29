import json,re,urllib.parse,urllib.request,time,os
UA={'User-Agent':'historic-interior-research/0.1'}
T={'c_3rdcabin':'3rd Class Cabin.jpg','c_boats_olympic':'Lifeboats on Olympic Boat Deck.jpg','c_gym_deck':'Titanic outdoor gym.jpg','c_portboats':"Port's lifeboats on Titanic.jpg",'c_boatdeck':'Boat Deck of Titanic.jpg','c_smith':'Titanic and Captain Smith.jpg','c_mcelroy':'Chief Purser McElroy and Captain Edward Smith, RMS Titanic, 11 April 1912.jpg','c_2ndboat':'Titanic portside second class boat deck.jpg','c_b21':'B-21.jpg','c_a37':"Titanic's cabin A-37.png",'c_boilers':"Olympic's boilers.jpg",'c_crane':'A Floating Crane lifting a Boiler on board the Olympic, 9 November 1910, Fig 41 (The Shipbuilder special numbers Olympic).jpg','c_rau_deck':'Wrau-olympic-deck.jpg','c_browne_pass':'Passengers of the RMS Titanic.jpg','c_newboats':"RMS Olympic's new lifeboats.jpg",'c_plans':'Titanic plans.jpg','c_origplans':'Titanic Original Plans.jpg','c_boatplan':'Titanic boat deck plan.png','c_brochure':'Brochure for White Star Line’s Two Ships “Olympic” and “Titanic” WDL11257.pdf'}
q=urllib.parse.urlencode(dict(action='query',format='json',prop='imageinfo',iiprop='url|size|extmetadata',titles='|'.join('File:'+v for v in T.values())))
d=json.load(urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+q,headers=UA),timeout=40))
inv={'File:'+v:k for k,v in T.items()}; log=[]
for p in d['query']['pages'].values():
    k=inv.get(p['title'])
    if not k or 'imageinfo' not in p: print('MISSING',p['title']); continue
    i=p['imageinfo'][0]; m=i['extmetadata']; c=lambda n:re.sub('<[^>]+>','',m.get(n,{}).get('value','')).strip()
    dst='refs2/'+k+os.path.splitext(i['url'].split('?')[0])[1].lower()
    for a in range(3):
        try: open(dst,'wb').write(urllib.request.urlopen(urllib.request.Request(i['url'],headers=UA),timeout=60).read()); break
        except Exception as e: print(k,e); time.sleep(5*(a+1))
    log.append(dict(key=k,title=p['title'],page=i['descriptionurl'],size=[i['width'],i['height']],license=c('LicenseShortName'),artist=c('Artist'),date=c('DateTimeOriginal')[:40],desc=c('ImageDescription')[:300])); time.sleep(.8)
json.dump(log,open('refs2/sources.json','w'),indent=1)
for l in log: print(l['key'],l['size'],'|',l['license'],'|',l['date'],'|',l['desc'][:160].replace('\n',' '))
