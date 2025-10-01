import cv2

img_file = "img/girl.jpg"
img = cv2.imread(img_file)

if img is not None:
    cv2.imshow('img', img)
    cv2.waitKey()
    cv2.destroyAllWindows()
else:
    print('No image file.')

# 2025.9.17 pillow를 사용한 이미지 보기
from PIL import Image
Image.open("./img/boy_face.jpg").show()


img = cv2.imread(img_file, cv2.IMREAD_GRAYSCALE)

if img is not None:
    cv2.imshow('img', img)
    cv2.waitKey()
    cv2.destroyAllWindows()
else:
    print('No image file.')

# 동영상 읽기
video_file = "./img/big_buck.avi"
cap = cv2.VideoCapture(video_file)
if cap.isOpened():
    while True:
        ret, img = cap.read()
        if ret:
            cv2.imshow(video_file, img)
            cv2.waitKey(3)
        else:
            break
else:
    print("cannot open video")

cap.release()
cv2.destroyAllWindows()

