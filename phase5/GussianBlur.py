import cv2 

image = cv2.imread(r"c:\Users\hp\Downloads\Onigashima.jpg")

blur = cv2.GaussianBlur(image,(7,7) , 0 )
cv2.imshow(" OriginalImage", image)
cv2.imshow("Blur image " , blur)
cv2.waitKey(0)
cv2.destroyAllWindows()
