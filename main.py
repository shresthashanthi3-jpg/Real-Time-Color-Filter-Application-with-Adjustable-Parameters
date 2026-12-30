
import cv2
import numpy as np
import os

image = cv2.imread("images/image.jpg")

if image is None:
    print("Image not found!")
    exit()

red = 0
green = 0
blue = 0

while True:
    result = image.copy()

    result[:, :, 2] = np.clip(result[:, :, 2] + red, 0, 255)
    result[:, :, 1] = np.clip(result[:, :, 1] + green, 0, 255)
    result[:, :, 0] = np.clip(result[:, :, 0] + blue, 0, 255)

    cv2.imshow("Real-Time Color Filter", result)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('y'):
        red = 100

    elif key == ord('w'):
        green = 100

    elif key == ord('b'):
        blue = 100

    elif key == ord('t'):
        red = min(red + 10, 255)

    elif key == ord('d'):
        blue = max(blue - 10, 0)

    elif key == 82:
        green = min(green + 10, 255)

    elif key == ord('q'):
        break

    elif key == ord('r'):
        red = 0
        green = 0
        blue = 0

    elif key == ord('s'):
        name = input("Enter file name: ")
        name = "".join(c for c in name if c.isalnum() or c in "_-")

        if name:
            os.makedirs("images", exist_ok=True)
            cv2.imwrite("images/" + name + ".jpg", result)
            print("Image saved successfully!")

cv2.destroyAllWindows()
