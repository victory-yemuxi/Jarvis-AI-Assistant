# modules/vision.py
import cv2
import mediapipe as mp
import numpy as np
import pyautogui
import math
import time
import config
from utils.filters import OneEuroFilter

class HandDetector:
    def __init__(self):
        self.hands = mp.solutions.hands.Hands(max_num_hands=1)
        self.mp_draw = mp.solutions.drawing_utils
    def find_hands(self, img):
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        if self.results.multi_hand_landmarks:
            for hl in self.results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(img, hl, mp.solutions.hands.HAND_CONNECTIONS)
        return img
    def find_position(self, img):
        lm_list = []
        if self.results.multi_hand_landmarks:
            for id, lm in enumerate(self.results.multi_hand_landmarks[0].landmark):
                h, w, c = img.shape
                lm_list.append([id, int(lm.x*w), int(lm.y*h)])
        return lm_list

def run_vision(status_getter):
    cap = cv2.VideoCapture(0)
    cap.set(3, config.CAM_W)
    cap.set(4, config.CAM_H)
    detector = HandDetector()
    scr_w, scr_h = pyautogui.size()
    physics_x = OneEuroFilter(config.ONE_EURO_MIN_CUTOFF, config.ONE_EURO_BETA)
    physics_y = OneEuroFilter(config.ONE_EURO_MIN_CUTOFF, config.ONE_EURO_BETA)

    while True:
        success, img = cap.read()
        if not success: break
        img = cv2.flip(img, 1)
        img = detector.find_hands(img)
        lm = detector.find_position(img)
        
        if lm:
            x1, y1 = lm[8][1:]
            x2, y2 = lm[4][1:]
            tx = np.interp(x1, (config.FRAME_MARGIN, config.CAM_W-config.FRAME_MARGIN), (0, scr_w))
            ty = np.interp(y1, (config.FRAME_MARGIN, config.CAM_H-config.FRAME_MARGIN), (0, scr_h))
            
            curr = time.time()
            sx = physics_x.process(tx, curr)
            sy = physics_y.process(ty, curr)
            
            dist = math.hypot(x2-x1, y2-y1)
            if dist < config.CLICK_THRESHOLD:
                pyautogui.click()
                cv2.circle(img, (x1, y1), 15, (0, 255, 0), -1)
            else:
                try: pyautogui.moveTo(sx, sy)
                except: pass

        # UI
        cv2.rectangle(img, (config.FRAME_MARGIN, config.FRAME_MARGIN), 
                     (config.CAM_W-config.FRAME_MARGIN, config.CAM_H-config.FRAME_MARGIN), (255, 0, 255), 2)
        cv2.putText(img, status_getter(), (20, 50), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 255), 2)
        cv2.imshow("Jarvis Modular", img)
        if cv2.waitKey(1) & 0xFF == ord('q'): break
    cap.release()
    cv2.destroyAllWindows()