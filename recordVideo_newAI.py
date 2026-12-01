import degirum as dg
import cv2
from picamera2 import Picamera2
import numpy as np

CAM_ID_FRONT = 1
CAM_ID_BACK = 0
IMG_SIZE = (256, 256) # Zielgröße für Modell

CAMERA_MATRIX = np.array([[100.0,   0.0, IMG_SIZE[1] / 2.0],    # [ focalLength_x,             0, center_x ] 100.0
				          [  0.0,  100.0, IMG_SIZE[0] / 2.0],    # [             0, focalLength_y, center_y ] 77.0
				          [  0.0,   0.0,               1.0]])   # [             0,             0,        1 ]
DISTORTION_COEFFICIENTS = np.array([[-0.186046, 0.02756991, 0.00125694, -0.0011467, -0.0015494]])

def initCams():
	#
	# Cam0
	#
    camF = None
    try:
        camF = Picamera2(camera_num=CAM_ID_FRONT)
    except Exception as e:
        ERROR(f"Failed to initialize camF:\n{e}")
    if camF is not None:
        camF.configure(camF.create_preview_configuration(main={"format": "BGR888", "size": IMG_SIZE}))
        camF.start()
    #
    # Cam1
    #
    camB = None
    try:
        camB = Picamera2(camera_num=CAM_ID_BACK)
    except Exception as e:
        ERROR(f"Failed to initialize camB:\n{e}")
    if camB is not None:
        camB.configure(camB.create_preview_configuration(main={"format": "BGR888", "size": IMG_SIZE}))
        camB.start()
    #
    # Distortion
    #
    mat, roi = cv2.getOptimalNewCameraMatrix(CAMERA_MATRIX, DISTORTION_COEFFICIENTS, IMG_SIZE, 0.57) # 0.435
    mapX, mapY = cv2.initUndistortRectifyMap(CAMERA_MATRIX, DISTORTION_COEFFICIENTS, None, mat, IMG_SIZE, cv2.CV_16SC2)
    return camF, camB, mapX, mapY


def initVideos():
	fourcc = cv2.VideoWriter_fourcc(*'mp4v')
	videoF = cv2.VideoWriter(f"outputVideoFront_newAIV3.mp4", fourcc, 24.0, IMG_SIZE)
	videoB = cv2.VideoWriter(f"outputVideoBack_newAIV3.mp4", fourcc, 24.0, IMG_SIZE)
	return videoF, videoB

#camF, camB = initCams()
camF, camB, mapX, mapY = initCams()
videoF, videoB = initVideos()

def safe_crop_top(img, px=0):
    h, w = img.shape[:2]
    if px == 0:
        return img
    img_cropped = img[px:h, 0:w]  # nur obere px weg, alles andere bleibt
    return cv2.resize(img_cropped, (w, h), interpolation=cv2.INTER_LINEAR)


while True:
    imgF = camF.capture_array('main')
    imgF = cv2.remap(imgF, mapX, mapY, interpolation=cv2.INTER_LINEAR)
    imgB = camB.capture_array('main')
    imgB = cv2.remap(imgB, mapX, mapY, interpolation=cv2.INTER_LINEAR)

    imgF = safe_crop_top(imgF, px=60)
    imgB = safe_crop_top(imgB, px=60)

    videoF.write(imgF)
    videoB.write(imgB)

    #cv2.imshow("Front Cam", imgF)
    #cv2.imshow("Back Cam", imgB)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('x') or key == ord('q'):
        break
videoF.release()
videoB.release()
cv2.destroyAllWindows()
