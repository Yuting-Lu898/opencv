import cv2 as cv
import numpy as np
ok=cv.imread("rugby.jpg")

def resized(frame,scale=0.1):
    width=int(frame.shape[1]*scale)
    length=int(frame.shape[0]*scale)
    dimensions=(width,length)

    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)

rug=resized(ok)
cv.imshow("Rugby",rug)

blank=np.zeros(rug.shape,dtype='uint8')
cv.imshow("Blank",blank)

gray=cv.cvtColor(rug,cv.COLOR_BGR2GRAY)
cv.imshow("Gray",gray)

ret,thresh=cv.threshold(gray, 125, 255, cv.THRESH_BINARY)
cv.imshow("Thresh",thresh)

contours,hierarchies=cv.findContours(thresh,cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)
print(f'{len(contours)}countous(s)found')

blur=cv.GaussianBlur(gray,(9,9),cv.BORDER_DEFAULT)
cv.imshow("blur",blur)

cv.drawContours(blank,contours,-1,(0,0,255),2)
cv.imshow("Contours Draw",blank)










cv.waitKey(0)