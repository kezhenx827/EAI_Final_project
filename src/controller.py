# 開攝影機、用推論手勢、茶map對應操作、呼叫 gui 模擬

import cv2 # openCV 開啟攝影機和影像處理
import pyautogui # 模擬鍵盤和滑鼠操作
import webbrowser # 打開yt
import time # 控制延遲
from ultralytics import YOLO

### Device Check ### 
import torch
torch.backends.mps.is_available()  # True 表示可以用

# 要改成自己做的 models 位置
model = YOLO("best.pt")  # fine-tune 後的手勢分類模型 


# Open YouTube
webbrowser.open("https://www.youtube.com")
time.sleep(5)

# Hand detection setup
cap = cv2.VideoCapture(0) # 開攝影機

### Model Detection ### 
while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    h, w, c = img.shape
    results = model.predict(img, stream=True)  # stream=True 可以逐張影像
    


    cv2.imshow("Gesture Controller", img)
    if cv2.waitKey(1) == ord('q'):
        break






######################

cap.release()
cv2.destroyAllWindows()