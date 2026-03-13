import cv2
import pickle
import cvzone
import numpy as np

# Load video
cap = cv2.VideoCapture('carPark.mp4')

# Load parking positions
with open('CarParkPos', 'rb') as f:
    posList = pickle.load(f)

# Size of each parking slot
width, height = 100, 200
def checkParkingSpace(imgPro):

    spaceCounter = 0

    for pos in posList:
        x, y = pos

        # Crop parking area
        imgCrop = imgPro[y:y+height, x:x+width]

        # Count white pixels
        count = cv2.countNonZero(imgCrop)

        # Detect empty slot
        if count < 765:   # 765 = 255*3 (white pixel) * 1 (threshold)
            color = (0,255,0)   # Green = Empty
            thickness = 3
            spaceCounter += 1
        else:
            color = (0,0,255)   # Red = Occupied
            thickness = 2

        cv2.rectangle(img,(x,y),(x+width,y+height),color,thickness)

    cvzone.putTextRect(img,f'Free: {spaceCounter}/{len(posList)}',(50,60),scale=3,thickness=5)

while True:

    # Loop video
    if cap.get(cv2.CAP_PROP_POS_FRAMES) == cap.get(cv2.CAP_PROP_FRAME_COUNT):
        cap.set(cv2.CAP_PROP_POS_FRAMES,0)

    success,img = cap.read()

    # Image processing
    imgGray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    imgBlur = cv2.GaussianBlur(imgGray,(3,3),1)
    imgThreshold = cv2.adaptiveThreshold(imgBlur,255,
                     cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                     cv2.THRESH_BINARY_INV,25,16)

    imgMedian = cv2.medianBlur(imgThreshold,5)

    kernel = np.ones((3,3),np.uint8)
    imgDilate = cv2.dilate(imgMedian,kernel,iterations=1)

    # Check parking slots
    checkParkingSpace(imgDilate)

    cv2.imshow("Parking System",img)

    cv2.waitKey(10)