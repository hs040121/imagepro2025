# 직선그리기

import cv2
import numpy as np

img = np.full(shape=(500, 500, 3), fill_value=255, dtype=np.uint8)

cv2.line(img, pt1=(50,50), pt2=(150,50), color= (255,0,0))
cv2.line(img, pt1=(200,50), pt2=(300,50), color= (0,255,0))
cv2.line(img, pt1=(350,50), pt2=(450,50), color= (0,0,255))
# img[:][:][0] = 198
# img[:][:][1] = 47
# img[:][:][2] = 185

cv2.line(img, pt1=(100,100), pt2=(400,100), color= (255,255,0),thickness=10)
cv2.line(img, pt1=(100,150), pt2=(400,150), color= (255,0,255),thickness=10)
cv2.line(img, pt1=(100,200), pt2=(400,200), color= (200,200,200),thickness=10)
cv2.line(img, pt1=(100,250), pt2=(400,252), color= (0,0,0),thickness=10)
cv2.line(img, pt1=(100,300), pt2=(400,302), color= (0,0,0),thickness=10,  lineType=cv2.LINE_AA)

cv2.line(img, pt1=(100,300), pt2=(400,302), color= (0,0,0),thickness=10,  lineType=cv2.LINE_4)
cv2.line(img, pt1=(100,300), pt2=(400,302), color= (0,0,0),thickness=10,  lineType=cv2.LINE_8)



cv2.imshow(winname="IMG", mat=img)
cv2.waitKey()
cv2.destroyAllWindows()