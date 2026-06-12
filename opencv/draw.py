import cv2 as cv
import numpy as np

blank = np.zeros((500,500,3), dtype='uint8')
cv.imshow('Blank',blank)
#rectangle
#cv.rectangle(blank,(0,0),(250,250),(0,255,0),thickness=3)
cv.rectangle(blank,(0,0),(blank.shape[1]//3,blank.shape[0]//3),(0,255,0),thickness=3)#

cv.imshow('rectangle',blank)
#circle
cv.circle(blank,(blank.shape[1]//2,blank.shape[0]//2),20,(0,0,255))
cv.imshow('circle',blank)
#line
cv.line(blank,(0,0),(blank.shape[1]//3,blank.shape[0]//3),(0,255,0),thickness=3)
cv.imshow('line',blank)
#write
cv.putText(blank,"Hello",(230,230),cv.FONT_HERSHEY_COMPLEX,1.0,(23,230,0),1)
cv.imshow('word',blank)


cv.waitKey(0)