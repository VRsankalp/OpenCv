import cv2
image = cv2.imread(r"C:\Users\hp\OneDrive\Desktop\OpenCv\ChatGPT Image Jan 15, 2026, 04_38_27 PM.png ")
gray = cv2.cvtColor(image , cv2.COLOR_BGR2GRAY)
cv2.imshow("hello" , gray)
cv2.waitKey(0)
cv2.destroyAllWindows()
#save the image 
cv2.imwrite('hello.jpg', image)

