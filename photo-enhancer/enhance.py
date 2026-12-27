import sys
import cv2
import numpy as np

# Load: a photo is a grid of numbers
img = cv2.imread(sys.argv[1])
if img is None:
    sys.exit("Photo not found")

# Quality: average out the grain
img = cv2.fastNlMeansDenoisingColored(
    img, None, 8, 10)

# Brightness: lift the dark parts
level = max(img.mean(), 1) / 255
power = np.log(0.4) / np.log(level)
steps = np.arange(256) / 255
curve = 255 * steps ** min(power, 1)
img = cv2.LUT(img, np.uint8(curve))

# Contrast: stretch light and dark
lab = cv2.cvtColor(
    img, cv2.COLOR_BGR2LAB)
light, a, b = cv2.split(lab)
tiles = cv2.createCLAHE(2.0, (8, 8))
light = tiles.apply(light)
img = cv2.cvtColor(
    cv2.merge((light, a, b)),
    cv2.COLOR_LAB2BGR)

# Resolution: twice the size, sharp
img = cv2.resize(
    img, None, fx=2, fy=2,
    interpolation=cv2.INTER_LANCZOS4)
soft = cv2.GaussianBlur(
    img, (0, 0), 2)
img = cv2.addWeighted(
    img, 1.5, soft, -0.5, 0)

# Save the result
cv2.imwrite("enhanced.jpg", img)
now = img.mean() / 255
print(f"Light: {level:.0%}",
      f"to {now:.0%}")
print("Width:", img.shape[1], "px")
