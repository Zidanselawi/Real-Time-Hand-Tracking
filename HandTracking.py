import numpy as np
import mediapipe as mp
import time
import cv2

cap = cv2.VideoCapture(0)## capture videos

mpHands = mp.solutions.hands ## The Class From mediapipe
hands = mpHands.Hands(static_image_mode=False, max_num_hands=2,
                     min_detection_confidence=0.5, min_tracking_confidence=0.5)## Method in handsclass
mpDraw = mp.solutions.drawing_utils ## Another class to draw connections
pTime = 0
cTime = 0

while True:
    success, img = cap.read()
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)## preprocess the img
    results = hands.process(imgRGB)
    #print(results.multi_hand_landmarks)


    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            for id, lm in enumerate(handLms.landmark): ## id for marks from 0-21  AND lm -> its the position
                #print(id,lm)
                h,w,c = img.shape
                cx,cy = int(lm.x * w), int(lm.y * h) ## to get the pixel value
                #print(id,cx,cy)
                if id == 15 :
                    cv2.circle(img,(cx,cy),15,(255,0,255),cv2.FILLED)
            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

    cTime = time.time()
    fps = 1/(cTime-pTime) ## frame per time
    pTime = cTime

    cv2.putText(img,str(int(fps)),(10,70),cv2.FONT_HERSHEY_PLAIN,3,(225,0,225),3)

    cv2.imshow('Image',img)
    cv2.waitKey(1) ## 1 ms delay