import os
import cv2 
import time
from matplotlib import category
import mediapipe as mp 
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

Connections = vision.HandLandmarksConnections

HAND_CONNECTIONS = [ 
    Connections.HAND_THUMB_CONNECTIONS,        # Polegar
    Connections.HAND_INDEX_FINGER_CONNECTIONS,  # Indicador
    Connections.HAND_MIDDLE_FINGER_CONNECTIONS, # Médio
    Connections.HAND_RING_FINGER_CONNECTIONS,   # Anelar
    Connections.HAND_PINKY_FINGER_CONNECTIONS,  # Mínimo
    Connections.HAND_PALM_CONNECTIONS           # Base da palma
]

class HandTracker:
    def __init__(self, num_hands=2, min_confidence=0.5):
        # localizando o arquivo hand_landmarker dentro do diretorio atual
        base_dir = os.path.dirname(os.path.abspath(__file__)) 
        model_path = os.path.join(base_dir, "hand_landmarker.task")

        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.HandLandmarkerOptions(
            base_options = base_options,
            running_mode = vision.RunningMode.VIDEO,
            num_hands = num_hands,
            min_hand_detection_confidence=min_confidence,
            min_hand_presence_confidence=min_confidence,
            min_tracking_confidence=min_confidence,
        )
        self.detector = vision.HandLandmarker.create_from_options(options)
        self._start_time = time.monotonic()
        self._last_timestamp_ms = -1

    def _next_timestamp_ms(self) -> int:
        elapsed_ms = int((time.monotonic() - self._start_time) * 1000)
        if elapsed_ms <= self._last_timestamp_ms:
            elapsed_ms = self._last_timestamp_ms + 1
        self._last_timestamp_ms = elapsed_ms
        return elapsed_ms

    def process_frame(self, frame: np.ndarray, draw: bool = True) -> np.ndarray:
        
        h,w, _ = frame.shape
        timestamp_ms = self._next_timestamp_ms()

        rgb_frame = np.ascontiguousarray(frame)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        results = self.detector.detect_for_video(mp_image, timestamp_ms)

        rgb_frame = cv2.flip(rgb_frame, 1)  # Flip the frame horizontally


        if draw and results.hand_landmarks:
            for i, hand_landmarks in enumerate(results.hand_landmarks):
                points = [(int((lm.x * -1) * w + w), int(lm.y * h)) for lm in hand_landmarks]
                hand_box = cv2.boundingRect(np.array(points))

                # cv2.rectangle(rgb_frame, (hand_box[0], hand_box[1]), (hand_box[0] + hand_box[2], hand_box[1] + hand_box[3]), (20, 200, 20), 1)
                cv2.putText(rgb_frame, f"{results.handedness[i][0].category_name}", (hand_box[0] + hand_box[2] // 2, hand_box[1] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (250, 30, 250), 2)
                for index, (cx, cy) in enumerate(points):
                    cv2.circle(rgb_frame, (cx, cy), 4, (255,55,255), -1)
                #    cv2.putText(rgb_frame, str(index), (cx,cy), cv2.FONT_HERSHEY_COMPLEX, 0.7, (20,200,20), 1)
                # for fingers in HAND_CONNECTIONS:
                #    for i in range(len(fingers)):
                #        cv2.line(rgb_frame, points[fingers[i].start], points[fingers[i].end], (200,20,200), 2)
        return rgb_frame