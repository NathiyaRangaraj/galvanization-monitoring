"""Anonymized sample: adaptive thresholding for lighting robustness.
17 tanks, harsh sunlight by day, dark/reflective tanks by night.
Global thresholding failed; adaptive (local) thresholding normalised
each frame region so beam/number detection stayed reliable.
Client code and parameters are not included.
"""
# import cv2
# gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
# enhanced = cv2.adaptiveThreshold(
#     gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
#     cv2.THRESH_BINARY, blockSize=51, C=10)
# detections = model.detect(enhanced)
