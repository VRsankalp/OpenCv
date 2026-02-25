import cv2
image = cv2.imread(r"C:\Users\hp\OneDrive\Desktop\OpenCv\phase2\6411344716d2651bd498a4ccfa161baf.jpg")
if image is None:
    print("not found")
else:
    (h , w) = image.shape[0:2]
    center = (w//2 , h//2)
    M = cv2.getRotationMatrix2D(center, 90 , 1.0)
    rotaed = cv2.warpAffine(image , M , (w , h ))
    cv2.imshow("orignal" , image )
    cv2.imshow(" rotatedorignal" , rotaed )
    cv2.waitKey(0)
    cv2.destroyAllWindows