import cv2 
cap = cv2.VideoCapture(0)
"""
here it get the camera resolution(widthe , height ) in acording to requilrment of the 
frame and it get the value in float so it convert it into int 
"""
fw = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)) 
fh = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

codec = cv2.VideoWriter_fourcc(*'XVID')
"""
 codec is compression format where
 Defines video compression format

🧠 FOURCC = Four Character Code

Each codec is identified by 4 letters.

Common codecs
Codec	Use
mp4v	MP4 files
XVID	AVI
MJPG	Fast, less compression
"""
recoder = cv2.VideoWriter("my_video.mp4",codec,30,(fw ,fh))

while True:
    succ , image = cap.read()
    if not succ:
        break 
    recoder.write(image)
    """ 
 ✅ What this line does (simple words)

It takes one frame (image) from your webcam and adds it as the next frame in the output video file.

Think of a video as:

📸 image1 → image2 → image3 → image4 → …

write() adds one image at a time to this sequence.
    """
    cv2.imshow("recording ", image)
    if cv2.waitKey(1) & 0xff == ord('q'):
        print("Quitting...")
        break

cap.release()
recoder.release()
cv2.destroyAllWindows()
