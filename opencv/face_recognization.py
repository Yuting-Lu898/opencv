import cv2 as cv
import numpy as np

haar_cascade=cv.CascadeClassifier('Face.xml')

people = ['Cheslin Kolbe','Jonah Lomu']

# features=np.load('features.npy')
# labels=np.load('labels.npy')

face_recognizer=cv.face.LBPHFaceRecognizer_create()

face_recognizer.read('face_recognizer.yml')

img=cv.imread(r"C:\Users\luyut\Desktop\People\Cheslin Kolbe\49031-list.jpg")

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('Person',gray)

face_rect=haar_cascade.detectMultiScale(gray,1.1,4)

for(x,y,w,h) in face_rect:
    face_roi=gray[y:y+h,x:x+w]

    label,confidence=face_recognizer.predict(face_roi)
    print(f'Label={people[label]} with confidence {confidence}')

    cv.putText(img, people[label],(20,20),cv.FONT_HERSHEY_COMPLEX,1.0,
               (0,255,0), thickness=3)
    cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),thickness=3)

cv.imshow('Dectected face',img)

cv.waitKey(0)    