import cv2 
import numpy as np 
image = cv2.imread(r"C:\Users\hp\Downloads\6411344716d2651bd498a4ccfa161baf.jpg")
sharp_kernal = np.array([
    [0,-1,0],
    [-1,5,-1],
    [0,-1,0]
])
sharped= cv2.filter2D(image ,-1,sharp_kernal )
cv2.imshow(" OriginalImage", image)
cv2.imshow("Blur image " , sharped)
cv2.waitKey(0)
cv2.destroyAllWindows()
