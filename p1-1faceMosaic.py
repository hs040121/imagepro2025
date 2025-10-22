import cv2

# 얼굴 인식용 필터 로드
face_cascade = cv2.CascadeClassifier('./recdata/haarcascade_frontalface_default.xml')

# 이미지 읽기
img = cv2.imread('./img/smilings.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 얼굴 검출
faces = face_cascade.detectMultiScale(gray)

# 얼굴마다 모자이크 적용
for (fx, fy, fw, fh) in faces:
    # 얼굴 부분 잘라내기
    roi = img[fy:fy+fh, fx:fx+fw]

    # 축소 → 확대 (모자이크 효과)
    roi = cv2.resize(roi, (fw//10, fh//10))  # 축소
    roi= cv2.resize(roi, (fw, fh))

    # 이미지에 덮어쓰기
    img[fy:fy+fh, fx:fx+fw] = roi

# 결과 출력
cv2.imshow('img', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
