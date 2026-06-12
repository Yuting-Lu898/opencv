import cv2 as cv#将cv2代称为cv

#开始读取图片------------------------
# player=cv.imread('rugby.jpg')

# resized = cv.resize(player, (800,600))#重新定义图片大小

# cv.imshow('rugby.jpg',resized)
#完成读取并显示----------------------

#读取视频----------------------------
tackle = cv.VideoCapture('output.mp4')

while True:
    isTrue, frame = tackle.read()
    cv.imshow('output.mp4',frame)

    if cv.waitKey(20) & 0xFF==ord('d'):
     break
tackle.release()
cv.destroyAllWindows()

#cv.waitKey(0)#