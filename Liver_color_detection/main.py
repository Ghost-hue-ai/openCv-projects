import cv2
import numpy as np

cap = cv2.VideoCapture(0)


while True:
  ret,frame = cap.read()
  if not ret :
    print("cannot fetch frame")
    break
  frame = cv2.flip(frame,1)
  kernel  = np.array([[ 1, 1 ,1 ],
                      [ 1,  1, 1 ],
                      [ 1, 1 ,1 ]]
                                    ) / 9
  frame = cv2.filter2D(frame,-1,kernel)
  hsv_img = cv2.cvtColor(frame , cv2.COLOR_BGR2HSV)

  lower_red1 = np.array([0,100,100])
  upper_red1 = np.array([10,255,255])

  lower_red2 = np.array([170,100,100])
  upper_red2 = np.array([180,255,255])

  lower_yellow = np.array([20,100,100])
  upper_yellow = np.array([30,255,255])

  lower_blue = np.array([100,100,100])
  upper_blue = np.array([140,255,255])

  lower_green = np.array([40,100,100])
  upper_green = np.array([80,255,255])

  # lower_skin = np.array([0, 20, 70])
  # upper_skin = np.array([20, 255, 255])


  mask_red1 = cv2.inRange(hsv_img,lower_red1,upper_red1)
  mask_red2 = cv2.inRange(hsv_img,lower_red2,upper_red2)

  mask_red =  cv2.bitwise_or(mask_red1,mask_red2)

  mask_blue = cv2.inRange(hsv_img,lower_blue,upper_blue)
  mask_green = cv2.inRange(hsv_img,lower_green,upper_green)
  mask_yellow = cv2.inRange(hsv_img,lower_yellow,upper_yellow)
  # mask_skin = cv2.inRange(hsv_img,lower_skin,upper_skin)

  masks = []

  if cv2.countNonZero(mask_red)!=0:
    masks.append(mask_red)
  if cv2.countNonZero(mask_blue):
    masks.append(mask_blue)
  if cv2.countNonZero(mask_yellow) != 0:
    masks.append(mask_yellow)
  if cv2.countNonZero(mask_green) != 0:
    masks.append(mask_green)
  # if cv2.countNonZero(mask_skin) != 0:
  #   masks.append(mask_skin)
  
  for mask in masks:
    countours,_ = cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(frame,countours,-1,(0,255,0),4)
  
  cv2.imshow("color detection",frame)

  if cv2.waitKey(1) & 0xFF == ord("q"):
    break

cap.release()
cv2.destroyAllWindows()


