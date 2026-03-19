import cv2
import numpy as np


img = cv2.imread("Color_detection_Image/Color Red.jpeg")

if img is None:
  print("No image found")
else:
  hsv_img = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
  mask1 = cv2.inRange(hsv_img,np.array([0,100,100]),np.array([10,255,255]))
  mask2 = cv2.inRange(hsv_img,np.array([170,100,100]),np.array([180,255,255]))

  mask = cv2.bitwise_or(mask1,mask2)
  # edges = cv2.Canny(mask,50,150)
  countors,_ = cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
  cv2.drawContours(img,countors,-1,(255,0,0),4)
  cv2.imshow("original Image",img)
  cv2.imshow("masked img", mask)
  # cv2.imshow("edges",edges)
  

  while True:
    if cv2.waitKey(0) & 0xFF == ord("q"):
        break

  cv2.destroyAllWindows()