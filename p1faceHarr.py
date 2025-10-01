# 얼굴인식 프로젝트
# opencv Harr filter
# 2025.10.1
# 필터 다운로드 사이트
# https://github.com/opencv/opencv/blob/master/data/haarcascades

import cv2
import numpy as np
from PIL import ImageFont, ImageDraw, Image

face_cascade = cv2.CascadeClassifier('./recdata/haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier('./recdata/haarcascade_eye.xml')



img = cv2.imread('./img/smilings.jpg')
gray =cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(gray)
eyes = eye_cascade.detectMultiScale(gray)
# [[146 96 120 120]
# [398 97 106 106]]
print(faces)
for (x,y,w,h) in faces:
    cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),5)

for (x,y,w,h) in faces:
    print(x,y,w,h)
#children.jpg
# cv2.rectangle(img, (146, 96), (120+146,120+96), (255, 0, 0), 5)
#
# cv2.rectangle(img, (398, 97), (10+398,106+97), (0, 255, 0), 5)

# boy_face.jpg
# cv2.rectangle(img, (146, 190), (146+306, 190+306), (0, 255, 0), 5)

# image.png
# cv2.rectangle(img, (276, 68), (276+388, 68+88), (0, 255, 0), 5)

# 네모를 일반적으로 표시함
for face in faces:
    fx, fy, fw, fh = face
    cv2.rectangle(img, (fx, fy), (fx+fw, fy+fh), (0, 255, 0), 2)
    # 눈 검출 시작
    eyes = eye_cascade.detectMultiScale(gray[fy:fy+fh, fx:fx+fw])
    for eye in eyes:
        ex, ey, ew, eh = eye
        cv2.rectangle(img, (fx+ex, fy+ey), (fx+ex+ew, fy+ey+eh), (0, 0, 255), 2)



img_pil = Image.fromarray(img)


font_path = "C:/Windows/Fonts/malgun.ttf"  # 맑은 고딕
font = ImageFont.truetype(font_path, 24)   # 폰트 크기 24


draw = ImageDraw.Draw(img_pil)
draw.text((1200, 470), "2025 10.1 방현석", font=font, fill=(0, 0, 255))  # 빨간색

img = np.array(img_pil)

cv2.imshow('img', img)
cv2.waitKey()
cv2.destroyAllWindows()