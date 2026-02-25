import cv2 
image = cv2.imread(r"C:\Users\hp\OneDrive\Desktop\OpenCv\phase2\6411344716d2651bd498a4ccfa161baf.jpg")
crooped_image = image[100:200,50:150]
cv2.imshow("original", crooped_image)
cv2.imshow( "cropedImabde",image)
cv2.waitKey(0)
cv2.destroyWindow()
