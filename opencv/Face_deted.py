import cv2 as cv

img =cv.imread("ok.png")

def rescale(Frame,scale=0.2):
    width=int(Frame.shape[1]*scale)
    length=int(Frame.shape[0]*scale)
    dimensions=(width,length)
    return cv.resize(Frame,dimensions,interpolation=cv.INTER_AREA)

rug=rescale(img)

gray=cv.cvtColor(rug,cv.COLOR_BGR2GRAY)
cv.imshow("Gray Person",gray)

harra_cascade=cv.CascadeClassifier('Face.xml')

face_rect=harra_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=3)

print(f'Number of faces found={len(face_rect)}')
print(harra_cascade.empty())
for(x,y,w,h) in face_rect:
    cv.rectangle(rug,(x,y),(x+w,y+h),(0,255,0),thickness=3)
cv.imshow("face",rug)






cv.imshow("Rugby",rug)
cv.waitKey(0)