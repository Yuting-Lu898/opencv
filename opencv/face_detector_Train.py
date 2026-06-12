import cv2 as cv
import os
import numpy as np

DIR = r'C:\Users\luyut\Desktop\People'

people = []
for person in os.listdir(DIR):
    people.append(person)

features = []
labels = []

harra_cascade = cv.CascadeClassifier(
    cv.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

def create_train():
    for person in people:
        path = os.path.join(DIR, person)
        label = people.index(person)

        for img in os.listdir(path):
            img_path = os.path.join(path, img)

            img_array = cv.imread(img_path)
            if img_array is None:
                continue

            gray = cv.cvtColor(img_array, cv.COLOR_BGR2GRAY)

            face_rect = harra_cascade.detectMultiScale(
                gray, scaleFactor=1.1, minNeighbors=3
            )

            for (x, y, w, h) in face_rect:
                face_roi = gray[y:y+h, x:x+w]
                features.append(face_roi)
                labels.append(label)

create_train()
print('Training done--------------------')

features=np.array(features,dtype='object')
labels=np.array(labels)

face_recognizer=cv.face.LBPHFaceRecognizer_create()

face_recognizer.train(features,labels)

face_recognizer.save('face_recognizer.yml')
np.save('features.npy',features)
np.save('labels.npy',labels)