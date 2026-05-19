import cv2 as cv

img = cv.imread('messi_gray.png',0)
cv.imshow('grey messi',img)

cv.waitKey(0)
cv.destroyAllWindows()