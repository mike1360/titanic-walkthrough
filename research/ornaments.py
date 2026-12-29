import cv2,numpy as np
a=cv2.imread('refs/rau_adeck.jpg'); s=3888/2121
q=lambda pts,w,h:cv2.warpPerspective(a,cv2.getPerspectiveTransform((np.float32(pts)*s),np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC)
cv2.imwrite('refs/r_newel.png',q([(1806,1122),(1856,1128),(1858,1405),(1808,1398)],160,860))
cv2.imwrite('refs/r_newelc.png',q([(735,1212),(780,1212),(778,1402),(736,1400)],160,680))
side=cv2.imread('refs/r_side.png'); cv2.imwrite('refs/r_rail.png',side[52:98,60:1290]); cv2.imwrite('refs/r_frieze.png',side[752:816,0:1296]); cv2.imwrite('refs/r_med.png',side[232:374,584:676])
