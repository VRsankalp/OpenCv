import cv2 
face_cacscade=cv2.CascadeClassifier(r"C:\Users\hp\OneDrive\Desktop\OpenCv\FaceDetection\haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(0)
while True:
    ret , frame = cap.read()
    
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)

    Faces = face_cacscade.detectMultiScale(gray,1.1,5 )
    """
    detectMultiFace =  sacn & detect faces
    1.1 balance , not too slow , blind
     
    minNeihbour = 5     
  """
    
    for( x , y  , w , h ) in Faces:
        cv2.rectangle(frame , (x ,y) , (x+w , y+h) , (0 , 335 , 0 ) , 2)
        """ 
        for(x , y ,z w ) -> 1[100 . 140 . 130 320]

        
         x -> how far form left 
         y -> ho wfar from right 
        h -> height of faces
        w -> width  of faces
        """
    cv2.imshow("webcame Face detecttion" , frame )
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()