# Select end point with the mouse
import cv2 as cv
import numpy as np

GREEN = (0, 255, 0)
p0, p1 = (100, 30), (400, 90)

def mouse(event, x, y, flags, param):
    # CRITICAL FIX: Tell the function to modify the global variables outside
    global p1
    
    # FIX: Use event check for a clean left-click action
    if event == cv.EVENT_LBUTTONDOWN:
        p1 = (x, y)
        
        # Reset the canvas to pure black
        img[:] = 0
        
        # SAFE OVERLAY ALTERNATIVE: Draw coordinates directly onto the image pixels
        text = f'p1=({x}, {y})'
        cv.putText(img, text, (15, 25), cv.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        # Draw the updated line to the new endpoint
        cv.line(img, p0, p1, GREEN, 10)
        
        # Refresh the screen
        cv.imshow('window', img)

# Create the base black image
img = np.zeros((100, 500, 3), np.uint8)

# Draw the initial default line
cv.line(img, p0, p1, GREEN, 10)

cv.namedWindow('window')
cv.imshow('window', img)

# Link the mouse event listener
cv.setMouseCallback('window', mouse)

cv.waitKey(0)
cv.destroyAllWindows()