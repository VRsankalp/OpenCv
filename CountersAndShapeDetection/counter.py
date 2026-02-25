import cv2
import numpy as np 

img = cv2.imread(r"C:\Users\hp\Downloads\images.png")

# 1. Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 2. Blur to remove noise
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# 3. Threshold (binary image)
_, thresh = cv2.threshold(blur, 127, 255, cv2.THRESH_BINARY)

# 4. Find contours (IMPORTANT: pass thresh)
contours, hierarchy = cv2.findContours(
    thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE
)

# 5. Draw contours
cv2.drawContours(img, contours, -1, (233, 45, 23), 2)

for contour in contours:
    approx = cv2.approxPolyDP(
        contour, 0.01 * cv2.arcLength(contour, True), True
    )

    corner = len(approx)

    if corner == 3:
        shape_name = "Triangle"
    elif corner == 4:
        shape_name = "Rectangle"
    else:
        shape_name = "Unknown"

    cv2.drawContours(img, [approx], 0, (0, 255, 0), 2)

    x = approx.ravel()[0]
    y = approx.ravel()[1] - 10

    cv2.putText(
        img, shape_name, (x, y),
        cv2.FONT_HERSHEY_COMPLEX, 0.6, (255, 0, 0), 2
    )

# 6. Show result
cv2.imshow("Contours", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
