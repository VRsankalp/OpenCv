import cv2 
image = cv2.imread(r"C:\Users\hp\Downloads\Onigashima.jpg",cv2.IMREAD_GRAYSCALE)
edges = cv2.Canny(image , 50  ,150)
cv2.imshow("origna" ,image)
cv2.imshow("Blur image " , edges)
cv2.waitKey(0)
cv2.destroyAllWindows()

                   