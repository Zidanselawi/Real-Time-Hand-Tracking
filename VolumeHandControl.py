import cv2
import time
import numpy as np
import HandTrackingModule as htm
import math

from ctypes import cast,POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities,IAudioEndpointVolume

################################
wCam,hCam = 640,480
################################


cap = cv2.VideoCapture(0)
cap.set(3, wCam) ## PropId 3 is the width
cap.set(4, hCam) ## PropId 4 is the height
pTime = 0

detector = htm.handDetector(detectionCon=0.7) ## Custom From HandTrackingModule



devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(
    IAudioEndpointVolume._iid_, CLSCTX_ALL,None)


volume = cast(interface, POINTER(IAudioEndpointVolume))
VolumeRange = volume.GetVolumeRange() ## The Range Between -65.25, 0.0

minVol= VolumeRange[0]
maxVol= VolumeRange[1]
vol = 0
volBar = 400
volPer = 0

while(True):
    success, img = cap.read() ## success of the capture
    img = detector.findHands(img)
    lmList,_ = detector.findPosition(img,draw=False)

    if len(lmList) != 0:
        #print(lmList[4],lmList[8])
        ## width ,height and the center of the landmarks 4And8
        x1,y1 = lmList[4][1],lmList[4][2]
        x2,y2 = lmList[8][1],lmList[8][2]
        cx,cy = (x1+x2)//2,(y1+y2)//2

        cv2.circle(img,(x1,y1),15,(255,0,255),cv2.FILLED)
        cv2.circle(img, (x2, y2), 15, (255, 0, 255), cv2.FILLED)
        cv2.line(img,(x1,y1),(x2,y2),(255,0,255),3)
        cv2.circle(img,(cx,cy),15,(255,0,255),cv2.FILLED)

        ## Find The length to Control the Volume Based on that
        length = math.hypot(x2-x1,y2-y1) ### length of the line we draw between landmark 4 and landmark 8
        #print(length)

        # Hand Range (Distance Between lm[4] and lm[8])--> 50 -300
        # Volume Range -65 - 0

        vol = np.interp(length,[50,250],[minVol,maxVol])
        volBar = np.interp(length,[50,250],[400,150])
        volPer = np.interp(length, [50, 250], [0, 100])
        print(int(length),vol)
        volume.SetMasterVolumeLevel(vol, None)

        if length < 60:
            cv2.circle(img, (cx, cy), 15, (255, 255, 255), cv2.FILLED)## Change a Color Based on the length



    cv2.rectangle(img, (50, 150), (85, 400), (255, 0, 0), 3)
    cv2.rectangle(img, (50, int(volBar)), (85, 400), (255, 0, 0), cv2.FILLED)
    cv2.putText(img, f'{int(volPer)}%', (40, 450), cv2.FONT_HERSHEY_COMPLEX,
                1, (255, 0, 0), 3)


    cTime = time.time()
    fps = 1/(cTime - pTime)
    pTime = cTime
    cv2.putText(img,f'FPS:{int(fps)}',(40,50),cv2.FONT_HERSHEY_COMPLEX,
                1,(255,0,0),3)

    cv2.imshow('Image', img)
    cv2.waitKey(1)