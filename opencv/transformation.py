import cv2 as cv
import numpy as np

resized=cv.imread("rugby.jpg")
rug=cv.resize(resized,(700,550),interpolation=1)
cv.imshow("rugby",rug)

def translated(img, x, y):
    transMat=np.float32([[1,0,x],[0,1,y]])
    dimensions=(img.shape[1],img.shape[0])
    return cv.warpAffine(img, transMat,dimensions)

trans=translated(rug,100,2)
cv.imshow("Translate",trans)

def rotaion(img,angle,rotPoint=None):
    (height,width)=img.shape[:2]

    if(rotPoint==None):
        rotPoint=(height//2,width//2)

    rotMat=cv.getRotationMatrix2D(rotPoint,angle,1.0)
    dimensions=(width,height)

    return cv.warpAffine(img,rotMat,dimensions)

rotated=rotaion(rug,45)
cv.imshow("Rotaion",rotated)

flip=cv.flip(rug,0)
cv.imshow("Flipped",flip)
    
cropped=rug[100:10,10:250]
cv.imshow("Cropped",cropped)

cv.waitKey(0)