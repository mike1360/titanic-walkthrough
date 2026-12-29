"""Wood of the gymnasium's deck door: the grain of the deck's teak (pm_teak.jpg), varnished and nearly as dark as the window frames beside it, as in Francis Browne's photograph. Run from blender/ ; writes tex/tf_gdoor.jpg"""
import cv2,numpy as np
i=cv2.imread('tex/pm_teak.jpg').astype(np.float32)/255; g=i.mean(2,keepdims=True)
o=np.clip((g/g.mean())**1.15,0,2.2)*np.array([.050,.066,.118],np.float32)[None,None]*1.55; cv2.imwrite('tex/tf_gdoor.jpg',np.clip(o*255,0,255).astype(np.uint8),[1,93])
