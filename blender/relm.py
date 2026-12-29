"""relm.py <id …>: works out the light picture of finished great rooms again from the raw light, without touching anything mended by hand in the model. The model gets the scale of each surface, the room its doors' light on both sides.
Also used by packroom.py: relight(id, folder of the public room, room.json as a dictionary)"""
import sys,os,json,shutil,numpy as np,lightpic,leaves,seal,envpic
def relight(i,O,J,raw='raw/'):
    import cleanroom
    R=f'{raw}{i}/'; a=np.load(R+'lm.npy').astype('f4'); c,m=cleanroom.cleanroom(R+'room.glb',a,J.get('inst')); k=float(np.percentile(c[m],99.8))*1.1; J['k']=round(k,4); print(lightpic.store(c,k,R+'room_p.glb',R+'room_p.glb',O+'lm.jpg')); J['ls']=1; J['sides']=leaves.sides(R+'room_p.glb',c,J); return c
if __name__=='__main__':
    PUB=os.environ.get('PUB','../web_next/public')
    for i in sys.argv[1:]:
        q={'boatdeck':'boatdeck2'}.get(i,i); R=f'raw/{q}/'; O=f'{PUB}/{i}/'; J=json.load(open(O+'room.json'))
        p,p0,n=R+'room_p.glb',R+'room_p0.glb',R+'lm.npy'; fresh=os.path.exists(p0) and not (os.path.exists(n) and os.path.getmtime(n)>os.path.getmtime(p0)); shutil.copy(*((p0,p) if fresh else (p,p0)))   # always start from the model as it was before its first run here, unless the room was lit again since
        if os.path.exists(R+'lm.npy'): relight(q,O,J)
        else: J['sides']=leaves.sides(R+'room_p.glb',None,J)
        J['envs']=envpic.settle(R,O,J); json.dump(J,open(O+'room.json','w'),separators=(',',':')); print(i,'k',J.get('k'),'doors',sum(map(len,(J.get('sides') or {}).values())),seal.seal(q,PUB,i))
