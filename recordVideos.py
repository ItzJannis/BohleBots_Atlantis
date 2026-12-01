from Setup import *
from time import time



def initVideos():
	fourcc = cv2.VideoWriter_fourcc(*'mp4v')
	t = int(time())
	videoF = cv2.VideoWriter(f"outputVideoFront_{t}.mp4", fourcc, 24.0, IMG_SIZE)
	videoB = cv2.VideoWriter(f"outputVideoBack_{t}.mp4", fourcc, 24.0, IMG_SIZE)
	return videoF, videoB



if __name__ == "__main__":
	camF, camB, mapX, mapY = initCams()
	videoF, videoB = initVideos()
	start = time()
	if camF is not None and camB is not None:
		while time() - start < 30:
			imgF = camF.capture_array()
			imgB = camB.capture_array()
			imgF = cv2.remap(imgF, mapX, mapY, interpolation=cv2.INTER_LINEAR)
			imgB = cv2.remap(imgB, mapX, mapY, interpolation=cv2.INTER_LINEAR)
			imgF_bgr = cv2.cvtColor(imgF, cv2.COLOR_RGB2BGR)
			imgB_bgr = cv2.cvtColor(imgB, cv2.COLOR_RGB2BGR)
			videoF.write(imgF_bgr)
			videoB.write(imgB_bgr)
			#cv2.imshow("Front", imgF_bgr)
			#cv2.imshow("Back", imgB_bgr)
			# Exit on 'q' key
			#if cv2.waitKey(1) == ord('q'):
			#	break
		videoF.release()
		videoB.release()
		#cv2.destroyAllWindows()
