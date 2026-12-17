import cv2
import numpy as np

def main():
    dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    marker = cv2.aruco.drawMarker(dictionary, 0, 400)
    marker = cv2.copyMakeBorder(marker, 60,60,60,60,cv2.BORDER_CONSTANT,value=255)
    cv2.imwrite('aruco_0.png', marker)
    print('Saved aruco_0.png')
