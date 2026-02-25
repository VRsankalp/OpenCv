import cv2

cap = cv2.VideoCapture(0)

while True:
    ren, frame = cap.read()   # read frame INSIDE loop

    if not ren:
        print("No image found")
        break

    cv2.imshow("Webcam Feed", frame)

    if cv2.waitKey(1) & 0xff == ord('q'):
        print("Quitting...")
        break

cap.release()
cv2.destroyAllWindows()
