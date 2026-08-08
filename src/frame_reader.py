import cv2
cap=cv2.VideoCapture("video.mp4"); print("FPS:",cap.get(cv2.CAP_PROP_FPS)); cap.release()
