import cv2
image = cv2.imread(r"C:\Users\hp\OneDrive\Desktop\OpenCv\phase2\6411344716d2651bd498a4ccfa161baf.jpg")
if image is None:
    print("not found")
else:
     flipHorizontal=cv2.flip(image , 0 )
     flipVertical=cv2.flip(image , 1)
     flipHV=cv2.flip(image , -1 )
     cv2.imshow("original"  , image)
     cv2.imshow("originl"  , flipHorizontal)
     cv2.imshow("origal"  , flipVertical)
     cv2.imshow("orinal"  , flipHV)
     cv2.waitKey(0)
     cv2.destroyAllWindows () 
