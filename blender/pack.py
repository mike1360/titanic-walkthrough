"""raw bakes -> web files. pack.py <rawdir>"""
import sys,cv2,numpy as np,json,shutil,os
R=sys.argv[1]; O='../web_next/public/ship/'; T='../web_next/public/tex/'; os.makedirs(T,exist_ok=True); K={}
for n in('oak','white','tread','floorA','floorB'):
    a=np.load(f'{R}/main_{n}.npy').astype('f4'); m=(a[...,3]>.01); c=np.nan_to_num(a[...,:3]); inv=(~m).astype('u1'); _,lb=cv2.distanceTransformWithLabels(inv,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); lut=np.zeros((lb.max()+1,3),'f4'); lut[lb[m]]=c[m]; c=lut[lb]; s=np.sqrt(np.clip(c,0,40))
    s=cv2.bilateralFilter(cv2.bilateralFilter(s,9,.16,3.),9,.10,3.); c=s*s
    k=float(np.percentile(c[m],99.8))*1.1; e=(np.clip(c/k,0,1)**(1/2.2)*255+.5).astype('u1'); cv2.imwrite(f'{O}lm_{n}.jpg',e[:,:,::-1],[1,93]); K[n]=round(k,4)
json.dump(K,open(O+'lm.json','w')); print(K)
for f in('oak.jpg','oak_n.png','oak_r.jpg','orn_a.jpg','orn_n.png','clock_a.jpg','clock_n.png','dial.jpg','dome.jpg','floorA.jpg','floorB.jpg','wicker.jpg'):
    if f.endswith('_n.png'): cv2.imwrite(T+f.replace('png','jpg'),cv2.imread('tex/'+f),[1,92])
    else: shutil.copy('tex/'+f,T+f)
for f,o in(('rau_adeck','photoA'),('pre1914','photoB')): i=cv2.imread(f'../research/refs/{f}.jpg'); k=min(1,2000/i.shape[1]); cv2.imwrite(f'../web_next/public/{o}.jpg',cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA),[1,88])
