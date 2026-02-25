import cv2 
image = cv2.imread(r"C:\Users\hp\OneDrive\Desktop\OpenCv\phase2\6411344716d2651bd498a4ccfa161baf.jpg")
if image is None:
    print("image is not found ")
else:
    print("found the omage ")
    resized = cv2.resize(image,(300 ,300))
    cv2.imshow("op", image)
    cv2.imshow("op", resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

