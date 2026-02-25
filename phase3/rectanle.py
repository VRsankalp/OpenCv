import cv2 
image = cv2.imread(r"c:\Users\hp\Downloads\1a827fb3f52ec0452737ee9e0e99a608.jpg")
#drawing a rectangle
print(image.shape)
line = cv2.rectangle(image,(500,10),(100,500),(0,0,255),-1)
cv2.imshow("op", image)
cv2.waitKey(0)
cv2.destroyAllWindows()