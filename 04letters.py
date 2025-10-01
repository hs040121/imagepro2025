import cv2
import numpy as np
from PIL import ImageFont, ImageDraw, Image

# 흰 배경 이미지 생성
img = np.full((500, 500, 3), 255, np.uint8)

# ✅ OpenCV로 영문 텍스트 출력
cv2.putText(img, "Plain",         (50, 30),  cv2.FONT_HERSHEY_PLAIN,        1, (0, 0, 0))
cv2.putText(img, "Simplex",       (50, 70),  cv2.FONT_HERSHEY_SIMPLEX,      1, (0, 0, 0))
cv2.putText(img, "Duplex",        (50, 110), cv2.FONT_HERSHEY_DUPLEX,       1, (0, 0, 0))
cv2.putText(img, "Simplex X 2",   (200,110), cv2.FONT_HERSHEY_SIMPLEX,      2, (0, 0, 0))

cv2.putText(img, "Serif plain",   (50, 180), cv2.FONT_HERSHEY_COMPLEX_SMALL,1, (0, 0, 0))
cv2.putText(img, "Serif normal",  (50, 220), cv2.FONT_HERSHEY_COMPLEX,      1, (0, 0, 0))
cv2.putText(img, "Serif bold",          (50, 260), cv2.FONT_HERSHEY_TRIPLEX,      1, (0, 0, 0))
cv2.putText(img, "Serif plain",         (200,260), cv2.FONT_HERSHEY_TRIPLEX,      2, (0, 0, 0))

# ✅ OpenCV 이미지 → PIL 이미지로 변환
img_pil = Image.fromarray(img)

# ✅ 한글 폰트 설정 (Windows 기준, 없으면 다른 경로 지정)
font_path = "C:/Windows/Fonts/malgun.ttf"  # 맑은 고딕
font = ImageFont.truetype(font_path, 24)   # 폰트 크기 24

# ✅ PIL로 한글 텍스트 추가 (원래 위치인 (50, 470))
draw = ImageDraw.Draw(img_pil)
draw.text((50, 470), "방현석 제작", font=font, fill=(0, 0, 255))  # 빨간색

# ✅ 다시 OpenCV 이미지로 변환
img = np.array(img_pil)

# ✅ 출력
cv2.imshow("Girl", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
