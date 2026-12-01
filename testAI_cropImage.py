import degirum as dg
import cv2
from picamera2 import Picamera2
import numpy as np

CAM_ID_FRONT = 1
CAM_ID_BACK = 0
CAM_RES = (256, 256)  # Kamera direkt auf Zielgröße
IMG_SIZE = (256, 256) # Zielgröße für Modell

def initCams():
    # Cam0
    camF = None
    try:
        camF = Picamera2(camera_num=CAM_ID_FRONT)
    except Exception as e:
        print(f"Failed to initialize camF:\n{e}")
    if camF is not None:
        camF.configure(camF.create_preview_configuration(main={"format": "BGR888", "size": CAM_RES}))
        camF.start()

    # Cam1
    camB = None
    try:
        camB = Picamera2(camera_num=CAM_ID_BACK)
    except Exception as e:
        print(f"Failed to initialize camB:\n{e}")
    if camB is not None:
        camB.configure(camB.create_preview_configuration(main={"format": "BGR888", "size": CAM_RES}))
        camB.start()

    return camF, camB

# Modell laden
model = dg.load_model(model_name='yolov8n_seg', inference_host_address='@local',
                      zoo_url='./testModelZoo/yolov8n_seg.json')

camF, camB = initCams()

# Funktion für Crop + Resize
def crop_and_resize(img, top_crop=0, bottom_crop=0, output_size=(256,256)):
    h, w = img.shape[:2]
    y1 = top_crop
    y2 = h - bottom_crop
    img_cropped = img[y1:y2, :]  # alles in der Breite behalten
    #return img_cropped
    return cv2.resize(img_cropped, output_size, interpolation=cv2.INTER_AREA)

while True:
    img0 = camF.capture_array() if camF is not None else np.zeros((CAM_RES[0], CAM_RES[1], 3), dtype=np.uint8)
    img1 = camB.capture_array() if camB is not None else np.zeros((CAM_RES[0], CAM_RES[1], 3), dtype=np.uint8)

    # Crop oben/unten und resize auf 256x256
    img0_resized = crop_and_resize(img0, top_crop=40, bottom_crop=50, output_size=IMG_SIZE)
    img1_resized = crop_and_resize(img1, top_crop=40, bottom_crop=50, output_size=IMG_SIZE)

    # Modell-Inferenz
    # results0 = model(img0_resized)
    # results1 = model(img1_resized)

    # Anzeige
    cv2.imshow("Front Cam", img0_resized)
    cv2.imshow("Back Cam", img1_resized)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('x') or key == ord('q'):
        break

cv2.destroyAllWindows()
