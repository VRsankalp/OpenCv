import cv2

image = cv2.imread(r"c:\Users\hp\Downloads\1a827fb3f52ec0452737ee9e0e99a608.jpg")

if image is None:
    print("Image not found")
else:
    addText = cv2.putText(
        image,
        "hello brother",
        (50, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        (0, 255, 0),   # Green color (BGR)
        2,             # Thickness
        cv2.LINE_AA    # Smooth text
    )

    cv2.imshow("Output", addText)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
