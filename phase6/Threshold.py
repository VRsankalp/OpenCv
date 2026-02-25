import cv2 
image = cv2.imread(r"C:\Users\hp\Downloads\Onigashima.jpg",cv2.IMREAD_GRAYSCALE)
ret ,Thold = cv2.threshold(image , 150 ,255 , cv2.THRESH_BINARY)
cv2.imshow("origna" ,image)
cv2.imshow("Blur image " , Thold)
cv2.waitKey(0)
cv2.destroyAllWindows()

                   