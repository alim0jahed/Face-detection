import cv2 as cv

cascade = cv.CascadeClassifier('haarcascade_frontalface_default.xml')

camera = cv.VideoCapture(0)

while True:
    ret, frame = camera.read()

    grayscale = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    face = cascade.detectMultiScale(grayscale, 1.3, 6)
    for (x, y, w, h) in face:
        cv.rectangle(frame, (x,y), (x+w, y+h), (0,0,255), 3)
    cv.imshow('Face', frame)
    if cv.waitKey(3) & 0xff == ord('q'):
        break
camera.release()
cv.destroyAllWindows()