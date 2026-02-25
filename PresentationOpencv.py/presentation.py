import cvzone
import cv2
import os
import numpy as np
from cvzone.HandTrackingModule import HandDetector
#variable 
width , height = 720  ,720
folderpath = r"C:\Users\hp\OneDrive\Desktop\OpenCv\PresentationOpencv.py\Presentation"
buttonPresses = False

# video 
cap = cv2.VideoCapture(0)
cap.set(3 , width)
cap.set( 4 , height )

#set path 
pathImage= sorted(os.listdir(folderpath) , key = len)
print(pathImage)


#variable
imgNumber= 0
hs , ws  = int(120*1) , int(213*1) # rezize the image 
gestureThreshold = 300
detector = HandDetector(detectionCon=0.8,maxHands=1)
buttonCounter=0
buttonDelay = 35
annotains = [[]]
annotainsNumber = -1
annotainsStart = False 

# vidoe loop
while True:
    #import image
    sucees , image = cap.read()
    image = cv2.flip(image,1)
    pathFullimage = os.path.join(folderpath , pathImage[imgNumber])#jointhe image in a sequnce
    imgCurrent = cv2.imread(pathFullimage)

    hands , imagea= detector.findHands(image)#it return the hands ans optuput the imag 
    cv2.line(image,(0,gestureThreshold),(width , gestureThreshold) , (0,255,0) , 20)
     
    if hands and buttonPresses is False:
        hand = hands[0]
        fingers = detector.fingersUp(hand)
        cx , cy = hand['center']
        lmlist = hand['lmList']
        # constraints va;ue for easy representation
        indexFinger = lmlist[8][0],lmlist[8][1] 
        xVal =int( np.interp(lmlist[8][0] ,(width//2 , w) , [0,width]))
        yVal = int(np.interp(lmlist[8][1] ,(150 , height-150) , [0,height]))
        indexFinger = xVal,yVal

        if cy <=gestureThreshold:# if hand is height of the face 
            annotainsStart = False 
            #gesture 1 --- left 
            if fingers == [1 , 0 ,0,0,0]:
                print("left")
                if imgNumber>0:
                    buttonPresses = True
                    annotains = [[]]
                    annotainsNumber = 0
                    annotainsStart = False 
                    imgNumber-=1

            #gesture 2--- right 
            if fingers == [0 ,0,0,0,1]:
                print("right ")
                if imgNumber < len(pathImage)-1:
                  buttonPresses=True
                  annotains = [[]]
                  annotainsNumber = 0
                  annotainsStart = False 
                  imgNumber+=1
            
        # gesture 3 
        if fingers == [0,1,1,0,0]:
         cv2.circle(imgCurrent ,indexFinger,12,(0, 0 ,255),cv2.FILLED )
         annotainsStart = False
        

        #gesture 4 
        if fingers == [0,1,0,0,0]:
            if annotainsStart is False:
               annotainsStart = True
               annotainsNumber+=1
               annotains.append([])
            cv2.circle(imgCurrent ,indexFinger,12,(0, 0 ,255),cv2.FILLED )
            annotains[annotainsNumber].append(indexFinger)
        else:
           annotainsStart=False
        
        #gesture 5 
        if fingers ==[0,1,1,1,0]:
           if annotains:
              annotains.pop(-1)
              annotainsNumber-=1
              buttonPresses = True
           
   
    #buuto
    if buttonPresses :
        buttonCounter+=1
        if buttonCounter > buttonDelay:
            buttonCounter = 0 
            buttonPresses = False 
    for  i  in range(len(annotains)):
        for j in range(len(annotains[i])):
         if j !=0:
            cv2.line(imgCurrent,annotains[i][j-1],annotains[i][j] , (0 , 0 , 200) , 12)






    #adding webcame imag on the slide

    imgSmall=cv2.resize(image ,(ws , hs))
    h , w , _ = imgCurrent.shape
    imgCurrent[0 : hs ,w-ws:w] = imgSmall


    cv2.imshow("image " , image)
    cv2.imshow("Slides" , imgCurrent)
    key = cv2.waitKey(1)
    if key == ord('q'):
        break 
cap.release()
cv2.destroyAllWindows()