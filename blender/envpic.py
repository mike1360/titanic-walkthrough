"""envpic.py [id …]: the pictures that polished things mirror, as small JPEGs instead of .hdr files (5.5 MB become about .3 MB).
A JPEG knows 256 steps, so brightness goes in on a logarithmic scale: y = ln(1+x/s) / ln(1+M/s). room.json gets "envs": [[s, M], …] and the page turns it back (web/src/heavy.js). The .hdr files move to raw/<id>."""
import sys,os,json,shutil,numpy as np,cv2
def settle(raw,out,J,q=93):
    E=[]
    for e in range(len(J['probes'])):
        h,r,o=f'{out}env{e}.hdr',f'{raw}env{e}.hdr',f'{out}env{e}.jpg'
        if os.path.exists(h): shutil.move(h,r)
        a=np.nan_to_num(cv2.imread(r,cv2.IMREAD_UNCHANGED).astype('f4'),nan=0,posinf=60,neginf=0).clip(0,None); s=max(.35*float(np.median(a.max(2))),1e-4); M=max(float(a.max()),8*s); s,M=round(s,6),round(M,4)
        cv2.imwrite(o,np.round(np.log1p(np.minimum(a,M)/s)/np.log1p(M/s)*255).astype('u1'),[1,q]); E.append([s,M])
    return E
if __name__=='__main__':
    PUB=os.environ.get('PUB','../web_next/public')
    for i in sys.argv[1:]:
        q={'boatdeck':'boatdeck2'}.get(i,i); O=f'{PUB}/{i}/'; J=json.load(open(O+'room.json')); J['envs']=settle(f'raw/{q}/',O,J); json.dump(J,open(O+'room.json','w'),separators=(',',':')); print(i,[round(os.path.getsize(f'{O}env{e}.jpg')/1e6,2) for e in range(len(J['envs']))],'MB')
