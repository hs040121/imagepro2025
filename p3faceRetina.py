# 2025.12.3 이미지처리 소규모프로젝트
#종강
#환경설정
# conda create -n imgretina python==9
#conda activate imgretina
#conda install conda-fotge::retina-face
#pip install opencv-python
import cv2
import numpy as np
from PIL import ImageFont, ImageDraw, Image
import cv2
from retinaface import RetinaFace
img_path = "./img/smilings.jpg"

faces = RetinaFace.detect_faces(img_path)
print(faces)

img = cv2.imread(img_path)
for key, face in faces.items():
    facial_area = face['facial_area']
    cv2.rectangle(img, (facial_area[0], facial_area[1]),
                    (facial_area[2], facial_area[3]), (255,0, 0), 2)
    cv2.putText(img, f"{face['score']:.3f}",
                (facial_area[0], facial_area[1]), cv2.FONT_HERSHEY_PLAIN, 1, (0,255,0))
# face1 = faces['face_1']
# print(face1)
# facial_area = face1['facial_area']
# print(facial_area)
# children
# 1st: 400, 95, 490, 208
# 2nd: 155, 93, 251, 212

# cv2.rectangle(img, (facial_area[0], facial_area[1]),
#               (facial_area[2], facial_area[3]), (0,255,0), 2)

# ✅ OpenCV 이미지 → PIL 이미지로 변환
img_pil = Image.fromarray(img)

# ✅ 한글 폰트 설정 (Windows 기준, 없으면 다른 경로 지정)
font_path = "C:/Windows/Fonts/malgun.ttf"  # 맑은 고딕
font = ImageFont.truetype(font_path, 24)   # 폰트 크기 24

# ✅ PIL로 한글 텍스트 추가 (원래 위치인 (50, 470))
draw = ImageDraw.Draw(img_pil)
draw.text((50, 470), "방현석 제작", font=font, fill=(0, 255, 0))  # 빨간색

# ✅ 다시 OpenCV 이미지로 변환
img = np.array(img_pil)

cv2.imshow('img', img)
cv2.waitKey()
cv2.destroyAllWindows()