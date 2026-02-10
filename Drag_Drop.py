import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math
import time


SMOOTHENING = 4
FRAME_MARGIN = 100
PINCH_THRESHOLD = 35
ACTION_DELAY = 0.35


pyautogui.FAILSAFE = False
screen_w, screen_h = pyautogui.size()

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
draw = mp.solutions.drawing_utils

prev_x, prev_y = 0, 0
paused = False
dragging = False
last_action_time = 0

def fingers_up(lm):
    tips = [4, 8, 12, 16, 20]
    fingers = []
    fingers.append(lm[4].x < lm[3].x)
    for i in range(1, 5):
        fingers.append(lm[tips[i]].y < lm[tips[i] - 2].y)
    return fingers

while True:
    ret, img = cap.read()
    if not ret:
        break

    img = cv2.flip(img, 1)
    h, w, _ = img.shape

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    xmin, xmax = FRAME_MARGIN, w - FRAME_MARGIN
    ymin, ymax = FRAME_MARGIN, h - FRAME_MARGIN
    cv2.rectangle(img, (xmin, ymin), (xmax, ymax), (0, 255, 0), 2)

    if result.multi_hand_landmarks:
        hand = result.multi_hand_landmarks[0]
        lm = hand.landmark
        fingers = fingers_up(lm)

        ix, iy = int(lm[8].x * w), int(lm[8].y * h)
        ix = np.clip(ix, xmin, xmax)
        iy = np.clip(iy, ymin, ymax)

        screen_x = np.interp(ix, [xmin, xmax], [0, screen_w])
        screen_y = np.interp(iy, [ymin, ymax], [0, screen_h])

        curr_x = prev_x + (screen_x - prev_x) / SMOOTHENING
        curr_y = prev_y + (screen_y - prev_y) / SMOOTHENING

        if not paused:
            pyautogui.moveTo(curr_x, curr_y)

        tx, ty = int(lm[4].x * w), int(lm[4].y * h)
        mx, my = int(lm[12].x * w), int(lm[12].y * h)

        d_index_thumb = math.hypot(ix - tx, iy - ty)
        d_middle_thumb = math.hypot(mx - tx, my - ty)

        pinch_index = d_index_thumb < PINCH_THRESHOLD
        pinch_middle = d_middle_thumb < PINCH_THRESHOLD

        now = time.time()

        if (
            pinch_index and pinch_middle
            and not paused
            and now - last_action_time > ACTION_DELAY
        ):
            if dragging:
                pyautogui.mouseUp()
                dragging = False

            pyautogui.doubleClick()
            last_action_time = now

        elif pinch_index and not pinch_middle and not paused:
            if not dragging:
                pyautogui.mouseDown()
                dragging = True

        else:
            if dragging:
                pyautogui.mouseUp()
                dragging = False

        if (
            pinch_middle and not pinch_index
            and not paused
            and now - last_action_time > ACTION_DELAY
        ):
            pyautogui.rightClick()
            last_action_time = now

        if fingers == [0, 0, 0, 0, 0]:
            paused = True

        if fingers == [1, 1, 1, 1, 1]:
            paused = False

        prev_x, prev_y = curr_x, curr_y
        draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Hand Gesture Virtual Mouse", img)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
