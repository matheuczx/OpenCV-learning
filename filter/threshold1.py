import cv2 as cv
import numpy as np

# Load the original image in full color
img = cv.imread('messi.jpg') # Make sure this file is in your ~/opencv/filter/ folder!

if img is None:
    print("❌ Error: Cannot find your image file in ~/opencv/filter/")
    exit()

# Convert to grayscale for threshold processing
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

def trackbar(x):
    # Example threshold operations (yours might look slightly different)
    _, img1 = cv.threshold(gray, x, 255, cv.THRESH_BINARY)
    _, img2 = cv.threshold(gray, x, 255, cv.THRESH_BINARY_INV)
    
    # --- CRITICAL FIX: Convert 1-channel images to 3-channel BGR layouts ---
    img1_3ch = cv.cvtColor(img1, cv.COLOR_GRAY2BGR)
    img2_3ch = cv.cvtColor(img2, cv.COLOR_GRAY2BGR)
    # ----------------------------------------------------------------------
    
    # Now all three images have identical structures and can be stacked safely!
    combined_view = np.hstack([img, img1_3ch, img2_3ch])
    
    cv.imshow('window', combined_view)

# Setup window and trackbar
cv.namedWindow('window')
cv.createTrackbar('Threshold', 'window', 127, 255, trackbar)

# Call it manually once to initialize the view (matching your line 14)
trackbar(127)

cv.waitKey(0)
cv.destroyAllWindows()