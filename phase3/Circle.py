import cv2 
image = cv2.imread(r"c:\Users\hp\Downloads\1a827fb3f52ec0452737ee9e0e99a608.jpg")
#drawing a circle
(w , h) = image.shape[:2]
center = (h//2 , w//2)
radius = 250 
color = (123,232.190)
thickness = 3
circle = cv2.circle(image , center , radius , color , thickness )
cv2.imshow("op", image)
cv2.waitKey(0)
cv2.destroyAllWindows()