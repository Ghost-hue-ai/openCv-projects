import cv2
import numpy as np
cam = cv2.VideoCapture(0)

def find_biggest_countor(countors):
  max_area = 0
  biggest_countor =None 
  for countor in countors:
    countor_area = cv2.contourArea(countor)
    if max_area < countor_area:
      max_area = countor_area
      biggest_countor = countor
  return biggest_countor

    



while True:
  ret, frame = cam.read()
  frame = cv2.flip(frame,1)
  if not ret:
    print("frame not found")
    break
  gray_img = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
  edges = cv2.Canny(gray_img,50,150)
  countors,_= cv2.findContours(edges,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
  
  countor = find_biggest_countor(countors)
  approx = cv2.approxPolyDP(countor,0.02*cv2.arcLength(countor,True),True)

  corners = len(approx)
  if corners == 3:
    shaped_name = "Triangle"
  elif corners == 4:
    shaped_name = "Parallelogram"
  elif corners == 5:
    shaped_name = "Pentagon"
  elif corners == 6:
    shaped_name ="Hexagon"
  elif corners >6:
    shaped_name = "Circle"
  else:
    shaped_name = "Unknown"
  
  cv2.drawContours(frame,[approx],0,(0,255,0),2)
  x = countor.ravel()[0]
  y = countor.ravel()[1]-10
  cv2.putText(frame,shaped_name,(x,y),cv2.FONT_HERSHEY_PLAIN,1,(0,255,0))


  if countor is None:
    continue
  cv2.imshow("shape detection",frame)
  if cv2.waitKey(1) & 0xFF == ord("q"):
    break
cam.release()
cv2.destroyAllWindows()
