import cv2
import numpy as np

image_path = "color_detection_V2/Image/test-shapes.webp"
img = cv2.imread(image_path)

if img is None:
  print("No image found.")
else:
  masks = []
  hsv_img = cv2.cvtColor(img , cv2.COLOR_BGR2HSV)
  lower_red1 = np.array([0,100,100])
  upper_red1 = np.array([10,255,255])
  lower_red2 = np.array([170,100,100])
  upper_red2 = np.array([180,255,255])

  lower_yellow = np.array([20,100,100])
  upper_yellow = np.array([30,255,255])

  lower_green = np.array([40,100,100])
  upper_green = np.array([80,255,255])

  lower_blue = np.array([100,100,100])
  upper_blue = np.array([140,255,255])

  red_mask1 = cv2.inRange(hsv_img,lower_red1,upper_red1)
  red_mask2 = cv2.inRange(hsv_img , lower_red2,upper_red2)

  red_mask  = cv2.bitwise_or(red_mask1,red_mask2)

  blue_mask = cv2.inRange(hsv_img , lower_blue, upper_blue)

  yellow_mask = cv2.inRange(hsv_img, lower_yellow, upper_yellow)

  green_mask = cv2.inRange(hsv_img, lower_green , upper_green)

  if cv2.countNonZero(red_mask) != 0:
    masks.append(red_mask)
  if cv2.countNonZero(blue_mask) != 0:
    masks.append(blue_mask)
  if cv2.countNonZero(yellow_mask) !=0:
    masks.append(yellow_mask)
  if cv2.countNonZero(green_mask) != 0:
    masks.append(green_mask)

  for mask in masks:
    countors,_ = cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(img,countors,-1,(255,0,0),4)
    

  
  cv2.imshow("color detected", img)
  cv2.waitKey(0)
  cv2.destroyAllWindows()




