import cv2 as cv

def rescaleFrame(frame, scale=0.1):
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width, height)
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

img = cv.imread("rugby.jpg")
rug = rescaleFrame(img)

cv.imshow('Original', rug)

# 灰度
gray = cv.cvtColor(rug, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# 模糊
blur = cv.GaussianBlur(rug, (9, 9), 0)
cv.imshow("Blur", blur)

# 边缘检测（⭐ 新加的）
edges = cv.Canny(rug, 90, 180)
cv.imshow("Edges", edges)

dilated=cv.dilate(edges,(7,7),iterations=1)
cv.imshow("Dilate",dilated)

eroded = cv.erode(dilated,(3,3),iterations=1)
cv.imshow("Eroded",eroded)

cv.waitKey(0)
cv.destroyAllWindows()

    