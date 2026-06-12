import cv2 as cv

player=cv.imread('rugby.jpg')


#调整大小----------------------------
def resacleFrame(frame, scale=0.3):
#对视频，实时视频，图片都行
    width=int(frame.shape[1]*scale)
    height=int(frame.shape[0]*scale)
    dimensions = (width,height)

    return cv.resize(frame,dimensions, interpolation=cv.INTER_AREA)
#-----------------------------------------
resized_img = resacleFrame(player)

def changeRes(width,length):
    #实时视频
    player.set(3,width)
    player.set(4,length)




cv.imshow('rugby.jpg',resized_img)

cv.waitKey(0)