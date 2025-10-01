import cv2
import numpy as np

img_file = "./img/girl.jpg"
img = cv2.imread(img_file)

cv2.rectangle(img, (50, 50), (150, 150), (255, 0, 0), 10)
cv2.rectangle(img, (300, 300), (100, 100), (0, 255, 0), 10)
cv2.rectangle(img, (450, 200), (200, 450), (0, 0, 255), -1)

cv2.imshow(winname="Girl", mat=img)
cv2.waitKey()
cv2.destroyAllWindows()

img = np.full(shape=(500,500,3), fill_value=255, dtype=np.uint8)

cv2.circle(img, center=(150,150), radius=100, color=(255, 0, 0))
cv2.circle(img, center=(300,150), radius=70, color=(0, 255, 0), thickness=5)
cv2.circle(img, center=(450,200), radius=50, color=(0, 0, 0), thickness=-1)

cv2.imshow(winname="Girl", mat=img)
cv2.waitKey()
cv2.destroyAllWindows()

cv2.ellipse(img, (325, 300), (75, 50), 0, 0, 360, (255, 0, 0))
cv2.ellipse(img, (450, 300), (50, 75), 0, 0, 360, (255, 0, 255))

cv2.ellipse(img, (50, 425), (75, 50), 15, 0, 360, (255, 0, 0))
cv2.ellipse(img, (200, 523), (50, 75), 45, 0, 180, (255, 0, 255))

cv2.imshow(winname="Girl", mat=img)
cv2.waitKey()
cv2.destroyAllWindows()
