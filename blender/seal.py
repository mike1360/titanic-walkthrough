"""The last step of packing: raw/<id>/room_p.glb -> web_next/<public>/<id>/room.glb, with every seam closed (tjoin.py) and compressed (web tools/pack.mjs).
seal.py [id ...]: does it again for finished rooms, no new light needed; without names, for all whose packed file was made from the raw file that lies there"""
import os,sys,json,subprocess,tjoin,apart,grain,longcut
H=os.path.dirname(os.path.abspath(__file__)); WEB=H+'/../web_next' if os.path.isdir(H+'/../web_next') else H+'/../web'
def whole(path):
    """Takes out shapes that have no triangle left (closing the seams removes slivers, and now and then a shape was nothing else): the writer refuses them"""
    b=open(path,'rb').read(); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); A=G['accessors']; E={i for i,a in enumerate(A) if not a['count']}
    if not E: return 0
    M=[]; to={}
    for j,m in enumerate(G['meshes']):
        m['primitives']=[p for p in m['primitives'] if p.get('indices') not in E and p['attributes']['POSITION'] not in E]
        if m['primitives']: to[j]=len(M); M.append(m)
    G['meshes']=M
    for q in G['nodes']:
        if 'mesh' in q:
            j=q.pop('mesh')
            if j in to: q['mesh']=to[j]
    k=min((i for i,a in enumerate(A) if a['count']),key=lambda i:A[i]['count'])
    for i in E: A[i]=dict(A[k])   # nothing points to it any more
    js=json.dumps(G,separators=(',',':')).encode(); js+=b' '*((-len(js))%4); r=b[20+n:]; open(path,'wb').write(b'glTF'+(2).to_bytes(4,'little')+(20+len(js)+len(r)).to_bytes(4,'little')+len(js).to_bytes(4,'little')+b'JSON'+js+r); return len(E)
def seal(i,pub='public',to=None):
    L,O=f'{H}/raw/{i}/lm.npy',f'{WEB}/{pub}/{to or i}/lm.jpg'   # a trial light may have been made since: its shapes do not belong to the picture on the page
    if __name__=='__main__' and os.path.exists(L) and os.path.exists(O) and os.path.getmtime(L)>os.path.getmtime(O)+30: return 'left as it is: the light picture on the page is older than the raw one (a trial?)'
    a=f'{H}/raw/{i}/room_p.glb'; b=f'{H}/raw/{i}/room_j.glb'; o=f'{WEB}/{pub}/{to or i}/room.glb'; t=o+f'.{os.getpid()}.glb'; w='' if i!='boatdeck2' else longcut.cut(a,b)+' | '; w+=tjoin.tjoin(b if w else a,b); w+=' | '+apart.apart(b)[0]; e=whole(b); w+=' | '+grain.grain(b,json.load(open(f'{H}/raw/{i}/room.json'))['mats'])[0]; w+=f' | {e} empty shapes left out' if e else ''
    p=subprocess.run(['node','tools/pack.mjs',b,t],cwd=WEB,capture_output=True,text=True)
    if p.returncode or not os.path.exists(t) or os.path.getsize(t)<1000: raise SystemExit(f'Error: {i} was not packed: '+p.stderr[-400:])
    os.replace(t,o); os.remove(b); return w+' | '+p.stdout.strip().split('\n')[-1]
if __name__=='__main__':
    L=sys.argv[1:]
    if not L:
        for i in sorted(os.listdir(H+'/raw')):
            a,o=f'{H}/raw/{i}/room_p.glb',f'{WEB}/public/{i}/room.glb'
            if os.path.exists(a) and os.path.exists(o): d=os.path.getmtime(o)-os.path.getmtime(a); (L.append(i) if -1<d<240 else print('left out, packed file is not from this raw file:',i,round(d),'s'))
    for i in L: print(i,seal(i),flush=True)
