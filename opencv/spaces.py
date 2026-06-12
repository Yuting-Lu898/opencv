import cv2 as cv
 
img=cv.imread("rugby.jpg")

def rescale(Frame,scale=0.1):
    width=int(Frame.shape[1]*scale)
    length=int(Frame.shape[0]*scale)
    dimensions=(width,length)
    return cv.resize(Frame,dimensions,interpolation=cv.INTER_AREA)

rug=rescale(img)
cv.imshow("Rugby",rug)

gray=cv.cvtColor(rug,cv.COLOR_BGR2GRAY)
cv.imshow("Gray",gray)

hsv=cv.cvtColor(rug,cv.COLOR_BGR2HSV)
cv.imshow("HSV",hsv)

lab=cv.cvtColor(rug,cv.COLOR_BGR2LAB)
cv.imshow("LAB",lab)



cv.waitKey(0)