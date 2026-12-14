import cv2
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow('Video Feed', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    edgedetectionchoice = print("Choose the edge detection method: \nr=increase red tint \ng=increase green tint \nb=increase blue tint \nc=apply Canny edge detection \ns=apply Sobel edge detection \nq=quit\n")
    wait=cv2.waitKey(0) & 0xFF
    if wait == ord('r'):
        red=frame.copy()
        red[:,:,1]=0
        red[:,:,0]=0
        cv2.imshow('Red Tint', red)
    elif wait == ord('g'):
        green=frame.copy()
        green[:,:,0]=0
        green[:,:,2]=0
        cv2.imshow('Green Tint', green)
    elif wait == ord('b'):
        blue=frame.copy()
        blue[:,:,2]=0
        blue[:,:,1]=0
        cv2.imshow('Blue Tint', blue)
    elif wait == ord('c'):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        cv2.imshow('Canny Edge Detection', edges)
    elif wait == ord('s'):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=5)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=5)
        sobel = cv2.magnitude(sobelx, sobely)
        cv2.imshow('Sobel Edge Detection', sobel)
    elif wait == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()