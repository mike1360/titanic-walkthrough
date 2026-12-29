import cv2,numpy as np,json
exec(open('ortho.py').read().split("ortho('o_wallA'")[0])
def raw(f,u,v,ppf,im,cam,s):
    U,V=np.meshgrid(np.arange(u[0],u[1],1/ppf),np.arange(v[1],v[0],-1/ppf)); x,y,z=proj(cam,f(U,V)); return cv2.remap(im,(x*s).astype('f4'),(y*s).astype('f4'),cv2.INTER_CUBIC)
st=lambda a,b,c:np.stack(np.broadcast_arrays(a,b,c),-1)
cv2.imwrite('refs/r_clock.png',raw(lambda u,v:st(u,0.,v),(-2.6,2.6),(9.2,18.7),130,ia,A,sa))
cv2.imwrite('refs/r_side.png',raw(lambda u,v:st(-10.,u,v),(-13.2,-6),(8.4,13.1),180,ia,A,sa))
b=cv2.imread('refs/rau_boatdeck.jpg'); cv2.imwrite('refs/r_curve.png',b[1130:1480,1130:1910]); cv2.imwrite('refs/r_near.png',b[1080:1582,780:1130])
