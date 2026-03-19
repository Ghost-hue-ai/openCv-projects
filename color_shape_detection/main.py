import cv2
import numpy as np


def find_biggest_countour(countors):
  biggest_area = 0
  biggest_countour = None

  for countour in countors:
    countour_area = cv2.contourArea(countour)
    # if countour_area < 50:
    #   continue
    if countour_area < biggest_area:
      continue
    biggest_area = countour_area
    biggest_countour = countour
  
  return biggest_countour


cap = cv2.VideoCapture(0)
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
while True:
  ret,frame = cap.read()
  if not ret:
    print("frame not found")
    break

  frame = cv2.flip(frame,1)
  frame = cv2.GaussianBlur(frame,(3,3),0)

  edges = cv2.Canny(frame,50,150)
  hsv_img = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)

  mask_red1 = cv2.inRange(hsv_img,lower_red1,upper_red2)
  mask_red2 = cv2.inRange(hsv_img,lower_red2,upper_red2)

  mask_red = cv2.bitwise_or(mask_red1,mask_red2)
  mask_blue = cv2.inRange(hsv_img,lower_blue,upper_blue) 
  mask_green = cv2.inRange(hsv_img,lower_green,upper_green) 
  mask_yellow = cv2.inRange(hsv_img,lower_yellow,upper_yellow) 

  countours,_ = cv2.findContours(edges,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

  
  biggest_countour = find_biggest_countour(countours)
  mask = np.zeros(frame.shape[:2], dtype = np.uint8)

  if biggest_countour is None:
    continue
  approx = cv2.approxPolyDP(biggest_countour,0.03*cv2.arcLength(biggest_countour,True),True)
  corners = len(approx)
  cv2.drawContours(mask,[approx],-1,255,cv2.FILLED)
  cv2.drawContours(frame,[approx],-1,(0,255,0),4)
  mask_region = cv2.bitwise_and(frame,frame,mask=mask)
  hsv_region = cv2.cvtColor(mask_region,cv2.COLOR_BGR2HSV)
  mean_color = cv2.mean(hsv_region,mask = mask)
  print(mean_color)

  cv2.imshow("img",mask_region)
  if cv2.waitKey(1) & 0xFF == ord("q"):
    break

cap.release()
cv2.destroyAllWindows()
  