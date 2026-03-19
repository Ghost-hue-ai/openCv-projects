import cv2
import numpy

thress= None
cap = cv2.VideoCapture(0)
prev_frame = None
while True:
  ret,frame = cap.read()
  if not ret:
    break
  
  gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
  if prev_frame:
    prev_frame = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)
  
  if prev_frame:
    frame_diff = cv2.absdiff(frame,prev_frame)
  
  if prev_frame :
    thress = cv2.threshold(frame_diff,150,255)

  prev_frame = frame
  if thress:
    cv2.imshow("video capturing", thress)
  if cv2.waitKey(1) & 0xFF == ord("q"):
    break

cap.release()
cv2.destroyAllWindows()