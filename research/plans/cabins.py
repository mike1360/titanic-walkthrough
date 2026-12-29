"""Numbers, beds and furniture of the first class cabins, read by eye off White Star's own Titanic plan of December 1911 and tied to the traced rooms. Writes ../../blender/plans/cabins.json {deck:{room id:{n,t,s}}}
Types: S1 bed along the passage wall, sofa on a partition, second bed at the hull. S2 the same with a writing table instead of the sofa. S3 beds side by side with sofa and round table. SR sitting room.
I1 inner room, upper and lower berth, sofa, bed. I2 inner, two beds. I3 inner single. TH hull room of a trio. TI inboard room of a trio. FR front row. AS A Deck single, AT A Deck corner room.
EH, EI E Deck hull and inboard rooms, EN E Deck inner rooms. s: which partition things stand on, a = aft, f = forward, in the order given for the type."""
import json
C={}; J={d:json.load(open(f'../../blender/plans/{d}.json'))['rooms'] for d in 'ACDE'}
def bb(r): X=[p[0] for p in r['p']]; Y=[p[1] for p in r['p']]; return min(X),max(X),min(Y),max(Y)
def put(d,nums,sel,kinds=('F1','F2','F3','F4','F-SITTING','S2','S4'),t=None,s=None,skip=()):
    l=[]
    for r in J[d]:
        if r['k'] in kinds and r['id'] not in skip:
            b=bb(r)
            if sel(*b): l.append(((b[2]+b[3])/2,r['id'],r))
    l.sort(); nums=nums.split()
    if len(l)!=len(nums): print('!!',d,nums[0],nums[-1],'numbers',len(nums),'rooms',len(l),[(round(y),i) for y,i,_ in l])
    for n,(y,i,r) in zip(nums,l): C.setdefault(d,{})[i]=dict(n=n,t=t(n) if callable(t) else t,s=(s or {}).get(n,''))
S1=dict(zip('102 100 98 96 94 92 80 78 76 68 66 93 91 89 87 85 73 71 69 61 59'.split(),'af fa af fa ff aa ff ff aa ff aa fa af fa ff aa ff ff aa ff aa'.split()))
S2=dict(zip('90 88 86 84 82 83 81 79 77 75 57 64'.split(),'faaf affa faaf fffa afaf faaf affa faaf fffa afaf ffaf ffaf'.split())); S3=dict(zip('74 72 70 67 65 63'.split(),'ffaffa')); H={**S1,**S2,**S3,'55':'','62':''}
ty=lambda n:'S1' if n in S1 else 'S2' if n in S2 else 'S3' if n in S3 else 'SR'
put('C','102 100 98 96 94 92 90 88 86 84 82 80 78 76 74 72 70 68 66 64 62',lambda a,b,c,d:b<-27 and a<-40 and d<-28,t=ty,s=H)
put('C','93 91 89 87 85 83 81 79 77 75 73 71 69 67 65 63 61 59 57 55',lambda a,b,c,d:a>28 and d<-28,t=ty,s=H)
I1=dict(zip('148 146 144 140 138 136 134 132 130 128 126 127 125 123 121 119 117 115 101 99 95 112 110 108 106 104'.split(),'afaaffafafafafaffaafffaf fa'.replace(' ','')))
I2=dict(zip('124 122 116 114 109 107 105 103 97'.split(),'aaffffaaf')); I4='120 118 113 111'.split(); I3=dict(zip('60 58 56 54 52 50 53 51 49 47 45'.split(),'afafaffafaf'))
ti=lambda n:'I1' if n in I1 else 'I2' if n in I2 else 'I4' if n in I4 else 'I3'; si={**I1,**I2,**I3}
put('C','148 146 144 142 140 138 136 134 132 130 128 126 124 122 116 114 112 110 108 106 104',lambda a,b,c,d:-24<a<-20 and b<-9 and d<-28 and c>-310,t=ti,s={**si,'142':'a'})
put('C','120 118',lambda a,b,c,d:-10<a<-9 and b<1 and -130<c<-90,t=ti,s=si)
put('C','127 125 123 121 117 115 109 107 105 103 101 99 97 95',lambda a,b,c,d:10<a<11 and 22<b<24 and d<-28,t=ti,s=si)
put('C','113 111',lambda a,b,c,d:0<=a<1 and 9<b<11 and -130<c<-90,t=ti,s=si)
put('C','60 58 56 54 52 50',lambda a,b,c,d:-19<a<-18 and -11<b<-10 and 41<c<108,t=ti,s=si)
put('C','53 51 49 47 45',lambda a,b,c,d:9<a<11 and 17<b<19 and 43<c<106,t=ti,s=si)
def trio(d,port,stb,y0,y1):
    put(d,port[0],lambda a,b,c,e:-33<b<-29 and a<-41 and c>y0 and e<y1,t='TH',kinds=('F2','F3')); put(d,port[1],lambda a,b,c,e:-26<b<-21 and a<-41 and c>y0 and e<y1,t='TI',kinds=('F2','F3'))
    put(d,stb[0],lambda a,b,c,e:30<a<34 and b>41 and c>y0 and e<y1,t='TH',kinds=('F2','F3')); put(d,stb[1],lambda a,b,c,e:22<a<27 and b>41 and c>y0 and e<y1,t='TI',kinds=('F2','F3'))
trio('C',('38 36 32 30 26 24 20 18 14 12','34 28 22 16 10'),('39 37 33 31 27 25 21 19 15 11','35 29 23 17 9'),-1,121)
trio('D',('36 32 28 24 20 16 12','34 30 22 18 14 10'),('37 33 29 25 21 17 11','35 31 27 23 19 15 9'),25,123)
def row(d,nums,y0,xs):
    l=sorted((bb(r)[0],r['id']) for r in J[d] if r['k'] in('F1','F2','F3','F4') and bb(r)[2]>y0)
    if len(l)!=len(nums.split()): print('!!',d,'front',nums,l)
    for n,(x,i) in zip(nums.split(),l): C.setdefault(d,{})[i]=dict(n=n,t='FR',s='')
row('C','8 6 4 2 1 3 5 7',119,0); row('D','8 6 4 2 1 3 5 7',122,0)
put('C','48 41 43',lambda a,b,c,d:106<c<111 and d<119 and b-a>10 and abs(a+b)<30,t='FR'); 
for i,n in zip([i for _,i in sorted((bb(r)[0],r['id']) for r in J['C'] if r['k']=='F2' and 106<bb(r)[2]<111 and abs(sum(bb(r)[:2]))<30)],('48','41','43')): C['C'][i]=dict(n=n,t='I2',s='f')
put('D','48 46 44 42',lambda a,b,c,d:-19<a<-17 and -11<b<-9 and 56<c<100,t='I3',s=dict.fromkeys('48 46 44 42'.split(),'f')); put('D','49 47 45 43',lambda a,b,c,d:9<a<11 and 17<b<19 and 50<c<100,t='I3',s=dict.fromkeys('49 47 45 43'.split(),'f'))
put('D','40',lambda a,b,c,d:-19<a<-17 and 105<c<111,t='I3',s={'40':'f'}); put('D','38',lambda a,b,c,d:-11<a<-9 and 105<c<111,t='I2',s={'38':'f'}); put('D','39',lambda a,b,c,d:-1<a<1 and 105<c<111,t='I2',s={'39':'f'}); put('D','41',lambda a,b,c,d:9<a<11 and 105<c<111,t='I3',s={'41':'x'})
A_='32 28 24 20 16 12 8'; put('A',A_,lambda a,b,c,d:a<-28 and b<-21 and c>14 and d<106,t='AS'); put('A','30 26 22 18 14 10 6',lambda a,b,c,d:-24<a<-21 and b<-13 and c>14 and d<106,t='AS')
put('A','33 29 25 21 17 11 7',lambda a,b,c,d:22<a<25 and b>29 and c>14 and d<106,t='AS'); put('A','31 27 23 19 15 9 5',lambda a,b,c,d:14<a<17 and 21<b<25 and c>14 and d<106,t='AS')
put('A','34 4',lambda a,b,c,d:a<-28 and -20<b<-13,t='AT'); put('A','35 3',lambda a,b,c,d:b>29 and 14<a<20,t='AT'); put('A','2',lambda a,b,c,d:-11<a<-9 and c>104,t='AS'); put('A','1',lambda a,b,c,d:0<a<2 and c>104,t='AS')
put('E','88 86 84 78 76 74 72 70 68 67 65 56 54 52 50 46 44 37 35 33 31 29 25 23 21 19 17 10 8 6 4 2',lambda a,b,c,d:a>30 and b>41 and c>-332,t='EH'); put('E','87 85 83 77 75 73 71 69 66 64 55 53 51 49 45 43 36 34 32 30 28 24 22 20 18 16 9 7 5 3 1',lambda a,b,c,d:22<a<29 and b>28 and c>-332,t='EI')
put('E','82 81 80 79',lambda a,b,c,d:10<a<11 and 21<b<23 and c<-250 and d<-270,t='EN'); put('E','63 62 61 60 59 58 57 48 47',lambda a,b,c,d:10<a<11 and 17<b<19 and -210<c<-100,t='EN'); put('E','42 41 40 39 38 27 26 15 14 12 11',lambda a,b,c,d:10<a<12 and 17<b<19 and -90<c<100,t='EN')
for d in C: print(d,len(C[d]))
json.dump(C,open('../../blender/plans/cabins.json','w'),separators=(',',':'))
