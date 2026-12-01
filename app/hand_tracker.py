import os
import cv2 
import mediapipe as mp 
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

HAND_CONNECTIONS = [ 
    (0, 1), (1, 2), (2, 3), (3, 4),        # Polegar
    (0, 5), (5, 6), (6, 7), (7, 8),        # Indicador
    (5, 9), (9, 10), (10, 11), (11, 12),   # Médio
    (9, 13), (13, 14), (14, 15), (15, 16), # Anelar
    (13, 17), (17, 18), (18, 19), (19, 20),# Mínimo
    (0, 17)                                # Base da palma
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
            for hand_landmarks in results.hand_landmarks:
                points = [(int(lm.x * w), int(lm.y * h)) for lm in hand_landmarks]

                for start_index, end_index in HAND_CONNECTIONS:
                    cv2.line(rgb_frame, points[start_index], points[end_index], (240,20,240),2)
                for index, (cx, cy) in enumerate(points):
                    cv2.circle(rgb_frame, (cx, cy), 4, (255,255,255), -1)
                    cv2.putText(rgb_frame, str(index), (cx,cy), cv2.FONT_HERSHEY_COMPLEX, 0.7, (20,200,20), 1)

        return rgb_frame