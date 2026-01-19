import cv2
import mediapipe as mp
import pygame
import time

pygame.mixer.init()

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

kamera = cv2.VideoCapture(0)

teslim = False
MIN_YUKSEKLIK_FARKI = 75
start_time = time.time()

font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 2
font_color = (0, 0, 255)
thickness = 4
line_type = cv2.LINE_AA

while kamera.isOpened():
    ret, frame = kamera.read()
    if not ret:
        break

    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        results = pose.process(rgb)

    text_to_show = ""

    if results.pose_landmarks:
        mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        landmarks = results.pose_landmarks.landmark
        right_hand_y = int(landmarks[16].y * h)
        right_shoulder_y = int(landmarks[12].y * h)
        left_hand_y = int(landmarks[15].y * h)
        left_shoulder_y = int(landmarks[11].y * h)

        eller_yukari = (right_shoulder_y - right_hand_y > MIN_YUKSEKLIK_FARKI and
                        left_shoulder_y - left_hand_y > MIN_YUKSEKLIK_FARKI)

        if eller_yukari:
            if not teslim:
                text_to_show = "TESLIM OLDU"
                pygame.mixer.music.load("C:/Users/Javel/javel-motion-project/allah.mp3")
                pygame.mixer.music.play()
                teslim = True
        else:
            if teslim:
                text_to_show = "ELLERINI INDIRDI"
                pygame.mixer.music.stop()
                teslim = False

    if time.time() - start_time >= 39:
        pygame.mixer.music.stop()
        kamera.release()
        cv2.destroyAllWindows()
        print("DUSMAN TESLIM OLDU")
        break

    if text_to_show:
        cv2.putText(frame, text_to_show, (50, 100), font, font_scale, font_color, thickness, line_type)

    cv2.imshow("Motion Capture", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

kamera.release()
cv2.destroyAllWindows()
